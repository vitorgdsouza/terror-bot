"""Texturas do orelhão (320x240, tons de cinza).
O aviso colado no aparelho: papel de caderno arrancado, caneta, fita nas pontas. "NÃO ATENDA." fica em vermelho (linhas 80-130).
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 240


def aviso(im):
    random.seed(7); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, TH - 1], fill=222)
    for yy in range(30, TH, 26): d.line([0, yy, TW, yy], fill=196, width=1)
    y = 32
    for tx, z, k in (("SE ELE TOCAR:", 38, 14), ("NÃO ATENDA.", 42, 8), ("NÃO FALE NADA", 32, 14), ("PERTO DELE.", 36, 14)):
        c = Image.new("L", (TW, z + 20), 0); ImageDraw.Draw(c).text((TW / 2 + random.uniform(-4, 4), (z + 20) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-2.5, 2.5), resample=Image.BICUBIC); im.paste(k, (0, int(y - z / 2 - 10)), c); y += z + 17
    d.line([58, 128, 262, 124], fill=10, width=3)   # sublinhado no "não atenda"
    for x0, y0 in ((0, 0), (TW - 46, 0), (0, TH - 20), (TW - 46, TH - 20)): d.rectangle([x0, y0, x0 + 45, y0 + 19], fill=238)   # fita
    for _ in range(2600): x, yy = random.randrange(TW), random.randrange(TH); im.putpixel((x, yy), max(0, min(255, im.getpixel((x, yy)) + random.randrange(-26, 12))))


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); aviso(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
