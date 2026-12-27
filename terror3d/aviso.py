import sys
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
F = Path(__file__).resolve().parent.parent / "assets/fontes"
def f(z, n="ArchivoBlack-Regular.ttf"): return ImageFont.truetype(str(F / n), z)
im = Image.new("L", (320, 440), 226); d = ImageDraw.Draw(im); d.rectangle([8, 8, 311, 431], outline=30, width=5); d.rectangle([8, 8, 311, 82], fill=30)
def c(t, y, z, k=25): d.text((160, y), t, font=f(z), fill=k, anchor="mm")
c("AVISO", 45, 50, 235); c("ESTE PRÉDIO", 118, 32); c("NÃO TEM", 156, 32); c("7º ANDAR", 212, 56)
d.line([30, 252, 290, 252], fill=30, width=4); c("Se a porta", 284, 27); c("abrir no 7:", 316, 27); c("NÃO SAIA", 356, 40); c("NÃO OLHE PRA TRÁS", 402, 23)
import random; random.seed(4)
for _ in range(900): x, y = random.randrange(320), random.randrange(440); im.putpixel((x, y), max(0, im.getpixel((x, y)) - random.randrange(70)))
open(sys.argv[1], "wb").write(im.tobytes())
