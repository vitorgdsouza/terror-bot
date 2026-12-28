"""Thumb na hora exata: dorme até 1 min depois da publicação de UM vídeo e reaplica a thumb assim que ele fica
público, conferindo de novo 3 min depois. Se faltar mais de 5 h, dorme 5 h e se re-agenda (limite de 6 h por job).
Uso: python -m src.thumb_na_hora <video_id> <publicar_em ISO>"""
import json, os, sys, time
from datetime import datetime

import requests

import glob, subprocess

from .agendar_yt import RAIZ, _thumb_longo, _versao_do_repo, carregar_agendados, marcar_thumb_ok
from .analise import DATA, _get, _token
from .thumb_youtube import _gerar_thumb, definir

MAX_ESPERA = 5 * 3600


def _redespachar(vid: str, quando: str, canal: str) -> None:
    r = requests.post(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/thumb-na-hora.yml/dispatches",
                      headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "Accept": "application/vnd.github+json"},
                      json={"ref": "main", "inputs": {"video_id": vid, "quando": quando, "canal": canal}}, timeout=30)
    print("re-agendado:", r.status_code)


def _roteiro_pelo_titulo(vid: str):
    """Reserva: sem registro, acha o roteiro pelo título do vídeo no YouTube."""
    tit = ((_get(f"{DATA}/videos", _token(), part="snippet", id=vid).get("items") or [{}])[0].get("snippet") or {}).get("title", "")
    for f in sorted(glob.glob(str(RAIZ / "roteiros" / "**" / "*.json"), recursive=True), reverse=True):   # o mais novo primeiro
        try:
            r = json.loads(open(f, encoding="utf-8").read())
        except Exception:
            continue
        if isinstance(r, dict) and tit and (r.get("titulo_youtube") or "").strip()[:100] == tit.strip():
            print("roteiro pelo título:", f)
            return r
    return None


def main() -> None:
    vid, quando = sys.argv[1], sys.argv[2]
    alvo = datetime.fromisoformat(quando.replace("Z", "+00:00")).timestamp()
    espera = alvo + 60 - time.time()
    if espera > MAX_ESPERA:
        print(f"faltam {int(espera / 60)} min: durmo 5 h e me re-agendo")
        time.sleep(MAX_ESPERA)
        _redespachar(vid, quando, os.environ.get("CANAL") or "terror")
        return
    if espera > 0:
        print(f"dormindo {int(espera)} s até {quando} + 1 min")
        time.sleep(espera)
    subprocess.run(["git", "pull", "-q", "--rebase", "--autostash"], cwd=RAIZ)   # a cópia do começo tem horas
    item = next((a for a in carregar_agendados() if a["id"] == vid), None)
    rot = _versao_do_repo(item["roteiro"]) if item else _roteiro_pelo_titulo(vid)
    if not rot:
        sys.exit(f"{vid}: não achei o registro nem o roteiro pelo título")
    img = _thumb_longo(rot) if rot.get("blocos") else _gerar_thumb(rot, RAIZ / "trabalho" / "thumbs")
    ok = False
    for tentativa in range(8):                       # até ~12 min esperando o YouTube virar o vídeo para público
        tok = _token()
        st = (_get(f"{DATA}/videos", tok, part="status", id=vid).get("items") or [{}])[0].get("status", {})
        if st.get("privacyStatus") == "public":
            res = definir(vid, img, tok).get("_status")
            print(f"THUMB {vid} {res} (público)")
            ok = bool(res and res < 300)
            if ok:
                time.sleep(180)                        # confere de novo 3 min depois (o YouTube às vezes troca de volta)
                res2 = definir(vid, img, _token()).get("_status")
                print(f"THUMB {vid} {res2} (conferência +3 min)")
                break
        else:
            print(f"ainda não público ({st.get('privacyStatus')}); tento de novo em 90 s")
        time.sleep(90)
    if ok:
        marcar_thumb_ok(vid)
    else:
        sys.exit("não consegui aplicar a thumb na hora; a reserva de hora em hora tenta de novo")


if __name__ == "__main__":
    main()
