"""Texturas da barraca (320x400, tons de cinza com código de cor).
O cartão plastificado do guarda-parque, preso por dentro na lona da porta.
Código: 0-90 tinta preta, 120-150 tinta vermelha (a regra 3), 170-200 faixa verde do cabeçalho, 215+ papel.
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ArchivoBlack-Regular.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 400
VERM = 135


def cartao(im):
    random.seed(4); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, TH - 1], fill=236)
    for _ in range(1800): x, y = random.randrange(TW), random.randrange(TH); im.putpixel((x, y), max(215, min(255, im.getpixel((x, y)) + random.randrange(-14, 10))))
    d.rectangle([0, 0, TW - 1, 64], fill=185)   # faixa verde do cabeçalho
    d.text((TW / 2, 24), "GUARDA-PARQUE", font=f(30), fill=240, anchor="mm")
    d.text((TW / 2, 51), "AVISO AO CAMPISTA", font=f(17), fill=240, anchor="mm")
    y = 92
    for num, linhas, c in (("1.", ["SE CHAMAREM SEU", "NOME LÁ FORA,", "NÃO RESPONDA."], 20),
                           ("2.", ["NÃO ABRA O ZÍPER", "ANTES DE O SOL", "NASCER."], 20),
                           ("3.", ["SE O ZÍPER ABRIR", "SOZINHO, FECHE", "OS OLHOS E", "CONTE ATÉ 10."], VERM)):
        d.text((14, y), num, font=f(27), fill=c, anchor="lm")
        for k, tx in enumerate(linhas):
            z = 27
            while f(z).getlength(tx) > TW - 60: z -= 1
            d.text((50, y + k * 29), tx, font=f(z), fill=c, anchor="lm")
        y += len(linhas) * 29 + 14
    d.rectangle([2, 2, TW - 3, TH - 3], outline=60, width=3)


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); cartao(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
