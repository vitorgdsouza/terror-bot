"""Sobe o vídeo direto pela API do YouTube (sem Upload-Post) como PRIVADO e AGENDADO para a hora da faixa.

    python -m src.agendar_yt escopo     # mostra os escopos do token (precisa de youtube.upload ou youtube)
    python -m src.agendar_yt            # sobe baixado/**/video_final.mp4 com título, descrição, thumb e publishAt

Variáveis: TITULO_YOUTUBE, LEGENDA_POST, PUBLICAR_EM (ISO UTC, ex.: 2026-11-26T19:17:00Z; vazio = fica só privado).
Se o YouTube travar o vídeo como privado (projeto de API não verificado), o aviso diz isso: aí o Vitor só abre o Studio e publica.
"""
import json, time
import os
import sys
from pathlib import Path

import requests

from .util import RAIZ, log


def escopo():
    from .analise import _token
    tok = _token()
    r = requests.get("https://oauth2.googleapis.com/tokeninfo", params={"access_token": tok}, timeout=30)
    print("escopos do token:", r.json().get("scope"))


def _capitulos_do_log(base: Path) -> str:
    """Capítulos tirados do log do render (linhas "0:00 A caixa" depois de "Capítulos:"), se o capitulos.txt faltar."""
    import re
    for arq in sorted(base.rglob("*.log")) + sorted(base.rglob("*.txt")):
        linhas, dentro = [], False
        for ln in arq.read_text(encoding="utf-8", errors="ignore").splitlines():
            if "Capítulos:" in ln:
                linhas, dentro = [], True
                continue
            m = re.search(r"\s(\d{1,2}:\d{2}) (\S.*)$", " " + ln) if dentro else None
            if m:
                linhas.append(f"{m.group(1)} {m.group(2).strip()}")
            elif dentro and linhas:
                dentro = False
        if linhas and linhas[0].startswith("0:00"):
            return "\n".join(linhas)
    return ""


