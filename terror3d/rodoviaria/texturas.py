"""Texturas da rodoviária (320 de largura, tons de cinza).
Linhas 0-439: o papel colado no vidro do guichê (folha de caderno, caneta grossa). "NÃO SUBA." sai em vermelho no cena.c (faixa 330-420).
Linhas 440-519: a placa azul em cima do guichê ("PASSAGENS"), letra branca.
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="Poppins-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 520


def papel(im):
    random.seed(11); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, 439], fill=226)
    for yy in range(40, 440, 30): d.line([0, yy, TW, yy], fill=200, width=1)   # pauta do caderno
    d.line([34, 0, 34, 439], fill=205, width=2)
    y = 44
    for tx, z in (("O ÔNIBUS", 50), ("DAS 3H10", 54), ("NÃO PARA", 50), ("AQUI.", 50), (None, 0), ("SE ELE PARAR,", 36), ("NÃO SUBA.", 48)):
        if tx is None: d.line([40, y - 10, 280, y - 14], fill=20, width=4); y += 16; continue
        c = Image.new("L", (TW, z + 24), 0); ImageDraw.Draw(c).text((TW / 2 + random.uniform(-4, 4), (z + 24) / 2), tx, font=f(z), fill=255, anchor="mm")
        c = c.rotate(random.uniform(-2, 2), resample=Image.BICUBIC); im.paste(12, (0, int(y - z / 2 - 12)), c); y += z + 14
    d.line([60, 418, 262, 414], fill=12, width=4)   # sublinhado no "não suba"
    for x0, y0 in ((0, 0), (TW - 56, 0)): d.rectangle([x0, y0, x0 + 55, y0 + 22], fill=240)   # fita em cima
    for _ in range(2200): x, yy = random.randrange(TW), random.randrange(440); im.putpixel((x, yy), max(0, min(255, im.getpixel((x, yy)) + random.randrange(-22, 10))))


def placa(im):
    d = ImageDraw.Draw(im); d.rectangle([0, 440, TW - 1, TH - 1], fill=40)
    d.text((TW / 2, 480), "PASSAGENS", font=f(44), fill=240, anchor="mm")


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); papel(im); placa(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
