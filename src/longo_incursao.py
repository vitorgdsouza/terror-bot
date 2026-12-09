"""Vídeo longo do E Se Fosse Real?: "E se as Incursões do Doutor Destino fossem reais?" (semana de estreia, 12/2026).

Usa a montagem de src/longo.py (narração por bloco, capítulos, legenda, trilha) e troca só o desenho dos quadros.
NENHUMA imagem da Marvel: só Terras, cidade genérica, mapas e objetos desenhados aqui. Nomes ficam na fala.

Quadros ("quadro" da cena):
  ceu_cidade  avenida à noite com prédios, gente olhando para cima e a outra Terra no céu; "tam": [r0, r1] (fração de H)
  duas_terras as duas Terras no espaço; "dist": [d0, d1] (distância entre centros em raios), "faiscas": true
  relogio     contagem regressiva grande; "de": "08:00:00", "corre": segundos de relógio por segundo de vídeo
  timeline    linha do tempo que vai acendendo; "itens": [["0 min", "texto"], ...]
  mapa_brasil mapa do Brasil; "pinos": [["São Paulo", lat, lon], ...], "br116": true (estrada com carros parados)
  cartoes     até 3 cartões que entram um por vez; "itens": [["icone", "título", "linha"], ...]
              (ícones: arvore, folhas, bolhas, livro, atomo, claquete, lua_terra, mar, rachadura, satelite)
  radiacao    mapa da radiação cósmica de fundo com o círculo procurado e um X; "texto"
  numero      número grande que entra crescendo + legenda; "valor", "legenda", "icone" (opcional, ao lado)
  mares       praia de perfil com o mar recuando; "texto"
  satelites   a Terra com satélites saindo da órbita e o aviso de GPS sem sinal
  telescopio  visão do telescópio: o lado noturno da outra Terra com luzes de cidade apagando em ondas
  balanca     balança com uma Terra em cada prato; "inclina": [a0, a1] (graus; positivo = a nossa desce)
  botao       botão vermelho pulsando e o relógio; "de": "00:07:00"
  mesa        mesa redonda vista de cima, cadeiras vazias, luz de cima
  retrato     porta-retrato antigo com silhuetas de uma família (sem rostos)
  desvio      linha do tempo com um desvio brilhando; "rotulos": ["texto do ponto", "texto do desvio"]
  colcha      planeta-colcha (pedaços de mundos diferentes costurados) com um trono vazio no alto
  selo        selo "SEM SPOILERS" e os ícones quadrinho, átomo e claquete
  calendario  folha de calendário com o dia circulado; "dia": "17", "mes": "DEZ"
  dividida    tela dividida: a nossa Terra e a outra, com as luzes acesas
  celular     celular com notificações entrando; "itens": ["texto", ...]
  pergunta    as duas Terras e a pergunta no meio; "texto": "SIM ou NÃO?"
Em qualquer cena: "camera" e "rotulo" (faixa de documentário), como no longo dos planetas.

python -m src.longo_incursao            (lê ROTEIRO_ARQ, como o longo)
python -m src.longo_incursao prova      (folha com um quadro de cada tipo em /tmp/incursao_prova.jpg)
python -m src.longo_incursao thumb      (thumb 16:9 em /tmp/incursao_thumb.jpg)
"""
from __future__ import annotations

import json
import math
import os
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from . import longo
from .longo import AMARELO, BRANCO, CIANO, FUNDO, H, VERMELHO, W, _colar, _f, _fundo_espaco, _suave, _texto
from .util import RAIZ

ROXO = (120, 230, 140)                                     # brilho da terra2 (Latvéria): verde de magia
_spr: dict = {}


def _terra(nome: str, R: int) -> Image.Image:
    """Terra (nossa) ou terra2 (a outra), do mesmo desenho dos Shorts. Gera grande uma vez e reduz."""
    from .astros_falam import astro
    base = 560 if R > 300 else 300
    k = (nome, base)
    if k not in _spr:
        _spr[k] = astro(nome, base)
    sp = _spr[k]
    s = max(4, int(sp.width * R / base))
    k2 = (nome, s)
    if k2 not in _spr:
        if len(_spr) > 120:
            for kk in [x for x in _spr if x[1] not in (300, 560)][:60]:
                _spr.pop(kk, None)
        _spr[k2] = sp.resize((s, s), Image.LANCZOS)
    return _spr[k2]


def _seg(txt: str) -> int:
    h, m, s = (int(x) for x in txt.split(":"))
    return h * 3600 + m * 60 + s


def _hms(s: float) -> str:
    s = max(0, int(s))
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def _brilho(img, cx, cy, r, cor, a=120, blur=None):
    """Mancha de luz desfocada. Desenha só na caixa em volta (rápido) e cola no lugar."""
    b = int((blur or r * 0.35) * 3 + r + 4)
    caixa = Image.new("RGBA", (2 * b, 2 * b), (0, 0, 0, 0))
    ImageDraw.Draw(caixa).ellipse((b - r, b - r, b + r, b + r), fill=tuple(cor[:3]) + (int(a),))
    caixa = caixa.filter(ImageFilter.GaussianBlur(blur or r * 0.35))
    if img.mode == "RGBA":
        img.alpha_composite(caixa, (int(cx - b), int(cy - b))) if 0 <= cx - b and 0 <= cy - b and cx + b <= img.width and cy + b <= img.height else img.paste(caixa, (int(cx - b), int(cy - b)), caixa)
    else:
        img.paste(caixa, (int(cx - b), int(cy - b)), caixa)


def _rotulo_grande(d, txt, y, cor=AMARELO, px=96):
    _texto(d, W / 2, y, txt, px, cor)


# ---------------------------------------------------------------- céu da cidade com a outra Terra
def _ceu_noite(t):
    k = "ceu_noite"
    if k not in _spr:
        g = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        a = np.array([6, 8, 26], np.float32) * (1 - g) + np.array([46, 30, 80], np.float32) * g
        a = np.repeat(a, W, axis=1)
        _spr[k] = Image.fromarray(a.astype(np.uint8))
    img = _spr[k].copy()
    d = ImageDraw.Draw(img)
    for i in range(140):
        r = random.Random(i * 13)
        x, y = r.random() * W, r.random() * H * 0.55
        b = int(150 + 90 * math.sin(t * 2 + i))
        d.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=(b, b, b))
    return img


def _cidade(img, t, pessoas=True, apagar=0.0, altura=1.0):
    """Cidade em camada pronta (desenhada uma vez por combinação), colada a cada quadro; a luz das antenas pisca."""
    k = ("cidade", bool(pessoas), round(float(apagar), 2), altura)
    if k not in _spr:
        cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        _cidade_desenho(cam, 0.0, pessoas, apagar, altura)
        _spr[k] = cam
    img.paste(_spr[k], (0, 0), _spr[k])