def subir_longo(run_dir: str, roteiro: str, quando: str):
    """Vídeo longo: baixado/<run>/longo/video_longo.mp4 + thumb_longo.jpg, descrição = legenda_post + capítulos.
    Serve aos dois canais: o terror (roteiros/longo_terror_*.json, categoria 24) e o E Se Fosse Real? (categoria 28).
    O token é o do workflow que chama (fila.yml = terror, fila-esfr.yml = E Se Fosse Real?)."""
    import re
    from . import telegram
    from .analise import _token
    from .thumb_youtube import definir
    base = Path(run_dir)
    video = next(base.rglob("video_longo.mp4"))
    thumb = next(base.rglob("thumb_longo.jpg"), None)
    r = json.loads(Path(roteiro).read_text(encoding="utf-8"))
    esfr = r.get("canal") == "esfr" or "roteiros/esfr/" in roteiro
    if esfr:
        cap = Path(roteiro.replace("roteiros/esfr/", "data/esfr/").replace(".json", "_capitulos.txt").replace("longo_01_planetas", "longo_01"))
        if not cap.exists():                              # capítulos do próprio render (artefato video-longo)
            cap = next(base.rglob("capitulos.txt"), cap)
        caps = cap.read_text(encoding="utf-8").strip() if cap.exists() else ""
        legenda = r.get("legenda_post", "").strip()
    else:
        cap = next(base.rglob("capitulos.txt"), None)     # capítulos reais do render (artefato video-longo-terror)
        caps = cap.read_text(encoding="utf-8").strip() if cap else _capitulos_do_log(base)
        # a legenda do roteiro traz uma lista de tempos ESTIMADOS: sai, para valer só a lista real do render
        legenda = re.sub(r"\n{3,}", "\n\n", "\n".join(l for l in r.get("legenda_post", "").splitlines()
                                                    if not re.match(r"^\d{1,2}:\d{2} ", l.strip()))).strip()
        if not caps:
            log("AVISO: sem capítulos (nem capitulos.txt nem log): descrição sem capítulos")
    desc = legenda + ("\n\nCapítulos:\n" + caps if caps else "")
    if not esfr and r.get("hashtags"):
        desc += "\n\n" + " ".join(r["hashtags"])
    corpo = {"snippet": {"title": r["titulo_youtube"][:100], "description": desc[:4900], "categoryId": "28" if esfr else "24",
                         "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"},
             "status": {"privacyStatus": "private", "publishAt": quando, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
    tok = _token()
    ini = requests.post("https://www.googleapis.com/upload/youtube/v3/videos", timeout=60,
                        params={"uploadType": "resumable", "part": "snippet,status", "notifySubscribers": "true"},
                        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                                 "X-Upload-Content-Type": "video/mp4"}, data=json.dumps(corpo))
    if ini.status_code >= 400:
        sys.exit(f"falhou: {ini.status_code} {ini.text[:400]}")
    up = requests.put(ini.headers["Location"], data=video.read_bytes(), timeout=1800,
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"})
    v = up.json()
    if "id" not in v:
        sys.exit(f"upload falhou: {up.text[:400]}")
    vid = v["id"]
    log(f"Subiu: {vid} | status: {json.dumps(v.get('status'))}")
    st = "sem thumb"
    if thumb:
        from PIL import Image
        t2 = thumb.with_name("thumb_yt.jpg")
        im = Image.open(thumb).convert("RGB")
        log(f"Thumb: {im.size[0]}x{im.size[1]}")
        im.save(t2, quality=85)
        st = f"thumb {definir(vid, t2, tok).get('_status')}"
    reg = r
    if not esfr:                                      # para reaplicar a thumb 16:9 certa (a do motor do terror) depois de público
        from .longo_terror import preparar
        reg = dict(preparar(r), modulo="src.longo_terror")
    _registrar(vid, quando, roteiro, reg)             # para a thumb ser reaplicada depois de pública
    from datetime import datetime, timedelta
    brt = (datetime.fromisoformat(quando.replace("Z", "+00:00")) - timedelta(hours=3)).strftime("%d/%m às %Hh%M")
    pre = "[E Se Fosse Real?]" if esfr else "[Você Escaparia?]"
    msg = (f"{pre} VÍDEO LONGO agendado: \"{r['titulo_youtube']}\"\nSai sozinho às {quando} (UTC; {brt} de Brasília), "
           f"com descrição e capítulos. {st}\nhttps://studio.youtube.com/video/{vid}/edit")
    telegram.enviar_mensagem(msg)
    Path(os.environ.get("GITHUB_OUTPUT", "/dev/null")).open("a").write(f"video_id={vid}\n")
    print(msg)


def _versao_do_repo(r: dict) -> dict:
    """O roteiro que vem no artefato do render é de quando o vídeo foi feito; o do repositório pode ter thumb nova."""
    iguais = []
    for f in sorted((RAIZ / "roteiros").rglob("*.json")):
        try:
            x = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(x, dict) and x.get("titulo") == r.get("titulo") and x.get("canal", "") == r.get("canal", ""):
            iguais.append(x)
    # 28/12: a sorveteria 3D foi ao ar com a thumb da versão 2D, porque as duas têm o mesmo título. Vale a mesma arte e formato.
    for chaves in (("thumb_arte", "formato"), ("formato",)):
        certos = [x for x in iguais if all(x.get(k) == r.get(k) for k in chaves)]
        if certos:
            return certos[-1]
    return r


def subir():
    from . import telegram
    from .analise import _token
    base = RAIZ / "baixado"
    videos = sorted(base.rglob("video_final.mp4"), key=lambda p: p.stat().st_mtime)
    if not videos:
        sys.exit("sem vídeo em baixado/")
    roteiros = sorted(base.rglob("roteiro.json"))
    r = json.loads(roteiros[0].read_text(encoding="utf-8")) if roteiros else {}
    r = _versao_do_repo(r)
    titulo = (os.environ.get("TITULO_YOUTUBE") or r.get("titulo_youtube") or r.get("titulo", "")).strip()[:100]
    desc = (os.environ.get("LEGENDA_POST") or r.get("legenda_post", "")).strip()[:4900]
    quando = os.environ.get("PUBLICAR_EM", "").strip()
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if quando:
        status["publishAt"] = quando
    corpo = {"snippet": {"title": titulo, "description": desc, "categoryId": "28" if r.get("canal") == "esfr" and r.get("formato") != "novela" else "24",
                         "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"}, "status": status}
    tok = _token()
    ini = requests.post("https://www.googleapis.com/upload/youtube/v3/videos", timeout=60,
                        params={"uploadType": "resumable", "part": "snippet,status", "notifySubscribers": "true"},
                        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                                 "X-Upload-Content-Type": "video/mp4"}, data=json.dumps(corpo))
    if ini.status_code >= 400:
        telegram.enviar_mensagem(f"Agendar no YouTube falhou ({ini.status_code}): {ini.text[:400]}")
        sys.exit(f"falhou: {ini.status_code} {ini.text[:400]}")
    up = requests.put(ini.headers["Location"], data=videos[-1].read_bytes(), timeout=600,
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"})
    v = up.json()
    if up.status_code >= 400 or "id" not in v:
        telegram.enviar_mensagem(f"Upload no YouTube falhou ({up.status_code}): {up.text[:400]}")
        sys.exit(f"upload falhou: {up.text[:400]}")
    vid = v["id"]
    log(f"Subiu: {vid} | status: {json.dumps(v.get('status'))}")
    thumb = "thumb: não"
    try:
        from .thumb_youtube import _gerar_thumb, definir, _marcar
        img = _gerar_thumb(r, RAIZ / "trabalho" / "thumbs")
        if img:
            res = definir(vid, img, tok)
            thumb = "thumb: ok" if res.get("_status", 500) < 300 else f"thumb: {res.get('_status')}"
            if res.get("_status", 500) < 300:
                _marcar(vid, titulo)
    except Exception as e:
        thumb = f"thumb: falhou ({e})"
    st = v.get("status", {})
    travado = st.get("privacyStatus") == "private" and quando and not st.get("publishAt")
    hora = ""
    if st.get("publishAt"):
        from datetime import datetime, timedelta
        h = datetime.fromisoformat(st["publishAt"].replace("Z", "+00:00")) - timedelta(hours=3)
        hora = h.strftime("%d/%m às %Hh%M")
    msg = (f"{'[E Se Fosse Real?] ' if r.get('canal') == 'esfr' else ''}No YouTube, pronto: \"{titulo}\"\n"
           f"https://studio.youtube.com/video/{vid}/edit\n"
           + (f"Agendado: sai sozinho {hora}. Não precisa fazer nada no YouTube." if hora else
              "Ficou PRIVADO, sem agendamento: abra o link e toque em Publicar.")
           + (" (O YouTube não aceitou o agendamento pela API.)" if travado else "")
           + f"\n{thumb}")
    try:                                              # o vídeo JÁ subiu: falha no aviso não pode impedir o "fila feito"
        telegram.enviar_mensagem(msg[:3800])          # (11/12: o Telegram caiu e a Fita 5 ia subir duplicada)
    except Exception as e:
        log(f"Aviso no Telegram falhou (o vídeo já está agendado): {e}")
    print(msg)
    _registrar(vid, quando, os.environ.get("ROTEIRO_ARQ", ""), r)
    Path(os.environ.get("GITHUB_OUTPUT", "/dev/null")).open("a").write(f"video_id={vid}\n")
    _esperar_e_reaplicar(vid, quando, r)


def _esperar_e_reaplicar(vid: str, quando: str, r: dict):
    """O cron do GitHub atrasa ou nem roda. Então o próprio job espera o vídeo ficar público e reaplica a thumb
    (1 min e 4 min depois da hora). Repositório público: os minutos do Actions são grátis."""
    import time
    from datetime import datetime, timezone
    from .analise import _token, _get, DATA
    from .thumb_youtube import _gerar_thumb, definir
    if not quando:
        return
    alvo = datetime.fromisoformat(quando.replace("Z", "+00:00")).timestamp()
    espera = alvo + 60 - time.time()
    if espera > 40 * 60:                          # longe: um job próprio dorme até a hora exata (thumb-na-hora.yml)
        try:
            import requests
            canal = "esfr" if (os.environ.get("CANAL") == "esfr" or r.get("canal") == "esfr") else "terror"
            resp = requests.post(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/thumb-na-hora.yml/dispatches",
                                 headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "Accept": "application/vnd.github+json"},
                                 json={"ref": "main", "inputs": {"video_id": vid, "quando": quando, "canal": canal}}, timeout=30)
            log(f"Thumb na hora agendada para {quando}: {resp.status_code}")
        except Exception as e:
            log(f"Não consegui agendar a thumb na hora ({e}); a reserva de hora em hora cobre")
        return
    if espera > 0:
        log(f"Esperando {int(espera)} s para o vídeo ficar público e reaplicar a thumb")
        time.sleep(espera)
    for tentativa in range(4):
        tok = _token()
        st = (_get(f"{DATA}/videos", tok, part="status", id=vid).get("items") or [{}])[0].get("status", {})
        if st.get("privacyStatus") == "public":
            img = _gerar_thumb(r, RAIZ / "trabalho" / "thumbs")
            res = definir(vid, img, tok).get("_status") if img else None
            log(f"Thumb reaplicada no vídeo público {vid}: {res}")
            if res and res < 300:
                marcar_thumb_ok(vid)
                return
        time.sleep(90)


AGENDADOS = RAIZ / "data" / "agendados.json"          # legado: só leitura (o arquivo único perdia vídeos)
AGENDADOS_DIR = RAIZ / "data" / "agendados"           # 1 arquivo por vídeo: dois workflows nunca apagam o registro um do outro
THUMBS_OK = RAIZ / "data" / "thumbs_ok"               # 1 marcador por vídeo com a thumb já reaplicada depois de público


def carregar_agendados() -> list:
    """19/12: o agendados.json único era reescrito inteiro por jobs que dormiam horas com uma cópia velha, e o
    rebase -X theirs apagava os vídeos novos (Amigo secreto, Halley e Natal 49 h ficaram sem thumb). Agora cada
    vídeo tem o seu arquivo; o antigo continua sendo lido."""
    por_id = {}
    if AGENDADOS.exists():
        for a in json.loads(AGENDADOS.read_text(encoding="utf-8")):
            por_id[a["id"]] = a
    if AGENDADOS_DIR.exists():
        for f in sorted(AGENDADOS_DIR.glob("*.json")):
            a = json.loads(f.read_text(encoding="utf-8"))
            por_id[a["id"]] = a
    for a in por_id.values():
        if (THUMBS_OK / a["id"]).exists():
            a["thumb_reaplicada"] = True
    return list(por_id.values())


def marcar_thumb_ok(vid: str) -> None:
    THUMBS_OK.mkdir(parents=True, exist_ok=True)
    (THUMBS_OK / vid).write_text(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) + "\n", encoding="utf-8")


