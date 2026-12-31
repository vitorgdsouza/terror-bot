"""Texturas da lavanderia (320x300, tons de cinza).
Linhas 0-219: o aviso colado na máquina do meio (folha de caderno, caneta).
Linhas 220-299: o visor da máquina, 4 células de 160x40: "0:03", "0:02", "0:01", "0:00".
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 300


def aviso(im):
    random.seed(21); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, 219], fill=224)
    for yy in range(36, 220, 24): d.line([0, yy, TW, yy], fill=198, width=1)
    y = 34
    for tx, z, k in (("SE ELA LIGAR", 30, 14), ("SOZINHA:", 30, 14), ("NÃO ABRA A PORTA.", 26, 8), ("ESPERE ACABAR.", 30, 8)):
        c = Image.new("L", (TW, z + 18), 0); ImageDraw.Draw(c).text((TW / 2 + random.uniform(-5, 5), (z + 18) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-2, 2), resample=Image.BICUBIC); im.paste(k, (0, int(y - z / 2 - 9)), c); y += z + 17
    d.line([70, y - 12, 250, y - 15], fill=20, width=3)
    for _ in range(2000): x, yy = random.randrange(TW), random.randrange(220); im.putpixel((x, yy), max(0, min(255, im.getpixel((x, yy)) + random.randrange(-24, 14))))


def visor(im):
    d = ImageDraw.Draw(im); d.rectangle([0, 220, TW - 1, TH - 1], fill=0)
    for k, s in enumerate(("0:03", "0:02", "0:01", "0:00")):
        x, y = (k % 2) * 160, 220 + (k // 2) * 40; d.text((x + 80, y + 20), s, font=f(34, "ArchivoBlack-Regular.ttf"), fill=255, anchor="mm")


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); aviso(im); visor(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