def _cidade_desenho(img, t, pessoas=True, apagar=0.0, altura=1.0):
    """Skyline genérico com janelas acesas, torres de antena e a avenida com gente olhando para cima."""
    d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(3)
    base = H * 0.80
    x = -20
    while x < W + 40:
        bw = rnd.randint(90, 190)
        bh = int(rnd.randint(int(H * 0.18), int(H * 0.52)) * altura)
        cor = (18 + rnd.randint(0, 10), 20 + rnd.randint(0, 10), 40 + rnd.randint(0, 16))
        d.rectangle((x, base - bh, x + bw, base), fill=cor)
        for wy in range(int(base - bh + 18), int(base - 14), 26):
            for wx in range(int(x + 12), int(x + bw - 14), 22):
                rr = random.Random(wx * 31 + wy)
                if rr.random() < 0.55 and rr.random() > apagar:
                    pisca = 0.8 + 0.2 * math.sin(t * 1.5 + wx)
                    d.rectangle((wx, wy, wx + 10, wy + 14), fill=(255, 214, 140, int(200 * pisca)))
        if rnd.random() < 0.12 and altura >= 1:           # torre de antena com luz vermelha
            ax = x + bw / 2
            d.line((ax, base - bh, ax, base - bh - 160), fill=(60, 60, 80), width=6)
            for k in range(1, 5):
                d.line((ax - 30 + k * 6, base - bh - k * 34, ax + 30 - k * 6, base - bh - k * 34), fill=(60, 60, 80), width=3)
            d.ellipse((ax - 8, base - bh - 172, ax + 8, base - bh - 156), fill=VERMELHO)
        x += bw + rnd.randint(4, 20)
    d.rectangle((0, base, W, H), fill=(14, 14, 24))       # a avenida
    for k in range(9):
        lx = k * W / 8
        d.line((lx, base, lx, base - 120), fill=(70, 70, 90), width=5)
        _brilho(img, lx, base - 124, 40, (255, 210, 130), 110)
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(-6, 7):                                # faixas da avenida
        d.line((W / 2 + k * 30, base + 10, W / 2 + k * 260, H), fill=(240, 240, 240, 40), width=4)
    if pessoas:
        rp = random.Random(9)
        for i in range(46):
            px = rp.random() * W
            py = base + 40 + rp.random() * (H - base - 50)
            s = 0.6 + (py - base) / (H - base) * 0.9
            hh = 70 * s
            d.ellipse((px - 9 * s, py - hh - 18 * s, px + 9 * s, py - hh), fill=(8, 8, 14))
            d.rounded_rectangle((px - 13 * s, py - hh, px + 13 * s, py), radius=int(8 * s), fill=(8, 8, 14))
            if rp.random() < 0.55:                        # celular erguido, tela acesa
                bx, by = px + 16 * s, py - hh - 30 * s
                d.line((px + 8 * s, py - hh + 10 * s, bx, by + 10 * s), fill=(8, 8, 14), width=max(2, int(6 * s)))
                d.rectangle((bx - 6 * s, by - 10 * s, bx + 6 * s, by + 10 * s), fill=(190, 220, 255, 230))


def q_ceu_cidade(img, c, t, dur):
    img.paste(_ceu_noite(t))
    r0, r1 = c.get("tam", [0.26, 0.34])
    R = int(H * (r0 + (r1 - r0) * _suave(t / max(0.1, dur))))
    cx, cy = W * c.get("x", 0.64), H * c.get("y", 0.30)
    astro = c.get("astro", "terra2")                     # "terra": a cidade do OUTRO lado olhando para nós
    _brilho(img, cx, cy, R * 1.25, ROXO if astro == "terra2" else CIANO, 90)
    _colar(img, _terra(astro, R), cx, cy)
    _cidade(img, t, c.get("pessoas", True), c.get("apagar", 0.0))


# ---------------------------------------------------------------- espaço
def q_duas_terras(img, c, t, dur):
    d0, d1 = c.get("dist", [3.2, 2.4])
    R = int(H * c.get("raio", 0.24))
    f = _suave(t / max(0.1, dur))
    dist = (d0 + (d1 - d0) * f) * R
    cx, cy = W / 2, H * 0.55
    ax, bx = cx - dist / 2, cx + dist / 2
    _brilho(img, bx, cy, R * 1.3, ROXO, 80)
    _brilho(img, ax, cy, R * 1.3, CIANO, 60)
    _colar(img, _terra("terra2", R), bx, cy - R * 0.08)
    _colar(img, _terra("terra", R), ax, cy + R * 0.08)
    if c.get("lua"):                                       # a nossa Lua sendo puxada para a outra Terra
        from .thumb_esfr import lua
        a = math.pi * 1.1 - f * 1.3
        rl = R * (1.7 + f * 0.6)
        lx, ly = ax + math.cos(a) * rl + f * R * 1.2, cy + math.sin(a) * rl * 0.5
        k = ("lua", int(R * 0.27))
        if k not in _spr:
            _spr[k] = lua(int(R * 0.27))
        _colar(img, _spr[k], lx, ly)
    if c.get("some"):                                      # os dois universos acabando: tudo escurece
        g = _suave((t - dur * 0.4) / max(0.1, dur * 0.5))
        cam = Image.new("RGBA", img.size, (0, 0, 0, int(250 * g)))
        img.paste(cam, (0, 0), cam)
    if c.get("faiscas") or dist < R * 2.15:
        mx, my = cx, cy
        p = 0.7 + 0.3 * math.sin(t * 9)
        _brilho(img, mx, my, R * 0.5 * p, (255, 140, 40), 200)
        _brilho(img, mx, my, R * 0.22, (255, 240, 210), 255, R * 0.08)
        d = ImageDraw.Draw(img)
        rnd = random.Random(int(t * 8))
        for k in range(8):
            a = rnd.uniform(0, 2 * math.pi)
            px, py = mx, my
            for _ in range(5):
                a += rnd.uniform(-0.6, 0.6)
                nx, ny = px + math.cos(a) * R * 0.08, py + math.sin(a) * R * 0.08
                d.line((px, py, nx, ny), fill=(255, 230, 160), width=4)
                px, py = nx, ny


def q_relogio(img, c, t, dur):
    de = _seg(c.get("de", "08:00:00"))
    agora = de - t * float(c.get("corre", 1.0))
    q_duas_terras(img, dict(c, dist=c.get("dist", [3.6, 3.3]), raio=0.17), t, dur)
    cam = Image.new("RGBA", img.size, (4, 8, 24, 150))
    img.paste(cam, (0, 0), cam)
    d = ImageDraw.Draw(img, "RGBA")
    pul = 1 + 0.03 * math.sin(t * math.pi * 2)
    d.rounded_rectangle((W / 2 - 560 * pul, H / 2 - 150 * pul, W / 2 + 560 * pul, H / 2 + 150 * pul), radius=40,
                        fill=(10, 14, 34, 235), outline=VERMELHO if agora < 600 else AMARELO, width=8)
    _texto(d, W / 2, H / 2, _hms(agora), 210, VERMELHO if agora < 600 else AMARELO)
    if c.get("legenda"):
        _texto(d, W / 2, H / 2 + 230, str(c["legenda"]).upper(), 52, BRANCO)


def q_timeline(img, c, t, dur):
    itens = c.get("itens") or []
    d = ImageDraw.Draw(img, "RGBA")
    y = H * 0.55
    x0, x1 = 160, W - 160
    d.line((x0, y, x1, y), fill=(255, 255, 255, 70), width=8)
    n = max(1, len(itens))
    prog = _suave(t / max(0.1, dur * 0.85))
    d.line((x0, y, x0 + (x1 - x0) * prog, y), fill=AMARELO, width=10)
    for i, (quando, txt) in enumerate(itens):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        aceso = prog >= (i + 0.5) / n - 0.02
        r = 22 if aceso else 12
        d.ellipse((x - r, y - r, x + r, y + r), fill=AMARELO if aceso else (110, 120, 150))
        if aceso:
            sob = (i % 2 == 0)
            _texto(d, x, y - 80 if sob else y + 80, str(quando).upper(), 44, AMARELO)
            linhas = _quebra(str(txt), 18)
            for k, ln in enumerate(linhas):
                _texto(d, x, (y - 140 - (len(linhas) - 1 - k) * 46) if sob else (y + 140 + k * 46), ln, 38, BRANCO)


def _quebra(txt, n):
    out, ln = [], ""
    for w in txt.split():
        if len(ln) + len(w) + 1 > n and ln:
            out.append(ln)
            ln = w
        else:
            ln = (ln + " " + w).strip()
    if ln:
        out.append(ln)
    return out


# ---------------------------------------------------------------- mapa do Brasil
BR116 = [(-3.73, -38.5), (-7.2, -39.3), (-12.27, -38.97), (-15.0, -40.5), (-18.85, -41.95), (-21.1, -42.6),
         (-22.9, -43.2), (-23.55, -46.63), (-25.43, -49.27), (-28.3, -50.0), (-30.03, -51.2), (-32.56, -53.37)]
LAT0, LAT1, LON0, LON1 = 6.5, -34.5, -75.0, -33.0


def _mapa_br():
    if "mapa_br" not in _spr:
        from .globo import _mapa, tem_mapa
        hh, ww = int(H * 0.9), int(H * 0.9 * (LON1 - LON0) / (LAT0 - LAT1))
        if tem_mapa():
            m = _mapa()
            ys = ((90 - np.linspace(LAT0, LAT1, hh)) / 180 * 1023).astype(int).clip(0, 1023)
            xs = ((np.linspace(LON0, LON1, ww) + 180) / 360 * 2047).astype(int).clip(0, 2047)
            terra = m[ys][:, xs] > 0.5
        else:
            terra = np.zeros((hh, ww), bool)
        a = np.zeros((hh, ww, 4), np.uint8)
        a[terra] = (46, 120, 74, 255)
        a[~terra] = (10, 40, 92, 255)
        im = Image.fromarray(a, "RGBA")
        borda = im.filter(ImageFilter.FIND_EDGES)
        _spr["mapa_br"] = (im, ww, hh)
    return _spr["mapa_br"]


