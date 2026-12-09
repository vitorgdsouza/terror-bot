"""Peças de identidade do E Se Fosse Real? para campanhas (banner do canal e imagens de posts da comunidade).

    python -m src.identidade_esfr incursoes   -> /tmp/esfr_campanha/ (banner 2560x1440 + 4 posts 1080x1080)

Banner do YouTube: 2560x1440; a área que aparece em TODOS os aparelhos é o miolo de 1546x423 no centro.
Nada de logo, uniforme ou rosto de personagem da Marvel: as Terras só "vestem" cores.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .astros_falam import astro, galhos, rosto
from .thumb_esfr import FONTE, _ceu, lua

AMARELO = (255, 214, 40)
BRANCO = (255, 255, 255)
VERMELHO = (235, 50, 45)
AZUL_SELO = (40, 120, 230)
ESCURO = (10, 10, 22)


def _f(px):
    return ImageFont.truetype(str(FONTE), px)


def _texto(d, xy, txt, px, cor, ancora="la", contorno=None):
    d.text(xy, txt, font=_f(px), fill=cor, anchor=ancora, stroke_width=contorno or max(4, px // 12), stroke_fill=ESCURO)


def _encaixa(d, txt, px, larg):
    while d.textlength(txt, font=_f(px)) > larg and px > 30:
        px -= 4
    return px


def _brilho(img, x, y, r, cor, a=110):
    b = int(r * 1.8)
    c = Image.new("RGBA", (2 * b, 2 * b), (0, 0, 0, 0))
    ImageDraw.Draw(c).ellipse((b - r, b - r, b + r, b + r), fill=cor + (a,))
    c = c.filter(ImageFilter.GaussianBlur(r * 0.35))
    img.paste(c, (int(x - b), int(y - b)), c)


def _terra(img, nome, x, y, R, expr=None, olhar=(0, 0), halo=None):
    if halo:
        _brilho(img, x, y, R * 1.3, halo, 90)
    a = astro(nome, int(R))
    img.alpha_composite(a, (int(x - a.width / 2), int(y - a.height / 2)))
    if expr:
        rosto(img, x, y, R, expr, olhar)


def _faiscas(img, x, y, R, seed=3):
    _brilho(img, x, y, R * 0.55, (255, 90, 30), 170)
    _brilho(img, x, y, R * 0.28, (255, 200, 90), 230)
    _brilho(img, x, y, R * 0.12, (255, 250, 230), 255)
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for k in range(10):
        a = rnd.uniform(0, 2 * math.pi)
        px, py = x, y
        for _ in range(5):
            a += rnd.uniform(-0.6, 0.6)
            nx, ny = px + math.cos(a) * R * 0.09, py + math.sin(a) * R * 0.09
            d.line((px, py, nx, ny), fill=(255, 235, 180), width=max(3, int(R / 50)))
            px, py = nx, ny


def banner_incursoes(destino: Path) -> Path:
    W, H = 2560, 1440
    img = _ceu(W, H).convert("RGBA")
    galhos(img, 2.5, 3.0, seed=9)
    # miolo seguro: x 507..2053, y 508..931. Terras grandes nas laterais (aparecem na TV/PC), texto no miolo.
    _terra(img, "terra_mutante", 330, 560, 230, "raiva", (0.8, 0.2), (250, 205, 40))
    _terra(img, "terra2", 2290, 430, 210, "malicia", (-0.8, 0.4), (110, 230, 140))
    _terra(img, "terra_quarteto", 600, 1050, 170, "choque", (0.6, -0.6), (200, 225, 255))
    _terra(img, "terra_teia", 1990, 1060, 160, "feliz", (-0.6, -0.6), (240, 240, 255))
    # as duas do centro se chocando, no miolo à direita do texto
    _terra(img, "terra_616", 1880, 700, 185, "raiva", (-0.9, 0), (255, 120, 60))
    _terra(img, "terra", 1545, 735, 185, "choque", (0.9, -0.2), (90, 170, 255))
    _faiscas(img, 1712, 718, 200)
    d = ImageDraw.Draw(img)
    _texto(d, (540, 560), "E SE", 120, BRANCO)
    _texto(d, (540, 680), "FOSSE REAL?", 120, AMARELO)
    linha = "O MULTIVERSO ESTÁ COLIDINDO"
    px = _encaixa(d, linha, 54, 880)
    lw = d.textlength(linha, font=_f(px)) + 50
    d.rounded_rectangle((540, 830, 540 + lw, 830 + px + 30), radius=24, fill=VERMELHO)
    d.text((565, 840), linha, font=_f(px), fill=BRANCO)
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, quality=92)
    return destino


def _post_base():
    S = 1080
    return _ceu(S, S).convert("RGBA"), S


def _rodape(d, S, txt="E SE FOSSE REAL?"):
    lw = d.textlength(txt, font=_f(34)) + 56
    d.rounded_rectangle(((S - lw) / 2, S - 92, (S + lw) / 2, S - 36), radius=28, fill=AZUL_SELO)
    d.text((S / 2, S - 64), txt, font=_f(34), fill=BRANCO, anchor="mm")


def post_botao(destino: Path) -> Path:
    img, S = _post_base()
    _terra(img, "terra", 300, 560, 210, "choque", (0.9, -0.1), (90, 170, 255))
    _terra(img, "terra_616", 780, 560, 210, "raiva", (-0.9, -0.1), (255, 120, 60))
    _faiscas(img, 540, 560, 220)
    d = ImageDraw.Draw(img)
    _texto(d, (S / 2, 120), "DUAS TERRAS. 8 HORAS.", _encaixa(d, "DUAS TERRAS. 8 HORAS.", 74, 980), BRANCO, "mm")
    _texto(d, (S / 2, 215), "SÓ UMA SOBREVIVE.", _encaixa(d, "SÓ UMA SOBREVIVE.", 74, 980), AMARELO, "mm")
    _texto(d, (S / 2, 880), "VOCÊ APERTARIA O BOTÃO?", _encaixa(d, "VOCÊ APERTARIA O BOTÃO?", 64, 980), VERMELHO, "mm")
    _rodape(d, S)
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, quality=92)
    return destino


def post_qual_terra(destino: Path) -> Path:
    img, S = _post_base()
    galhos(img, 2.0, 3.0, seed=5)
    pos = [("terra_mutante", 220, 400, "raiva", (250, 205, 40), "1"), ("terra_616", 540, 330, "raiva", (255, 120, 60), "2"),
           ("terra_quarteto", 860, 400, "choque", (200, 225, 255), "3"), ("terra2", 330, 720, "malicia", (110, 230, 140), "4"),
           ("terra_teia", 750, 720, "feliz", (240, 240, 255), "5")]
    d = ImageDraw.Draw(img)
    for nome, x, y, ex, cor, num in pos:
        _terra(img, nome, x, y, 125, ex, (0, 0.3), cor)
        d = ImageDraw.Draw(img)
        d.ellipse((x - 34, y + 110, x + 34, y + 178), fill=AMARELO, outline=ESCURO, width=5)
        d.text((x, y + 144), num, font=_f(44), fill=ESCURO, anchor="mm")
    _texto(d, (S / 2, 110), "SÓ DÁ PRA SALVAR UMA.", _encaixa(d, "SÓ DÁ PRA SALVAR UMA.", 72, 980), BRANCO, "mm")
    _texto(d, (S / 2, 950), "QUAL TERRA VOCÊ SALVA?", _encaixa(d, "QUAL TERRA VOCÊ SALVA?", 64, 900), AMARELO, "mm")
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, quality=92)
    return destino


def post_quiz(destino: Path) -> Path:
    img, S = _post_base()
    _terra(img, "terra", 420, 520, 260, "choque", (0.8, -0.3), (90, 170, 255))
    lu = lua(72)
    img.alpha_composite(lu, (int(840 - lu.width / 2), int(380 - lu.height / 2)))
    rosto(img, 840, 380, 72, "malicia", (-0.8, 0.3))
    d = ImageDraw.Draw(img)
    _texto(d, (S / 2, 105), "QUANTAS VEZES A TERRA", _encaixa(d, "QUANTAS VEZES A TERRA", 70, 980), BRANCO, "mm")
    _texto(d, (S / 2, 195), "PESA MAIS QUE A LUA?", _encaixa(d, "PESA MAIS QUE A LUA?", 70, 980), AMARELO, "mm")
    for i, op in enumerate(("8x", "27x", "81x", "200x")):
        x = 165 + i * 250
        d.rounded_rectangle((x - 95, 830, x + 95, 920), radius=24, fill=(20, 30, 70), outline=AMARELO, width=4)
        d.text((x, 875), op, font=_f(52), fill=BRANCO, anchor="mm")
    _rodape(d, S, "RESPOSTA NO SHORT DE SEXTA")
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, quality=92)
    return destino


def post_bastidor(destino: Path) -> Path:
    """Teaser: as Terras em silhueta, só os olhos aparecendo."""
    img, S = _post_base()
    escuro = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pos = [(200, 520, 130), (420, 420, 150), (660, 430, 150), (880, 520, 130), (540, 700, 170)]
    olhos = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for i, (x, y, R) in enumerate(pos):
        de = ImageDraw.Draw(escuro)
        de.ellipse((x - R, y - R, x + R, y + R), fill=(6, 8, 18, 255))
        _brilho(img, x, y, R * 1.25, [(250, 205, 40), (255, 120, 60), (200, 225, 255), (110, 230, 140), (90, 170, 255)][i], 70)
        rosto(olhos, x, y, R, ["raiva", "raiva", "choque", "malicia", "choque"][i], (0, 0))
    img.alpha_composite(escuro)
    img.alpha_composite(olhos)
    d = ImageDraw.Draw(img)
    _texto(d, (S / 2, 120), "SEXTA, 12H17", 80, AMARELO, "mm")
    _texto(d, (S / 2, 900), "ELAS VÃO FALAR.", 76, BRANCO, "mm")
    _rodape(d, S)
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, quality=92)
    return destino


def incursoes(pasta: Path = Path("/tmp/esfr_campanha")) -> list[Path]:
    return [banner_incursoes(pasta / "banner_incursoes.jpg"), post_botao(pasta / "post_1_botao.jpg"),
            post_qual_terra(pasta / "post_2_qual_terra.jpg"), post_quiz(pasta / "post_3_quiz.jpg"),
            post_bastidor(pasta / "post_4_bastidor.jpg")]


if __name__ == "__main__":
    if sys.argv[1:2] == ["incursoes"]:
        for p in incursoes():
            print(p)
