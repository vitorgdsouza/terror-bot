"""Formato "protocolo": comunicado de alerta em pictogramas vermelhos (estilo terror analógico), com identidade própria.

Tela preta com uma faixa vermelho-escura e um anel; ao fundo, pictogramas apagados do universo da série
(casa, cama, janela com lua, porta, relógio, olho); no centro, o pictograma da frase em vermelho vivo, com
cintilação, linhas de TV e glitch. O texto aparece palavra por palavra no ritmo da narração (sem legenda extra).

Cena: {"narracao": "...", "icones": ["cama", "gato:deitado"], "destaque": "preste atenção"}
  - "icones": 1 ou 2 pictogramas (lista em ICONES; "gato:<ação>" e "pessoa:<pose>" usam o gato e o boneco)
  - "destaque": em vez de pictograma, uma palavra grande no centro (ex.: "primeiro", "trate como anormal")
"""
import math
import random
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .util import RAIZ

W, H, FPS = 1080, 1920, 24
VERM = (226, 26, 30)
VERM_ESC = (86, 6, 8)
FAIXA = (34, 2, 3)
MONO = next((p for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
                         "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
                         str(RAIZ / "assets" / "fontes" / "Poppins-Bold.ttf")) if Path(p).exists()))
Y0, Y1 = int(H * 0.30), int(H * 0.64)        # faixa vermelha
_cache: dict = {}


# ---------------------------------------------------------------- pictogramas (desenhados em branco; colore depois)
def _tela(n=400):
    img = Image.new("L", (n, n), 0)
    return img, ImageDraw.Draw(img)