def q_mapa_brasil(img, c, t, dur):
    im, ww, hh = _mapa_br()
    x0, y0 = (W - ww) / 2, (H - hh) / 2 + 20
    img.paste(im.convert("RGB"), (int(x0), int(y0)))
    d = ImageDraw.Draw(img, "RGBA")

    def xy(lat, lon):
        return x0 + (lon - LON0) / (LON1 - LON0) * ww, y0 + (LAT0 - lat) / (LAT0 - LAT1) * hh
    if c.get("br116"):
        pts = [xy(a, b) for a, b in BR116]
        f = _suave(t / max(0.1, dur * 0.5))
        n = max(2, int(len(pts) * f))
        d.line(pts[:n], fill=VERMELHO + (230,), width=10, joint="curve")
        for k in range(60):                               # carros parados (pontinhos) ao longo da estrada
            i = k % (len(pts) - 1)
            if i + 1 >= n:
                continue
            u = (k * 0.37) % 1
            px = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u
            py = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u
            d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=(255, 230, 120) if k % 2 else (255, 80, 80))
        a, b = pts[-1]
        _texto(d, pts[6][0] + 150, pts[6][1] - 40, "BR-116", 44, VERMELHO)
    for i, (nome, lat, lon) in enumerate(c.get("pinos") or []):
        f = _suave((t - i * 0.6) / 0.4)
        if f <= 0:
            continue
        x, y = xy(lat, lon)
        p = 1 + 0.15 * math.sin(t * 5 + i)
        rr = 18 * f * p
        d.ellipse((x - rr * 2.2, y - rr * 2.2, x + rr * 2.2, y + rr * 2.2), outline=AMARELO + (120,), width=4)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=AMARELO)
        _texto(d, x + (170 if lon < -40 else -150), y, nome.upper(), 40, BRANCO)


# ---------------------------------------------------------------- cartões e ícones
def _icone(d, img, nome, cx, cy, s, t):
    if nome == "arvore":                                   # muitos mundos: um tronco que se divide em ramos
        def ramo(x, y, ang, comp, prof):
            if prof == 0:
                d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=AMARELO)
                return
            nx, ny = x + math.cos(ang) * comp, y - math.sin(ang) * comp
            d.line((x, y, nx, ny), fill=CIANO, width=max(3, prof * 3))
            ramo(nx, ny, ang + 0.45, comp * 0.68, prof - 1)
            ramo(nx, ny, ang - 0.45, comp * 0.68, prof - 1)
        ramo(cx, cy + s * 0.9, math.pi / 2, s * 0.6, 4)
    elif nome == "folhas":                                 # branas: membranas paralelas
        for k in range(3):
            off = (k - 1) * s * 0.45
            ond = math.sin(t * 2 + k) * 10
            pts = [(cx - s + off * 0.4, cy - s * 0.5 + off + ond), (cx + s * 0.6 + off * 0.4, cy - s * 0.7 + off),
                   (cx + s + off * 0.4, cy + s * 0.1 + off - ond), (cx - s * 0.6 + off * 0.4, cy + s * 0.3 + off)]
            d.polygon(pts, fill=(86, 214, 255, 90 if k != 1 else 170), outline=CIANO)
    elif nome == "bolhas":                                 # inflação eterna: bolhas nascendo
        rnd = random.Random(4)
        for k in range(9):
            r = s * (0.15 + rnd.random() * 0.35) * (1 + 0.08 * math.sin(t * 2 + k))
            x, y = cx + rnd.uniform(-s, s) * 0.8, cy + rnd.uniform(-s, s) * 0.8
            d.ellipse((x - r, y - r, x + r, y + r), outline=CIANO, width=5, fill=(86, 214, 255, 40))
    elif nome == "livro":                                  # quadrinho genérico: páginas com quadros
        d.rounded_rectangle((cx - s * 0.8, cy - s, cx + s * 0.8, cy + s), radius=12, fill=(245, 240, 225))
        for i in range(2):
            for j in range(3):
                d.rectangle((cx - s * 0.7 + i * s * 0.72, cy - s * 0.9 + j * s * 0.62, cx - s * 0.06 + i * s * 0.72,
                             cy - s * 0.36 + j * s * 0.62), outline=(30, 30, 40), width=4)
    elif nome == "atomo":
        for k in range(3):
            a = k * math.pi / 3 + t * 0.6
            cam = Image.new("RGBA", (int(s * 2.4), int(s * 2.4)), (0, 0, 0, 0))
            ImageDraw.Draw(cam).ellipse((s * 0.1, s * 0.75, s * 2.3, s * 1.65), outline=CIANO + (255,), width=6)
            cam = cam.rotate(math.degrees(a), resample=Image.BICUBIC)
            img.paste(cam, (int(cx - s * 1.2), int(cy - s * 1.2)), cam)
        d.ellipse((cx - s * 0.18, cy - s * 0.18, cx + s * 0.18, cy + s * 0.18), fill=AMARELO)
    elif nome == "claquete":
        d.rectangle((cx - s, cy - s * 0.3, cx + s, cy + s * 0.9), fill=(30, 30, 36), outline=BRANCO, width=5)
        abre = 0.25 + 0.2 * math.sin(t * 4)
        topo = [(cx - s, cy - s * 0.35), (cx + s, cy - s * 0.35 - s * abre), (cx + s, cy - s * 0.65 - s * abre),
                (cx - s, cy - s * 0.65)]
        d.polygon(topo, fill=(245, 245, 245))
        for k in range(4):
            u = k / 4
            d.line((cx - s + u * 2 * s, cy - s * 0.35 - s * abre * u, cx - s + (u + 0.12) * 2 * s,
                    cy - s * 0.65 - s * abre * (u + 0.12)), fill=(30, 30, 36), width=10)
    elif nome == "lua_terra":
        _colar(img, _terra("terra", int(s * 0.7)), cx - s * 0.35, cy)
        from .thumb_esfr import lua
        _colar(img, lua(int(s * 0.19)), cx + s * 0.75, cy - s * 0.3)
    elif nome == "mar":
        for k in range(4):
            y = cy - s * 0.5 + k * s * 0.35
            pts = [(cx - s + i * s / 10, y + math.sin(i * 0.9 + t * 3 + k) * 12) for i in range(21)]
            d.line(pts, fill=CIANO, width=8)
    elif nome == "rachadura":
        rnd = random.Random(2)
        x, y = cx - s, cy
        for _ in range(9):
            nx, ny = x + s * 0.22, y + rnd.uniform(-s, s) * 0.35
            d.line((x, y, nx, ny), fill=(255, 140, 60), width=10)
            x, y = nx, ny
    elif nome == "satelite":
        a = t * 0.8
        x, y = cx + math.cos(a) * s * 0.3, cy + math.sin(a) * s * 0.3
        d.rectangle((x - s * 0.18, y - s * 0.14, x + s * 0.18, y + s * 0.14), fill=(220, 220, 230))
        d.rectangle((x - s * 0.9, y - s * 0.1, x - s * 0.24, y + s * 0.1), fill=(60, 110, 200))
        d.rectangle((x + s * 0.24, y - s * 0.1, x + s * 0.9, y + s * 0.1), fill=(60, 110, 200))


def q_cartoes(img, c, t, dur):
    itens = c.get("itens") or []
    n = max(1, len(itens))
    d = ImageDraw.Draw(img, "RGBA")
    larg = 520
    esp = (W - n * larg) / (n + 1)
    for i, it in enumerate(itens):
        ic, tit, linha = (list(it) + ["", ""])[:3]
        ent = _suave((t - i * dur / (n + 0.6)) / 0.5)
        if ent <= 0:
            continue
        x = esp + i * (larg + esp)
        y = H * 0.2 + (1 - ent) * 120
        d.rounded_rectangle((x, y, x + larg, y + 640), radius=36, fill=(12, 26, 62, int(235 * ent)),
                            outline=AMARELO + (int(255 * ent),), width=5)
        _icone(d, img, ic, x + larg / 2, y + 230, 150, t)
        d = ImageDraw.Draw(img, "RGBA")
        _texto(d, x + larg / 2, y + 470, str(tit).upper(), 46, AMARELO)
        for k, ln in enumerate(_quebra(str(linha), 22)):
            _texto(d, x + larg / 2, y + 540 + k * 44, ln, 34, BRANCO)


