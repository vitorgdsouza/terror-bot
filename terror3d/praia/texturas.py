"""Texturas da casa de praia (320x620, tons de cinza).
Linhas 0-559: a tela do celular: a conversa com o dono da casa (uma mensagem escrita e o áudio, com a onda sonora).
As barras da onda ficam em 245 (o motor pinta de verde as já tocadas); todo o resto fica abaixo de 235.
python3 texturas.py saida [png]"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="Poppins-Bold.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 620


def tela(im):
    random.seed(7); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW - 1, 559], fill=28)
    d.rectangle([0, 0, TW - 1, 92], fill=52); d.ellipse([14, 26, 64, 76], fill=120); d.ellipse([30, 34, 48, 52], fill=70); d.pieslice([22, 50, 56, 84], 180, 360, fill=70)
    d.text((78, 36), "Dono da casa", font=f(25), fill=228); d.text((78, 66), "visto por último às 22:14", font=f(13), fill=150)
    d.rounded_rectangle([14, 130, 262, 200], 16, fill=62); d.text((28, 146), "A chave tá embaixo", font=f(18), fill=215); d.text((28, 170), "do vaso. Boa estadia!", font=f(18), fill=215); d.text((206, 186), "22:10", font=f(10), fill=140)
    d.rounded_rectangle([14, 270, 300, 390], 20, fill=70)
    d.polygon([(40, 310), (40, 350), (72, 330)], fill=230)
    for k in range(31):
        x = 96 + k * 6; h = 6 + int(abs(random.gauss(0, 1)) * 11 + 10 * (0.5 + 0.5 * __import__("math").sin(k * .7)))
        h = min(h, 28); d.rectangle([x, 330 - h, x + 3, 330 + h], fill=245)
    d.text((96, 362), "0:05", font=f(13), fill=160); d.text((254, 366), "22:14", font=f(10), fill=140)
    d.rectangle([0, 500, TW - 1, 559], fill=44); d.rounded_rectangle([14, 512, 250, 548], 18, fill=66); d.text((30, 520), "Mensagem", font=f(15), fill=130); d.ellipse([262, 510, 302, 550], fill=110)


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); tela(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
