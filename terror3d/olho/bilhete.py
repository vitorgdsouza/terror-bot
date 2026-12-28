"""O bilhete colado na porta (textura 320x440, tons de cinza). python3 bilhete.py saida"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
im = Image.new("L", (320, 440), 228); d = ImageDraw.Draw(im); random.seed(7)
y = 34
for tx, z, k in (("SE BATEREM", 36, 28), ("3 VEZES", 46, 28), ("DE MADRUGADA:", 30, 28), ("", 10, 0), ("OLHE PELO", 34, 30), ("OLHO MÁGICO.", 34, 30), ("NUNCA ABRA.", 38, 20), ("", 8, 0), ("ELE NÃO", 40, 12), ("VÊ VOCÊ.", 44, 12)):
    if tx:
        ang = random.uniform(-1.6, 1.6); c = Image.new("L", (320, z + 16), 0); ImageDraw.Draw(c).text((160 + random.uniform(-6, 6), (z + 16) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(ang, resample=Image.BICUBIC); im.paste(k, (0, int(y - 8)), c)
    y += z + 4
d.line([60, 412, 262, 405], fill=40, width=4)   # o traço embaixo, de quem escreveu com força
for _ in range(1400): x, yy = random.randrange(320), random.randrange(440); im.putpixel((x, yy), max(0, im.getpixel((x, yy)) - random.randrange(60)))
for _ in range(3):  # dobras do papel
    yy = random.randrange(60, 400); d.line([0, yy, 320, yy + random.randrange(-6, 6)], fill=200, width=1)
open(sys.argv[1], "wb").write(im.tobytes())
if len(sys.argv) > 2: im.save(sys.argv[2])
