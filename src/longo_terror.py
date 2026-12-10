"""Vídeo longo do TERROR em 16:9: "As Fitas da Madrugada".

Os cenários do terror são verticais (9:16). Aqui cada quadro vertical do motor de Shorts (animacao.quadro) é
encaixado num 16:9:
- moldura "fita": a cena passa numa TV de tubo 4:3 no centro, com cara de VHS (PLAY, data, contador, tracking,
  chiado, cores separadas). Em volta, a sala escura de quem assiste, com a própria cena desfocada como luz da TV.
- moldura "quarto": a cena em tela cheia (recorte 16:9 do vertical), com vinheta. É o mundo de quem assiste.

A montagem (blocos, narração guardada, capítulos, trilha, legendas) é a mesma do longo do E Se Fosse Real?
(src/longo.py), só que com este quadro e com a voz e o canal do terror.

    ROTEIRO_ARQ=roteiros/longo_terror_01_fitas.json python -m src.longo_terror
    python -m src.longo_terror prova     # salva quadros de prova em /tmp/prova_longo_terror_*.jpg
"""
import json
import math
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .util import RAIZ, log

W, H = 1920, 1080
FONTE = RAIZ / "assets" / "fontes" / "Poppins-Bold.ttf"
FONTE_VHS = RAIZ / "assets" / "fontes" / "VT323-Regular.ttf"
VERMELHO = (225, 25, 35)

# a TV de tubo (posição e tamanho da tela 4:3)
TV_X, TV_Y, TV_W, TV_H = 590, 120, 740, 555          # tela
CORPO = (520, 70, 1400, 790)                         # gabinete


def _f(px, vhs=False):
    arq = FONTE_VHS if vhs and FONTE_VHS.exists() else FONTE
    return ImageFont.truetype(str(arq), px)


def _cena_pronta(c: dict) -> dict:
    """Troca imagens que ainda não existem pela reserva do roteiro, e garante as chaves que o motor espera."""
    from .animacao import META
    c = dict(c)
    if c.get("cenario") not in META:
        c["cenario"] = c.get("cenario_reserva") or "tv_estatica"
    c.setdefault("efeito", None)
    c.setdefault("camera", "parada")
    c.setdefault("personagem", None)
    return c


def _vertical(c, t, dur, n):
    from .animacao import quadro
    return quadro(_cena_pronta(c), t, dur, "homem", n).convert("RGB")


