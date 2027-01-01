"""Texturas do espantalho (320x300, tons de cinza).
Linhas 0-219: a tábua pregada no mourão, pintada à mão com tinta branca (a linha do meio vai em vermelho no cena.c).
Linhas 220-299: a costura do saco de pano (linha grossa em zigue-zague), usada na frente da cabeça.
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 300


def tabua(im):
    random.seed(7); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, 219], fill=0)
    y = 26
    # tudo em branco; o cena.c pinta de vermelho a faixa da 4ª linha (NÃO OLHE PRA ELE)
    for tx, z, k in (("SE O ESPANTALHO", 28, 255), ("ESTIVER VIRADO", 29, 255), ("PRA ESTRADA:", 29, 255), ("NÃO OLHE PRA ELE.", 28, 255), ("CONTINUE ANDANDO.", 25, 255)):
        c = Image.new("L", (TW, z + 18), 0); ImageDraw.Draw(c).text((TW / 2 + random.uniform(-6, 6), (z + 18) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-2.5, 2.5), resample=Image.BICUBIC); im.paste(k, (0, int(y - z / 2 - 9)), c); y += z + 13
    for _ in range(80):   # tinta falhando e escorrendo
        x, yy = random.randrange(TW), random.randrange(200)
        if im.getpixel((x, yy)) > 60: d.line([x, yy, x + random.randrange(-1, 2), yy + random.randrange(4, 16)], fill=im.getpixel((x, yy)), width=2)
    for _ in range(2600): x, yy = random.randrange(TW), random.randrange(220); v = im.getpixel((x, yy)); im.putpixel((x, yy), 0 if v > 0 and random.random() < .18 else v)


def costura(im):
    d = ImageDraw.Draw(im); d.rectangle([0, 220, TW - 1, TH - 1], fill=0)
    pts = [(x, 260 + (10 if (x // 16) % 2 else -10)) for x in range(0, TW + 16, 16)]
    d.line(pts, fill=255, width=5); d.line([0, 260, TW, 260], fill=150, width=3)


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); tabua(im); costura(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
