"""Texturas do posto (320x400, tons de cinza com código de cor).
Em cima à esquerda (x 0-199, y 0-319): as 3 tiras de fita crepe coladas por dentro no vidro do caixa, escritas a pincel.
Embaixo (y 342-380): os algarismos 0-9 do visor da bomba (24 px cada), 255 = segmento aceso.
Código da fita: 0-9 transparente (o vidro), 20-90 tinta preta, 120-150 tinta vermelha (a regra 3), 200-214 borda da fita, 215+ fita.
python3 texturas.py saida [png]"""
import math, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ArchivoBlack-Regular.ttf"): return ImageFont.truetype(str(F / n), z)
TW, TH = 320, 400
VERM = 135


def tira(linhas, cor, larg, alt, seed):
    random.seed(seed); im = Image.new("L", (larg, alt), 0); d = ImageDraw.Draw(im)
    # a fita: bordas rasgadas nas pontas, um pouco de textura do papel
    pts = [(6 + random.randrange(-3, 4), 0)] + [(larg - 6 + random.randrange(-5, 3), y) for y in range(0, alt + 1, 6)] + [(6 + random.randrange(-3, 5), y) for y in range(alt, -1, -6)]
    d.polygon(pts, fill=228)
    for _ in range(larg * alt // 9):
        x, y = random.randrange(larg), random.randrange(alt)
        if im.getpixel((x, y)) >= 215: im.putpixel((x, y), max(215, min(250, im.getpixel((x, y)) + random.randrange(-12, 10))))
    n = len(linhas); lh = (alt - 10) / n
    z = 28
    while max(f(z).getlength(tx) for tx in linhas) > larg - 30: z -= 1
    for k, tx in enumerate(linhas):
        d.text((larg / 2 + random.randrange(-3, 3), 6 + lh * (k + .5)), tx, font=f(z), fill=cor, anchor="mm")
    return im


def fita(im):
    for (linhas, cor, y0, alt, ang, s) in ((["1. A BOMBA 4 ESTÁ", "DESLIGADA. SE ALGUÉM", "USAR, NÃO SAIA", "DO CAIXA."], 35, 2, 98, -1.6, 3),
                                           (["2. NÃO PEGUE NADA", "PELO VÃO COM O", "PÁTIO APAGADO."], 35, 104, 80, 1.3, 5),
                                           (["3. SE O MONITOR", "MOSTRAR MAIS CLIENTES", "QUE O BALCÃO, NÃO", "OLHE PARA O VIDRO."], VERM, 190, 126, -.9, 7)):
        t = tira(linhas, cor, 196, alt, s).rotate(ang, resample=Image.NEAREST, expand=True)
        im.paste(t, (int(100 - t.width / 2), y0 + int((alt - t.height) / 2)), t.point(lambda v: 255 if v >= 10 else 0))


def digitos(im):
    d = ImageDraw.Draw(im)
    for k in range(10): d.text((k * 24 + 12, 361), str(k), font=f(34), fill=255, anchor="mm")


if __name__ == "__main__":
    im = Image.new("L", (TW, TH), 0); fita(im); digitos(im); open(sys.argv[1], "wb").write(im.tobytes())
    if len(sys.argv) > 2: im.save(sys.argv[2])