def _vhs(img: Image.Image, t: float, n: int, forca=1.0) -> Image.Image:
    a = np.asarray(img, dtype=np.float32)
    h, w, _ = a.shape
    r = np.random.RandomState(n % 100000)
    a = a + r.normal(0, 7 * forca, (h, w, 1))                     # grão
    a[::3] *= 0.86                                               # linhas
    sh = max(2, int(w * 0.004))                                  # cores separadas
    a[..., 0] = np.roll(a[..., 0], sh, 1)
    a[..., 2] = np.roll(a[..., 2], -sh, 1)
    y = int((t * 0.23 % 1.0) * h)                                # faixa de tracking descendo
    hh = max(6, h // 40)
    a[y:y + hh] = np.roll(a[y:y + hh], int(10 + 8 * math.sin(t * 9)), 1) * 1.18
    if r.rand() < 0.06:                                          # soluço de imagem de vez em quando
        y2 = r.randint(0, h - 20)
        a[y2:y2 + 14] = np.roll(a[y2:y2 + 14], r.randint(-40, 40), 1)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def _contador(base, t):
    h0, m0, s0 = base
    tot = int(h0 * 3600 + m0 * 60 + s0 + t)
    return f"{tot // 3600:02d}:{tot // 60 % 60:02d}:{tot % 60:02d}"


def _tela_fita(v: Image.Image, c: dict, t: float, n: int) -> Image.Image:
    """O conteúdo da tela 4:3: recorte do vertical + VHS + PLAY, data e contador."""
    fy = (c.get("foco") or [0.5, 0.5])[1] if not c.get("_sem_foco_y") else 0.5
    ch = int(v.width * 3 / 4)
    y0 = int(min(max(0, fy * v.height - ch / 2), v.height - ch))
    tela = v.crop((0, y0, v.width, y0 + ch)).resize((TV_W, TV_H), Image.LANCZOS)
    tela = _vhs(tela, t, n)
    d = ImageDraw.Draw(tela)
    fv = _f(40, vhs=True)
    fita = c.get("_fita") or {}
    if (t % 1.2) < 0.85:
        d.text((24, 16), "PLAY ▶" if FONTE_VHS.exists() else "PLAY", font=fv, fill=(240, 240, 240))
    if fita.get("data_fita"):
        d.text((24, TV_H - 56), fita["data_fita"], font=fv, fill=(240, 240, 240))
    if fita.get("hora_fita"):
        txt = _contador(fita["hora_fita"], t + c.get("_t_fita", 0.0))
        if c.get("_embaralha"):
            txt = "??:??:??"
        d.text((TV_W - 24 - fv.getlength(txt), TV_H - 56), txt, font=fv, fill=(240, 240, 240))
    return tela


def _sala(v: Image.Image, t: float) -> Image.Image:
    """A sala escura em volta da TV: a própria cena, enorme e desfocada, como a luz da TV na parede."""
    esc = max(W / v.width, H / v.height)
    fundo = v.resize((int(v.width * esc) + 1, int(v.height * esc) + 1), Image.BILINEAR)
    fundo = fundo.crop(((fundo.width - W) // 2, (fundo.height - H) // 2, (fundo.width - W) // 2 + W, (fundo.height - H) // 2 + H))
    fundo = fundo.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BICUBIC)
    a = np.asarray(fundo, dtype=np.float32) * (0.22 + 0.03 * math.sin(t * 7))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = np.clip(1.25 - np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.42) / (H * 0.7)) ** 2), 0.05, 1)
    a *= vin[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


_GABINETE = None


def _gabinete() -> Image.Image:
    """Gabinete da TV de tubo + videocassete embaixo (desenhado uma vez)."""
    global _GABINETE
    if _GABINETE is not None:
        return _GABINETE
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    x0, y0, x1, y1 = CORPO
    d.rounded_rectangle((x0 + 14, y0 + 18, x1 + 14, y1 + 18), radius=46, fill=(0, 0, 0, 160))      # sombra
    d.rounded_rectangle(CORPO, radius=46, fill=(38, 34, 36, 255), outline=(14, 12, 13, 255), width=6)
    d.rounded_rectangle((x0 + 26, y0 + 26, x1 - 26, y1 - 90), radius=34, fill=(22, 20, 22, 255))
    d.rounded_rectangle((TV_X - 18, TV_Y - 18, TV_X + TV_W + 18, TV_Y + TV_H + 18), radius=40, fill=(8, 8, 9, 255))
    for k in range(5):                                                                   # botões e grade do alto-falante
        d.ellipse((x1 - 150 + k * 22, y1 - 62, x1 - 136 + k * 22, y1 - 48), fill=(70, 66, 68, 255))
    for k in range(9):
        d.line((x0 + 60 + k * 16, y1 - 64, x0 + 60 + k * 16, y1 - 40), fill=(20, 18, 20, 255), width=6)
    d.ellipse((x1 - 70, y1 - 66, x1 - 50, y1 - 46), fill=(180, 20, 25, 255))             # luz de ligado
    d.rounded_rectangle((640, 812, 1280, 900), radius=10, fill=(30, 28, 30, 255), outline=(10, 10, 10, 255), width=4)
    d.rounded_rectangle((700, 836, 960, 862), radius=6, fill=(8, 8, 8, 255))
    d.rounded_rectangle((1040, 834, 1210, 878), radius=6, fill=(10, 22, 14, 255))
    _GABINETE = g
    return g


def _tela_curva(tela: Image.Image) -> tuple[Image.Image, Image.Image]:
    m = Image.new("L", tela.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, tela.width - 1, tela.height - 1), radius=46, fill=255)
    a = np.asarray(tela, dtype=np.float32)
    yy, xx = np.mgrid[0:tela.height, 0:tela.width].astype(np.float32)
    vin = np.clip(1.35 - (((xx - tela.width / 2) / (tela.width * 0.62)) ** 2 + ((yy - tela.height / 2) / (tela.height * 0.62)) ** 2), 0.35, 1)
    return Image.fromarray((a * vin[..., None]).clip(0, 255).astype(np.uint8)), m