def _silhueta(rgba: Image.Image, n=400) -> Image.Image:
    a = rgba.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    bb = a.getbbox()
    a = a.crop(bb) if bb else a
    a.thumbnail((int(n * 0.92), int(n * 0.92)))
    img = Image.new("L", (n, n), 0)
    img.paste(a, ((n - a.width) // 2, (n - a.height) // 2))
    return img


def _ic_gato(acao):
    from . import gato as G
    return _silhueta(G.desenhar(G.animar(acao or "sentado", 0.6), 360)[0])


def _ic_pessoa(pose):
    from . import boneco as B
    from PIL import ImageChops
    acao = {"medo": "parado", "deitado": "parado"}.get(pose or "", pose or "parado")
    p = B.animar(acao, 1.0, 4, 0.0, None)
    img = B.desenhar(dict(p), 380)[0]
    if not p.get("com_gato"):
        return _silhueta(img)
    # com_gato: na silhueta chapada o gato some no peito. Recorta o contorno do gato (folga preta em volta)
    # para ele aparecer no colo.
    sem = B.desenhar(dict(p, com_gato=False), 380)[0]
    corpo = img.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    gato = ImageChops.difference(img, sem).convert("L").point(lambda v: 255 if v > 10 else 0)
    gato = ImageChops.multiply(gato, corpo)
    folga = gato.filter(ImageFilter.MaxFilter(13))
    m = ImageChops.lighter(ImageChops.subtract(corpo, folga), gato)
    rgba = Image.new("RGBA", img.size, (255, 255, 255, 0))
    rgba.putalpha(m)
    return _silhueta(rgba)


def _ic_cachorro(acao, falso=False):
    from . import cachorro as C
    acao = acao or ("de_pe" if falso else "sentado")
    return _silhueta(C.desenhar(C.animar(acao, 0.6, 4.0, falso=falso), 360, falso=falso)[0])


def _ic_cama():
    img, d = _tela()
    d.rectangle((40, 210, 360, 250), fill=255)
    d.rectangle((40, 150, 70, 300), fill=255)
    d.rectangle((330, 200, 360, 300), fill=255)
    d.rounded_rectangle((80, 180, 160, 212), radius=12, fill=255)
    return img


def _ic_janela():
    img, d = _tela()
    d.rectangle((70, 60, 330, 340), outline=255, width=14)
    d.line((200, 60, 200, 340), fill=255, width=10)
    d.line((70, 200, 330, 200), fill=255, width=10)
    d.ellipse((215, 80, 305, 170), fill=255)
    d.ellipse((240, 72, 320, 152), fill=0)
    return img


def _ic_olho():
    img, d = _tela()
    d.chord((30, 110, 370, 330), 180, 360, fill=255)
    d.chord((30, 70, 370, 290), 0, 180, fill=255)
    d.ellipse((140, 130, 260, 250), fill=0)
    d.ellipse((172, 162, 228, 218), fill=255)
    return img


def _ic_porta():
    img, d = _tela()
    d.rectangle((110, 40, 290, 370), outline=255, width=14)
    d.ellipse((240, 200, 262, 222), fill=255)
    return img


def _ic_porta_aberta():
    img, d = _tela()
    d.rectangle((110, 40, 290, 370), outline=255, width=12)
    d.polygon([(110, 40), (210, 80), (210, 400), (110, 370)], fill=255)
    return img


def _ic_alerta():
    img, d = _tela()
    d.polygon([(200, 40), (370, 340), (30, 340)], outline=255, width=1)
    d.line([(200, 40), (370, 340), (30, 340), (200, 40)], fill=255, width=18, joint="curve")
    d.rounded_rectangle((188, 130, 212, 260), radius=10, fill=255)
    d.ellipse((186, 280, 214, 308), fill=255)
    return img


def _ic_relogio():
    img, d = _tela()
    d.ellipse((60, 60, 340, 340), outline=255, width=16)
    d.line((200, 200, 200, 105), fill=255, width=14)
    d.line((200, 200, 270, 235), fill=255, width=14)
    return img


def _ic_casa():
    img, d = _tela()
    d.polygon([(200, 50), (360, 190), (40, 190)], fill=255)
    d.rectangle((80, 185, 320, 350), fill=255)
    d.rectangle((170, 250, 230, 350), fill=0)
    return img


def _ic_prancheta():
    img, d = _tela()
    d.rounded_rectangle((90, 60, 310, 360), radius=16, outline=255, width=14)
    d.rectangle((160, 40, 240, 80), fill=255)
    for k in range(4):
        y = 130 + k * 55
        d.line((130, y, 150, y + 15, 175, y - 10), fill=255, width=8)
        d.line((195, y, 280, y), fill=255, width=10)
    return img


def _ic_som():
    img, d = _tela()
    d.polygon([(60, 160), (130, 160), (210, 90), (210, 310), (130, 240), (60, 240)], fill=255)
    for r in (60, 110, 160):
        d.arc((210 - r, 200 - r, 210 + r, 200 + r), -45, 45, fill=255, width=14)
    return img


def _ic_parar():
    img, d = _tela()
    d.ellipse((50, 50, 350, 350), outline=255, width=20)
    d.line((100, 300, 300, 100), fill=255, width=20)
    return img


def _ic_coleira():
    img, d = _tela()
    d.ellipse((60, 120, 340, 280), outline=255, width=22)
    d.ellipse((260, 230, 340, 310), fill=255)
    d.line((270, 270, 330, 270), fill=0, width=8)
    return img


def _ic_pegadas():
    img, d = _tela()
    for k, (x, y) in enumerate(((120, 320), (210, 250), (140, 170), (230, 95))):
        d.ellipse((x - 26, y - 20, x + 26, y + 20), fill=255)
        for dx, dy in ((-24, -28), (-8, -40), (8, -40), (24, -28)):
            d.ellipse((x + dx - 9, y + dy - 9, x + dx + 9, y + dy + 9), fill=255)
    return img


def _ic_escada():
    img, d = _tela()
    pts = [(40, 360)]
    for k in range(6):
        x, y = 40 + k * 55, 360 - k * 50
        pts += [(x, y - 50), (x + 55, y - 50)]
    pts += [(370, 60), (370, 360)]
    d.polygon(pts, fill=255)
    return img


def _ic_sino():
    """Sininho de porta de loja (a campainha que toca duas vezes)."""
    img, d = _tela()
    d.line((200, 30, 200, 80), fill=255, width=12)
    d.rectangle((120, 30, 280, 44), fill=255)
    d.pieslice((95, 80, 305, 330), 180, 360, fill=255)
    d.rectangle((95, 205, 305, 300), fill=255)
    d.polygon([(70, 300), (330, 300), (305, 260), (95, 260)], fill=255)
    d.ellipse((175, 300, 225, 350), fill=255)
    for r in (40, 75):                                  # o som balançando
        d.arc((200 - 150 - r, 120 - r, 200 - 150 + r, 120 + r), 120, 240, fill=255, width=10)
        d.arc((200 + 150 - r, 120 - r, 200 + 150 + r, 120 + r), -60, 60, fill=255, width=10)
    return img


def _ic_camera():
    """Câmera de segurança presa no teto."""
    img, d = _tela()
    d.rectangle((40, 60, 120, 90), fill=255)
    d.line((80, 90, 130, 160), fill=255, width=22)
    d.polygon([(110, 140), (330, 210), (300, 300), (85, 225)], fill=255)
    d.ellipse((290, 215, 350, 285), fill=255)
    d.ellipse((303, 228, 337, 272), fill=0)
    d.ellipse((150, 175, 175, 200), fill=0)              # luzinha de gravação
    return img


def _ic_celular():
    img, d = _tela()
    d.rounded_rectangle((120, 30, 280, 370), radius=26, fill=255)
    d.rounded_rectangle((138, 70, 262, 320), radius=8, fill=0)
    d.ellipse((185, 333, 215, 360), fill=0)
    # tocando
    for r in (60, 100):
        d.arc((200 - r - 60, 200 - r, 200 - 60 + r, 200 + r), 150, 210, fill=255, width=10)
        d.arc((200 + 60 - r, 200 - r, 200 + 60 + r, 200 + r), -30, 30, fill=255, width=10)
    return img


def _ic_cliente():
    """O Cliente das 3h17: alto e magro, capuz, ombros caídos, braços compridos demais, o rosto escuro com só o sorriso."""
    img, d = _tela()
    d.ellipse((158, 14, 242, 118), fill=255)                     # capuz
    d.polygon([(150, 92), (250, 92), (288, 146), (112, 146)], fill=255)      # ombros caídos
    d.polygon([(116, 140), (284, 140), (268, 300), (132, 300)], fill=255)    # casaco
    d.polygon([(118, 148), (102, 152), (76, 388), (92, 390)], fill=255)      # braços que passam do joelho
    d.polygon([(282, 148), (298, 152), (324, 388), (308, 390)], fill=255)
    for x in (78, 308):                                          # dedos compridos
        for k in range(3):
            d.line((x + 6, 384, x - 4 + k * 8, 398), fill=255, width=4)
    d.polygon([(150, 296), (178, 296), (172, 396), (154, 396)], fill=255)   # pernas finas
    d.polygon([(222, 296), (250, 296), (246, 396), (228, 396)], fill=255)
    d.ellipse((176, 48, 224, 104), fill=0)                       # rosto: um buraco escuro no capuz
    d.chord((180, 66, 220, 92), 10, 170, fill=255)               # e só o sorriso, largo demais
    d.line((182, 76, 218, 76), fill=0, width=2)
    return img


# ---- Câmera 4 (Protocolo 13º Andar): o elevador, o interfone e a Moradora do 13º
def _ic_elevador():
    """Porta de elevador fechada (duas folhas), com o visor em cima mostrando 13."""
    img, d = _tela()
    d.rectangle((90, 110, 310, 390), outline=255, width=14)          # batente
    d.line((200, 118, 200, 384), fill=255, width=8)                   # junção das duas folhas
    d.rounded_rectangle((140, 20, 260, 88), radius=10, fill=255)      # visor do andar
    try:
        f = ImageFont.truetype(MONO, 54)
    except OSError:
        f = ImageFont.load_default()
    d.text((200, 55), "13", fill=0, font=f, anchor="mm")
    d.polygon([(322, 230), (346, 200), (370, 230)], fill=255)         # botão de subir, ao lado
    return img


def _ic_interfone():
    """Interfone de parede com o fone no gancho e a grade do alto-falante."""
    img, d = _tela()
    d.rounded_rectangle((110, 30, 290, 370), radius=22, outline=255, width=14)
    d.rounded_rectangle((136, 60, 196, 340), radius=26, fill=255)    # o fone
    for y in range(90, 200, 26):                                      # grade do alto-falante
        d.line((220, y, 262, y), fill=255, width=8)
    for y in (240, 280, 320):                                         # botões
        d.ellipse((228, y - 12, 252, y + 12), fill=255)
    return img


def _ic_moradora():
    """A Moradora do 13º: mulher magra de camisola comprida, cabelo longo caído na frente do rosto, braços colados."""
    img, d = _tela()
    d.ellipse((164, 24, 236, 104), fill=255)                          # cabeça
    d.polygon([(160, 50), (240, 50), (250, 190), (150, 190)], fill=255)    # cabelo comprido caído
    d.polygon([(166, 104), (234, 104), (290, 390), (110, 390)], fill=255)  # camisola até o chão
    d.line((172, 112, 150, 300), fill=255, width=12)                  # braços colados no corpo
    d.line((228, 112, 250, 300), fill=255, width=12)
    for x in (176, 200, 224):                                          # fios do cabelo na frente do rosto
        d.line((x, 60, x - 4, 186), fill=0, width=3)
    return img


# ---- Pode Entrar? (Protocolo Geada): os sinais dos Ocos e o Primeiro
def _ic_vapor():
    """Cabeça de perfil soltando vapor pela boca (o humano no frio)."""
    img, d = _tela()
    d.ellipse((40, 70, 210, 250), fill=255)                         # cabeça
    d.polygon([(190, 170), (226, 196), (196, 206)], fill=255)        # nariz
    d.rectangle((90, 230, 160, 330), fill=255)                       # pescoço
    d.pieslice((20, 300, 230, 470), 180, 360, fill=255)              # ombros
    d.line((188, 222, 212, 222), fill=0, width=8)                    # boca
    for x, y, r in ((248, 222, 22), (292, 206, 30), (342, 184, 38)):  # o bafo subindo
        d.ellipse((x - r, y - r, x + r, y + r), outline=255, width=9)
    return img


def _ic_olho_magico():
    """Olho mágico da porta: vidro redondo, limpo, com um reflexo."""
    img, d = _tela()
    d.ellipse((60, 60, 340, 340), outline=255, width=26)
    d.ellipse((96, 96, 304, 304), outline=255, width=6)
    d.arc((130, 130, 270, 270), 200, 250, fill=255, width=14)        # reflexo
    return img


def _ic_vidro_embacado():
    """O mesmo olho mágico, embaçado por um bafo quente (o humano): o vidro cheio de névoa ondulada."""
    img = _ic_olho_magico()
    d = ImageDraw.Draw(img)
    d.ellipse((104, 104, 296, 296), fill=0)
    for k, y in enumerate((150, 192, 234, 270)):                     # névoa (ondas, como o ícone de neblina)
        larg = 150 if k in (0, 3) else 176
        pts = [(200 - larg / 2 + t * larg / 24, y + 9 * math.sin(t * math.pi / 4 + k)) for t in range(25)]
        d.line(pts, fill=255, width=14, joint="curve")
    return img


def _ic_geada():
    """Cristal de geada (seis braços com ramos)."""
    img, d = _tela()
    c = 200
    for k in range(6):
        a = math.radians(90 + k * 60)
        x, y = c + 165 * math.cos(a), c - 165 * math.sin(a)
        d.line((c, c, x, y), fill=255, width=16)
        for f in (0.45, 0.72):
            bx, by = c + 165 * f * math.cos(a), c - 165 * f * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.radians(45)
                d.line((bx, by, bx + 52 * math.cos(b), by - 52 * math.sin(b)), fill=255, width=11)
    d.ellipse((c - 24, c - 24, c + 24, c + 24), fill=255)
    return img


def _ic_oco():
    """Um Oco: parece gente, mas por dentro não tem ninguém (só o contorno de uma pessoa)."""
    cheio = _ic_pessoa("parado")
    miolo = cheio.filter(ImageFilter.MinFilter(23))
    return Image.fromarray(np.where(np.asarray(miolo) > 0, 0, np.asarray(cheio)).astype(np.uint8))


def _ic_primeiro():
    """O Primeiro, líder dos Ocos: alto demais e curvado, a cabeça pequena tombada quase no ombro, braços
    finos que passam dos joelhos, um deles com um cotovelo a mais. Só a silhueta (o design é do Diretor de Arte)."""
    img, d = _tela()
    d.ellipse((96, 58, 146, 112), fill=255)                          # cabeça pequena, caída para o lado
    d.line((128, 104, 160, 92, 186, 70), fill=255, width=14, joint="curve")   # pescoço comprido e dobrado
    d.polygon([(166, 60), (238, 54), (246, 92), (232, 240), (186, 240), (170, 96)], fill=255)  # tronco fino e curvado
    d.line((172, 76, 146, 170, 132, 262, 120, 360), fill=255, width=11, joint="curve")        # braço que passa do joelho
    d.line((238, 66, 276, 150, 248, 214, 290, 300, 284, 372), fill=255, width=11, joint="curve")  # cotovelo a mais
    for x0, y0 in ((120, 356), (284, 368)):                          # dedos compridos demais
        for k in range(4):
            d.line((x0, y0, x0 - 18 + k * 12, y0 + 34), fill=255, width=4)
    d.line((194, 236, 178, 316, 196, 396), fill=255, width=13, joint="curve")   # pernas finas, joelho ao contrário
    d.line((226, 236, 246, 312, 232, 396), fill=255, width=13, joint="curve")
    return img


def _ic_porta_derrubada():
    """O batente vazio e a porta caída no chão, rachada."""
    img, d = _tela()
    d.line([(110, 380), (110, 40), (290, 40), (290, 380)], fill=255, width=14)   # batente vazio
    d.polygon([(40, 330), (300, 268), (330, 318), (70, 384)], fill=255)          # a porta no chão
    d.line((150, 324, 186, 300, 176, 342, 214, 318), fill=0, width=6)           # rachadura
    d.ellipse((268, 286, 286, 302), fill=0)                                       # maçaneta
    for x, y in ((150, 150), (240, 110), (200, 210)):                           # lascas no ar
        d.polygon([(x, y), (x + 18, y + 6), (x + 6, y + 20)], fill=255)
    return img


# ---- Protocolo Loira do Banheiro (folclore, versão nossa): torneira, espelho, cabines e a Loira
def _ic_torneira():
    """Torneira de pia de escola pingando: o cano, a alavanca e três gotas caindo."""
    img, d = _tela()
    d.rectangle((40, 70, 90, 170), fill=255)                          # base presa na parede
    d.rounded_rectangle((80, 96, 290, 140), radius=18, fill=255)      # cano horizontal
    d.rounded_rectangle((250, 110, 294, 200), radius=14, fill=255)    # bico virado para baixo
    d.rounded_rectangle((150, 40, 176, 100), radius=10, fill=255)     # alavanca
    d.ellipse((128, 26, 198, 56), fill=255)
    for k, y in enumerate((236, 290, 346)):                           # gotas
        r = 14 + k * 3
        d.polygon([(272, y - r - 16), (272 - r, y), (272 + r, y)], fill=255)
        d.ellipse((272 - r, y - r, 272 + r, y + r), fill=255)
    return img


def _ic_loira():
    """A Loira do Banheiro (versão nossa): menina magra de uniforme antigo, cabelo comprido e molhado
    escorrendo até a cintura, braços colados, os pés sem tocar o chão (pingos embaixo)."""
    img, d = _tela()
    d.ellipse((168, 28, 232, 100), fill=255)                          # cabeça
    d.polygon([(162, 50), (238, 50), (262, 230), (138, 230)], fill=255)    # cabelo comprido e liso
    d.polygon([(170, 100), (230, 100), (262, 300), (138, 300)], fill=255)  # vestido de uniforme
    d.rectangle((146, 120, 254, 150), fill=255)                       # gola/ombros
    d.line((166, 300, 166, 352), fill=255, width=14)                  # pernas finas
    d.line((234, 300, 234, 352), fill=255, width=14)
    for x in (180, 200, 220):                                         # fios molhados na frente do rosto
        d.line((x, 58, x - 2, 222), fill=0, width=3)
    for x, y in ((150, 374), (200, 390), (250, 378)):                 # pingos caindo do cabelo
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=255)
    return img


def _ic_espelho(com_ela=False):
    """Espelho comprido de banheiro, com dois reflexos de luz. Com "espelho:ela", a Loira aparece pequena e
    apagada no fundo do reflexo (o detalhe escondido para quem rever)."""
    img, d = _tela()
    d.rounded_rectangle((40, 60, 360, 300), radius=10, outline=255, width=16)
    d.line((90, 100, 140, 150), fill=255, width=8)                    # reflexos
    d.line((110, 90, 170, 150), fill=255, width=5)
    d.rectangle((60, 320, 340, 344), fill=255)                        # a pia embaixo
    if com_ela:
        ela = _ic_loira().resize((120, 120))
        fraco = ela.point(lambda v: int(v * 0.55))
        img.paste(fraco, (240, 160), ela)
    return img


def _ic_cabine():
    """Uma cabine de banheiro com a porta fechada e o vão embaixo vazio (nenhum pé)."""
    img, d = _tela()
    d.rectangle((90, 30, 310, 320), outline=255, width=14)            # porta
    d.line((60, 30, 60, 370), fill=255, width=12)                     # divisórias
    d.line((340, 30, 340, 370), fill=255, width=12)
    d.rounded_rectangle((268, 160, 292, 196), radius=6, fill=255)     # tranca
    d.rectangle((272, 168, 288, 178), fill=0)                         # o visor da tranca: ocupado
    d.line((60, 370, 340, 370), fill=255, width=6)                    # chão (o vão vazio embaixo da porta)
    return img


def _ic_cabines():
    """A fileira de cabines (quatro portas), vista de frente."""
    img, d = _tela()
    for k in range(4):
        x = 24 + k * 90
        d.rectangle((x, 60, x + 80, 310), outline=255, width=10)
        d.ellipse((x + 58, 176, x + 70, 188), fill=255)
    d.line((14, 350, 386, 350), fill=255, width=8)
    return img


def _ic_pisca_pisca(modo=""):
    """Pisca-pisca de Natal: um fio caído em curva com seis lâmpadas penduradas. "pisca_pisca:fora" = uma lâmpada
    vazada (a que piscou fora do ritmo); "pisca_pisca:apagado" = todas vazadas (apagou sozinho);
    "pisca_pisca:mais" = sete lâmpadas em vez de seis (sobrou uma)."""
    img, d = _tela()
    pts = [(20 + k * 18, 150 + 90 * math.sin(math.pi * k / 20)) for k in range(21)]
    d.line(pts, fill=255, width=10, joint="curve")
    n = 7 if modo == "mais" else 6                                                   # "mais": sobra uma
    for i in range(n):
        k = 2 + i * (16.0 / (n - 1))
        x, y = 20 + k * 18, 150 + 90 * math.sin(math.pi * k / 20)
        ang = (k - 10) * 0.04
        cx, cy = x + math.sin(ang) * 10, y + 22
        d.rectangle((cx - 12, cy - 16, cx + 12, cy + 8), fill=255)                   # bocal
        vazada = modo == "apagado" or (modo == "fora" and i == 3)
        caixa = (cx - 24, cy + 4, cx + 24, cy + 74)
        if vazada:
            d.ellipse(caixa, outline=255, width=9)
        else:
            d.ellipse(caixa, fill=255)
            d.ellipse((cx - 12, cy + 16, cx - 2, cy + 34), fill=0)                   # brilho
    return img


ICONES = {"cama": _ic_cama, "janela": _ic_janela, "olho": _ic_olho, "porta": _ic_porta, "porta_aberta": _ic_porta_aberta,
          "alerta": _ic_alerta, "relogio": _ic_relogio, "casa": _ic_casa, "prancheta": _ic_prancheta, "som": _ic_som,
          "parar": _ic_parar, "coleira": _ic_coleira, "pegadas": _ic_pegadas, "escada": _ic_escada,
          "sino": _ic_sino, "camera": _ic_camera, "celular": _ic_celular, "cliente": _ic_cliente,
          "vapor": _ic_vapor, "olho_magico": _ic_olho_magico, "vidro_embacado": _ic_vidro_embacado,
          "geada": _ic_geada, "oco": _ic_oco, "primeiro": _ic_primeiro, "porta_derrubada": _ic_porta_derrubada,
          "elevador": _ic_elevador, "interfone": _ic_interfone, "moradora": _ic_moradora,
          "torneira": _ic_torneira, "loira": _ic_loira, "espelho": _ic_espelho, "cabine": _ic_cabine,
          "cabines": _ic_cabines, "pisca_pisca": _ic_pisca_pisca}


def icone(nome: str) -> Image.Image:
    if nome not in _cache:
        base, _, arg = nome.partition(":")
        if base == "gato":
            _cache[nome] = _ic_gato(arg)
        elif base == "pessoa":
            _cache[nome] = _ic_pessoa(arg)
        elif base in ("cachorro", "falso"):                 # o cão, ou o falso (a coisa vestida com a pele dele)
            _cache[nome] = _ic_cachorro(arg, falso=base == "falso")
        elif base == "pisca_pisca":                         # "pisca_pisca:fora" / "pisca_pisca:apagado"
            _cache[nome] = _ic_pisca_pisca(arg)
        elif base == "espelho":                             # "espelho:ela" = ela aparece no reflexo
            _cache[nome] = _ic_espelho(arg == "ela")
        else:
            _cache[nome] = ICONES.get(base, _ic_alerta)()
    return _cache[nome]


# ---------------------------------------------------------------- composição
def _fundo(sombra: str = "abismo") -> Image.Image:
    if ("fundo", sombra) not in _cache:
        img = Image.new("RGB", (W, H), (0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rectangle((0, Y0, W, Y1), fill=FAIXA)
        cx, cy, r = W // 2, (Y0 + Y1) // 2, int(W * 0.47)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(40, 6, 8), width=6)
        # pictogramas apagados ao fundo (o universo da série)
        for k, (nome, x, y, n) in enumerate((("relogio", 0.14, 0.36, 120), ("casa", 0.33, 0.35, 130), ("janela", 0.8, 0.36, 140),
                                             ("porta", 0.08, 0.52, 150), ("escada", 0.9, 0.55, 130),
                                             ("cama", 0.28, 0.58, 150), ("olho", 0.7, 0.6, 110))):
            ic = icone(nome).resize((n, n))
            img.paste(Image.new("RGB", (n, n), (58, 8, 10)), (int(W * x - n / 2), int(H * y - n / 2)), ic)
        # silhueta enorme e apagada no meio (o Abismo observando, sempre presente)
        if sombra == "falso":                               # o falso Rufus de pé, enorme e apagado
            ab = _ic_cachorro("de_pe", True).resize((700, 700))
        elif sombra == "cliente":                           # o Cliente das 3h17, enorme e apagado
            ab = _ic_cliente().resize((700, 700))
        elif sombra == "primeiro":                          # o Primeiro (Pode Entrar?), enorme e apagado
            ab = _ic_primeiro().resize((700, 700))
        elif sombra == "moradora":                          # a Moradora do 13º (Câmera 4), enorme e apagada
            ab = _ic_moradora().resize((700, 700))
        elif sombra == "loira":                             # a Loira do Banheiro, enorme e apagada
            ab = _ic_loira().resize((700, 700))
        else:
            from . import abismo_anim as AB
            p = AB.animar("parado", 1.0, 4)
            p["silhueta"] = True
            ab = _silhueta(AB.desenhar(p, 900)[0], 700)
        img.paste(Image.new("RGB", (700, 700), (44, 5, 7)), (cx - 350, cy - 350), ab)
        _cache[("fundo", sombra)] = img
    return _cache[("fundo", sombra)]


def _linhas_tv(img: Image.Image, n: int) -> Image.Image:
    a = np.asarray(img).astype(np.int16)
    a[::4] = (a[::4] * 0.55).astype(np.int16)
    rnd = np.random.default_rng(n)
    a += rnd.integers(-10, 11, (H, W, 1), dtype=np.int16)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def _glitch(img: Image.Image, n: int) -> Image.Image:
    rnd = random.Random(n)
    a = np.asarray(img).copy()
    for _ in range(rnd.randint(3, 7)):
        y = rnd.randint(Y0, Y1 - 40)
        h = rnd.randint(8, 40)
        a[y:y + h] = np.roll(a[y:y + h], rnd.randint(-60, 60), axis=1)
    return Image.fromarray(a)


def _texto(d: ImageDraw.ImageDraw, palavras: list, t: float, frase: str) -> None:
    """Escreve a frase palavra por palavra (pelo tempo da fala), quebrando em até 2 linhas."""
    ditas = [p["texto"] for p in palavras if p["inicio"] <= t] if palavras else frase.split()
    if not ditas:
        return
    f = ImageFont.truetype(MONO, 44)
    linhas, linha = [], ""
    for w in frase.lower().split()[:len(ditas)]:
        if f.getlength((linha + " " + w).strip()) > W * 0.86:
            linhas.append(linha)
            linha = w
        else:
            linha = (linha + " " + w).strip()
    linhas.append(linha)
    linhas = linhas[-2:]
    y = Y1 - 40 - 58 * len(linhas)
    for ln in linhas:
        x = (W - f.getlength(ln)) / 2
        d.text((x + 3, y + 3), ln, font=f, fill=(20, 0, 0))
        d.text((x, y), ln, font=f, fill=(210, 28, 32))
        y += 58


def quadro(cena: dict, t: float, dur: float, n: int) -> Image.Image:
    img = _fundo(cena.get("_sombra", "abismo")).copy()
    d = ImageDraw.Draw(img)
    cx, cy = W // 2, (Y0 + Y1) // 2 - 40
    entra = min(1.0, t / 0.25)
    if cena.get("destaque"):
        txt = cena["destaque"].lower()
        px = 92
        while px > 40 and ImageFont.truetype(MONO, px).getlength(txt) > W * 0.8:
            px -= 4
        f = ImageFont.truetype(MONO, px)
        cor = tuple(int(c * entra) for c in VERM)
        d.text(((W - f.getlength(txt)) / 2, cy - px / 2), txt, font=f, fill=cor)
    else:
        nomes = (cena.get("icones") or ["alerta"])[:2]
        tam = 520 if len(nomes) == 1 else 380
        escala = 0.92 + 0.08 * entra
        for k, nome in enumerate(nomes):
            ic = icone(nome)
            s = int(tam * escala)
            ic = ic.resize((s, s), Image.LANCZOS)
            x = cx - s // 2 + (0 if len(nomes) == 1 else (-200 if k == 0 else 200))
            pulso = 0.85 + 0.15 * math.sin(t * 3 + k)
            if nome.startswith("pisca_pisca") and not nome.endswith(":apagado"):
                pulso = 0.3 + 0.7 * (0.5 + 0.5 * math.sin(t * 2 * math.pi / 2.6))   # acende e apaga como um fôlego
            elif random.Random(n * 7 + k).random() < 0.05:   # cintila de vez em quando
                pulso *= 0.4
            cor = tuple(int(c * pulso * entra) for c in VERM)
            brilho = ic.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.6))
            img.paste(Image.new("RGB", (s, s), VERM_ESC), (x, cy - s // 2), brilho)
            img.paste(Image.new("RGB", (s, s), cor), (x, cy - s // 2), ic)
    _texto(d, cena.get("_palavras") or [], t, cena["narracao"])
    # selo do canal (canto) e "sinal"
    fp = ImageFont.truetype(MONO, 28)
    d.text((40, Y0 - 50), cena.get("_rotulo", "PROTOCOLO STU"), font=fp, fill=(150, 20, 24))
    if (n // 12) % 2 == 0:
        d.ellipse((W - 70, Y0 - 46, W - 46, Y0 - 22), fill=(200, 20, 24))
    if random.Random(n // 3).random() < 0.08 or t < 0.12:
        img = _glitch(img, n)
    img = _linhas_tv(img, n)
    borda = min(t, dur - t)
    if borda < 0.15:
        img = Image.blend(img, Image.new("RGB", (W, H)), 1 - max(0.0, borda) / 0.15)
    return img


def renderizar_cena_protocolo(cena: dict, voz: dict, destino: Path, pausa: float, indice: int) -> float:
    dur = voz["duracao"] + pausa
    cena["_palavras"] = voz.get("palavras") or []
    frames = math.ceil(dur * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", str(voz["arquivo"]), "-filter_complex",
                           "[1:a]aresample=44100,apad[a]", "-map", "0:v", "-map", "[a]", "-t", f"{dur:.3f}",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(destino)], stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for k in range(frames):
            ff.stdin.write(quadro(cena, k / FPS, dur, indice * 10000 + k).tobytes())
    finally:
        ff.stdin.close()
        erro = ff.stderr.read().decode(errors="ignore")
        ff.wait()
    if ff.returncode != 0:
        raise RuntimeError(erro[-800:])
    return dur


def sobrepor_alerta(img: Image.Image, cena: dict, t: float, n: int) -> Image.Image:
    """Cena ilustrada (cena especial) dentro de um protocolo: a transmissão continua por cima da imagem.
    Texto vermelho palavra por palavra no rodapé (longe do rosto), o rótulo no topo e as linhas de TV."""
    d = ImageDraw.Draw(img)
    ditas = [p["texto"] for p in (cena.get("_palavras") or []) if p["inicio"] <= t] or []
    frase = cena["narracao"].lower().split()[:len(ditas)]
    if frase:
        f = ImageFont.truetype(MONO, 46)
        linhas, linha = [], ""
        for w in frase:
            if f.getlength((linha + " " + w).strip()) > W * 0.86:
                linhas.append(linha)
                linha = w
            else:
                linha = (linha + " " + w).strip()
        linhas.append(linha)
        linhas = linhas[-2:]
        y = int(H * float(cena.get("legenda_y", 0.90)))   # "legenda_y" sobe a faixa quando ela taparia o gato no chão
        d.rectangle((0, y - 24, W, y + 60 * len(linhas) + 10), fill=(12, 0, 1))
        for ln in linhas:
            x = (W - f.getlength(ln)) / 2
            d.text((x, y), ln, font=f, fill=(226, 30, 34))
            y += 60
    fp = ImageFont.truetype(MONO, 28)
    d.rectangle((24, 70, 24 + fp.getlength(cena.get("_rotulo", "")) + 32, 120), fill=(12, 0, 1))
    d.text((40, 78), cena.get("_rotulo", ""), font=fp, fill=(200, 24, 28))
    if (n // 12) % 2 == 0:
        d.ellipse((W - 70, 82, W - 46, 106), fill=(220, 20, 24))
    if random.Random(n // 3).random() < 0.1:
        a = np.asarray(img).copy()
        rnd = random.Random(n)
        for _ in range(rnd.randint(3, 6)):
            y0 = rnd.randint(0, H - 60)
            h = rnd.randint(8, 50)
            a[y0:y0 + h] = np.roll(a[y0:y0 + h], rnd.randint(-70, 70), axis=1)
        img = Image.fromarray(a)
    return _linhas_tv(img, n)