def _thumb_longo(r: dict) -> Path:
    """Thumb do vídeo longo. Se o roteiro tem "modulo" próprio (ex.: src.longo_incursao), usa o thumb DELE;
    o src.longo.thumb é o dos 8 planetas e trocaria a thumb certa por outra."""
    import importlib
    mod = importlib.import_module(r["modulo"]) if r.get("modulo") else None
    if mod is None or not hasattr(mod, "thumb"):
        from . import longo as mod
    pasta = RAIZ / "trabalho" / "thumbs"
    pasta.mkdir(parents=True, exist_ok=True)  # no runner limpo a pasta não existe (12/12: o reaplicar caía aqui)
    return mod.thumb(r, pasta / "thumb_longo.jpg")


def _registrar(vid: str, quando: str, arq: str, r: dict):
    """Guarda o vídeo agendado: depois de público, a thumb é aplicada de novo (no privado o YouTube às vezes não mostra)."""
    AGENDADOS_DIR.mkdir(parents=True, exist_ok=True)
    (AGENDADOS_DIR / f"{vid}.json").write_text(json.dumps({"id": vid, "publicar_em": quando, "canal": r.get("canal", "terror"),
                                                          "roteiro": r, "thumb_reaplicada": False}, ensure_ascii=False, indent=1), encoding="utf-8")