def _titulo(img: Image.Image, c: dict, t: float):
    """Cartão do capítulo no começo: fundo preto, etiqueta da fita escrita à mão."""
    if not c.get("_titulo_cap") or t > 1.6:
        return img
    alfa = 1.0 if t < 1.1 else max(0.0, 1 - (t - 1.1) / 0.5)
    cartao = Image.new("RGB", (W, H), (6, 4, 5))
    d = ImageDraw.Draw(cartao)
    d.rounded_rectangle((W / 2 - 420, H / 2 - 120, W / 2 + 420, H / 2 + 120), radius=14, fill=(232, 226, 210))
    d.rectangle((W / 2 - 420, H / 2 - 120, W / 2 + 420, H / 2 - 80), fill=VERMELHO)
    f = _f(74)
    txt = c["_titulo_cap"].upper()
    while f.getlength(txt) > 760 and f.size > 30:
        f = _f(f.size - 4)
    d.text((W / 2 - f.getlength(txt) / 2, H / 2 - 40), txt, font=f, fill=(25, 20, 20))
    return Image.blend(img, cartao, alfa)


def quadro(c: dict, t: float, dur: float, n: int) -> Image.Image:
    v = _vertical(c, t, dur, n)
    if c.get("corte_preto") and t >= c.get("_fim_voz", dur):
        return Image.new("RGB", (W, H), (0, 0, 0))
    if c.get("_moldura", "fita") == "fita" and not c.get("fora_da_fita"):
        img = _sala(v, t).convert("RGBA")
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))                    # a luz azulada da tela na sala
        ImageDraw.Draw(glow).ellipse((TV_X - 300, TV_Y - 200, TV_X + TV_W + 300, TV_Y + TV_H + 260), fill=(90, 130, 200, 60))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)))
        img.alpha_composite(_gabinete())
        tela, mask = _tela_curva(_tela_fita(v, c, t, n))
        img.paste(tela, (TV_X, TV_Y), mask)
        brilho = Image.new("RGBA", (W, H), (0, 0, 0, 0))                  # reflexo no vidro curvo
        ImageDraw.Draw(brilho).arc((TV_X + 30, TV_Y + 20, TV_X + TV_W * 0.7, TV_Y + TV_H * 0.8), 190, 250, fill=(255, 255, 255, 55), width=18)
        img.alpha_composite(brilho.filter(ImageFilter.GaussianBlur(8)))
        d = ImageDraw.Draw(img)
        fv = _f(30, vhs=True)
        fita = c.get("_fita") or {}
        if fita.get("hora_fita"):                                         # visor verde do videocassete
            d.text((1052, 838), _contador(fita["hora_fita"], t + c.get("_t_fita", 0.0))[:5], font=fv, fill=(90, 255, 140))
        if fita.get("etiqueta"):
            fe = _f(18)
            d.text((708, 840), fita["etiqueta"][:24], font=fe, fill=(200, 196, 180))
        img = img.convert("RGB")
    else:                                                                 # tela cheia: recorte 16:9 do vertical
        ch = int(v.width * 9 / 16)
        fy = (c.get("foco") or [0.5, 0.5])[1]
        y0 = int(min(max(0, fy * v.height - ch / 2), v.height - ch))
        img = v.crop((0, y0, v.width, y0 + ch)).resize((W, H), Image.LANCZOS)
        a = np.asarray(img, dtype=np.float32)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        a *= np.clip(1.3 - np.sqrt(((xx - W / 2) / W) ** 2 * 2.2 + ((yy - H / 2) / H) ** 2 * 2.2), 0.25, 1)[..., None]
        img = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        if c.get("fora_da_fita"):
            img = _vhs(img, t, n, 0.5)
    img = _titulo(img, c, t)
    if c.get("_fade"):
        borda = min(t, dur - t)
        if borda < 0.25:
            img = Image.fromarray((np.asarray(img, dtype=np.float32) * max(0.0, borda) / 0.25).astype(np.uint8))
    return img


