"""Texturas da escada de incêndio (320x400, tons de cinza).
Linhas 0-219: o aviso colado na porta do térreo (folha de caderno, caneta preta, letra de quem escreveu com pressa).
Linhas 220-399: os números pintados na parede de cada andar (T, 1..9), uma célula de 32 px por andar.
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ComicRelief-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 400


def aviso(im):
    random.seed(9); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, 219], fill=222)
    for _ in range(2400): x, y = random.randrange(TW), random.randrange(220); im.putpixel((x, y), max(0, min(255, im.getpixel((x, y)) + random.randrange(-24, 16))))
    for yy in range(40, 220, 22): d.line([0, yy, TW, yy], fill=196, width=1)   # pauta do caderno
    d.line([34, 0, 34, 219], fill=180, width=2)
    y = 26
    for tx, z, k in (("ESCADA:", 30, 4), ("1. A LUZ DURA 30 SEGUNDOS.", 17, 22), ("2. OUVIU PASSOS NO SEU", 19, 22), ("RITMO? NÃO PARE.", 25, 14), ("3. NUNCA OLHE", 25, 14), ("PELO VÃO.", 31, 4)):
        c = Image.new("L", (TW, z + 18), 0); ImageDraw.Draw(c).text((TW / 2 + 10 + random.uniform(-4, 4), (z + 18) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-1.6, 1.6), resample=Image.BICUBIC); im.paste(k, (0, int(y - z / 2 - 9)), c); y += z + 12
    d.line([90, y - 8, 270, y - 11], fill=20, width=3)   # traço embaixo da última linha
    for x0, y0 in ((0, 0), (TW - 30, 0)): d.rectangle([x0, y0, x0 + 29, 14], fill=200)   # fita adesiva


def numeros(im):
    d = ImageDraw.Draw(im); d.rectangle([0, 220, TW - 1, TH - 1], fill=0)
    for k, s in enumerate("T123456789"):
        z = 150
        while f(z, "ArchivoBlack-Regular.ttf").getlength(s) > 50: z -= 4
        big = Image.new("L", (64, 180), 0); ImageDraw.Draw(big).text((32, 92), s, font=f(z, "ArchivoBlack-Regular.ttf"), fill=255, anchor="mm")
        big = big.resize((32, 180), Image.LANCZOS)   # o número fica alto e estreito, como pintado com estêncil
        im.paste(big, (k * 32, 220))


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); aviso(im); numeros(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
