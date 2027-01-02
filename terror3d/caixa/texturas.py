"""Texturas do caixa 24 h (7 células de 320x240 bytes, tons de cinza, uma atrás da outra).
0: o adesivo ao lado da câmera (amarelo no shader; "CANCELE." em vermelho: linhas 168-226).
1-4: a tela: BEM-VINDO, AGUARDE, OLHE PARA A CÂMERA, IMPRIMINDO (texto branco sobre azul no shader).
5: o comprovante (160x480): impresso de baixo para cima; a foto da cabine vem da própria cena.c (modo foto).
6: o letreiro de cima (320x80 nas linhas 0-79): AUTOATENDIMENTO 24 HORAS, sem nome de banco.
python3 texturas.py saida [foto.rgb largura altura] [png_prefixo]"""
import random, sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / "assets/fontes"
def f(z, n="ArchivoBlack-Regular.ttf"): return ImageFont.truetype(str(F / n), z)
def pp(z): return f(z, "Poppins-Bold.ttf")
TW, TH = 320, 240
RW, RH = 160, 480     # o comprovante
FY0, FY1 = 92, 340    # a foto no comprovante (linhas)


def adesivo():
    random.seed(11); im = Image.new("L", (TW, TH), 230); d = ImageDraw.Draw(im)
    d.rectangle([4, 4, TW - 5, TH - 5], outline=20, width=5); d.rectangle([4, 4, TW - 5, 44], fill=20)
    d.text((TW / 2, 25), "ATENÇÃO", font=f(30), fill=230, anchor="mm")
    y = 72
    for tx, z in (("SE A TELA PEDIR PARA", 26), ("VOCÊ OLHAR PARA", 30), ("A CÂMERA,", 30)):
        w = f(z).getlength(tx); z = z if w < 296 else int(z * 296 / w); d.text((TW / 2, y), tx, font=f(z), fill=12, anchor="mm"); y += 36
    d.text((TW / 2, 197), "CANCELE.", font=f(50), fill=12, anchor="mm")
    a = np.array(im).astype(int); a += np.random.default_rng(3).integers(-14, 8, a.shape); a[np.random.default_rng(4).random(a.shape) < .004] = 200   # sujeira e arranhão
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def tela(linhas, seta=False, barra=None):
    im = Image.new("L", (TW, TH), 40); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, TW, 26], fill=70); d.text((10, 13), "AUTOATENDIMENTO", font=pp(14), fill=230, anchor="lm"); d.text((TW - 10, 13), "03:07", font=pp(14), fill=230, anchor="rm")
    for tx, y, z in linhas:
        while f(z).getlength(tx) > 300: z -= 1
        d.text((TW / 2, y), tx, font=f(z), fill=255, anchor="mm")
    if seta: d.polygon([(160, 38), (128, 74), (148, 74), (148, 98), (172, 98), (172, 74), (192, 74)], fill=255)
    if barra is not None: d.rectangle([60, 180, 260, 196], outline=255, width=2); d.rectangle([64, 184, 64 + int(192 * barra), 192], fill=255)
    d.rectangle([0, TH - 30, TW, TH], fill=70); d.text((12, TH - 15), "CANCELAR: TECLA VERMELHA", font=pp(14), fill=230, anchor="lm")
    return im


def comprovante(foto):
    im = Image.new("L", (RW, RH), 238); d = ImageDraw.Draw(im)
    d.text((RW / 2, 18), "AUTOATENDIMENTO", font=pp(15), fill=30, anchor="mm"); d.text((RW / 2, 38), "24 HORAS", font=f(20), fill=20, anchor="mm")
    d.text((RW / 2, 60), "03:07:41  TERM 0417", font=pp(14), fill=40, anchor="mm"); d.text((RW / 2, 78), "FOTO DE SEGURANÇA", font=pp(13), fill=40, anchor="mm")
    if foto is not None:
        g = foto.convert("L").resize((RW - 12, FY1 - FY0), Image.LANCZOS); a = np.array(g).astype(float)
        a = 255 * (1 - np.exp(-np.maximum(a - 5, 0) / 44)); g = Image.fromarray(a.astype(np.uint8)).convert("1")   # térmica: preto ou branco, pontilhado
        g = Image.fromarray(np.where(np.array(g), 236, 34).astype(np.uint8)); im.paste(g, (6, FY0))
    d.rectangle([5, FY0 - 1, RW - 6, FY1], outline=30, width=1)
    d.text((RW / 2, 362), "PESSOAS NA", font=f(19), fill=18, anchor="mm"); d.text((RW / 2, 390), "CABINE: 2", font=f(26), fill=18, anchor="mm")
    d.line([12, 412, RW - 12, 412], fill=60, width=1); d.text((RW / 2, 432), "OPERAÇÃO NÃO", font=pp(14), fill=40, anchor="mm"); d.text((RW / 2, 450), "CANCELADA", font=pp(14), fill=40, anchor="mm")
    a = np.array(im).astype(int); r = np.random.default_rng(9); fade = (np.sin(np.arange(RH) / 7.0) * 6)[:, None]   # faixas da cabeça térmica
    a = np.clip(a + fade + r.integers(-10, 8, a.shape), 0, 255); return Image.fromarray(a.astype(np.uint8))


def letreiro():
    im = Image.new("L", (TW, TH), 0); d = ImageDraw.Draw(im); d.rectangle([0, 0, TW, 80], fill=30)
    d.text((TW / 2, 28), "AUTOATENDIMENTO", font=f(25), fill=255, anchor="mm"); d.text((TW / 2, 60), "24 HORAS", font=f(24), fill=200, anchor="mm"); return im


def tudo(foto=None):
    cel = [adesivo(), tela([("BEM-VINDO", 90, 40), ("APROXIME OU", 140, 22), ("INSIRA SEU CARTÃO", 168, 22)]),
           tela([("AGUARDE...", 110, 42), ("PROCESSANDO", 150, 20)], barra=.62),
           tela([("OLHE PARA", 132, 44), ("A CÂMERA", 178, 44)], seta=True),
           tela([("IMPRIMINDO...", 96, 34), ("RETIRE SEU", 140, 24), ("COMPROVANTE", 168, 24)]),
           comprovante(foto), letreiro()]
    return cel


if __name__ == "__main__":
    a = sys.argv[1:]; foto = None; png = None
    if len(a) >= 4: foto = Image.frombytes("RGB", (int(a[2]), int(a[3])), open(a[1], "rb").read()); png = a[4] if len(a) > 4 else None
    elif len(a) == 2: png = a[1]
    cel = tudo(foto); open(a[0], "wb").write(b"".join(c.tobytes() for c in cel))
    if png:
        for k, c in enumerate(cel): c.save(f"{png}_{k}.png")