def q_radiacao(img, c, t, dur):
    if "cmb" not in _spr:
        from .globo import _ruido
        ww, hh = 1500, 750
        n = _ruido(ww, hh, 22, 11)
        n = (n - n.min()) / (n.max() - n.min())
        a = np.zeros((hh, ww, 3), np.float32)
        a[..., 0] = 40 + 215 * np.clip(n * 1.6 - 0.4, 0, 1)
        a[..., 1] = 60 + 140 * np.clip(1 - abs(n - 0.5) * 2.2, 0, 1)
        a[..., 2] = 60 + 195 * np.clip(1 - n * 1.6, 0, 1)
        yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        dentro = ((xx - ww / 2) / (ww / 2)) ** 2 + ((yy - hh / 2) / (hh / 2)) ** 2 <= 1
        alfa = np.where(dentro, 255, 0).astype(np.uint8)
        _spr["cmb"] = Image.fromarray(np.dstack([a.clip(0, 255).astype(np.uint8), alfa]), "RGBA")
    m = _spr["cmb"]
    _colar(img, m, W / 2, H * 0.5)
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy, r = W / 2 + 300, H * 0.42, 110 * (1 + 0.05 * math.sin(t * 4))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=AMARELO, width=8)
    f = _suave((t - dur * 0.45) / 0.4) if c.get("x", True) else 0
    if f > 0:
        k = 80 * f
        d.line((cx - k, cy - k, cx + k, cy + k), fill=VERMELHO, width=16)
        d.line((cx - k, cy + k, cx + k, cy - k), fill=VERMELHO, width=16)
        _texto(d, W / 2, H * 0.92, str(c.get("texto", "procurado, não encontrado")).upper(), 52, BRANCO)


def q_numero(img, c, t, dur):
    d = ImageDraw.Draw(img, "RGBA")
    f = _suave(t / 0.5)
    tem_icone = bool(c.get("icone"))
    cx = W * (0.36 if tem_icone else 0.5)
    _texto(d, cx, H * 0.45, str(c.get("valor", "")), int(260 * (0.7 + 0.3 * f)), AMARELO)
    if c.get("legenda"):
        larg = d.textlength(str(c["legenda"]), font=_f(46)) + 80
        d.rounded_rectangle((cx - larg / 2, H * 0.62, cx + larg / 2, H * 0.62 + 80), radius=40, fill=VERMELHO)
        _texto(d, cx, H * 0.62 + 40, str(c["legenda"]), 46, BRANCO, sombra=False)
    if tem_icone:
        _icone(d, img, c["icone"], W * 0.74, H * 0.5, 260, t)


# ---------------------------------------------------------------- efeitos físicos
def q_mares(img, c, t, dur):
    a = np.zeros((H, W, 3), np.uint8)
    g = np.linspace(0, 1, H)[:, None]
    a[..., 0] = (30 + 40 * g).astype(np.uint8)
    a[..., 1] = (40 + 60 * g).astype(np.uint8)
    a[..., 2] = (90 + 80 * g).astype(np.uint8)
    img.paste(Image.fromarray(a))
    d = ImageDraw.Draw(img, "RGBA")
    R = int(H * 0.16)
    _colar(img, _terra("terra2", R), W * 0.78, H * 0.2)   # a outra Terra no céu puxando a água
    d = ImageDraw.Draw(img, "RGBA")
    areia = [(0, H * 0.55), (W, H * 0.92), (W, H), (0, H)]
    f = _suave(t / max(0.1, dur * 0.8))
    nivel = H * (0.62 + 0.22 * f)                         # a água recua: a linha do mar desce na praia inclinada
    d.polygon(areia, fill=(214, 186, 132))
    mar = [(0, H * 0.55), (0, nivel - H * 0.25), (W, nivel + H * 0.05), (W, H * 0.92)]
    d.polygon([(0, H * 0.45 + f * H * 0.25), (W * 0.35, H * 0.45 + f * H * 0.25), (W, H * 0.6 + f * H * 0.28),
               (W, H), (W * 0.99, H)], fill=(30, 110, 190, 230))
    for k in range(5):
        y = H * 0.48 + f * H * 0.25 + k * 30
        pts = [(i * W / 20, y + math.sin(i * 0.8 + t * 3 + k) * 8 + i * (H * 0.0075)) for i in range(21)]
        d.line(pts, fill=(200, 230, 255, 120), width=4)
    rp = random.Random(5)
    for i in range(14):                                   # gente na areia filmando
        px = W * (0.1 + rp.random() * 0.5)
        py = H * (0.72 + rp.random() * 0.2)
        d.ellipse((px - 7, py - 52, px + 7, py - 38), fill=(30, 26, 30))
        d.rounded_rectangle((px - 10, py - 38, px + 10, py), radius=6, fill=(30, 26, 30))
        d.rectangle((px + 10, py - 60, px + 20, py - 44), fill=(200, 230, 255))
    if c.get("texto"):
        _texto(d, W / 2, H * 0.17, str(c["texto"]).upper(), 64, AMARELO)


def q_satelites(img, c, t, dur):
    R = int(H * 0.22)
    cx, cy = W * 0.42, H * 0.52
    _colar(img, _terra("terra", R), cx, cy)
    d = ImageDraw.Draw(img, "RGBA")
    f = _suave((t - dur * 0.25) / max(0.1, dur * 0.6))
    for k in range(6):
        rx, ry = R * (1.5 + k * 0.22), R * (0.55 + k * 0.1)
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(120, 160, 220, 90), width=2)
        a = t * (0.5 + k * 0.1) + k
        x = cx + math.cos(a) * rx + f * (k - 2) * 160
        y = cy + math.sin(a) * ry + f * (k % 3 - 1) * 120
        d.rectangle((x - 12, y - 9, x + 12, y + 9), fill=(225, 225, 235))
        d.rectangle((x - 46, y - 6, x - 14, y + 6), fill=(60, 110, 200))
        d.rectangle((x + 14, y - 6, x + 46, y + 6), fill=(60, 110, 200))
    g = _suave((t - dur * 0.55) / 0.4)
    if g > 0:
        x0, y0 = W * 0.70, H * 0.36
        d.rounded_rectangle((x0, y0, x0 + 440, y0 + 300), radius=30, fill=(14, 22, 50, int(240 * g)), outline=VERMELHO, width=6)
        _texto(d, x0 + 220, y0 + 100, "GPS", 90, BRANCO)
        _texto(d, x0 + 220, y0 + 210, "SEM SINAL", 58, VERMELHO if int(t * 3) % 2 else BRANCO)


def q_telescopio(img, c, t, dur):
    img.paste((0, 0, 0), (0, 0, W, H))
    vis = Image.new("RGB", (W, H), (2, 4, 10))
    R = int(H * 0.9)
    sp = _terra("terra2", R)
    vis.paste(sp, (int(W * 0.5 - sp.width / 2 + 200), int(H * 0.5 - sp.height / 2 + 260)), sp)
    dv = ImageDraw.Draw(vis, "RGBA")
    cam = Image.new("RGBA", (W, H), (0, 0, 10, 150))      # lado noturno: escurece e põe as luzes de uma cidade
    vis.paste(cam, (0, 0), cam)
    dv = ImageDraw.Draw(vis, "RGBA")
    rnd = random.Random(7)
    onda = _suave(t / max(0.1, dur * 0.85))
    for i in range(520):
        ang = rnd.uniform(0, 2 * math.pi)
        rr = abs(rnd.gauss(0, 1)) * 170
        x, y = W * 0.5 + math.cos(ang) * rr * 1.5, H * 0.5 + math.sin(ang) * rr
        apaga = c.get("apaga", True) and (rr / 340 + rnd.random() * 0.15) < onda * 1.2
        if apaga:
            continue
        b = 0.75 + 0.25 * math.sin(t * 7 + i)
        s = 3 + rnd.random() * 4
        dv.ellipse((x - s * 2.2, y - s * 2.2, x + s * 2.2, y + s * 2.2), fill=(255, 170, 80, 60))
        dv.ellipse((x - s, y - s, x + s, y + s), fill=(255, int(220 * b), int(140 * b)))
    vis = vis.filter(ImageFilter.GaussianBlur(1.2))
    tremor = (math.sin(t * 13) * 4, math.cos(t * 11) * 4)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse((W / 2 - 470, H / 2 - 470, W / 2 + 470, H / 2 + 470), fill=255)
    img.paste(vis.transform((W, H), Image.AFFINE, (1, 0, tremor[0], 0, 1, tremor[1])), (0, 0), mask)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((W / 2 - 470, H / 2 - 470, W / 2 + 470, H / 2 + 470), outline=(70, 70, 80), width=14)
    d.line((W / 2 - 470, H / 2, W / 2 + 470, H / 2), fill=(255, 255, 255, 60), width=2)
    d.line((W / 2, H / 2 - 470, W / 2, H / 2 + 470), fill=(255, 255, 255, 60), width=2)


