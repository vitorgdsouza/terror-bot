"""Texturas do parquinho (320x300, tons de cinza).
Linhas 0-219: a placa de metal da praça (impressa, sem brasão nem nome de cidade) com o adendo escrito à mão embaixo, de caneta.
Linhas 220-299: livre.
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 300


def placa(im):
    random.seed(7); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, 219], fill=228); d.rectangle([4, 4, TW - 5, 215], outline=45, width=4)
    d.rectangle([4, 4, TW - 5, 50], fill=45)
    d.text((160, 28), "PARQUE INFANTIL", font=f(28, "ArchivoBlack-Regular.ttf"), fill=232, anchor="mm")
    d.text((160, 68), "CRIANÇAS ATÉ 12 ANOS", font=f(17, "ArchivoBlack-Regular.ttf"), fill=45, anchor="mm")
    d.text((160, 88), "COM UM ADULTO", font=f(17, "ArchivoBlack-Regular.ttf"), fill=45, anchor="mm")
    d.line([22, 101, 298, 101], fill=70, width=2)
    y = 117
    for tx, z, k in (("SE O BALANÇO ESTIVER", 19, 16), ("MEXENDO SOZINHO:", 19, 16), ("NÃO SEGURE.", 27, 6), ("NÃO SENTE NO OUTRO.", 21, 6)):   # à mão, depois
        c = Image.new("L", (TW, z + 18), 0); ImageDraw.Draw(c).text((TW / 2 + random.uniform(-4, 4), (z + 18) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-2.2, 2.2), resample=Image.BICUBIC); im.paste(k, (0, int(y - z / 2 - 9)), c); y += z + 3
    for _ in range(2200): x, yy = random.randrange(TW), random.randrange(220); im.putpixel((x, yy), max(0, min(255, im.getpixel((x, yy)) + random.randrange(-30, 12))))
    for _ in range(5): x = random.randrange(12, 308); d.line([x, 214, x + random.randrange(-3, 3), 214 - random.randrange(3, 7)], fill=150, width=2)   # ferrugem escorrendo
    for x, yy in ((14, 14), (TW - 15, 14), (14, 205), (TW - 15, 205)): d.ellipse([x - 4, yy - 4, x + 4, yy + 4], fill=110)   # rebites


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); placa(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