def reaplicar():
    """Para cada vídeo deste canal já publicado (publicar_em passou) e com a thumb ainda não reaplicada: aplica de novo."""
    from datetime import datetime, timezone
    from .analise import _token
    from .thumb_youtube import _gerar_thumb, definir
    canal = "esfr" if os.environ.get("CANAL") == "esfr" else "terror"
    lst = carregar_agendados()
    agora = datetime.now(timezone.utc)
    tok = None
    for a in lst:
        if a.get("thumb_reaplicada") or a.get("canal", "terror") != canal or not a.get("publicar_em"):
            continue
        if datetime.fromisoformat(a["publicar_em"].replace("Z", "+00:00")) > agora:
            continue
        tok = tok or _token()
        try:  # um vídeo com erro não pode travar a thumb dos outros
            a["roteiro"] = _versao_do_repo(a["roteiro"])
            if a["roteiro"].get("blocos"):
                img = _thumb_longo(a["roteiro"])
            else:
                img = _gerar_thumb(a["roteiro"], RAIZ / "trabalho" / "thumbs")
            st = definir(a["id"], img, tok).get("_status", 500) if img else 0
        except Exception as e:
            print("ERRO", a["id"], repr(e)[:200])
            st = 0
        print("REAPLICADA", a["id"], st)
        if st and st < 300:
            marcar_thumb_ok(a["id"])