# ---------------------------------------------------------------- o dilema
def q_balanca(img, c, t, dur):
    a0, a1 = c.get("inclina", [0, 0])
    ang = math.radians(a0 + (a1 - a0) * _suave(t / max(0.1, dur)) + math.sin(t * 1.4) * 1.5)
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy, L = W / 2, H * 0.34, 560
    d.polygon([(cx - 70, H * 0.9), (cx + 70, H * 0.9), (cx + 14, cy), (cx - 14, cy)], fill=(190, 160, 90))
    d.rectangle((cx - 220, H * 0.9, cx + 220, H * 0.94), fill=(190, 160, 90))
    ex, ey = math.cos(ang) * L, math.sin(ang) * L
    d.line((cx - ex, cy - ey, cx + ex, cy + ey), fill=(220, 190, 110), width=16)
    d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=AMARELO)
    for lado, nome in ((-1, "terra"), (1, "terra2")):
        px, py = cx + lado * ex, cy + lado * ey
        d.line((px, py, px - 130, py + 260), fill=(200, 200, 210), width=4)
        d.line((px, py, px + 130, py + 260), fill=(200, 200, 210), width=4)
        d.chord((px - 190, py + 200, px + 190, py + 320), 0, 180, fill=(200, 170, 100))
        _colar(img, _terra(nome, 120), px, py + 150)
        d = ImageDraw.Draw(img, "RGBA")


def q_botao(img, c, t, dur):
    de = _seg(c.get("de", "00:07:00"))
    agora = de - t
    d = ImageDraw.Draw(img, "RGBA")
    p = 0.5 + 0.5 * math.sin(t * 5)
    _brilho(img, W / 2, H * 0.6, 420, (255, 40, 40), int(80 + 80 * p))
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W / 2, H * 0.62
    d.rounded_rectangle((cx - 380, cy + 40, cx + 380, cy + 200), radius=40, fill=(60, 62, 72), outline=(20, 20, 26), width=8)
    d.ellipse((cx - 280, cy - 120, cx + 280, cy + 110), fill=(150, 15, 20), outline=(20, 10, 12), width=8)
    d.ellipse((cx - 280, cy - 190, cx + 280, cy + 40), fill=(235, 40, 40), outline=(20, 10, 12), width=8)
    d.ellipse((cx - 170, cy - 160, cx - 30, cy - 100), fill=(255, 150, 150))
    _texto(d, W / 2, H * 0.24, _hms(agora), 140, VERMELHO)


def q_mesa(img, c, t, dur):
    _brilho(img, W / 2, H / 2, 520, (255, 230, 170), 70)
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy, R = W / 2, H / 2, 300
    rot = t * 0.08
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(70, 46, 30), outline=(40, 26, 16), width=12)
    d.ellipse((cx - R * 0.85, cy - R * 0.85, cx + R * 0.85, cy + R * 0.85), outline=(96, 66, 44), width=4)
    for k in range(8):
        a = rot + k * math.pi / 4
        x, y = cx + math.cos(a) * (R + 90), cy + math.sin(a) * (R + 90)
        d.rounded_rectangle((x - 54, y - 54, x + 54, y + 54), radius=18, fill=(30, 30, 40), outline=(60, 60, 76), width=5)
    _texto(d, cx, cy, "?", 140, (255, 255, 255, 60), sombra=False)
    if c.get("racha"):                                     # o grupo racha: uma rachadura atravessa a mesa
        g = _suave(t / max(0.1, dur * 0.6))
        rnd = random.Random(8)
        pts = [(cx - R, cy - 40)]
        for k in range(1, 11):
            pts.append((cx - R + k * R * 0.2, cy - 40 + rnd.uniform(-50, 50)))
        n = max(2, int(len(pts) * g))
        d.line(pts[:n], fill=(10, 6, 4), width=14)
        d.line(pts[:n], fill=(255, 200, 120, 120), width=3)


def q_retrato(img, c, t, dur):
    img.paste((40, 30, 26), (0, 0, W, H))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(0, W, 90):
        d.line((k, 0, k, H), fill=(50, 38, 32), width=40)
    _brilho(img, W / 2, H * 0.45, 500, (255, 220, 160), 60)
    d = ImageDraw.Draw(img, "RGBA")
    x0, y0, x1, y1 = W / 2 - 360, H * 0.12, W / 2 + 360, H * 0.86
    d.rectangle((x0 - 40, y0 - 40, x1 + 40, y1 + 40), fill=(120, 86, 40))
    d.rectangle((x0, y0, x1, y1), fill=(196, 170, 128))
    for (px, alt, larg) in ((-150, 330, 70), (150, 300, 64), (0, 190, 50)):   # silhuetas sem rosto: homem, mulher, criança
        bx = W / 2 + px
        base = y1 - 20
        d.ellipse((bx - larg * 0.55, base - alt - larg * 0.5, bx + larg * 0.55, base - alt + larg * 0.6), fill=(90, 70, 50))
        d.rounded_rectangle((bx - larg, base - alt + larg * 0.6, bx + larg, base), radius=30, fill=(90, 70, 50))
    for i in range(40):                                   # poeira no ar
        r = random.Random(i)
        x = (r.random() * W + t * 12 * r.random()) % W
        y = (r.random() * H - t * 8) % H
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 230, 190, 120))


def q_desvio(img, c, t, dur):
    d = ImageDraw.Draw(img, "RGBA")
    y = H * 0.55
    f = _suave(t / max(0.1, dur * 0.6))
    xb = W * 0.45
    d.line((120, y, 120 + (W - 240) * f, y), fill=(200, 210, 230), width=10)
    g = _suave((t - dur * 0.35) / max(0.1, dur * 0.4))
    if g > 0:
        pts = [(xb, y)] + [(xb + k * 60, y - (k * 60) ** 1.25 * 0.35) for k in range(1, int(16 * g) + 1)]
        if len(pts) > 1:
            p = 0.6 + 0.4 * math.sin(t * 6)
            for w_, a in ((40, 60), (22, 140), (10, 255)):
                d.line(pts, fill=AMARELO + (int(a * p),), width=w_, joint="curve")
    d.ellipse((xb - 22, y - 22, xb + 22, y + 22), fill=VERMELHO)
    rot = c.get("rotulos") or []
    if rot:
        _texto(d, xb, y + 80, str(rot[0]).upper(), 44, BRANCO)
    if len(rot) > 1 and g > 0.6:
        _texto(d, W * 0.74, H * 0.22, str(rot[1]).upper(), 50, AMARELO)