def preparar(r: dict) -> dict:
    """Converte o roteiro (capítulos com cenas) para o formato de blocos do longo, guardando moldura e fita."""
    blocos = []
    for cap in r["capitulos"]:
        cenas = []
        for c in cap["cenas"]:
            c = dict(c)
            c["_moldura"] = c.get("moldura") or cap.get("moldura", "fita")
            c["_fita"] = cap.get("fita") or {}
            cenas.append(c)
        if cap.get("fita") and cenas:
            cenas[-1]["_embaralha"] = True                       # no fim de cada fita o contador embaralha
        blocos.append({"capitulo": cap["titulo"], "cenas": cenas, "tomadas": cap.get("tomadas", 2)})
    r = dict(r)
    r["blocos"] = blocos
    r["capitulos"] = [b["capitulo"] for b in blocos]
    r["canal"] = "terror"
    return r


def _acelerar(vozes: list, ritmo: float) -> list:
    """Acelera a narração já pronta (nova ou reaproveitada) sem mexer no áudio guardado para a próxima vez:
    grava rap_<nome>.wav ao lado e escala a duração e o tempo das palavras."""
    import subprocess
    from .util import duracao
    if abs(ritmo - 1) < 0.01:
        return vozes
    saida = []
    for v in vozes:
        src = Path(v["arquivo"])
        dst = src.with_name(f"rap_{src.stem}.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-filter:a", f"atempo={ritmo:.3f}",
                        "-ar", "24000", "-ac", "1", str(dst)], check=True)
        pals = [dict(p, inicio=p.get("inicio", 0) / ritmo, fim=p.get("fim", 0) / ritmo) if isinstance(p, dict) else p
                for p in v.get("palavras", [])]
        saida.append(dict(v, arquivo=dst, duracao=duracao(dst), palavras=pals))
    return saida


def main():
    from . import longo
    longo.quadro = quadro                                        # mesma montagem do longo, com o quadro do terror
    longo.W, longo.H = W, H
    longo._hud = lambda *a, **k: None
    longo.thumb = thumb
    arq = os.environ.get("ROTEIRO_ARQ", "").strip()
    bruto = json.loads((RAIZ / arq).read_text(encoding="utf-8"))
    # ritmo e pausas do terror (o longo.py é compartilhado e fica como está): a Enceladus em suspense fala ~1,7
    # palavra/s, e 1.301 palavras davam ~14 min. "ritmo" acelera a voz pronta; "pausa_cena"/"pausa_capitulo" encurtam
    # o respiro entre cenas. A narração guardada continua a original (a assinatura é só o texto).
    ritmo = float(bruto.get("ritmo") or 1.0)
    p_cena, p_cap = float(bruto.get("pausa_cena", 0.35)), float(bruto.get("pausa_capitulo", 0.9))
    narr_orig, cena_orig = longo._narracao, longo.renderizar_cena
    def _narr(sub, cfg, pasta, bi, narrar):
        vozes = narr_orig(sub, cfg, pasta, bi, narrar)
        try:
            nota = json.loads((pasta / "vozes.json").read_text(encoding="utf-8")).get("nota")
            log(f"  Nota da voz do bloco {bi + 1}: {nota if nota is not None else '?'}")
        except Exception:  # noqa: BLE001
            pass
        vozes = _acelerar(vozes, ritmo)
        log(f"  Voz do bloco {bi + 1} no ritmo {ritmo}: {sum(v['duracao'] for v in vozes):.1f}s")
        return vozes
    def _cena(c, voz, destino, pausa, n):
        return cena_orig(c, voz, destino, p_cap if pausa > 0.5 else p_cena, n)
    longo._narracao, longo.renderizar_cena = _narr, _cena
    r = preparar(bruto)
    tmp = RAIZ / "trabalho" / Path(arq).name             # mesmo nome do roteiro: a prévia sai como data/previas/<roteiro>.jpg
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
    os.environ["ROTEIRO_ARQ"] = str(tmp.relative_to(RAIZ))
    longo.main()