def status(vid: str):
    from .analise import _token, _get, DATA
    d = _get(f"{DATA}/videos", _token(), part="status,statistics,snippet,contentDetails,fileDetails", id=vid)
    for v in d.get("items", []):
        a = ((v.get("fileDetails") or {}).get("videoStreams") or [{}])[0]
        print("FORMATO", v.get("id"), a.get("widthPixels"), "x", a.get("heightPixels"), "| rotação", a.get("rotation"), "| proporção", a.get("aspectRatio"), "| duração", (v.get("contentDetails") or {}).get("duration"), "| Short:", bool(a.get("heightPixels", 0) >= a.get("widthPixels", 1)))
        print("STATUS", v.get("id"), v.get("snippet", {}).get("title", "")[:50], json.dumps(v["status"]), json.dumps(v.get("statistics")))


def cancelar(ids: str):
    """Tira o agendamento (fica PRIVADO, sem data): não apaga nada. Para duplicados agendados por engano."""
    import requests
    from .analise import _token
    tok = _token()
    for vid in [v.strip() for v in ids.split(",") if v.strip()]:
        r = requests.put("https://www.googleapis.com/youtube/v3/videos", params={"part": "status"},
                         headers={"Authorization": f"Bearer {tok}"},
                         json={"id": vid, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False}}, timeout=60)
        print("CANCELADO", vid, r.status_code, json.dumps(r.json().get("status", r.json()))[:200])


def reagendar(vid: str, quando: str):
    """Muda a hora de um vídeo já agendado (continua PRIVADO até publishAt). Para agendamento na faixa errada."""
    import requests
    from .analise import _token
    tok = _token()
    st = {"privacyStatus": "private", "publishAt": quando, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    r = requests.put("https://www.googleapis.com/youtube/v3/videos", params={"part": "status"},
                     headers={"Authorization": f"Bearer {tok}"}, json={"id": vid, "status": st}, timeout=60)
    print("REAGENDADO", vid, r.status_code, json.dumps(r.json().get("status", r.json()))[:300])
    if r.status_code >= 300:
        sys.exit(1)
    arq = AGENDADOS_DIR / f"{vid}.json"
    if arq.exists():
        d = json.loads(arq.read_text(encoding="utf-8"))
        d["publicar_em"] = quando
        arq.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["escopo"]:
        escopo()
    elif sys.argv[1:2] == ["reaplicar"]:
        reaplicar()
    elif sys.argv[1:2] == ["longo"]:                 # longo <pasta> <roteiro> <publishAt>
        subir_longo(sys.argv[2], sys.argv[3], sys.argv[4])
    elif sys.argv[1:2] == ["thumb"]:                 # thumb <video_id> <roteiro.json>
        from .thumb_youtube import _gerar_thumb, definir
        rr = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
        if rr.get("blocos"):                          # vídeo longo: thumb 16:9 própria (a do "modulo" do roteiro)
            img = _thumb_longo(rr)
        else:
            img = _gerar_thumb(rr, RAIZ / "trabalho" / "thumbs")
        print("THUMB", sys.argv[2], definir(sys.argv[2], img).get("_status"))
    elif sys.argv[1:2] == ["status"]:
        status(sys.argv[2])
    elif sys.argv[1:2] == ["reagendar"]:             # reagendar <video_id> <publishAt ISO UTC>
        reagendar(sys.argv[2], sys.argv[3])
    elif sys.argv[1:2] == ["cancelar"]:              # cancelar <id,id>: deixa privado e sem data (não apaga)
        cancelar(sys.argv[2])
    else:
        subir()