def q_colcha(img, c, t, dur):
    if "colcha" not in _spr:
        R = 330
        S = R * 2 + 20
        rnd = random.Random(6)
        sem = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(26)]
        cores = [(70, 140, 80), (200, 160, 90), (170, 70, 50), (90, 120, 200), (230, 230, 240), (120, 90, 160),
                 (60, 170, 160), (210, 110, 60), (110, 110, 120), (240, 200, 80)]
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
        X, Y = (xx - S / 2) / R, (yy - S / 2) / R
        r2 = X ** 2 + Y ** 2
        Z = np.sqrt(np.clip(1 - r2, 0, 1))
        dist = np.stack([(X - a) ** 2 + (Y - b) ** 2 for a, b in sem])
        idx = dist.argmin(0)
        srt = np.sort(dist, 0)
        borda = (srt[1] - srt[0]) < 0.006
        cor = np.array(cores, np.float32)[idx % len(cores)]
        luz = np.clip(-X * 0.5 - Y * 0.4 + Z * 0.75, 0.1, 1)[..., None]
        cor = cor * (0.25 + 0.95 * luz)
        cor[borda] = (250, 230, 180)
        alfa = np.where(r2 <= 1, 255, 0).astype(np.uint8)
        _spr["colcha"] = Image.fromarray(np.dstack([cor.clip(0, 255).astype(np.uint8), alfa]), "RGBA")
    sp = _spr["colcha"].rotate(t * 3, resample=Image.BICUBIC)
    _brilho(img, W / 2, H * 0.6, 420, (255, 200, 120), 60)
    _colar(img, sp, W / 2, H * 0.62)
    d = ImageDraw.Draw(img, "RGBA")
    tx, ty = W / 2, H * 0.62 - 345
    d.rectangle((tx - 70, ty - 150, tx + 70, ty), fill=(30, 40, 36))       # trono vazio, só silhueta
    d.rectangle((tx - 100, ty - 60, tx + 100, ty), fill=(30, 40, 36))
    d.polygon([(tx - 70, ty - 150), (tx, ty - 210), (tx + 70, ty - 150)], fill=(30, 40, 36))
    _brilho(img, tx, ty - 120, 140, (120, 255, 160), 50)


def q_selo(img, c, t, dur):
    d = ImageDraw.Draw(img, "RGBA")
    f = _suave(t / 0.5)
    s = 1.3 - 0.3 * f
    larg, alt = 900 * s, 220 * s
    d.rounded_rectangle((W / 2 - larg / 2, H * 0.3 - alt / 2, W / 2 + larg / 2, H * 0.3 + alt / 2), radius=40,
                        fill=(20, 130, 80, int(240 * f)), outline=BRANCO, width=8)
    _texto(d, W / 2, H * 0.3, "SEM SPOILERS", int(110 * s), BRANCO)
    for i, (ic, nome) in enumerate((("livro", "QUADRINHOS"), ("atomo", "CIÊNCIA"), ("claquete", "MATERIAL OFICIAL"))):
        g = _suave((t - 0.6 - i * 0.5) / 0.4)
        if g <= 0:
            continue
        x = W * (0.25 + i * 0.25)
        _icone(d, img, ic, x, H * 0.66, 110 * g, t)
        d = ImageDraw.Draw(img, "RGBA")
        _texto(d, x, H * 0.88, nome, 40, AMARELO)


def q_calendario(img, c, t, dur):
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W / 2, H * 0.52
    d.rounded_rectangle((cx - 330, cy - 380, cx + 330, cy + 380), radius=40, fill=(245, 245, 248))
    d.rounded_rectangle((cx - 330, cy - 380, cx + 330, cy - 200), radius=40, fill=VERMELHO)
    d.rectangle((cx - 330, cy - 240, cx + 330, cy - 200), fill=VERMELHO)
    _texto(d, cx, cy - 290, str(c.get("mes", "DEZ")), 110, BRANCO, sombra=False)
    _texto(d, cx, cy + 80, str(c.get("dia", "17")), 330, (30, 30, 40), sombra=False)
    f = _suave((t - 0.4) / 0.9)
    if f > 0:
        d.arc((cx - 260, cy - 150, cx + 260, cy + 300), -90, -90 + 360 * f, fill=VERMELHO, width=22)


def q_dividida(img, c, t, dur):
    R = int(H * 0.3)
    _colar(img, _terra("terra", R), W * 0.27, H * 0.55)
    _colar(img, _terra("terra2", R), W * 0.73, H * 0.55)
    d = ImageDraw.Draw(img, "RGBA")
    d.line((W / 2, 0, W / 2, H), fill=(255, 255, 255, 160), width=6)
    _texto(d, W * 0.27, H * 0.2, "A NOSSA", 62, CIANO)
    _texto(d, W * 0.73, H * 0.2, "A OUTRA", 62, ROXO)


def q_celular(img, c, t, dur):
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W / 2, H * 0.54
    d.rounded_rectangle((cx - 300, cy - 440, cx + 300, cy + 440), radius=60, fill=(20, 20, 26), outline=(90, 90, 110), width=8)
    d.rounded_rectangle((cx - 270, cy - 405, cx + 270, cy + 410), radius=40, fill=(30, 40, 70))
    itens = c.get("itens") or []
    for i, txt in enumerate(itens):
        g = _suave((t - i * dur / (len(itens) + 0.5)) / 0.35)
        if g <= 0:
            continue
        y = cy - 380 + i * 160 + (1 - g) * -60
        d.rounded_rectangle((cx - 250, y, cx + 250, y + 140), radius=24, fill=(245, 245, 250, int(240 * g)))
        d.ellipse((cx - 230, y + 40, cx - 170, y + 100), fill=VERMELHO if i % 2 else CIANO)
        for k, ln in enumerate(_quebra(str(txt), 20)[:2]):
            d.text((cx - 150, y + 26 + k * 44), ln, font=_f(34), fill=(30, 30, 40, int(255 * g)))


def q_pergunta(img, c, t, dur):
    R = int(H * 0.22)
    bal = math.sin(t * 1.2) * 10
    _colar(img, _terra("terra", R), W * 0.2, H * 0.55 + bal)
    _colar(img, _terra("terra2", R), W * 0.8, H * 0.55 - bal)
    d = ImageDraw.Draw(img, "RGBA")
    f = _suave(t / 0.5)
    _texto(d, W / 2, H * 0.5, str(c.get("texto", "SIM ou NÃO?")), int(150 * (0.8 + 0.2 * f)), AMARELO)


def q_multiverso(img, c, t, dur):
    """Várias Terras, cada uma com as cores de um universo (sem logo nem personagem), se chocando;
    "surpresa": true faz a Terra de teia (terra_teia) chegar no meio da cena; "galhos": true põe os galhos verdes do tempo se enroscando entre elas."""
    lista = c.get("terras") or [["terra_mutante", 0.15, 0.34, 0.14], ["terra_616", 0.50, 0.28, 0.15],
                                 ["terra_quarteto", 0.85, 0.32, 0.14], ["terra", 0.33, 0.70, 0.19], ["terra2", 0.67, 0.70, 0.17]]
    if c.get("rotulos_terras", False):
        nomes = {"terra": "A NOSSA", "terra_616": "A DOS VINGADORES"}
    else:
        nomes = {}
    img2 = img.convert("RGBA")
    for i, (nome, x, y, r) in enumerate(lista):
        R = int(H * r)
        bx = W * x + math.sin(t * 0.7 + i * 1.7) * 18
        by = H * y + math.cos(t * 0.6 + i) * 14
        cor = {"terra_mutante": (250, 205, 40), "terra_quarteto": (200, 225, 255), "terra2": ROXO,
               "terra_teia": (245, 245, 255), "terra_616": (255, 120, 60)}.get(nome, CIANO)
        if nome == "terra_teia" and c.get("surpresa"):      # a Terra-surpresa chega de cima no meio da cena
            g = _suave((t - dur * 0.35) / max(0.1, dur * 0.4))
            if g <= 0:
                continue
            by = -R * 1.5 + (by + R * 1.5) * g
        _brilho(img2, bx, by, R * 1.25, cor, 70)
        sp = _terra(nome, R)
        img2.alpha_composite(sp, (int(bx - sp.width / 2), int(by - sp.height / 2)))
        if nome in nomes and R > H * 0.1:                  # deixa claro: a nossa Terra NÃO é a dos Vingadores
            dd = ImageDraw.Draw(img2)
            _texto(dd, bx, by + R + 34, nomes[nome], 30, CIANO if nome == "terra" else (255, 150, 90))
    if c.get("galhos"):
        from .astros_falam import galhos
        galhos(img2, t, dur)
    img.paste(img2.convert("RGB"))


