"""Texturas da piscina (320x300, tons de cinza).
Linhas 0-219: a placa do portão (impressa) com a regra escrita à mão embaixo, de caneta.
Linhas 220-299: a etiqueta da caixa do interruptor ("LUZ DA PISCINA").
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 300


def placa(im):
    random.seed(12); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, 219], fill=232); d.rectangle([5, 5, TW - 6, 214], outline=40, width=4)
    d.rectangle([5, 5, TW - 6, 58], fill=40)
    d.text((160, 32), "PISCINA FECHADA", font=f(27, "ArchivoBlack-Regular.ttf"), fill=235, anchor="mm")
    d.text((160, 80), "DAS 22h ÀS 6h", font=f(26, "ArchivoBlack-Regular.ttf"), fill=40, anchor="mm")
    d.line([24, 104, 296, 104], fill=60, width=2)
    y = 128
    for tx, z, k in (("SE OUVIR ALGUÉM NADANDO:", 17, 18), ("NÃO ACENDA A LUZ.", 26, 8), ("NÃO CHAME NINGUÉM.", 21, 18)):   # à mão, depois
        c = Image.new("L", (TW, z + 18), 0); ImageDraw.Draw(c).text((TW / 2 + random.uniform(-4, 4), (z + 18) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-2.2, 2.2), resample=Image.BICUBIC); im.paste(k, (0, int(y - z / 2 - 9)), c); y += z + 13
    for _ in range(1800): x, yy = random.randrange(TW), random.randrange(220); im.putpixel((x, yy), max(0, min(255, im.getpixel((x, yy)) + random.randrange(-30, 12))))
    for _ in range(5): x = random.randrange(20, 300); d.line([x, 214, x + random.randrange(-6, 6), 214 - random.randrange(6, 16)], fill=150, width=2)   # ferrugem escorrendo


def etiqueta(im):
    d = ImageDraw.Draw(im); d.rectangle([0, 220, TW - 1, TH - 1], fill=210); d.rectangle([3, 223, TW - 4, TH - 4], outline=30, width=3)
    d.text((160, 260), "LUZ DA PISCINA", font=f(30, "ArchivoBlack-Regular.ttf"), fill=25, anchor="mm")


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); placa(im); etiqueta(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