def thumb(r: dict, destino: Path) -> Path:
    """Thumb 16:9: a TV de tubo com a cena da lente (ou chiado), título em vermelho com cara de fita."""
    cena = next((c for b in r.get("blocos", []) for c in b["cenas"] if c.get("thumb")), None) or {"cenario": "tv_estatica2"}
    c = dict(cena, _moldura="fita", _fita={}, _titulo_cap=None, foco=None)
    base = quadro(c, 0.8, 3.0, 7).convert("RGBA")
    base = base.resize((int(W * 1.18), int(H * 1.18)), Image.LANCZOS).crop((int(W * 0.18) - 120, int(H * 0.06), int(W * 0.18) - 120 + W, int(H * 0.06) + H))
    d = ImageDraw.Draw(base)
    som = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(som)
    for k in range(60):
        ds.rectangle((k * 14, 0, k * 14 + 14, H), fill=(0, 0, 0, int(235 * (1 - k / 60))))
    base.alpha_composite(som)
    d = ImageDraw.Draw(base)
    def esc(xy, txt, f, cor):
        for off, cc in (((-6, 0), (0, 220, 255, 170)), ((6, 0), (255, 0, 40, 200))):
            camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(camada).text((xy[0] + off[0], xy[1]), txt, font=f, fill=cc)
            base.alpha_composite(camada)
        ImageDraw.Draw(base).text(xy, txt, font=f, fill=cor, stroke_width=4, stroke_fill=(0, 0, 0))
    d.ellipse((70, 120, 110, 160), fill=VERMELHO)
    d.text((126, 110), "REC  5 FITAS ENCONTRADAS", font=_f(44), fill=(235, 235, 235))
    esc((60, 230), "AS FITAS", _f(170), (245, 245, 245))
    esc((60, 420), "DA MADRUGADA", _f(150), VERMELHO)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((60, 660, 760, 760), radius=16, fill=(235, 230, 215))
    d.text((90, 676), "NÃO ASSISTA A FITA 5", font=_f(58), fill=(30, 20, 20))
    base.convert("RGB").resize((1280, 720), Image.LANCZOS).save(destino, quality=92)
    return destino


def prova():
    r = preparar(json.loads((RAIZ / "roteiros" / "longo_terror_01_fitas.json").read_text(encoding="utf-8")))
    alvos = [(0, 0), (1, 0), (1, 2), (2, 3), (5, 2)]
    for bi, ci in alvos:
        b = r["blocos"][bi]
        c = dict(b["cenas"][ci])
        if ci == 0 and bi > 0:
            c["_titulo_cap"] = None
        img = quadro(c, 1.3, 3.0, bi * 100 + ci)
        destino = Path(f"/tmp/prova_longo_terror_{bi}_{ci}.jpg")
        img.save(destino, quality=88)
        print(destino, c.get("cenario"), c.get("_moldura"))


if __name__ == "__main__":
    if sys.argv[1:] == ["prova"]:
        prova()
    elif sys.argv[1:] == ["thumb"]:
        print(thumb(preparar(json.loads((RAIZ / "roteiros" / "longo_terror_01_fitas.json").read_text(encoding="utf-8"))), Path("/tmp/thumb_longo_terror.jpg")))
    else:
        main()