QUADROS = {
    "multiverso": q_multiverso,
    "ceu_cidade": q_ceu_cidade, "duas_terras": q_duas_terras, "relogio": q_relogio, "timeline": q_timeline,
    "mapa_brasil": q_mapa_brasil, "cartoes": q_cartoes, "radiacao": q_radiacao, "numero": q_numero, "mares": q_mares,
    "satelites": q_satelites, "telescopio": q_telescopio, "balanca": q_balanca, "botao": q_botao, "mesa": q_mesa,
    "retrato": q_retrato, "desvio": q_desvio, "colcha": q_colcha, "selo": q_selo, "calendario": q_calendario,
    "dividida": q_dividida, "celular": q_celular, "pergunta": q_pergunta,
}
SEM_ESTRELAS = {"ceu_cidade", "mares", "telescopio", "retrato"}


def quadro(c: dict, t: float, dur: float, n: int) -> Image.Image:
    tipo = c.get("quadro", "duas_terras")
    img = Image.new("RGB", (W, H), FUNDO) if tipo in SEM_ESTRELAS else _fundo_espaco(t)
    QUADROS[tipo](img, c, t, dur)
    cam = c.get("camera") or {}
    z0, z1 = cam.get("zoom", [1.0, 1.06])
    f = _suave(t / max(0.1, dur))
    z = z0 + (z1 - z0) * f
    (px0, py0), (px1, py1) = cam.get("pan", [[0.5, 0.5], [0.5, 0.5]])
    px, py = px0 + (px1 - px0) * f, py0 + (py1 - py0) * f
    if c.get("tremor"):                                    # chão tremendo
        z = max(z, 1.05)
        px += math.sin(t * 37) * 0.006
        py += math.cos(t * 29) * 0.008
    cw, ch = W / z, H / z
    x0 = min(max(0.0, px * W - cw / 2), W - cw)
    y0 = min(max(0.0, py * H - ch / 2), H - ch)
    img = img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    if c.get("teoria"):                                   # selo de especulação no canto enquanto a teoria é contada
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle((60, 130, 330, 200), radius=20, fill=(200, 60, 60, 230))
        d.text((92, 136), "TEORIA", font=_f(46), fill=BRANCO)
    longo._hud(img, c, t)
    a = np.asarray(img).astype(np.float32)
    if c.get("_fade"):
        borda = min(t, dur - t)
        if borda < 0.25:
            a *= max(0.0, borda) / 0.25
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def thumb(r: dict, destino: Path) -> Path:
    """Thumb 16:9 de estreia: a Latvéria (Terra do Destino) gigante sobre a cidade, raios verdes de magia atingindo
    os prédios, céu pegando fogo; texto no padrão do canal e selo vermelho com o gancho do filme."""
    img = Image.new("RGB", (W, H), FUNDO)
    img.paste(_ceu_noite(1.0))
    rgba = img.convert("RGBA")
    fogo = Image.new("RGBA", (W, H), (0, 0, 0, 0))            # horizonte vermelho de incêndio
    df = ImageDraw.Draw(fogo)
    for k in range(40):
        y = H * 0.45 + k * H * 0.0125
        df.rectangle((0, y, W, y + H * 0.0125), fill=(230, 70, 30, int(4 + k * 4.2)))
    rgba.alpha_composite(fogo)
    R = int(H * 0.40)                                        # sem rostos: a Latvéria baixa, colada na cidade
    cx, cy = W * 0.70, H * 0.65
    _brilho(rgba, cx, cy, R * 1.3, (110, 255, 140), 120)
    _colar(rgba, _terra("terra2", R), cx, cy)
    # trono de pedra genérico (gótico) no topo da Latvéria, com brilho verde
    th = H * 0.22
    tx0, tb = cx, cy - R + R * 0.04
    tr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dt = ImageDraw.Draw(tr)
    pedra, aresta = (38, 34, 48, 255), (90, 255, 130, 255)
    enc = [(tx0 - th * 0.22, tb - th * 0.42), (tx0 - th * 0.22, tb - th * 0.86), (tx0 - th * 0.15, tb - th * 0.80),
           (tx0 - th * 0.10, tb - th * 1.02), (tx0 - th * 0.05, tb - th * 0.88), (tx0, tb - th * 1.12),
           (tx0 + th * 0.05, tb - th * 0.88), (tx0 + th * 0.10, tb - th * 1.02), (tx0 + th * 0.15, tb - th * 0.80),
           (tx0 + th * 0.22, tb - th * 0.86), (tx0 + th * 0.22, tb - th * 0.42)]
    for poly in (enc,
                 [(tx0 - th * 0.30, tb - th * 0.42), (tx0 + th * 0.30, tb - th * 0.42), (tx0 + th * 0.27, tb - th * 0.30),
                  (tx0 - th * 0.27, tb - th * 0.30)],
                 [(tx0 - th * 0.36, tb - th * 0.58), (tx0 - th * 0.24, tb - th * 0.58), (tx0 - th * 0.24, tb - th * 0.36),
                  (tx0 - th * 0.36, tb - th * 0.36)],
                 [(tx0 + th * 0.24, tb - th * 0.58), (tx0 + th * 0.36, tb - th * 0.58), (tx0 + th * 0.36, tb - th * 0.36),
                  (tx0 + th * 0.24, tb - th * 0.36)],
                 [(tx0 - th * 0.26, tb - th * 0.30), (tx0 - th * 0.18, tb - th * 0.30), (tx0 - th * 0.20, tb),
                  (tx0 - th * 0.30, tb)],
                 [(tx0 + th * 0.18, tb - th * 0.30), (tx0 + th * 0.26, tb - th * 0.30), (tx0 + th * 0.30, tb),
                  (tx0 + th * 0.20, tb)],
                 [(tx0 - th * 0.40, tb), (tx0 + th * 0.40, tb), (tx0 + th * 0.46, tb + th * 0.08), (tx0 - th * 0.46, tb + th * 0.08)]):
        dt.polygon(poly, fill=pedra, outline=aresta, width=4)
    dt.ellipse((tx0 - th * 0.05, tb - th * 0.78, tx0 + th * 0.05, tb - th * 0.68), fill=(140, 255, 160, 255))  # gema verde
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow.putalpha(tr.getchannel("A"))
    gl = Image.new("RGBA", (W, H), (110, 255, 140, 0))
    gl.putalpha(tr.getchannel("A").filter(ImageFilter.GaussianBlur(22)).point(lambda v: min(255, v * 2)))
    rgba.alpha_composite(gl)
    rgba.alpha_composite(tr)
    _cidade(rgba, 1.0, True, 0.15, 0.62)
    raios = Image.new("RGBA", (W, H), (0, 0, 0, 0))           # raios verdes de magia descendo na cidade
    dr = ImageDraw.Draw(raios)
    rnd = random.Random(4)
    alvos = (W * 0.40, W * 0.50, W * 0.60, W * 0.70, W * 0.80, W * 0.90, W * 0.98)
    for k, alvo in enumerate(alvos):
        sx, sy = cx + (-0.66 + k * 0.22) * R, cy - R * (0.5 - abs(k - 3) * 0.07)
        ty = H * (0.78 + (k % 3) * 0.03)
        pts = [(sx, sy)]
        for q in range(1, 8):
            u = q / 7
            pts.append((sx + (alvo - sx) * u + (rnd.uniform(-30, 30) if q < 7 else 0), sy + (ty - sy) * u))
        for w_, al in ((36, 60), (16, 150), (6, 255)):
            dr.line(pts, fill=(150, 255, 160, al), width=w_, joint="curve")
    rgba.alpha_composite(raios.filter(ImageFilter.GaussianBlur(2)))
    rgba.alpha_composite(raios)
    for k, alvo in enumerate(alvos):
        _brilho(rgba, alvo, H * (0.78 + (k % 3) * 0.03), 90, (150, 255, 160), 230)
        _brilho(rgba, alvo, H * (0.79 + (k % 3) * 0.03), 58, (255, 140, 50), 220)
    som = Image.new("RGBA", (W, H), (0, 0, 0, 0))             # escurece a esquerda para o texto
    ds = ImageDraw.Draw(som)
    for k in range(60):
        ds.rectangle((k * 13, 0, k * 13 + 13, H), fill=(4, 6, 20, int(235 * (1 - k / 60))))
    rgba.alpha_composite(som)

    def alerta(img, x, y, lado, giro=0.0):                  # placa de atenção: triângulo amarelo com "!"
        t = int(lado * 1.4)
        pl = Image.new("RGBA", (t, t), (0, 0, 0, 0))
        dp = ImageDraw.Draw(pl)
        c, h_ = t / 2, lado * 0.866
        tri = [(c, c - h_ * 0.62), (c + lado / 2, c + h_ * 0.38), (c - lado / 2, c + h_ * 0.38)]
        dp.polygon(tri, fill=(255, 205, 0), outline=(15, 15, 20), width=max(6, int(lado * 0.07)))
        dp.text((c, c + h_ * 0.05), "!", font=_f(int(lado * 0.62)), fill=(15, 15, 20), anchor="mm")
        pl = pl.rotate(giro, resample=Image.BICUBIC)
        sombra = Image.new("RGBA", (t, t), (0, 0, 0, 0))
        sombra.putalpha(pl.getchannel("A").point(lambda v: int(v * 0.6)))
        img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(8)), (int(x - t / 2 + 6), int(y - t / 2 + 8)))
        img.alpha_composite(pl, (int(x - t / 2), int(y - t / 2)))

    d = ImageDraw.Draw(rgba)
    palavra = str(r.get("thumb_texto") or "INCURSÃO").replace("{", "").replace("}", "").replace("|", " ")
    px = 230
    while d.textlength(palavra, font=_f(px)) > W * 0.37 and px > 60:
        px -= 4
    larg = d.textlength(palavra, font=_f(px))
    tx, ty = 60, H * 0.52
    mx_t = tx + larg / 2
    d.text((tx + 8, ty + 10), palavra, font=_f(px), fill=(120, 0, 0), stroke_width=px // 12, stroke_fill=(120, 0, 0))
    d.text((tx, ty), palavra, font=_f(px), fill=(255, 205, 0), stroke_width=px // 12, stroke_fill=(10, 10, 20))
    lado = int(px * 0.85)                                   # fileira de placas de atenção sobre a palavra
    for k in range(3):
        alerta(rgba, mx_t + (k - 1) * lado * 1.35, ty - lado * 0.62, lado if k == 1 else int(lado * 0.82),
               (k - 1) * -8)
    alerta(rgba, mx_t - larg * 0.36, ty + px * 1.55, int(lado * 0.6), 12)   # placas espalhadas
    alerta(rgba, mx_t + larg * 0.36, ty + px * 1.55, int(lado * 0.6), -12)
    alerta(rgba, W * 0.95, H * 0.08, int(lado * 0.6), -14)
    d = ImageDraw.Draw(rgba)
    lw = d.textlength("E SE FOSSE REAL?", font=_f(44)) + 68     # selo do canal entre as placas de baixo
    by0 = ty + px * 1.55 - 40
    d.rounded_rectangle((mx_t - lw / 2, by0, mx_t + lw / 2, by0 + 80), radius=40, fill=(40, 120, 230))
    d.text((mx_t, by0 + 40), "E SE FOSSE REAL?", font=_f(44), fill=BRANCO, anchor="mm")
    # balão de grito: estouro limpo, contorno grosso, levemente inclinado, com brilho verde
    bal = str(r.get("thumb_balao") or "DOUTOR DESTINO|CHEGOU!").split("|")
    fp = [_f(74), _f(118)]
    lb = max(d.textlength(t, font=f) for t, f in zip(bal, fp))
    bxc, byc = 70 + lb / 2 + 90, H * 0.20
    ex, ey = lb / 2 + 165, 200
    n = 16

    def estouro(esc):
        pts = []
        for k in range(n * 2):
            a_ = 2 * math.pi * k / (n * 2) - 0.07
            f_ = 1.0 if k % 2 == 0 else 0.80
            pts.append((bxc + math.cos(a_) * ex * f_ * esc, byc + math.sin(a_) * ey * f_ * esc))
        return pts
    alvo_x, alvo_y = cx - R * 0.72, cy - R * 0.70            # ponta do balão encostando na Latvéria
    cauda = [(bxc + ex * 0.45, byc + ey * 0.55), (bxc + ex * 0.80, byc + ey * 0.12), (alvo_x, alvo_y)]
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dh = ImageDraw.Draw(halo)
    dh.polygon(estouro(1.08), fill=(110, 255, 140, 230))
    dh.polygon(cauda, fill=(110, 255, 140, 230))
    rgba.alpha_composite(halo.filter(ImageFilter.GaussianBlur(30)))
    bl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    db = ImageDraw.Draw(bl)
    db.polygon([(x + 10, y + 14) for x, y in estouro(1.0)], fill=(0, 0, 0, 160))        # sombra
    db.polygon(estouro(1.0), fill=(15, 15, 20), outline=(15, 15, 20))
    db.polygon(cauda, fill=(15, 15, 20))
    db.polygon(estouro(0.94), fill=(255, 250, 225))
    cx2, cy2 = bxc + ex * 0.6, byc + ey * 0.33
    db.polygon([(cx2 - 40, cy2 + 6), (cx2 + 30, cy2 - 18), (alvo_x - 14, alvo_y - 6)], fill=(255, 250, 225))
    yy = byc - (fp[0].size + fp[1].size) / 2 - 6
    for t, f, c in zip(bal, fp, [(25, 140, 55), (215, 25, 25)]):
        db.text((bxc, yy + f.size / 2), t, font=f, fill=c, anchor="mm", stroke_width=5, stroke_fill=(15, 15, 20))
        yy += f.size + 4
    bl = bl.rotate(4, center=(bxc, byc), resample=Image.BICUBIC)
    rgba.alpha_composite(bl)
    destino.parent.mkdir(parents=True, exist_ok=True)
    rgba.convert("RGB").resize((1280, 720), Image.LANCZOS).save(destino, quality=92)
    return destino


def main():
    longo.quadro = quadro
    longo.thumb = thumb
    longo.main()


def prova():
    tipos = [
        {"quadro": "ceu_cidade"}, {"quadro": "duas_terras", "dist": [2.3, 2.1]}, {"quadro": "relogio", "legenda": "até uma Terra sumir"},
        {"quadro": "timeline", "itens": [["0 min", "telescópios confirmam"], ["20 min", "a hashtag explode"], ["40 min", "a bolsa de Tóquio despenca"]]},
        {"quadro": "mapa_brasil", "pinos": [["São Paulo", -23.55, -46.63], ["Recife", -8.05, -34.9]], "br116": True},
        {"quadro": "cartoes", "itens": [["arvore", "Muitos mundos", "cada possibilidade acontece"], ["folhas", "Branas", "universos-membrana"], ["bolhas", "Inflação eterna", "universos-bolha"]]},
        {"quadro": "radiacao"}, {"quadro": "numero", "valor": "81x", "legenda": "a massa da Terra perto da Lua", "icone": "lua_terra"},
        {"quadro": "mares", "texto": "Recife, 22h47"}, {"quadro": "satelites"}, {"quadro": "telescopio"},
        {"quadro": "balanca", "inclina": [0, 8]}, {"quadro": "botao"}, {"quadro": "mesa"}, {"quadro": "retrato"},
        {"quadro": "desvio", "rotulos": ["o assalto no tempo", "uma conta a pagar?"], "teoria": True}, {"quadro": "colcha"},
        {"quadro": "selo"}, {"quadro": "calendario"}, {"quadro": "dividida"},
        {"quadro": "celular", "itens": ["#OutraTerra: 2 milhões de posts", "Bolsa de Tóquio: -11%", "KIT INCURSÃO por PIX!!"]},
        {"quadro": "pergunta"},
    ]
    caps = ["Hora zero", "Incursões", "Multiverso", "8 horas", "O dilema", "Vidas roubadas", "Mundo Bélico"]
    folha = Image.new("RGB", (480 * 4, 270 * 6))
    for i, c in enumerate(tipos):
        c.update(_capitulos=caps, _capitulo=caps[i % 7])
        im = quadro(c, 2.6, 4.0, i)
        folha.paste(im.resize((480, 270)), ((i % 4) * 480, (i // 4) * 270))
    folha.save("/tmp/incursao_prova.jpg", quality=88)
    print("/tmp/incursao_prova.jpg")


if __name__ == "__main__":
    if sys.argv[1:2] == ["prova"]:
        prova()
    elif sys.argv[1:2] == ["thumb"]:
        print(thumb({}, Path("/tmp/incursao_thumb.jpg")))
    else:
        main()
