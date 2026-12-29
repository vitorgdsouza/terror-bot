"""Texturas do banco de trás (5 de 320x440, tons de cinza, uma atrás da outra). python3 texturas.py saida [pasta_png]
0: o aviso no para-sol | 1: o painel dos cintos (códigos de cinza por banco) | 2-4: a tela do celular (embarcou, em viagem, finalizada)"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ArchivoBlack-Regular.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 440


def aviso():  # papel colado no para-sol, letra de quem escreveu com pressa (0,22 x 0,15 m)
    random.seed(3); im = Image.new("L", (440, 300), 226); d = ImageDraw.Draw(im); y = 22
    for tx, z, k in (("SE O CINTO DE TRÁS", 38, 28), ("FIZER CLIQUE:", 38, 28), ("", 4, 0), ("NÃO OLHE NO", 36, 24), ("RETROVISOR.", 36, 24), ("NÃO PARE O CARRO.", 34, 24), ("", 2, 0), ("ELE DESCE SOZINHO.", 34, 8)):
        if tx:
            c = Image.new("L", (440, z + 16), 0); ImageDraw.Draw(c).text((220 + random.uniform(-6, 6), (z + 16) / 2), tx, font=f(z, "ComicRelief-Bold.ttf"), fill=255, anchor="mm")
            c = c.rotate(random.uniform(-1.4, 1.4), resample=Image.BICUBIC); im.paste(k, (0, int(y - 8)), c)
        y += z + 2
    d.line([110, 286, 340, 281], fill=40, width=4)
    for _ in range(1700): x, yy = random.randrange(440), random.randrange(300); im.putpixel((x, yy), max(0, im.getpixel((x, yy)) - random.randrange(55)))
    for _ in range(2): xx = random.randrange(60, 380); d.line([xx, 0, xx + random.randrange(-5, 5), 300], fill=205, width=1)
    d.rectangle([0, 0, 439, 299], outline=150, width=3)
    return im


def painel():  # o carro visto de cima com os 5 bancos; 0 fundo, 255 contorno/texto, 100 motorista, 140 frente direita, 220 trás esquerda (atrás de você), 180 trás direita
    im = Image.new("L", (440, 280), 0); d = ImageDraw.Draw(im)
    d.text((220, 30), "CINTOS", font=f(30), fill=255, anchor="mm")
    d.rounded_rectangle([130, 62, 310, 266], 40, outline=255, width=5)   # a carroceria (frente para cima)
    d.line([150, 112, 290, 112], fill=255, width=3)                    # o painel
    for (x0, y0), c in (((152, 126), 100), ((232, 126), 140), ((152, 196), 220), ((232, 196), 180)):
        d.rounded_rectangle([x0, y0, x0 + 56, y0 + 56], 12, fill=c)
    d.text((70, 155), "FRENTE", font=f(18), fill=255, anchor="mm"); d.text((70, 225), "TRÁS", font=f(18), fill=255, anchor="mm")
    return im


def celular(estado):  # tela do app (alto: 0,07 x 0,14 m)
    im = Image.new("L", (220, 440), 22); d = ImageDraw.Draw(im); random.seed(9)
    d.rectangle([0, 0, 220, 26], fill=12); d.text((16, 13), "04:07", font=f(16), fill=200, anchor="lm"); d.text((204, 13), "23%", font=f(14), fill=170, anchor="rm")
    # o mapa: ruas claras no escuro e a rota
    for _ in range(9): x = random.randrange(0, 220); d.line([x, 30, x + random.randrange(-60, 60), 300], fill=55, width=6)
    for _ in range(8): y = random.randrange(40, 300); d.line([0, y, 220, y + random.randrange(-30, 30)], fill=55, width=6)
    if estado == 1: d.line([(110, 280), (110, 210), (60, 170), (60, 90), (150, 60)], fill=235, width=7); d.ellipse([140, 50, 160, 70], fill=255)
    d.ellipse([98, 268, 122, 292], fill=255); d.ellipse([104, 274, 116, 286], fill=22)
    d.rectangle([0, 300, 220, 440], fill=232)
    txt = {0: ("PASSAGEIRO", "EMBARCOU", "1 passageiro a bordo"), 1: ("EM VIAGEM", "18 MIN", "destino: Rua das Flores"), 2: ("CORRIDA", "FINALIZADA", "o passageiro desceu")}[estado]
    d.text((110, 336), txt[0], font=f(26), fill=20, anchor="mm"); d.text((110, 372), txt[1], font=f(30), fill=20, anchor="mm"); d.text((110, 412), txt[2], font=f(14, "Poppins-Bold.ttf"), fill=70, anchor="mm")
    if estado == 0: d.ellipse([186, 312, 208, 334], fill=20)
    return im


if __name__ == "__main__":
    ims = [aviso(), painel(), celular(0), celular(1), celular(2)]
    with open(sys.argv[1], "wb") as o:
        for im in ims: o.write(im.resize((TW, TH), Image.LANCZOS if im.size != (TW, TH) else Image.NEAREST).tobytes() if ims.index(im) != 1 else im.resize((TW, TH), Image.NEAREST).tobytes())
    if len(sys.argv) > 2:
        for i, im in enumerate(ims): im.save(Path(sys.argv[2]) / f"textura_{i}.png")
