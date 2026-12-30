"""Textura da babá eletrônica (320x220, tons de cinza): a fita crepe colada atrás do receptor, com o aviso do antigo dono.
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 220


def aviso():  # fita crepe (0,064 x 0,044 m), caneta preta, letra de quem escreveu com pressa
    random.seed(5); im = Image.new("L", (TW, TH), 214); d = ImageDraw.Draw(im)
    for _ in range(2600): x, y = random.randrange(TW), random.randrange(TH); im.putpixel((x, y), max(0, min(255, im.getpixel((x, y)) + random.randrange(-26, 18))))
    for _ in range(14): yy = random.randrange(TH); d.line([0, yy, TW, yy + random.randrange(-3, 3)], fill=random.randrange(196, 222), width=1)   # fibra do papel
    y = 30
    for tx, z, k in (("SE OUVIR CANTAR:", 29, 20), ("NÃO RESPONDA.", 31, 20), ("NÃO VÁ ATÉ O QUARTO.", 23, 20), ("ELE NÃO SAI DE LÁ.", 27, 4)):
        c = Image.new("L", (TW, z + 18), 0); ImageDraw.Draw(c).text((TW / 2 + random.uniform(-4, 4), (z + 18) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-1.5, 1.5), resample=Image.BICUBIC); im.paste(k, (0, int(y - z / 2 - 9)), c); y += z + 15
    d.line([40, y - 12, 282, y - 15], fill=30, width=3)   # o traço embaixo da última linha
    for x0 in (0, TW - 1):   # a borda rasgada da fita
        for yy in range(TH): im.putpixel((x0, yy), 40)
    return im


if __name__ == "__main__":
    im = aviso(); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
