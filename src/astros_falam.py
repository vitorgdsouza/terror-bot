"""Formato "Os astros conversam" (E Se Fosse Real?).

Astros com textura REALISTA (a mesma das thumbs do canal) e rosto de desenho por cima.
É o que nos diferencia da referência, que é toda cartum. Os quadros são de dois tipos:
- "fala": close gigante do astro que fala, cortado pela borda, com legenda de 1 a 3 palavras no topo;
- "aberto": céu com os astros pequenos e um rótulo com pílula (a parte da ciência).

    python -m src.astros_falam prova   # gera /tmp/astros_prova.jpg
"""
from __future__ import annotations

import math
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .thumb_esfr import FONTE, _ceu, lua, terra

W, H = 1080, 1920
AMARELO = (255, 214, 40)
VERMELHO = (255, 70, 60)
CIANO = (70, 220, 255)


# ---------- astros ----------
def sol(R: int, raiva: float = 0.0) -> Image.Image:
    """Sol com granulação e coroa. raiva 0..1 avermelha (gigante vermelha)."""
    from .thumb_esfr import _ruido
    S = int(R * 2.8)
    c = S / 2
    X = (np.arange(S)[None, :] - c) / R
    Y = (np.arange(S)[:, None] - c) / R
    r = np.sqrt(X ** 2 + Y ** 2)
    g = _ruido(S, S, max(4, R // 14), 3)
    borda = np.clip(1 - r, 0, 1) ** 0.35
    base = np.array([255, 190 - 90 * raiva, 40 - 20 * raiva])
    cor = base[None, None] * (0.75 + 0.35 * borda[..., None]) * (0.85 + 0.3 * g[..., None])
    a = np.clip((1 - r) * R, 0, 1) * 255
    disco = Image.fromarray(np.dstack([cor.clip(0, 255), a]).astype("uint8"), "RGBA")
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((c - R * 1.25, c - R * 1.25, c + R * 1.25, c + R * 1.25),
                                 fill=(255, int(150 - 80 * raiva), 30, 200))
    out.alpha_composite(halo.filter(ImageFilter.GaussianBlur(R * 0.15)))
    out.alpha_composite(disco)
    return out


def _sirius(R: int) -> Image.Image:
    """Sirius: estrela branco-azulada (tipo A, mais quente que o Sol), com granulação fina e halo azul."""
    from .thumb_esfr import _ruido
    S = int(R * 2.8)
    c = S / 2
    X = (np.arange(S)[None, :] - c) / R
    Y = (np.arange(S)[:, None] - c) / R
    r = np.sqrt(X ** 2 + Y ** 2)
    g = _ruido(S, S, max(4, R // 14), 7)
    borda = np.clip(1 - r, 0, 1) ** 0.35
    base = np.array([200, 222, 255])
    cor = base[None, None] * (0.80 + 0.30 * borda[..., None]) * (0.90 + 0.2 * g[..., None])
    a = np.clip((1 - r) * R, 0, 1) * 255
    disco = Image.fromarray(np.dstack([cor.clip(0, 255), a]).astype("uint8"), "RGBA")
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((c - R * 1.28, c - R * 1.28, c + R * 1.28, c + R * 1.28), fill=(140, 185, 255, 210))
    out.alpha_composite(halo.filter(ImageFilter.GaussianBlur(R * 0.16)))
    out.alpha_composite(disco)
    return out


def _ana_branca(R: int) -> Image.Image:
    """Anã branca (Sirius B): bolinha branca muito brilhante, com brilho em volta."""
    S = int(R * 4)
    c = S / 2
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((c - R * 1.7, c - R * 1.7, c + R * 1.7, c + R * 1.7), fill=(210, 230, 255, 200))
    out.alpha_composite(halo.filter(ImageFilter.GaussianBlur(R * 0.5)))
    ImageDraw.Draw(out).ellipse((c - R, c - R, c + R, c + R), fill=(250, 252, 255, 255))
    return out


def _eris(R: int) -> Image.Image:
    from .thumb_esfr import _ruido
    S = int(R * 2.6)
    c = S / 2
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    dx, dy = (xx - c) / R, (yy - c) / R
    r = np.sqrt(dx ** 2 + dy ** 2)
    dentro = r < 1.0
    z = np.sqrt(np.clip(1 - r ** 2, 0, 1))
    luz = np.clip(dx * -0.45 + dy * -0.5 + z * 0.75, 0, 1)
    n = _ruido(S, S, max(8, R // 6), 21)                    # manchas suaves de gelo (sem crateras)
    base = np.array([196, 222, 248], np.float32)
    cor = base[None, None, :] * (0.55 + 0.45 * luz[..., None]) + (n[..., None] - 0.5) * np.array([30, 25, 10], np.float32)
    brilho = np.clip((luz - 0.82) / 0.18, 0, 1) ** 2 * 120      # reflexo do gelo
    cor = cor + brilho[..., None]
    al = (np.clip((1.0 - r) * R / 1.5, 0, 1) * 255).astype(np.uint8)
    img = np.concatenate([cor.clip(0, 255).astype(np.uint8), al[..., None]], -1)
    out = Image.fromarray(img, "RGBA")
    d = ImageDraw.Draw(out)
    mr = R * 0.13                                            # Disnomia, a luazinha de Éris
    mx, my = c + R * 1.12, c - R * 0.78
    d.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=(150, 150, 165, 255))
    d.ellipse((mx - mr * 0.7, my - mr * 0.75, mx + mr * 0.2, my), fill=(185, 185, 198, 255))
    return out


def _encelado(R: int, jatos: bool = False) -> Image.Image:
    """Encélado: a superfície mais branca do Sistema Solar (neve), poucas crateras no norte e as 4 "listras de tigre"
    azuladas perto do polo sul. "jatos": os jatos de gelo saindo das listras para baixo (o que alimenta o anel E)."""
    from .thumb_esfr import _ruido
    S = int(R * 2.6)
    c = S / 2
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    dx, dy = (xx - c) / R, (yy - c) / R
    r = np.sqrt(dx ** 2 + dy ** 2)
    z = np.sqrt(np.clip(1 - r ** 2, 0, 1))
    luz = np.clip(dx * -0.4 + dy * -0.45 + z * 0.8, 0, 1)
    n = _ruido(S, S, max(8, R // 7), 33)
    base = np.array([240, 246, 252], np.float32)
    cor = base[None, None, :] * (0.62 + 0.38 * luz[..., None]) + (n[..., None] - 0.5) * np.array([18, 16, 10], np.float32)
    cor = cor + (np.clip((luz - 0.8) / 0.2, 0, 1) ** 2 * 90)[..., None]
    al = (np.clip((1.0 - r) * R / 1.5, 0, 1) * 255).astype(np.uint8)
    out = Image.fromarray(np.concatenate([cor.clip(0, 255).astype(np.uint8), al[..., None]], -1), "RGBA")
    marcas = Image.new("RGBA", out.size, (0, 0, 0, 0))      # crateras e listras numa camada (desenhar direto no RGBA
    d = ImageDraw.Draw(marcas)                              # troca o alfa e fura o astro)
    rnd = random.Random(12)
    for k in range(9):                                      # poucas crateras, só na metade de cima
        x, y = c + R * rnd.uniform(-0.8, 0.8), c - R * rnd.uniform(0.35, 0.85)
        if (x - c) ** 2 + (y - c) ** 2 > (R * 0.9) ** 2:
            continue
        rr = R * rnd.uniform(0.04, 0.09)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(215, 222, 235, 38), outline=(200, 210, 225, 60), width=2)
    for k in range(4):                                      # as listras de tigre (azuis, quase paralelas)
        y0 = c + R * (0.66 + k * 0.075)
        pts = []
        for q in range(13):
            u = -0.62 + q * 0.105
            x = c + R * u * (0.9 - k * 0.16)
            y = y0 + R * 0.05 * math.sin(u * 3 + k) + R * 0.06 * u
            if (x - c) ** 2 + (y - c) ** 2 < (R * 0.97) ** 2:
                pts.append((x, y))
        if len(pts) > 1:
            d.line(pts, fill=(80, 150, 215, 220), width=max(3, int(R * 0.028)))
    out.alpha_composite(marcas)
    if jatos:                                               # jatos de gelo em leque saindo do polo sul
        cam = Image.new("RGBA", out.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cam)
        for k in range(9):
            a = math.pi / 2 + (k - 4) * 0.11
            x0, y0 = c + R * (k - 4) * 0.09, c + R * 0.86
            L = R * rnd.uniform(0.25, 0.42)
            dc.polygon([(x0 - R * 0.03, y0), (x0 + R * 0.03, y0), (x0 + math.cos(a) * L + R * 0.08, y0 + math.sin(a) * L),
                        (x0 + math.cos(a) * L - R * 0.08, y0 + math.sin(a) * L)], fill=(235, 245, 255, 210))
        out.alpha_composite(cam.filter(ImageFilter.GaussianBlur(max(2, R * 0.025))))
    return out


def _manchas_acesas(g: Image.Image, R: int) -> None:
    """Acende as manchas claras de Ceres (os sais da cratera Occator): brilho branco-azulado em volta de cada uma."""
    a = np.asarray(g).astype(np.float32)
    lum = a[..., :3].mean(-1)
    m = (lum > 215) & (a[..., 3] > 200)
    if not m.any():
        return
    halo = Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(max(4, R * 0.1)))
    h = np.asarray(halo).astype(np.float32)[..., None] / 255.0
    a[..., :3] = a[..., :3] + h * np.array([200, 230, 255], np.float32) * 4.0
    g.paste(Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA"))


def _sol_juiz(R: int) -> Image.Image:
    base = sol(R)
    S = base.width
    c = S / 2
    cam = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    branco, sombra = (250, 250, 245, 255), (205, 205, 200, 255)
    for k in range(9):                                       # peruca: rolinhos brancos no alto
        ang = math.radians(200 + k * 17.5)
        x, y = c + math.cos(ang) * R * 0.98, c + math.sin(ang) * R * 0.98
        rr = R * 0.17
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=sombra)
        d.ellipse((x - rr * 0.9, y - rr * 0.95, x + rr * 0.85, y + rr * 0.8), fill=branco)
    for lado in (-1, 1):                                     # cachos descendo dos lados
        for k in range(4):
            x, y = c + lado * R * 1.02, c - R * 0.35 + k * R * 0.27
            rr = R * 0.16
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=sombra)
            d.ellipse((x - rr * 0.85, y - rr * 0.9, x + rr * 0.85, y + rr * 0.75), fill=branco)
    # chapeuzinho preto de juiz no topo
    cw, ch = R * 0.62, R * 0.2
    d.rounded_rectangle((c - cw / 2, c - R * 1.22, c + cw / 2, c - R * 1.22 + ch), radius=int(ch * 0.4), fill=(25, 22, 30, 255))
    d.ellipse((c - cw * 0.62, c - R * 1.06, c + cw * 0.62, c - R * 0.96), fill=(25, 22, 30, 255))
    # martelo de madeira, levantado do lado direito
    mart = Image.new("RGBA", (int(R * 1.1), int(R * 1.1)), (0, 0, 0, 0))
    dm = ImageDraw.Draw(mart)
    m = mart.width
    dm.rounded_rectangle((m * 0.46, m * 0.28, m * 0.54, m * 0.95), radius=int(m * 0.03), fill=(120, 70, 35, 255))
    dm.rounded_rectangle((m * 0.18, m * 0.12, m * 0.82, m * 0.34), radius=int(m * 0.06), fill=(150, 90, 45, 255))
    dm.rectangle((m * 0.26, m * 0.12, m * 0.32, m * 0.34), fill=(210, 170, 60, 255))
    dm.rectangle((m * 0.68, m * 0.12, m * 0.74, m * 0.34), fill=(210, 170, 60, 255))
    mart = mart.rotate(-35, resample=Image.BICUBIC)
    out = base.copy()
    out.alpha_composite(cam)
    px, py = int(c + R * 0.62), int(c + R * 0.15)
    px = min(px, S - mart.width)
    py = min(py, S - mart.height)
    out.alpha_composite(mart, (px, py))
    return out


def _fobos(R: int, sulcos_brilho: float = 0.0, sulcos: bool = True, base_cor=(138, 124, 112), seed: int = 7) -> Image.Image:
    """Fobos, a lua de Marte: uma "batata" escura (rocha tipo C, quase preta), cheia de crateras, com a cratera
    Stickney enorme na borda direita e os sulcos compridos e paralelos (as "estrias" que a gravidade de Marte
    está fazendo). "sulcos_brilho" de 0 a 1 acende os sulcos em amarelo (para apontar as estrias)."""
    from .thumb_esfr import _ruido
    S = int(R * 2.6)
    c = S / 2
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    dx, dy = (xx - c) / (R * 1.12), (yy - c) / (R * 0.9)
    rho = np.sqrt(dx ** 2 + dy ** 2)
    th = np.arctan2(dy, dx)
    borda = 1 + 0.07 * np.sin(2 * th + 0.4) + 0.05 * np.sin(3 * th + 1.1) + 0.03 * np.sin(5 * th + 2.0)
    q = rho / borda
    z = np.sqrt(np.clip(1 - q ** 2, 0, 1))
    luz = np.clip(dx / borda * -0.5 + dy / borda * -0.45 + z * 0.75, 0, 1)
    n = _ruido(S, S, max(6, R // 8), 31)
    base = np.array(base_cor, np.float32)
    cor = base[None, None, :] * (0.32 + 0.68 * luz[..., None]) + (n[..., None] - 0.5) * 46
    rnd = np.random.RandomState(seed)
    def cratera(cx, cy, rr, fundo=0.55):
        dd = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / rr
        dentro = dd < 1
        sombra = np.clip((xx - cx) * -0.6 + (yy - cy) * -0.6, -rr, rr) / rr     # lado da luz fica escuro dentro
        f = np.where(dentro, fundo + 0.25 * sombra * (dd < 1), 1.0)
        aro = np.exp(-((dd - 1.02) / 0.08) ** 2) * 0.35
        return f + aro
    m = np.ones((S, S), np.float32)
    for _ in range(38):
        a, r_ = rnd.uniform(0, 2 * np.pi), np.sqrt(rnd.uniform(0, 0.8))
        m *= cratera(c + np.cos(a) * r_ * R * 1.0, c + np.sin(a) * r_ * R * 0.78, R * rnd.uniform(0.025, 0.085))
    if sulcos:
        m *= cratera(c + R * 0.74, c + R * 0.28, R * 0.3, 0.45)                 # Stickney (9,7 km num astro de 27 km)
    cor = cor * m[..., None]
    al = (np.clip((borda - rho) * R / 1.5, 0, 1) * 255).astype(np.uint8)
    img = np.concatenate([cor.clip(0, 255).astype(np.uint8), al[..., None]], -1)
    out = Image.fromarray(img, "RGBA")
    if not sulcos:                                                             # rocha sem as estrias de Fobos (ex.: Kamo'oalewa)
        return out
    sul = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(sul)
    for k in range(9):                                                         # sulcos paralelos, levemente curvos
        y0 = c - R * 0.62 + k * R * 0.15
        pts = [(c - R * 1.2 + j * R * 0.12, y0 + R * 0.14 * math.sin(j * 0.25) + j * R * 0.035) for j in range(20)]
        larg = max(2, int(R * 0.022))
        d.line(pts, fill=(25, 20, 18, 190), width=larg)
        d.line([(x, y + larg * 0.8) for x, y in pts], fill=(170, 155, 140, 90), width=max(1, larg // 2))
        if sulcos_brilho > 0:
            d.line(pts, fill=(255, 214, 40, int(235 * sulcos_brilho)), width=max(3, int(larg * 1.3)))
    mask = Image.fromarray(np.minimum(np.asarray(sul.getchannel("A")), al))
    sul.putalpha(mask)
    out.alpha_composite(sul.filter(ImageFilter.GaussianBlur(max(1, R * 0.004))))
    return out


def _halley(R: int, cauda: float = 1.0) -> Image.Image:
    """O cometa Halley: núcleo de "batata" escura de gelo sujo (com jatos claros saindo do lado do Sol), a cabeleira
    (coma) azulada em volta e duas caudas para cima e para a direita (a de poeira, larga e amarelada, e a de gás,
    fina e azul). O sprite é maior que o núcleo (6,4 x o raio) e fica centrado no núcleo, como os outros astros."""
    from .thumb_esfr import _ruido
    S = int(R * 6.4)
    c = S / 2
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    if cauda > 0:                                            # caudas: apontam para longe do Sol (que fica à esquerda-baixo)
        q_ = 4                                               # calculadas em 1/4 da resolução e ampliadas (o sprite é grande)
        s_ = S // q_
        yy, xx = np.mgrid[0:s_, 0:s_].astype(np.float32) * q_
        X, Y = (xx - c) / R, (yy - c) / R
        acum = np.zeros((s_, s_, 4), np.float32)
        for ang_g, cor, larg0, larg1, curva, forca in ((-36, (255, 238, 200), 0.6, 1.25, 0.35, 0.85),
                                                        (-52, (130, 210, 255), 0.25, 0.45, 0.0, 0.95)):
            ang = math.radians(ang_g)
            ux, uy = math.cos(ang), math.sin(ang)
            ao_longo = X * ux + Y * uy                       # distância ao longo da cauda (em raios)
            lado = -X * uy + Y * ux - curva * (np.clip(ao_longo, 0, None) / 2.6) ** 2
            L = 3.2 * cauda
            f = np.clip(ao_longo / L, 0, 1)
            larg = larg0 + (larg1 - larg0) * f
            a_ = np.clip(np.exp(-(lado / larg) ** 2 * 2.2) * (ao_longo > 0) * (1 - f) ** 0.7 * forca * 1.5, 0, 0.95)
            acum[..., :3] += a_[..., None] * np.array(cor, np.float32)
            acum[..., 3] = 1 - (1 - acum[..., 3]) * (1 - a_)
        rgb = acum[..., :3] / np.maximum(1e-3, acum[..., 3:4] + (acum[..., 3:4] == 0))
        rgb = np.clip(rgb / np.maximum(1.0, rgb.max(-1, keepdims=True) / 255.0), 0, 255)
        cam = Image.fromarray(np.concatenate([rgb, acum[..., 3:4] * 235], -1).clip(0, 255).astype(np.uint8), "RGBA")
        cam = cam.resize((S, S), Image.BICUBIC).filter(ImageFilter.GaussianBlur(R * 0.04))
        out.alpha_composite(cam)
    coma = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(coma).ellipse((c - R * 1.55, c - R * 1.55, c + R * 1.55, c + R * 1.55), fill=(170, 225, 255, 120))
    out.alpha_composite(coma.filter(ImageFilter.GaussianBlur(R * 0.35)))
    s2 = int(R * 2.6)
    c2 = s2 / 2
    yy, xx = np.mgrid[0:s2, 0:s2].astype(np.float32)
    dx, dy = (xx - c2) / (R * 1.08), (yy - c2) / (R * 0.88)
    rho = np.sqrt(dx ** 2 + dy ** 2)
    th = np.arctan2(dy, dx)
    borda = 1 + 0.08 * np.sin(2 * th + 1.2) + 0.05 * np.sin(3 * th + 0.3) + 0.03 * np.sin(6 * th + 2.0)
    q = rho / borda
    z = np.sqrt(np.clip(1 - q ** 2, 0, 1))
    luz = np.clip(dx / borda * -0.55 + dy / borda * 0.35 + z * 0.75, 0, 1)
    n = _ruido(s2, s2, max(6, R // 7), 47)
    base = np.array([152, 148, 152], np.float32)
    cor = base[None, None, :] * (0.3 + 0.7 * luz[..., None]) + (n[..., None] - 0.5) * 50
    gelo = np.clip((n - 0.62) * 4, 0, 1) * luz                # manchas de gelo brilhando do lado do Sol
    cor = cor + gelo[..., None] * np.array([90, 110, 130], np.float32)
    al = (np.clip((1.0 - q) * R / 1.5, 0, 1) * 255).astype(np.uint8)
    nucleo = Image.fromarray(np.concatenate([cor.clip(0, 255).astype(np.uint8), al[..., None]], -1), "RGBA")
    out.alpha_composite(nucleo, (int(c - c2), int(c - c2)))
    jatos = Image.new("RGBA", (S, S), (0, 0, 0, 0))            # jatos de gás saindo do lado iluminado
    dj = ImageDraw.Draw(jatos)
    for a_ in (200, 225, 160):
        aa = math.radians(a_)
        x0, y0 = c + math.cos(aa) * R * 0.9, c + math.sin(aa) * R * 0.8
        x1, y1 = c + math.cos(aa) * R * 1.7, c + math.sin(aa) * R * 1.5
        dj.line((x0, y0, x1, y1), fill=(220, 245, 255, 150), width=max(2, int(R * 0.12)))
    out.alpha_composite(jatos.filter(ImageFilter.GaussianBlur(R * 0.06)))
    return out


def astro(nome: str, R: int) -> Image.Image:
    if nome == "terra":
        return terra(R)
    if nome == "lua":
        im = lua(R)
        S = int(R * 2.6)
        out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        out.alpha_composite(im, ((S - im.width) // 2, (S - im.height) // 2))
        return out
    if nome == "sol":
        return sol(R)
    if nome == "sol_juiz":                                 # o Sol juiz do Tribunal dos Astros: peruca branca, chapeuzinho e martelo
        return _sol_juiz(R)
    if nome == "gigante":
        return sol(R, 1.0)
    if nome == "sirius":
        return _sirius(R)
    if nome == "ana_branca":
        return _ana_branca(R)
    if nome in ("terra_mutante", "terra_quarteto", "terra_616", "terra2"):        # Terras de outros universos, só nas CORES (sem logo, sem personagem)
        t = terra(R)
        a = np.asarray(t).astype(np.float32)
        rgb, al = a[..., :3], a[..., 3:]
        lum = rgb.mean(-1, keepdims=True) / 255.0
        terra_m = ((rgb[..., 1] > rgb[..., 2] * 0.95) & (rgb[..., 1] > 60))[..., None]
        nuvem = (rgb.min(-1, keepdims=True) > 175)
        if nome == "terra_mutante":                        # amarelo e azul-marinho
            chao, mar = np.array([250, 205, 40]), np.array([22, 40, 120])
        elif nome == "terra2":                             # Latvéria: o reino do Doutor Destino (roxo e verde, magia)
            chao, mar = np.array([70, 205, 95]), np.array([78, 32, 140])
        elif nome == "terra_616":                          # a Terra dos heróis do cinema: vermelho e dourado (NÃO é a nossa)
            chao, mar = np.array([205, 40, 40]), np.array([20, 30, 70])
        else:                                              # azul e branco
            chao, mar = np.array([238, 242, 252]), np.array([30, 95, 225])
        novo = np.where(terra_m, chao * (0.35 + lum * 1.3), mar * (0.45 + lum * 1.4))
        novo = np.where(nuvem, rgb, novo)
        out = Image.fromarray(np.concatenate([novo.clip(0, 255), al], -1).astype("uint8"), "RGBA")
        if nome == "terra_mutante":                        # rachaduras irregulares brilhando (falhas, não um símbolo)
            _rachaduras(out, R)
        if nome == "terra_616":                            # veios dourados de tecnologia nos continentes
            _veios(out, R)
        return out
    if nome == "terra_teia":                               # a Terra-surpresa: coberta por uma teia branca
        out = terra(R).copy()
        _teia(out, R)
        return out
    if nome.startswith("saturno"):                         # Saturno com anéis: "saturno" (abertos), "saturno_fino" (de lado,
        return _saturno(nome, R)                           # como em mar/2025), "saturno_fraco" (anéis sumindo), "saturno_nu"
    if nome == "fobos":                                    # Fobos, a lua de Marte (batata escura, Stickney e os sulcos)
        return _fobos(R)
    if nome == "fobos_estrias":                            # o mesmo Fobos com os sulcos acesos em amarelo
        return _fobos(R, 1.0)
    if nome == "kamooalewa":                               # Kamo'oalewa, a quase-lua da Terra: rochinha cinza com crateras, sem as estrias
        return _fobos(R, sulcos=False, base_cor=(168, 162, 156), seed=11)   # (a rocha que pode ter saído da Lua)
    if nome == "halley":                                   # o cometa Halley com a cabeleira e as caudas
        return _halley(R)
    if nome == "halley_nucleo":                            # só o núcleo e a cabeleira (longe do Sol: sem cauda)
        return _halley(R, 0.0)
    if nome in ("encelado", "encelado_jatos"):            # Encélado, a lua-bola-de-neve de Saturno ("_jatos": jatos de gelo no sul)
        return _encelado(R, False)                         # os jatos são o efeito "jatos" do plano aberto
    if nome == "eris":                                     # Éris: gelo liso e brilhante (das superfícies mais claras do Sistema Solar),
        return _eris(R)                                    # azul-gelo, sem crateras (para não parecer a Lua) e com a lua Disnomia
    if nome == "plutao_coracao":                           # Plutão virado com o coração (New Horizons, 2015) bem de frente
        from .planetas import _globo
        return _globo("plutao", R, 12.0, inclina=0.1)
    if nome.startswith("urano"):                           # Urano deitado: faixas de pé e anéis quase na vertical (eixo de ~98°)
        return _urano(nome, R)
    if nome in ("ceres", "ceres_sal"):                    # Ceres: cinza com crateras e as manchas de sal da Occator ("_sal": acesas)
        from .planetas import _globo
        g = _globo("ceres", R, 0.0, inclina=0.3)
        if nome == "ceres_sal":
            _manchas_acesas(g, R)
        return g
    if nome in ("tita", "tita_lagos"):                     # Titã: névoa laranja; "_lagos": sem névoa, mares escuros no norte
        from .planetas import _globo
        return _globo(nome, R, 0.0, inclina=0.55 if nome == "tita_lagos" else 0.25)
    if nome in ("marte", "marte_azul", "jupiter", "plutao", "venus", "mercurio", "netuno"):   # textura do vídeo longo (planetas.py), norte para cima
        from .planetas import _globo
        return _globo(nome, R, 0.0, inclina=0.35 if nome not in ("jupiter", "venus") else 0.15)
    if nome == "venus_brasa":                              # Vênus "pegando fogo": a mesma textura, mais quente e avermelhada
        from .planetas import _globo
        g = _globo("venus", R, 0.0, inclina=0.15)
        a = np.asarray(g).astype(np.float32)
        a[..., 0] = np.minimum(255, a[..., 0] * 1.08 + 10)
        a[..., 1] *= 0.72
        a[..., 2] *= 0.45
        return Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA")
    raise ValueError(nome)


def _saturno(nome: str, R: int) -> Image.Image:
    """Saturno com a textura do vídeo longo. Os anéis são calculados num raio de até 360 px e ampliados
    (de perto, o sprite teria 5x o raio: pesado demais para calcular direto)."""
    from .planetas import _aneis, _globo
    corpo = _globo("saturno", R, 0.0, inclina=0.35)
    if nome == "saturno_nu":
        return corpo
    abre = {"saturno_fino": 0.035}.get(nome, 0.24)
    rb = min(R, 360)
    tras, frente = _aneis(rb, True, abre=abre, ang=-0.12)
    if rb != R:
        S = int(R * 5.0)
        tras, frente = tras.resize((S, S), Image.BICUBIC), frente.resize((S, S), Image.BICUBIC)
    if nome == "saturno_fraco":                            # anéis apagando (a chuva de anel levando o gelo)
        for camada in (tras, frente):
            a = camada.getchannel("A").point(lambda v: int(v * 0.3))
            camada.putalpha(a)
    out = tras.copy()
    out.alpha_composite(corpo, (int((out.width - corpo.width) / 2), int((out.height - corpo.height) / 2)))
    out.alpha_composite(frente)
    return out


def _urano(nome: str, R: int) -> Image.Image:
    """Urano com a textura do vídeo longo, rolado de lado (as faixas ficam em pé) e com os anéis finos
    quase na vertical. Os anéis são calculados em raio <= 360 e ampliados, como no Saturno.
    "urano_nu": sem anéis (close do rosto, para os anéis não riscarem a cara)."""
    from .planetas import _aneis, _globo
    corpo = _globo("urano", R, 0.0, inclina=0.1, rola=1.5)
    if nome == "urano_nu":
        return corpo
    rb = min(R, 360)
    tras, frente = _aneis(rb, False, abre=0.42, ang=1.45)
    if rb != R:
        S = int(R * 5.0)
        tras, frente = tras.resize((S, S), Image.BICUBIC), frente.resize((S, S), Image.BICUBIC)
    for camada in (tras, frente):                          # anéis um pouco mais visíveis (no longo eles somem no escuro)
        camada.putalpha(camada.getchannel("A").point(lambda v: min(255, int(v * 1.6))))
    out = tras.copy()
    out.alpha_composite(corpo, (int((out.width - corpo.width) / 2), int((out.height - corpo.height) / 2)))
    frente_m = frente.copy()                               # o anel da frente passa só fora do rosto (não risca os olhos)
    a = np.asarray(frente_m.getchannel("A")).astype(np.float32)
    S = frente_m.width
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    dist = np.sqrt((xx - S / 2) ** 2 + (yy - S / 2) ** 2) / R
    a *= np.clip((dist - 0.55) / 0.45, 0, 1) * 0.85 + 0.15 * (dist > 1)
    frente_m.putalpha(Image.fromarray(a.clip(0, 255).astype("uint8")))
    out.alpha_composite(frente_m)
    return out


def _rachaduras(img: Image.Image, R: float) -> None:
    S = img.width
    c = S / 2
    rnd = random.Random(12)
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    for k in range(4):                                     # 4 falhas tortas que atravessam o planeta
        a = rnd.uniform(0, math.pi)
        x, y = c + math.cos(a) * R * 0.95, c + math.sin(a) * R * 0.95
        alvo = a + math.pi + rnd.uniform(-0.7, 0.7)
        tx, ty = c + math.cos(alvo) * R * 0.95, c + math.sin(alvo) * R * 0.95
        pts = [(x, y)]
        for i in range(1, 12):
            u = i / 11
            pts.append((x + (tx - x) * u + rnd.uniform(-1, 1) * R * 0.07, y + (ty - y) * u + rnd.uniform(-1, 1) * R * 0.07))
        for w_, cor in ((R * 0.06, (255, 120, 30, 90)), (R * 0.025, (255, 200, 80, 220)), (R * 0.009, (255, 250, 220, 255))):
            d.line(pts, fill=cor, width=max(1, int(w_)), joint="curve")
    cam = Image.composite(cam, Image.new("RGBA", img.size, (0, 0, 0, 0)), img.getchannel("A"))
    img.alpha_composite(cam)


def _veios(img: Image.Image, R: float) -> None:
    S = img.width
    c = S / 2
    rnd = random.Random(21)
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    for k in range(16):                                    # linhas retas em ângulo, como circuitos dourados
        x, y = c + rnd.uniform(-0.8, 0.8) * R, c + rnd.uniform(-0.8, 0.8) * R
        for _ in range(4):
            dx, dy = rnd.choice([(1, 0), (0, 1), (0.7, 0.7), (-0.7, 0.7)])
            L = rnd.uniform(0.1, 0.3) * R
            nx, ny = x + dx * L, y + dy * L
            d.line((x, y, nx, ny), fill=(255, 210, 90, 200), width=max(1, int(R * 0.012)))
            x, y = nx, ny
        d.ellipse((x - R * 0.02, y - R * 0.02, x + R * 0.02, y + R * 0.02), fill=(255, 230, 150, 230))
    cam = Image.composite(cam, Image.new("RGBA", img.size, (0, 0, 0, 0)), img.getchannel("A"))
    img.alpha_composite(cam)


def _teia(img: Image.Image, R: float) -> None:
    S = img.width
    c = S / 2
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    ox, oy = c - R * 0.25, c - R * 0.2                    # centro da teia um pouco fora do meio
    n = 14
    angs = [k * 2 * math.pi / n + 0.1 * math.sin(k * 3) for k in range(n)]
    w_ = max(1, int(R * 0.012))
    for a in angs:
        d.line((ox, oy, ox + math.cos(a) * R * 2.2, oy + math.sin(a) * R * 2.2), fill=(245, 248, 255, 210), width=w_)
    for j in range(1, 11):
        r = R * 0.12 * j * (1 + 0.04 * j)
        pts = []
        for k, a in enumerate(angs + [angs[0]]):
            rr = r * (0.92 if k % 2 else 1.0)
            pts.append((ox + math.cos(a) * rr, oy + math.sin(a) * rr))
        d.line(pts, fill=(245, 248, 255, 190), width=w_)
    cam = Image.composite(cam, Image.new("RGBA", img.size, (0, 0, 0, 0)), img.getchannel("A"))
    img.alpha_composite(cam)


# ---------- rosto ----------
EXPRESSOES = {
    #            olho_aberto  sobrancelha(ang, alt)  boca(tipo, abertura)  lagrima
    "fala":     (1.00, (0.00, 0.00), ("aberta", 0.55), False),
    "choque":   (1.25, (-0.12, 0.30), ("o", 0.95), False),
    "triste":   (0.65, (-0.30, 0.00), ("triste", 0.0), True),
    "feliz":    (1.00, (0.10, 0.05), ("sorriso", 0.0), False),
    "tedio":    (0.45, (0.00, -0.05), ("aberta", 0.75), False),
    "malicia":  (0.55, (-0.20, -0.05), ("torto", 0.0), False),
    "raiva":    (0.80, (0.38, -0.08), ("aberta", 0.42), False),
}


def rosto(img: Image.Image, cx: float, cy: float, R: float, expr: str = "fala", olhar=(0.0, 0.0),
          boca_amp: float = 1.0, piscar: float = 0.0) -> None:
    """Desenha olhos, sobrancelhas e boca de desenho sobre o astro (centro cx,cy e raio R)."""
    aberto, (ang, alt), (boca, ab), lagrima = EXPRESSOES[expr]
    if boca in ("aberta", "o"):
        ab = ab * (0.12 + 0.88 * boca_amp)
    if piscar > 0:
        aberto = min(aberto, 0.79 - 0.7 * piscar)
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    ro = R * 0.2                       # raio do olho
    tr = max(3, int(R * 0.025))        # traço
    for lado in (-1, 1):
        ox, oy = cx + lado * R * 0.36, cy - R * 0.12
        h = ro * max(aberto, 1.0) if aberto < 0.8 else ro * aberto
        d.ellipse((ox - ro, oy - h, ox + ro, oy + h), fill=(255, 255, 255, 255), outline=(30, 20, 30, 255), width=tr)
        px, py = ox + olhar[0] * ro * 0.35, oy + olhar[1] * ro * 0.3
        rp = ro * 0.48 * min(1, aberto + 0.2)
        if _V2["on"]:                  # v2: sombra da pálpebra no branco, íris com cor e dois brilhos
            d.chord((ox - ro + tr, oy - h + tr, ox + ro - tr, oy - h + 2 * h * 0.4), 180, 360, fill=(222, 226, 240, 255))
            d.ellipse((ox - ro + tr, oy - h * 0.8, ox + ro - tr, oy + h - tr), fill=(255, 255, 255, 255))
            d.ellipse((px - rp * 1.22, py - rp * 1.22, px + rp * 1.22, py + rp * 1.22), fill=IRIS.get(_IRIS_ATUAL[0], (70, 55, 120, 255)))
            d.ellipse((px - rp * 0.78, py - rp * 0.78, px + rp * 0.78, py + rp * 0.78), fill=(18, 12, 24, 255))
            d.ellipse((px + rp * 0.35, py + rp * 0.3, px + rp * 0.65, py + rp * 0.6), fill=(255, 255, 255, 200))
        else:
            d.ellipse((px - rp, py - rp, px + rp, py + rp), fill=(25, 18, 30, 255))
        d.ellipse((px - rp * 0.15 - rp * 0.4, py - rp * 0.55 - rp * 0.25, px - rp * 0.15 + rp * 0.1, py - rp * 0.55 + rp * 0.25),
                  fill=(255, 255, 255, 255))
        if aberto < 0.8:               # pálpebra caída, da cor do próprio astro
            pele = img.getpixel((min(max(int(ox), 0), img.width - 1), min(max(int(oy - ro * 1.6), 0), img.height - 1)))[:3]
            topo = oy - ro - tr
            base = oy - ro + 2 * ro * (1 - aberto) * 0.75
            d.chord((ox - ro - tr, topo - (base - topo), ox + ro + tr, base), 0, 180, fill=pele + (255,))
            d.arc((ox - ro - tr, topo - (base - topo), ox + ro + tr, base), 0, 180, fill=(30, 20, 30, 255), width=tr)
        # sobrancelha
        sy = oy - h - ro * (0.45 + alt * 2)
        dx = ro * 0.9
        inc = ang * ro * lado
        if _V2["on"]:                  # v2: sobrancelha grossa por dentro, fina por fora, levemente arqueada
            esp = ro * 0.26
            de_x, de_y = ox - lado * dx, sy + lado * inc
            fo_x, fo_y = ox + lado * dx, sy - lado * inc
            cima, baixo = [], []
            for k in range(9):
                u = k / 8
                x_ = de_x + (fo_x - de_x) * u
                y_ = de_y + (fo_y - de_y) * u - math.sin(u * math.pi) * ro * 0.12
                e = esp * (1 - 0.6 * u)
                cima.append((x_, y_ - e / 2))
                baixo.append((x_, y_ + e / 2))
            d.polygon(cima + baixo[::-1], fill=(40, 25, 25, 255))
        else:
            d.line((ox - dx, sy + inc, ox + dx, sy - inc), fill=(40, 25, 25, 255), width=int(ro * 0.22))
        if lagrima and lado == 1:
            d.ellipse((ox + ro * 0.2, oy + h, ox + ro * 0.55, oy + h + ro * 0.6), fill=(150, 220, 255, 230))
    by = cy + R * 0.38
    bw = R * 0.26
    if _V2["on"] and expr in ("fala", "feliz", "malicia", "choque"):      # bochechas rosadas suaves
        for lado in (-1, 1):
            bx_, by_ = cx + lado * R * 0.52, cy + R * 0.2
            for k, a_ in ((1.0, 22), (0.75, 22), (0.5, 22)):          # 3 camadas = borda suave sem blur
                d.ellipse((bx_ - R * 0.11 * k, by_ - R * 0.06 * k, bx_ + R * 0.11 * k, by_ + R * 0.06 * k), fill=(255, 110, 140, a_))
    if boca == "aberta":
        d.chord((cx - bw, by - bw * ab * 0.6, cx + bw, by + bw * ab * 1.4), 0, 180, fill=(70, 15, 30, 255))
        if _V2["on"] and ab > 0.25:                       # dentes de cima
            d.chord((cx - bw * 0.82, by - bw * 0.5, cx + bw * 0.82, by + bw * min(0.32, ab * 0.4)), 0, 180, fill=(250, 248, 240, 255))
        d.chord((cx - bw * 0.55, by + bw * ab * 0.5, cx + bw * 0.55, by + bw * ab * 1.35), 180, 360, fill=(255, 130, 160, 255))
    elif boca == "o":
        fundo = by + bw * max(ab * 1.2, 0.0)
        d.ellipse((cx - bw * 0.55, by - bw * 0.5, cx + bw * 0.55, max(fundo, by - bw * 0.2)), fill=(70, 15, 30, 255))
        if ab > 0.4:
            d.chord((cx - bw * 0.35, by + bw * 0.3, cx + bw * 0.35, by + bw * ab * 1.15), 180, 360, fill=(255, 130, 160, 255))
    elif boca in ("sorriso", "triste", "torto") and boca_amp > 0.05:
        # falando com cara feliz/triste: a boca abre e fecha no ritmo da fala, sem perder a emoção
        h = bw * (0.15 + 0.75 * boca_amp)
        larg = bw * (0.85 if boca == "sorriso" else 0.6)
        if boca == "triste":       # boca aberta "de choro": base reta embaixo, curva para cima
            d.chord((cx - larg, by - h * 0.2, cx + larg, by + h * 1.6), 180, 360, fill=(70, 15, 30, 255))
        else:                      # sorriso aberto (D deitado): topo reto, curva para baixo
            dx = bw * 0.15 if boca == "torto" else 0
            d.chord((cx - larg + dx, by - h * 0.9, cx + larg + dx, by + h), 0, 180, fill=(70, 15, 30, 255))
            if h > bw * 0.35:
                d.chord((cx - larg * 0.5 + dx, by + h * 0.25, cx + larg * 0.5 + dx, by + h * 0.95), 180, 360, fill=(255, 130, 160, 255))
    elif boca == "sorriso":
        d.arc((cx - bw, by - bw * 0.8, cx + bw, by + bw * 0.6), 20, 160, fill=(50, 15, 30, 255), width=int(R * 0.045))
    elif boca == "triste":
        d.arc((cx - bw * 0.6, by, cx + bw * 0.6, by + bw * 0.8), 200, 340, fill=(50, 15, 30, 255), width=int(R * 0.04))
    elif boca == "torto":
        d.arc((cx - bw * 0.9, by - bw * 0.5, cx + bw * 0.5, by + bw * 0.3), 20, 120, fill=(50, 15, 30, 255), width=int(R * 0.04))
    if _V2["on"]:                      # sombra suave do rosto sobre o astro: o rosto "assenta" no planeta
        bb = camada.getbbox()
        if bb:
            m = int(R * 0.06)
            x0, y0 = max(0, bb[0] - m), max(0, bb[1] - m)
            x1, y1 = min(img.width, bb[2] + m), min(img.height, bb[3] + m)
            al = camada.crop((x0, y0, x1, y1)).getchannel("A").filter(ImageFilter.GaussianBlur(max(2, R * 0.012)))
            sombra = Image.new("RGBA", al.size, (10, 5, 20, 0))
            sombra.putalpha(al.point(lambda v: int(v * 0.45)))
            off = max(2, int(R * 0.012))
            img.alpha_composite(sombra, (max(0, min(img.width - sombra.width, x0 + off)), max(0, min(img.height - sombra.height, y0 + off))))
    img.alpha_composite(camada)


# ---------- texto ----------
def legenda(img: Image.Image, linhas: list[tuple[str, tuple]], y: int = 170) -> None:
    """Legenda gigante no topo: lista de (texto, cor). Contorno preto grosso."""
    d = ImageDraw.Draw(img)
    for txt, cor in linhas:
        px = 150
        while ImageFont.truetype(str(FONTE), px).getlength(txt) > W * 0.86 and px > 60:
            px -= 4
        f = ImageFont.truetype(str(FONTE), px)
        x = (W - f.getlength(txt)) / 2
        d.text((x, y), txt, font=f, fill=cor, stroke_width=int(px * 0.11), stroke_fill=(15, 10, 25))
        y += int(px * 1.02)


def rotulo(img: Image.Image, titulo: str, pilula: str, y: int, cor=AMARELO) -> None:
    d = ImageDraw.Draw(img)
    px = 96
    while ImageFont.truetype(str(FONTE), px).getlength(titulo) > W * 0.9 and px > 50:
        px -= 4
    f = ImageFont.truetype(str(FONTE), px)
    x = (W - f.getlength(titulo)) / 2
    d.text((x, y), titulo, font=f, fill=cor, stroke_width=8, stroke_fill=(15, 10, 25))
    if not pilula:
        return
    fp = ImageFont.truetype(str(FONTE), 40)
    lw = fp.getlength(pilula) + 70
    d.rounded_rectangle(((W - lw) / 2, y + 128, (W + lw) / 2, y + 196), 34, fill=(20, 25, 50, 230), outline=(90, 110, 170), width=2)
    d.text(((W - lw) / 2 + 35, y + 138), pilula, font=fp, fill=(235, 240, 255))


# ---------- quadros ----------
_CACHE: dict = {}


def _sprite(nome: str, R: int) -> Image.Image:
    k = (nome, R, _GORRO[0])
    if k not in _CACHE:
        im = _iluminar(astro(nome, R), nome, R) if _V2["on"] else astro(nome, R)
        if _GORRO[0] and nome not in ("sol_juiz", "ana_branca"):
            im = _com_gorro(im, R)
        _CACHE[k] = im
    return _CACHE[k]


_GORRO = [False]                                           # roteiro com "gorro": true = todo astro com gorro de Natal


def _com_gorro(im: Image.Image, R: int) -> Image.Image:
    """Gorro de Natal torto no alto do astro (vermelho, barra branca e pompom), em tela maior com o mesmo centro."""
    pad = int(R * 0.6)
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    out.alpha_composite(im, (pad, pad))
    c = out.width / 2
    d = ImageDraw.Draw(out)
    bl, br = (c - R * 0.78, c - R * 0.55), (c + R * 0.30, c - R * 0.97)       # base do gorro, inclinada
    ponta = (c - R * 0.95, c - R * 1.45)
    meio = (c - R * 0.05, c - R * 1.55)
    d.polygon([bl, br, meio, ponta], fill=(205, 28, 38, 255))
    d.polygon([bl, ((bl[0] + br[0]) / 2, (bl[1] + br[1]) / 2 - R * 0.05), meio, ponta], fill=(225, 45, 50, 255))
    esp = R * 0.13                                                       # barra de pelúcia branca
    n = 10
    for k in range(n + 1):
        u = k / n
        x, y = bl[0] + (br[0] - bl[0]) * u, bl[1] + (br[1] - bl[1]) * u
        d.ellipse((x - esp, y - esp, x + esp, y + esp), fill=(248, 248, 244, 255))
    pr = R * 0.14
    d.ellipse((ponta[0] - pr, ponta[1] - pr, ponta[0] + pr, ponta[1] + pr), fill=(250, 250, 246, 255))
    return out


_V2 = {"on": True}
IRIS = {"terra": (40, 110, 200, 255), "lua": (110, 115, 140, 255), "marte": (170, 70, 40, 255), "marte_azul": (40, 110, 200, 255),
        "jupiter": (150, 90, 50, 255), "saturno": (170, 130, 60, 255), "terra2": (40, 160, 70, 255), "terra_616": (190, 40, 40, 255),
        "terra_mutante": (210, 160, 20, 255), "terra_quarteto": (40, 110, 220, 255), "terra_teia": (120, 130, 150, 255),
        "sol": (220, 120, 20, 255), "sol_juiz": (220, 120, 20, 255), "gigante": (200, 50, 30, 255), "plutao": (120, 80, 60, 255), "eris": (90, 120, 170, 255),
        "venus": (200, 120, 30, 255), "mercurio": (110, 105, 100, 255), "netuno": (30, 70, 190, 255), "fobos": (120, 95, 70, 255),
        "urano": (40, 140, 150, 255), "halley": (60, 150, 200, 255),
        "ceres": (90, 110, 140, 255), "tita": (190, 110, 30, 255), "encelado": (60, 140, 210, 255),
        "sirius": (50, 100, 210, 255), "ana_branca": (120, 140, 170, 255)}
_IRIS_ATUAL = ["terra"]                                         # cenário v2 (céu com profundidade, luz nos astros)


def galhos(img: Image.Image, t: float, dur: float, seed: int = 3) -> None:
    """Galhos verdes do tempo crescendo e se enroscando entre as Terras (linhas do tempo se ramificando)."""
    rnd = random.Random(seed)
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    cresce = min(1.0, 0.25 + t / max(0.6, dur * 0.7))

    def ramo(x, y, ang, comp, prof, idade):
        if prof == 0 or idade > cresce:
            return
        n = 7
        px, py = x, y
        for k in range(n):
            if idade + k / n * 0.18 > cresce:
                return
            a = ang + math.sin(k * 0.9 + t * 1.5 + prof) * 0.25
            nx, ny = px + math.cos(a) * comp / n, py + math.sin(a) * comp / n
            for w_, al, cor in ((34, 50, (60, 230, 110)), (16, 120, (90, 245, 140)), (6, 255, (200, 255, 210))):
                d.line((px, py, nx, ny), fill=cor + (al,), width=max(2, int(w_ * prof / 5)))
            px, py = nx, ny
        ramo(px, py, ang - 0.55 + rnd.uniform(-0.2, 0.2), comp * 0.72, prof - 1, idade + 0.18)
        ramo(px, py, ang + 0.5 + rnd.uniform(-0.2, 0.2), comp * 0.72, prof - 1, idade + 0.18)
    LW, LH = img.size
    esc = max(LW, LH) / 1920
    ramo(-40, LH * 0.62, -0.35, 520 * esc * (1.6 if LW > LH else 1), 5, 0.0)
    ramo(LW + 40, LH * 0.30, math.pi + 0.3, 480 * esc * (1.6 if LW > LH else 1), 5, 0.05)
    img.alpha_composite(camada.filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(camada)


def _halo(img: Image.Image, x: float, y: float, R: float, forca: float) -> None:
    """Anel de luz atrás de quem está falando no plano aberto (para o público saber quem fala)."""
    b = int(R * 1.6)
    cam = Image.new("RGBA", (2 * b, 2 * b), (0, 0, 0, 0))
    ImageDraw.Draw(cam).ellipse((b - R * 1.22, b - R * 1.22, b + R * 1.22, b + R * 1.22), fill=(255, 235, 150, int(170 * forca)))
    cam = cam.filter(ImageFilter.GaussianBlur(R * 0.14))
    img.alpha_composite(cam, (int(x - b), int(y - b))) if x - b >= 0 and y - b >= 0 and x + b <= img.width and y + b <= img.height \
        else img.paste(cam, (int(x - b), int(y - b)), cam)


def _ceu_cache() -> Image.Image:
    if "ceu" not in _CACHE:
        _CACHE["ceu"] = _ceu(W, H).convert("RGBA")
    return _CACHE["ceu"]


# ---------- cenário v2: espaço com profundidade ----------
TEMAS_CEU = {                                              # cores da nebulosa (duas manchas) por clima do vídeo
    "padrao": ((90, 40, 160), (20, 120, 170)),
    "incursao": ((120, 30, 150), (30, 170, 90)),
    "quente": ((170, 60, 40), (120, 40, 140)),
    "gelo": ((40, 110, 190), (120, 170, 220)),
}
MARGEM = 90                                                # folga para a câmera deslizar (paralaxe)


def _nebulosa(tema: str) -> Image.Image:
    """Fundo fixo do vídeo: degradê do espaço + nebulosa de duas cores + faixa de Via Láctea + estrelas distantes."""
    k = ("neb", tema)
    if k not in _CACHE:
        from .thumb_esfr import _ruido
        w, h = W + 2 * MARGEM, H + 2 * MARGEM
        q = 4                                              # calculada a 1/4 e ampliada (rápido e já suave)
        sw, sh = w // q, h // q
        yy, xx = np.mgrid[0:sh, 0:sw].astype("float32")
        base = np.array([4, 6, 20], np.float32) + np.array([14, 22, 60], np.float32) * \
            np.exp(-np.sqrt(((xx / sw - 0.5) * 1.2) ** 2 + (yy / sh - 0.55) ** 2) * 2.6)[..., None]
        c1, c2 = (np.array(c, np.float32) for c in TEMAS_CEU.get(tema, TEMAS_CEU["padrao"]))
        n1 = _ruido(sw, sh, 60, 5) ** 2.2
        n2 = _ruido(sw, sh, 50, 9) ** 2.4
        m1 = np.exp(-(((xx / sw - 0.25) ** 2) / 0.10 + ((yy / sh - 0.28) ** 2) / 0.06))
        m2 = np.exp(-(((xx / sw - 0.78) ** 2) / 0.12 + ((yy / sh - 0.72) ** 2) / 0.08))
        banda = np.exp(-((yy / sh - 0.15 - xx / sw * 0.7) ** 2) / 0.012) * (0.5 + _ruido(sw, sh, 18, 4))
        rgb = base + c1 * (n1 * m1 * 1.6)[..., None] + c2 * (n2 * m2 * 1.6)[..., None] + \
            np.array([60, 60, 80], np.float32) * (banda * 0.45)[..., None]
        img = Image.fromarray(rgb.clip(0, 255).astype("uint8")).resize((w, h), Image.BICUBIC).convert("RGBA")
        d = ImageDraw.Draw(img)
        rnd = random.Random(7)
        for _ in range(900):                               # poeira de estrelas bem distante (fixa)
            x, y = rnd.random() * w, rnd.random() * h
            c = rnd.randint(90, 200)
            d.point((x, y), fill=(c, c, min(255, c + 30)))
        _CACHE[k] = img
    return _CACHE[k]


def _estrela_spr(r: int, cor) -> Image.Image:
    k = ("est", r, cor)
    if k not in _CACHE:
        S = r * 8
        im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        c = S / 2
        d.ellipse((c - r * 2.2, c - r * 2.2, c + r * 2.2, c + r * 2.2), fill=cor + (70,))
        im = im.filter(ImageFilter.GaussianBlur(r * 1.2))
        d = ImageDraw.Draw(im)
        if r >= 3:                                         # brilho em cruz nas estrelas grandes
            d.line((c - r * 3.6, c, c + r * 3.6, c), fill=cor + (150,), width=1)
            d.line((c, c - r * 3.6, c, c + r * 3.6), fill=cor + (150,), width=1)
        d.ellipse((c - r * 0.7, c - r * 0.7, c + r * 0.7, c + r * 0.7), fill=(255, 255, 255, 255))
        _CACHE[k] = im
    return _CACHE[k]


def _poeira_spr(r: int) -> Image.Image:
    k = ("poe", r)
    if k not in _CACHE:
        S = r * 4
        im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(im).ellipse((r, r, 3 * r, 3 * r), fill=(210, 225, 255, 38))
        _CACHE[k] = im.filter(ImageFilter.GaussianBlur(r * 0.35))
    return _CACHE[k]


def _vinheta() -> Image.Image:
    if "vin" not in _CACHE:
        q = 8
        yy, xx = np.mgrid[0:H // q, 0:W // q].astype("float32")
        d = np.sqrt(((xx / (W / q) - 0.5) * 1.1) ** 2 + (yy / (H / q) - 0.5) ** 2)
        a = (np.clip((d - 0.35) / 0.45, 0, 1) ** 1.6 * 170).astype("uint8")
        cam = np.zeros(a.shape + (4,), "uint8")
        cam[..., 3] = a
        _CACHE["vin"] = Image.fromarray(cam, "RGBA").resize((W, H), Image.BICUBIC)
    return _CACHE["vin"]


def ceu_v2(t: float, tema: str = "padrao", n: int = 0) -> Image.Image:
    """Espaço com profundidade: a nebulosa desliza devagar, duas camadas de estrelas cintilam e andam
    mais rápido (paralaxe) e, de vez em quando, passa uma estrela cadente."""
    neb = _nebulosa(tema)
    fase = n * 3.7 + t
    ox = MARGEM + math.sin(fase * 0.11) * MARGEM * 0.8
    oy = MARGEM + math.cos(fase * 0.09) * MARGEM * 0.6
    tela = neb.crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
    for camada, (qtd, r, vel) in enumerate(((70, 2, 1.8), (22, 3, 3.2))):
        rnd = random.Random(100 + camada)
        for i in range(qtd):
            x0, y0 = rnd.random() * (W + 400) - 200, rnd.random() * H
            cor = rnd.choice([(255, 255, 255), (200, 220, 255), (255, 230, 200)])
            pis = 0.55 + 0.45 * math.sin(t * rnd.uniform(1.5, 3.5) + i)
            x = (x0 - (ox - MARGEM) * vel) % (W + 200) - 100
            y = (y0 - (oy - MARGEM) * vel) % H
            sp = _estrela_spr(r, cor)
            if pis < 0.98:
                sp = sp.copy()
                sp.putalpha(sp.getchannel("A").point(lambda v, p=pis: int(v * p)))
            tela.alpha_composite(sp, (max(0, min(W - sp.width, int(x - sp.width / 2))),
                                      max(0, min(H - sp.height, int(y - sp.height / 2)))))
    ciclo = (t + n * 1.9) % 6.0                             # estrela cadente a cada ~6 s, rápida
    if ciclo < 0.5:
        rnd = random.Random(int((t + n * 1.9) // 6.0) + n * 31)
        x0, y0 = rnd.uniform(W * 0.1, W * 0.9), rnd.uniform(H * 0.05, H * 0.35)
        f = ciclo / 0.5
        x, y = x0 + 420 * f, y0 + 200 * f
        d = ImageDraw.Draw(tela)
        for k in range(10):
            a = int(200 * (1 - k / 10) * (1 - f))
            d.line((x - 26 * k, y - 12.4 * k, x - 26 * (k + 1), y - 12.4 * (k + 1)), fill=(255, 255, 255, a), width=max(1, 4 - k // 3))
    return tela


def _primeiro_plano(img: Image.Image, t: float, n: int) -> None:
    """Poeira cósmica desfocada passando na frente (profundidade) + vinheta."""
    rnd = random.Random(500 + n)
    for i in range(9):
        r = rnd.choice([22, 32, 46])
        x = (rnd.random() * W + t * rnd.uniform(14, 40)) % (W + 80) - 40
        y = (rnd.random() * H - t * rnd.uniform(6, 18)) % (H + 80) - 40
        sp = _poeira_spr(r)
        img.alpha_composite(sp, (max(0, min(W - sp.width, int(x))), max(0, min(H - sp.height, int(y)))))
    img.alpha_composite(_vinheta())


BORDA_COR = {"terra": (110, 180, 255), "lua": (200, 210, 230), "marte": (255, 150, 110), "marte_azul": (120, 180, 255),
             "jupiter": (255, 210, 160), "saturno": (255, 225, 170), "terra2": (150, 255, 160), "terra_616": (255, 120, 90),
             "terra_mutante": (255, 220, 90), "terra_quarteto": (140, 190, 255), "terra_teia": (230, 235, 255), "plutao": (240, 215, 190), "eris": (225, 235, 255),
             "venus": (255, 210, 130), "mercurio": (210, 205, 200), "netuno": (120, 170, 255), "fobos": (220, 190, 160),
             "urano": (170, 240, 250), "ceres": (215, 220, 230), "ceres_sal": (215, 220, 230), "tita": (255, 190, 110), "tita_lagos": (255, 190, 110)}


def _iluminar(a: Image.Image, nome: str, R: int) -> Image.Image:
    """Luz de cinema no astro: luz do lado esquerdo-alto, sombra suave do lado oposto e uma borda de
    atmosfera (rim light) com a cor do astro. Não mexe no Sol (ele é a luz)."""
    if nome in ("sol", "gigante", "sirius", "ana_branca") or nome.startswith("fobos") or nome.startswith("halley"):     # Fobos já tem luz própria (forma de batata)
        return a
    S = a.width
    c = S / 2
    q = 4
    s = S // q
    yy, xx = np.mgrid[0:s, 0:s].astype("float32") * q
    dx, dy = (xx - c) / R, (yy - c) / R
    r = np.sqrt(dx ** 2 + dy ** 2)
    luz = np.clip(-(dx * -0.62 + dy * -0.55), -1, 1)               # >0 = lado oposto à luz
    sombra = (np.clip(luz, 0, 1) ** 1.3 * 0.55 * (r < 1.02)).astype("float32")
    sombra_img = Image.fromarray((sombra * 255).astype("uint8")).resize((S, S), Image.BICUBIC)
    escuro = Image.new("RGBA", (S, S), (4, 6, 22, 0))
    escuro.putalpha(Image.fromarray(np.minimum(np.asarray(sombra_img), np.asarray(a.getchannel("A")))))
    out = a.copy()
    out.alpha_composite(escuro)
    anel = np.exp(-((r - 1.0) / 0.035) ** 2) * np.clip(0.35 - luz * 0.6, 0.05, 1)    # borda acesa do lado da luz
    cor = BORDA_COR.get(nome.split("_")[0] if nome not in BORDA_COR else nome, (180, 200, 255))
    rim = np.zeros((s, s, 4), "uint8")
    rim[..., :3] = cor
    rim[..., 3] = (np.clip(anel, 0, 1) * 200).astype("uint8")
    rim_img = Image.fromarray(rim, "RGBA").resize((S, S), Image.BICUBIC).filter(ImageFilter.GaussianBlur(max(1, R * 0.012)))
    out.alpha_composite(rim_img)
    return out


def _amp_boca(palavras: list, t: float) -> float:
    """Abertura da boca agora: abre e fecha enquanto há palavra sendo dita (sílabas ~ 7 por segundo)."""
    for w in palavras or []:
        if w["inicio"] - 0.03 <= t <= w["fim"]:
            return 0.35 + 0.65 * abs(math.sin((t - w["inicio"]) * math.pi * 7))
    return 0.0


def _piscada(t: float, n: int) -> float:
    ciclo = 3.1 + (n % 7) * 0.13
    f = (t + (n % 5) * 0.4) % ciclo
    return max(0.0, 1 - abs(f - 0.09) / 0.09) if f < 0.18 else 0.0


NOMES = {"terra": "terra", "lua": "lua", "sol": "sol", "gigante": "gigante", "marte": "marte", "outra terra": "terra2", "outra": "terra2", "vingadores": "terra_616", "mutante": "terra_mutante", "quarteto": "terra_quarteto", "latveria": "terra2", "teia": "terra_teia",
         "júpiter": "jupiter", "jupiter": "jupiter", "saturno": "saturno", "plutão": "plutao", "plutao": "plutao", "éris": "eris", "eris": "eris", "netuno": "netuno",
         "vênus": "venus", "venus": "venus", "mercúrio": "mercurio", "mercurio": "mercurio", "netuno": "netuno", "fobos": "fobos", "phobos": "fobos",
         "urano": "urano", "halley": "halley", "cometa": "halley",
         "ceres": "ceres", "titã": "tita", "tita": "tita", "encélado": "encelado", "encelado": "encelado",
         "sirius": "sirius", "kamo'oalewa": "kamooalewa", "kamooalewa": "kamooalewa"}


def q_conversa(img: Image.Image, cena: dict, t: float, dur: float, n: int, p=None) -> None:
    _GORRO[0] = bool(cena.get("gorro") or (isinstance(p, dict) and p.get("gorro")))   # no render, p é a paleta: vale o da cena
    if _V2["on"] and not cena.get("ceu_antigo"):
        tema = cena.get("ceu_tema") or (p.get("ceu_tema") if isinstance(p, dict) else None) or "padrao"
        tela = ceu_v2(t, tema, n)
    else:
        tela = _ceu_cache().copy()
    _desenha(tela, cena, t, dur, n)
    if _V2["on"]:
        _primeiro_plano(tela, t, n)
    tela = _edicao(tela, dict(cena, _dur=dur), t)
    img.paste(tela.convert(img.mode))


def _edicao(tela: Image.Image, cena: dict, t: float) -> Image.Image:
    """Ritmo de edição da referência (Shorts de astros falando): cada corte entra com um "soco" de zoom,
    raiva e choque tremem a câmera, e o plano aberto entra com um clarão rápido."""
    aberto = cena.get("modo") == "aberto"
    soco = max(0.0, 1 - t / 0.22)
    z = 1 + (0.06 if aberto else 0.14) * soco * soco
    dx = dy = 0.0
    if not aberto and cena.get("expr") in ("raiva", "choque"):
        forca = 10 if cena.get("expr") == "raiva" else 7
        dx, dy = math.sin(t * 41) * forca * (0.4 + soco), math.cos(t * 37) * forca * (0.4 + soco)
        z = max(z, 1.03)
    if z > 1.001 or dx or dy:
        cw, ch = W / z, H / z
        x0 = (W - cw) / 2 + dx
        y0 = (H - ch) / 2 + dy
        tela = tela.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    if cena.get("impacto") and cena.get("_dur"):         # fim com pancada: clarão branco crescendo nos últimos 0,35 s
        resta = cena["_dur"] - t
        if resta < 0.35:
            tela = Image.blend(tela.convert("RGBA"), Image.new("RGBA", tela.size, (255, 255, 255, 255)), min(1.0, (0.35 - resta) / 0.3))
    if aberto and t < 0.12:
        tela = Image.blend(tela.convert("RGBA"), Image.new("RGBA", tela.size, (255, 255, 255, 255)), 0.55 * (1 - t / 0.12))
    return tela


def _desenha(img: Image.Image, cena: dict, t: float, dur: float, n: int) -> None:
    """Quadro "conversa" do motor (src/voce.py). Campos da cena:
      fala      nome de quem fala (casa com "falantes" do roteiro; define a voz)
      quem      astro na tela (terra | lua | sol | gigante | marte | marte_azul); padrão: o nome de "fala" em minúsculas
      expr      fala | choque | triste | feliz | tedio | malicia;  "olhar": [x, y] de -1 a 1;  "lado": -1..1
      ouvindo   true = close de reação de quem NÃO está falando (boca parada)
      modo      "aberto": plano no espaço com "astros": [[nome, x, y, raio, expr|null], ...], "titulo", "pilula", "cor"
    """
    palavras = cena.get("_palavras") or []
    if cena.get("modo") == "aberto":
        dx, dy = cena.get("deriva", (0, 0))                  # px/s: quem se afasta (ex.: a Lua indo embora)
        astros_ = cena.get("astros", [])
        if cena.get("orbitar") and astros_:                  # o rastro da órbita fica atrás de tudo
            ox, oy = astros_[0][1], astros_[0][2]
            rx_, ry_, vol = cena["orbitar"]
            dor = ImageDraw.Draw(img)
            for k in range(0, 360, 8):
                dor.arc((ox - rx_, oy - ry_, ox + rx_, oy + ry_), k, k + 4, fill=(255, 214, 60, 200), width=6)
            if cena.get("contador"):
                ang_ = 2 * math.pi * vol * min(1.0, t / max(0.4, dur * 0.9))
                nv = min(int(vol), int(ang_ / (2 * math.pi) + 0.999)) if t > 0.05 else 0
                fnt = ImageFont.truetype(str(FONTE), 120)
                txt = f"{max(1, nv)}ª VOLTA"
                dor.text((W / 2 - fnt.getlength(txt) / 2, H * 0.30), txt, font=fnt, fill=(255, 214, 60, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
        for i, item in enumerate(astros_):
            nome, x, y, R, expr = item[:5]
            olh = tuple(item[5]) if len(item) > 5 else (0.0, 0.0)          # 6º campo opcional: para onde olha
            boia = math.sin(t * 1.3 + i) * 8
            if i == len(cena.get("astros", [])) - 1:
                if cena.get("alvo"):                       # investida: parte para cima do alvo e chega no fim da fala
                    tx, ty = cena["alvo"]
                    f = max(0.0, min(1.0, (t - dur * 0.35) / max(0.3, dur * 0.6)))
                    f = f * f * f                          # começa devagar e acelera, como um soco
                    x, y = x + (tx - x) * f, y + (ty - y) * f
                elif cena.get("orbitar"):                  # voltas rápidas em volta do 1º astro: [raio_x, raio_y, voltas na cena]
                    ox, oy = astros_[0][1], astros_[0][2]
                    rx_, ry_, vol = cena["orbitar"]
                    ang = math.pi * 0.15 + 2 * math.pi * vol * min(1.0, t / max(0.4, dur * 0.9))
                    x, y = ox + math.cos(ang) * rx_, oy + math.sin(ang) * ry_
                    cena["_orb"] = (ox, oy, rx_, ry_, ang)
                else:
                    x, y = x + dx * t, y + dy * t
            quem = NOMES.get(str(cena.get("fala", "")).lower())
            fal = bool(expr) and (nome == quem or (quem in ("marte", "saturno", "plutao", "venus", "sol", "fobos", "urano", "halley", "ceres", "tita", "encelado", "sirius") and nome.startswith(quem)))
            amp = _amp_boca(palavras, t) if fal else 0.0
            if fal:                                        # quem fala: halo pulsando e pulinho no ritmo da voz
                boia -= amp * R * 0.06
                _halo(img, x, y + boia, R, 0.55 + 0.45 * amp)
            a = _sprite(nome, int(R))
            img.alpha_composite(a, (int(x - a.width / 2), int(y + boia - a.height / 2)))
            if expr:
                _IRIS_ATUAL[0] = nome if nome in IRIS else nome.split("_")[0]
                rosto(img, x, y + boia, R, expr, olh, boca_amp=amp, piscar=_piscada(t, n + i))
        if cena.get("galhos"):
            galhos(img, t, dur)
        _extras_aberto(img, cena, t, dur)
        if cena.get("titulo"):
            cor = {"amarelo": AMARELO, "vermelho": VERMELHO, "ciano": CIANO}.get(cena.get("cor", "amarelo"), AMARELO)
            entra = min(1.0, t / 0.35)
            rotulo(img, str(cena["titulo"]).upper(), cena.get("pilula", ""), int(H * 0.68 + (1 - entra) * 40), cor)
        return
    quem = cena.get("quem") or NOMES.get(str(cena.get("fala", "")).lower(), "terra")
    R = 820
    a = _sprite(quem, R)
    lado = float(cena.get("lado", 0))
    cx = W / 2 + lado * 180
    cy = H * 0.62 + math.sin(t * 1.1) * 10
    img.alpha_composite(a, (int(cx - a.width / 2), int(cy - a.height / 2)))
    amp = 0.0 if cena.get("ouvindo") else _amp_boca(palavras, t)
    _IRIS_ATUAL[0] = quem if quem in IRIS else quem.split("_")[0]
    rosto(img, cx, cy, R, cena.get("expr", "fala"), tuple(cena.get("olhar", (0, 0))), amp, _piscada(t, n))
    if cena.get("botao"):                                   # o botão vermelho do dilema sobe do pé da tela
        _botao(img, W / 2, H - 135 + max(0.0, 1 - t / 0.5) * 300, t)


def _pedra(d, x, y, r, ang, brilho=True):
    """Pedaço de cometa: núcleo de rocha com cauda clara apontando para trás."""
    cx, cy = math.cos(ang), math.sin(ang)
    if brilho:
        for k in range(6, 0, -1):
            L = r * (1.2 + k * 0.9)
            w = max(2, int(r * 0.25 * k))
            d.line((x, y, x - cx * L, y - cy * L), fill=(200, 230, 255, 30 + 12 * (6 - k)), width=w)
    d.ellipse((x - r, y - r * 0.85, x + r, y + r * 0.85), fill=(150, 140, 130))
    d.ellipse((x - r * 0.6, y - r * 0.6, x + r * 0.2, y), fill=(200, 192, 180))


def _extras_aberto(img: Image.Image, cena: dict, t: float, dur: float) -> None:
    """Efeitos do plano aberto. "fragmentos": a fila de pedaços do cometa descendo até o 1º astro;
    "impactos": clarões e manchas escuras no 1º astro; "pedra": [x0, y0, x1, y1] uma rocha atravessando a tela."""
    astros = cena.get("astros") or []
    if not astros:
        return
    _, ax, ay, aR, _ = astros[0][:5]
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    u = min(1.0, t / max(0.4, dur * 0.85))
    if cena.get("fragmentos"):
        ang = math.atan2(ay - (-60), ax - (W * 1.02))                # vêm de cima à direita até o planeta
        n = int(cena.get("fragmentos")) if isinstance(cena.get("fragmentos"), int) and cena.get("fragmentos") > 1 else 21
        for k in range(n):
            dist = aR * (1.05 + 0.13 * k) - u * aR * 0.6
            if dist < aR * 0.98:
                continue
            x = ax - math.cos(ang) * dist + math.sin(k * 2.3) * 14
            y = ay - math.sin(ang) * dist + math.cos(k * 1.7) * 14
            _pedra(d, x, y, max(9, int(aR * (0.085 - 0.03 * (k % 3) / 2))), ang)
    if cena.get("impactos"):
        rnd = random.Random(5)
        for k in range(7):
            px = ax + rnd.uniform(-0.5, 0.5) * aR
            py = ay + aR * (0.58 + rnd.uniform(0, 0.16))
            ini = k * 0.12
            if u < ini:
                continue
            g = min(1.0, (u - ini) / 0.15)
            rr = aR * (0.07 + 0.04 * (k % 3))
            d.ellipse((px - rr * 1.3, py - rr * 0.6, px + rr * 1.3, py + rr * 0.6), fill=(40, 24, 20, int(200 * g)))
            fl = max(0.0, 1 - (u - ini) / 0.2)
            if fl > 0:
                d.ellipse((px - rr * 2.5, py - rr * 2.5, px + rr * 2.5, py + rr * 2.5), fill=(255, 240, 200, int(220 * fl)))
    if cena.get("chuva_anel"):                             # chuva de anel: gelo descendo dos anéis para o planeta
        rnd = random.Random(9)
        for k in range(30):
            lado = -1 if k % 2 else 1
            x_ini = ax + lado * aR * rnd.uniform(1.25, 1.75)
            y_ini = ay + aR * rnd.uniform(-0.12, 0.1)
            lat = rnd.uniform(0.35, 0.75)                  # cai em latitudes médias (norte e sul)
            x_fim = ax + lado * aR * rnd.uniform(0.35, 0.6)
            y_fim = ay + (-1 if k % 4 < 2 else 1) * aR * lat * 0.85
            fase = (t * 0.7 + k / 30 + (k % 5) * 0.13) % 1.0
            x = x_ini + (x_fim - x_ini) * fase
            y = y_ini + (y_fim - y_ini) * fase
            x2 = x_ini + (x_fim - x_ini) * max(0, fase - 0.07)
            y2 = y_ini + (y_fim - y_ini) * max(0, fase - 0.07)
            d.line((x2, y2, x, y), fill=(170, 230, 255, int(240 * (1 - fase * 0.4))), width=max(4, int(aR * 0.025)))
            rg = max(5, aR * 0.022)
            d.ellipse((x - rg, y - rg, x + rg, y + rg), fill=(225, 248, 255, 250))
    if cena.get("estufa"):                                 # efeito estufa: a luz entra, o calor bate no ar grosso e volta
        for k in range(5):
            f = (t * 0.6 + k / 5) % 1.0
            ang = math.radians(-140 + k * 9)
            x0, y0 = ax + math.cos(ang) * aR * 2.6, ay + math.sin(ang) * aR * 2.6
            x1, y1 = ax + math.cos(ang) * aR * 1.0, ay + math.sin(ang) * aR * 1.0
            x, y = x0 + (x1 - x0) * min(1.0, f * 1.6), y0 + (y1 - y0) * min(1.0, f * 1.6)
            d.line((x0, y0, x, y), fill=(255, 226, 90, 230), width=max(5, int(aR * 0.03)))
            if f > 0.62:                                   # o calor volta, bate na atmosfera e não sai (seta vermelha presa)
                g = (f - 0.62) / 0.38
                a0 = ang + 0.5 + g * 1.4
                pts = [(ax + math.cos(ang + 0.1 + (a0 - ang) * j / 8) * aR * (1.0 + 0.18 * math.sin(j / 8 * math.pi)),
                        ay + math.sin(ang + 0.1 + (a0 - ang) * j / 8) * aR * (1.0 + 0.18 * math.sin(j / 8 * math.pi))) for j in range(9)]
                d.line(pts, fill=(255, 80, 50, int(240 * (1 - g * 0.3))), width=max(6, int(aR * 0.035)), joint="curve")
        for k in range(3):                                 # o ar grosso: anel alaranjado pulsando
            rr = aR * (1.12 + 0.05 * k + 0.02 * math.sin(t * 3 + k))
            d.ellipse((ax - rr, ay - rr, ax + rr, ay + rr), outline=(255, 150, 60, 110 - 30 * k), width=max(6, int(aR * 0.05)))
    if cena.get("calor"):                                  # bolhas de calor subindo do astro
        rnd = random.Random(12)
        for k in range(22):
            fase = (t * 0.5 + rnd.random()) % 1.0
            x = ax + rnd.uniform(-0.9, 0.9) * aR + math.sin(t * 3 + k) * 10
            y = ay - aR * 0.9 - fase * aR * 1.1
            r = aR * (0.03 + 0.05 * fase)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 120, 60, int(200 * (1 - fase))), width=4)
    if cena.get("vulcoes"):                                # vulcões cuspindo gás: pontos de lava no astro e nuvens cinza subindo pela borda
        rnd = random.Random(21)
        for k, (fx, fy) in enumerate([(-0.68, 0.38), (0.7, 0.36), (-0.34, 0.72), (0.3, 0.74), (-0.72, -0.32), (0.7, -0.36)]):
            px, py = ax + fx * aR, ay + fy * aR                # longe do rosto (olhos e boca ficam no meio)
            rr = aR * (0.05 + 0.03 * (k % 3)) * (1 + 0.15 * math.sin(t * 6 + k))
            d.ellipse((px - rr * 1.6, py - rr * 1.6, px + rr * 1.6, py + rr * 1.6), fill=(255, 120, 40, 90))
            d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(255, 190, 70, 230))
        for k in range(26):
            fase = (t * 0.45 + k / 26) % 1.0
            ang = math.radians(-170 + (k * 47) % 160)
            r0 = aR * (0.98 + fase * 0.55)
            x, y = ax + math.cos(ang) * r0 + math.sin(t * 2 + k) * 8, ay + math.sin(ang) * r0
            rg = aR * (0.05 + 0.09 * fase)
            d.ellipse((x - rg, y - rg, x + rg, y + rg), fill=(205, 200, 195, int(200 * (1 - fase))))
    ar = cena.get("ar_lua")                                # a atmosfera de antigamente: "nasce" (cresce), "cheio" ou "foge" (vai pro espaço)
    if ar:
        g = {"nasce": u, "cheio": 1.0, "foge": 1.0 - u}.get(ar, 1.0)
        for k in range(7):
            rr = aR * (1.03 + 0.06 * k) * (0.9 + 0.1 * g)
            d.ellipse((ax - rr, ay - rr, ax + rr, ay + rr), outline=(255, 214, 150, int((120 - 15 * k) * g)), width=max(6, int(aR * 0.06)))
        if ar == "foge":
            rnd = random.Random(33)
            for k in range(40):
                ang = rnd.uniform(0, 2 * math.pi)
                fase = (t * 0.6 + rnd.random()) % 1.0
                r0 = aR * (1.1 + fase * 1.4)
                x, y = ax + math.cos(ang) * r0, ay + math.sin(ang) * r0
                rg = max(4, aR * 0.025)
                d.ellipse((x - rg, y - rg, x + rg, y + rg), fill=(255, 220, 160, int(230 * (1 - fase))))
    if cena.get("gelo_polos"):                             # gelo escondido nas crateras de sombra dos polos
        for sy in (-1, 1):
            for k in range(5):
                px = ax + (k - 2) * aR * 0.1
                py = ay + sy * aR * (0.86 - 0.03 * abs(k - 2))
                rg = aR * 0.05 * (1 + 0.2 * math.sin(t * 4 + k))
                d.ellipse((px - rg, py - rg, px + rg, py + rg), fill=(200, 240, 255, 240), outline=(90, 170, 255, 255), width=3)
    if cena.get("sonda"):                                  # a sonda descendo de paraquedas e esquentando até ficar em brasa
        g = min(1.0, t / max(0.5, dur * 0.7))
        sx, sy = ax + aR * 0.05, ay - aR * 2.2 + g * aR * 1.15
        d.line((sx - 26, sy - 10, sx - 60, sy - 110), fill=(230, 230, 240, 220), width=3)
        d.line((sx + 26, sy - 10, sx + 60, sy - 110), fill=(230, 230, 240, 220), width=3)
        d.chord((sx - 80, sy - 160, sx + 80, sy - 60), 180, 360, fill=(240, 240, 250, 235))
        quente = int(255 * g)
        d.ellipse((sx - 34, sy - 26, sx + 34, sy + 26), fill=(min(255, 150 + quente // 2), max(60, 160 - quente // 2), max(30, 170 - quente), 255))
        d.rectangle((sx - 20, sy + 18, sx + 20, sy + 34), fill=(110, 110, 120, 255))
        if g > 0.6:
            r = 50 + 30 * math.sin(t * 9)
            d.ellipse((sx - r, sy - r, sx + r, sy + r), outline=(255, 90, 40, 160), width=6)
    if cena.get("giro"):                                   # seta curva mostrando o giro ao contrário (sentido horário) e o Sol nascendo no oeste
        rr = aR * 1.22
        a0 = (t * 90) % 360
        d.arc((ax - rr, ay - rr * 0.35, ax + rr, ay + rr * 0.35), a0, a0 + 200, fill=(70, 220, 255, 240), width=max(8, int(aR * 0.05)))
        ang = math.radians(a0 + 200)
        hx, hy = ax + math.cos(ang) * rr, ay + math.sin(ang) * rr * 0.35
        tx, ty = -math.sin(ang), math.cos(ang) * 0.35
        L = math.hypot(tx, ty) or 1
        tx, ty = tx / L, ty / L
        s_ = aR * 0.12
        d.polygon([(hx + tx * s_, hy + ty * s_), (hx - ty * s_ * 0.6, hy + tx * s_ * 0.6), (hx + ty * s_ * 0.6, hy - tx * s_ * 0.6)], fill=(70, 220, 255, 240))
    if cena.get("ventos"):                                 # ventos de Netuno: faixas de nuvem branca riscando o disco, bem rápido
        rnd = random.Random(21)
        for k in range(16):
            lat = rnd.uniform(-0.75, 0.75)
            meia = aR * math.sqrt(max(0.0, 1 - lat * lat)) * 0.95
            y = ay + lat * aR
            f = (t * (0.9 + 0.5 * rnd.random()) + rnd.random()) % 1.0
            x = ax + meia - f * meia * 2.4                           # sopram para o oeste (para a esquerda)
            L = aR * (0.25 + 0.3 * rnd.random())
            x0_, x1_ = max(ax - meia, x), min(ax + meia, x + L)
            if x1_ > x0_:
                d.line((x0_, y, x1_, y), fill=(235, 245, 255, int(200 * math.sin(math.pi * f))), width=max(4, int(aR * 0.025)))
        for k in range(8):                                         # e o vento passando por fora, na tela
            f = (t * 1.6 + k / 8) % 1.0
            y = ay + (k / 7 - 0.5) * aR * 2.6
            x = W * (1.1 - 1.3 * f)
            d.line((x, y, x + aR * 0.6, y), fill=(160, 210, 255, int(150 * math.sin(math.pi * f))), width=6)
    if cena.get("voyager"):                                # a sonda passando pelo planeta e indo embora, menor a cada instante
        g = min(1.0, t / max(0.5, dur * 0.9))
        x0, y0 = -80, ay - aR * 1.6
        x1, y1 = W + 120, ay - aR * 0.2 - aR * 1.9
        mx, my = ax + aR * 0.2, ay - aR * 1.25                      # passa por cima do polo norte (como em 1989)
        bx = (1 - g) ** 2 * x0 + 2 * (1 - g) * g * mx + g * g * x1
        by = (1 - g) ** 2 * y0 + 2 * (1 - g) * g * my + g * g * y1
        for j in range(24):                                        # rastro pontilhado
            gj = g * j / 24
            px = (1 - gj) ** 2 * x0 + 2 * (1 - gj) * gj * mx + gj * gj * x1
            py = (1 - gj) ** 2 * y0 + 2 * (1 - gj) * gj * my + gj * gj * y1
            d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(255, 214, 60, 170))
        s = 1.25 - 0.55 * g
        d.ellipse((bx - 46 * s, by - 46 * s, bx + 46 * s, by + 46 * s), fill=(235, 235, 240, 255), outline=(150, 150, 160), width=4)  # antena
        d.ellipse((bx - 14 * s, by - 14 * s, bx + 14 * s, by + 14 * s), fill=(180, 180, 190, 255))
        d.rectangle((bx - 20 * s, by + 40 * s, bx + 20 * s, by + 76 * s), fill=(150, 120, 60, 255))                       # corpo dourado
        d.line((bx + 20 * s, by + 58 * s, bx + 110 * s, by + 70 * s), fill=(210, 210, 220, 255), width=max(3, int(5 * s)))   # braço
        d.line((bx - 20 * s, by + 58 * s, bx - 90 * s, by + 96 * s), fill=(210, 210, 220, 255), width=max(3, int(5 * s)))
    if cena.get("luz"):                                    # a luz do Sol saindo da esquerda e demorando a chegar
        glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((-260, ay - 260, 140, ay + 140), fill=(255, 220, 120, 200))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(60)))
        g = min(1.0, t / max(0.5, dur * 0.85))
        xf = 60 + (ax - aR - 60) * g
        for k in range(3):
            yy = ay - 60 + k * 60
            d.line((60, yy, xf, yy + (ay - yy) * 0.3 * g), fill=(255, 226, 90, 210), width=8)
        d.ellipse((xf - 18, ay - 18, xf + 18, ay + 18), fill=(255, 250, 200, 255))
    if cena.get("orbita"):                                 # a órbita enorme em volta do Sol: o ponto anda quase nada no tempo da cena
        rx, ry = W * 0.62, aR * 1.9
        cx_, cy_ = ax - rx, ay
        glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((cx_ - 150, cy_ - 150, cx_ + 150, cy_ + 150), fill=(255, 210, 110, 230))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(45)))
        d.ellipse((cx_ - 55, cy_ - 55, cx_ + 55, cy_ + 55), fill=(255, 236, 170, 255))
        for k in range(0, 360, 6):                                  # tracejado (some atrás do planeta)
            mx_, my_ = cx_ + math.cos(math.radians(k + 1.5)) * rx, cy_ + math.sin(math.radians(k + 1.5)) * ry
            if math.hypot(mx_ - ax, my_ - ay) > aR * 1.08:
                d.arc((cx_ - rx, cy_ - ry, cx_ + rx, cy_ + ry), k, k + 3, fill=(120, 200, 255, 220), width=7)
        ang0 = -math.asin(min(1.0, aR * 1.35 / ry))                 # seta amarela na órbita, logo acima do planeta, andando devagar
        g = min(1.0, t / max(0.5, dur))
        pts = [(cx_ + math.cos(ang0 - math.radians(1.5 * j + 3 * g)) * rx, cy_ + math.sin(ang0 - math.radians(1.5 * j + 3 * g)) * ry) for j in range(7)]
        d.line(pts, fill=(255, 214, 60, 255), width=12)
        hx, hy = pts[-1]
        px_, py_ = pts[-2]
        ux, uy = hx - px_, hy - py_
        L = math.hypot(ux, uy) or 1
        ux, uy = ux / L, uy / L
        d.polygon([(hx + ux * 34, hy + uy * 34), (hx - uy * 22, hy + ux * 22), (hx + uy * 22, hy - ux * 22)], fill=(255, 214, 60, 255))
        fnt = ImageFont.truetype(str(FONTE), 46)
        d.text((cx_ + 10, cy_ + 80), "SOL", font=fnt, fill=(255, 230, 160, 230))
    if cena.get("contas"):                                 # as contas que acharam o planeta antes de alguém ver
        fnt = ImageFont.truetype(str(FONTE), 60)
        pos = [(0.06, 0.2), (0.6, 0.19), (0.1, 0.28), (0.74, 0.27), (0.06, 0.36), (0.76, 0.35), (0.4, 0.24)]   # abaixo da legenda do topo
        for k, txt in enumerate(["F = G·M·m/r²", "x²", "a³/T²", "π", "= ?", "÷", "+"]):
            x, y = W * pos[k][0], H * pos[k][1] - (t * 18 + k * 9) % 40
            alfa = int(210 * min(1.0, max(0.0, t * 2 - k * 0.2)))
            d.text((x, y), txt, font=fnt, fill=(230, 240, 255, alfa))
    fob = next((it for it in astros if str(it[0]).startswith("fobos")), None)
    if cena.get("espiral") and fob is not None:          # o caminho de Fobos descendo em espiral até Marte
        fx, fy, fR = fob[1], fob[2], fob[3]
        g = min(1.0, t / max(0.5, dur * 0.85))
        pts = []
        for j in range(60):
            f = j / 59
            a = math.atan2(fy - ay, fx - ax) + f * 2 * math.pi * 1.6
            rr = math.hypot(fx - ax, fy - ay) * (1 - f) + aR * 0.95 * f
            pts.append((ax + math.cos(a) * rr, ay + math.sin(a) * rr * (1 - 0.45 * min(1.0, f * 3))))
        vis = pts[: max(2, int(len(pts) * g))]
        for j in range(0, len(vis) - 1, 2):
            d.line(vis[j] + vis[j + 1], fill=(255, 80, 60, 235), width=9)
        hx, hy = vis[-1]
        px_, py_ = vis[-2]
        ux, uy = hx - px_, hy - py_
        L = math.hypot(ux, uy) or 1
        ux, uy = ux / L, uy / L
        d.polygon([(hx + ux * 36, hy + uy * 36), (hx - uy * 24, hy + ux * 24), (hx + uy * 24, hy - ux * 24)], fill=(255, 80, 60, 255))
    if cena.get("stickney") and fob is not None:         # anel pulsando em volta da cratera Stickney
        fx, fy, fR = fob[1], fob[2], fob[3]
        sx, sy = fx + fR * 0.74, fy + fR * 0.28
        for k in range(2):
            rr = fR * (0.36 + 0.05 * k + 0.03 * math.sin(t * 6))
            d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), outline=(255, 214, 40, 240 - 80 * k), width=max(6, int(fR * 0.03)))
        d.line((sx + fR * 0.3, sy + fR * 0.3, sx + fR * 0.75, sy + fR * 0.75), fill=(255, 214, 40, 240), width=max(6, int(fR * 0.03)))
    if cena.get("anel"):                                 # pedaços se espalhando e formando um anel em volta do 1º astro
        g = min(1.0, t / max(0.5, dur * 0.8))
        rnd = random.Random(14)
        for k in range(160):
            a0 = rnd.uniform(0, 2 * math.pi)
            a = a0 * g + (1 - g) * (-0.6 + rnd.uniform(-0.25, 0.25)) + t * 0.35
            rr = aR * (1.45 + rnd.uniform(-0.12, 0.12))
            x, y = ax + math.cos(a) * rr, ay + math.sin(a) * rr * 0.28
            if math.sin(a) < 0 and abs(x - ax) < aR * 0.98:
                continue                                         # atrás do planeta
            r = rnd.uniform(3, 8)
            c = rnd.randint(110, 170)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(c, c - 10, c - 20, 235))
    for item in cena.get("eixos") or []:                   # eixo de giro tracejado: [índice do astro, graus a partir da vertical]
        i_, graus = item[0], item[1]
        if i_ >= len(astros):
            continue
        ex, ey, eR = astros[i_][1], astros[i_][2], astros[i_][3]
        g = min(1.0, t / 0.6)
        ang = math.radians(graus)
        L = eR * 1.55 * g
        ux, uy = math.sin(ang), -math.cos(ang)
        for j in range(-10, 10):
            f0, f1 = j / 10, (j + 0.55) / 10
            d.line((ex + ux * L * f0, ey + uy * L * f0, ex + ux * L * f1, ey + uy * L * f1), fill=(255, 214, 60, 240), width=max(6, int(eR * 0.035)))
        hx, hy = ex + ux * L, ey + uy * L
        s_ = max(16, eR * 0.1)
        d.polygon([(hx + ux * s_, hy + uy * s_), (hx - uy * s_ * 0.6, hy + ux * s_ * 0.6), (hx + uy * s_ * 0.6, hy - ux * s_ * 0.6)], fill=(255, 214, 60, 250))
    if cena.get("fusos"):                                  # meridianos (fusos) sobre o 1º astro e a faixa amarela da meia-noite andando
        cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cam)
        for k in range(-5, 6):
            ph = k * math.pi / 12
            rx = abs(math.sin(ph)) * aR
            dc.ellipse((ax + math.sin(ph) * 0 - rx, ay - aR, ax + rx, ay + aR), outline=(255, 255, 255, 90), width=3)
        ph = -math.pi / 2 + math.pi * min(1.0, t / max(0.5, dur * 0.95))
        xm = ax + math.sin(ph) * aR
        hw = max(10, aR * 0.07 * (0.3 + abs(math.cos(ph))))
        dc.rectangle((xm - hw, ay - aR, xm + hw, ay + aR), fill=(255, 214, 60, 105))
        mk = Image.new("L", img.size, 0)
        ImageDraw.Draw(mk).ellipse((ax - aR, ay - aR, ax + aR, ay + aR), fill=255)
        cam.putalpha(Image.fromarray(np.minimum(np.asarray(cam.split()[3]), np.asarray(mk))))
        img.alpha_composite(cam)
    if cena.get("pino"):                                   # alfinete vermelho pulsando num ponto do 1º astro: [fx, fy] em raios
        px_, py_ = ax + cena["pino"][0] * aR, ay + cena["pino"][1] * aR
        pr = aR * 0.09
        for k in range(2):
            ff = ((t * 0.9 + k * 0.5) % 1.0)
            rr = pr * (1.2 + ff * 2.5)
            d.ellipse((px_ - rr, py_ - rr, px_ + rr, py_ + rr), outline=(255, 70, 70, int(220 * (1 - ff))), width=5)
        d.polygon([(px_ - pr * 0.8, py_ - pr * 1.6), (px_ + pr * 0.8, py_ - pr * 1.6), (px_, py_)], fill=(220, 30, 40, 255))
        d.ellipse((px_ - pr, py_ - pr * 2.6, px_ + pr, py_ - pr * 0.8), fill=(235, 40, 50, 255), outline=(255, 255, 255, 255), width=3)
    if cena.get("jatos") or any(str(x[0]) == "encelado_jatos" for x in astros):   # jatos de gelo saindo do polo sul
        jx, jy, jR = ax, ay, aR
        for it in astros:
            if str(it[0]) == "encelado_jatos":
                jx, jy, jR = it[1], it[2], it[3]
        cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cam)
        rnd = random.Random(77)
        for k in range(7):                                 # leque de jatos (cones claros)
            a = math.pi / 2 + (k - 3) * 0.16
            x0, y0 = jx + jR * (k - 3) * 0.1, jy + jR * 0.88
            L = jR * (1.5 + 0.3 * math.sin(t * 3 + k))
            w = jR * 0.16
            dc.polygon([(x0 - jR * 0.025, y0), (x0 + jR * 0.025, y0), (x0 + math.cos(a) * L + w, y0 + math.sin(a) * L),
                        (x0 + math.cos(a) * L - w, y0 + math.sin(a) * L)], fill=(225, 240, 255, 120))
        img.alpha_composite(cam.filter(ImageFilter.GaussianBlur(max(3, jR * 0.06))))
        for k in range(40):                                # grãos de gelo voando
            a = math.pi / 2 + rnd.uniform(-0.55, 0.55)
            f = (t * rnd.uniform(0.5, 0.9) + rnd.random()) % 1.0
            L = jR * (0.9 + f * 1.6)
            x, y = jx + math.cos(a) * L, jy + jR * 0.3 + math.sin(a) * L
            r = rnd.uniform(2, 5)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 245, 255, int(230 * (1 - f))))
    if cena.get("polo_norte"):                             # a calota de gelo no alto do 1º astro e o "poste" listrado do Polo Norte
        cam = Image.new("RGBA", img.size, (0, 0, 0, 0))   # (o gelo balança: ele boia no mar)
        dc = ImageDraw.Draw(cam)
        sx = math.sin(t * 1.6) * aR * 0.03 + (aR * 0.12 * min(1.0, t / max(0.5, dur)) if cena.get("polo_norte") == "deriva" else 0)
        cy_ = ay - aR * 0.86
        dc.ellipse((ax - aR * 0.5 + sx, cy_ - aR * 0.16, ax + aR * 0.5 + sx, cy_ + aR * 0.16), fill=(240, 248, 255, 245))
        dc.ellipse((ax - aR * 0.38 + sx, cy_ - aR * 0.1, ax + aR * 0.3 + sx, cy_ + aR * 0.08), fill=(210, 228, 245, 255))
        px_, top = ax + sx, cy_ - aR * 0.55
        wp = aR * 0.035
        n = 7
        for k in range(n):                                 # poste listrado vermelho e branco
            y0 = top + (cy_ - top) * k / n
            y1 = top + (cy_ - top) * (k + 1) / n
            dc.rectangle((px_ - wp, y0, px_ + wp, y1), fill=(220, 30, 40, 255) if k % 2 == 0 else (250, 250, 250, 255))
        dc.ellipse((px_ - wp * 2, top - wp * 3.6, px_ + wp * 2, top + wp * 0.4), fill=(255, 214, 60, 255))
        img.alpha_composite(cam)
    if cena.get("neve"):                                   # neve caindo na tela toda: "cubos" (gelo seco: cubinhos girando),
        tipo = cena["neve"]                                # "agua" (flocos de 6 pontas) ou "some" (flocos que viram gás na descida)
        g = min(1.0, t / 0.4)
        rnd = random.Random(57)
        y_fim = H * 0.64                                   # acima do título do plano aberto
        for k in range(34):
            fx = rnd.uniform(40, W - 40) + math.sin(t * 1.4 + k) * 18
            vel = rnd.uniform(90, 170)
            fy = 470 + ((t * vel + rnd.random() * (y_fim - 470)) % (y_fim - 470))
            al = g
            if tipo == "some":                             # some na metade de baixo: vira vapor antes do chão
                al *= max(0.0, min(1.0, (y_fim - 120 - fy) / 160))
                if 0 < al < 0.6:                           # fiapo de vapor onde o floco some
                    d.ellipse((fx - 22, fy - 8, fx + 22, fy + 8), fill=(220, 235, 255, int(70 * al)))
            if al <= 0.02:
                continue
            r = rnd.uniform(12, 22)
            if tipo == "cubos":                            # cubinho em 3D (3 faces: topo claro, lados mais escuros), balançando
                a0 = math.sin(t * rnd.uniform(1.5, 3.0) + k) * 0.5 - math.pi / 2
                v = [(fx + math.cos(a0 + q * math.pi / 3) * r, fy + math.sin(a0 + q * math.pi / 3) * r) for q in range(6)]
                c0 = (fx, fy)
                A = int(245 * al)
                d.polygon([c0, v[5], v[0], v[1]], fill=(240, 248, 255, A))
                d.polygon([c0, v[1], v[2], v[3]], fill=(170, 205, 240, A))
                d.polygon([c0, v[3], v[4], v[5]], fill=(120, 160, 215, A))
                d.polygon(v, outline=(80, 120, 190, A))
            else:
                for q in range(3):                         # floco de 6 pontas
                    aq = q * math.pi / 3 + t * 0.8 + k
                    d.line((fx - math.cos(aq) * r, fy - math.sin(aq) * r, fx + math.cos(aq) * r, fy + math.sin(aq) * r),
                           fill=(235, 245, 255, int(240 * al)), width=3)
    if cena.get("diamantes"):                              # chuva de diamantes: pedrinhas lapidadas brilhando, caindo devagar (Netuno/Urano)
        g = min(1.0, t / 0.4)
        rnd = random.Random(83)
        y_fim = H * 0.64
        for k in range(30):
            fx = rnd.uniform(50, W - 50) + math.sin(t * 1.1 + k) * 12
            vel = rnd.uniform(70, 140)
            fy = 470 + ((t * vel + rnd.random() * (y_fim - 470)) % (y_fim - 470))
            r = rnd.uniform(14, 26)
            A = int(245 * g)
            topo, meio, base_ = (fx, fy - r * 0.55), fy - r * 0.15, (fx, fy + r * 0.85)
            e, dd = (fx - r * 0.7, meio), (fx + r * 0.7, meio)
            d.polygon([topo, e, (fx, meio)], fill=(235, 250, 255, A))            # coroa (faces claras)
            d.polygon([topo, (fx, meio), dd], fill=(170, 225, 255, A))
            d.polygon([e, (fx, meio), base_], fill=(120, 200, 250, A))          # pavilhão (faces mais escuras)
            d.polygon([(fx, meio), dd, base_], fill=(80, 160, 235, A))
            d.polygon([topo, dd, base_, e], outline=(255, 255, 255, A))
            if (int(t * 6) + k) % 5 == 0:                                       # brilho piscando
                br = r * 0.9
                d.line((fx - br, fy - r * 0.2, fx + br, fy - r * 0.2), fill=(255, 255, 255, A), width=3)
                d.line((fx, fy - r * 0.2 - br, fx, fy - r * 0.2 + br), fill=(255, 255, 255, A), width=3)
    if cena.get("escuro"):                                 # o lado longe do Sol no inverno escuro (metade direita do 1º astro)
        g = min(1.0, t / max(0.5, dur * 0.6))
        sombra = Image.new("RGBA", img.size, (0, 0, 0, 0))
        norte = cena.get("escuro") == "norte"              # "norte": a metade de cima no escuro (noite polar no Ártico)
        if norte:
            msk = Image.new("L", img.size, 0)
            ImageDraw.Draw(msk).ellipse((ax - aR * 1.02, ay - aR * 1.02, ax + aR * 1.02, ay + aR * 1.02), fill=255)
            ImageDraw.Draw(msk).rectangle((0, ay + aR * 0.12, W, H), fill=0)
            sombra.paste((2, 4, 18, int(228 * g)), (0, 0), msk)
        else:
            ImageDraw.Draw(sombra).ellipse((ax - aR * 0.05, ay - aR * 1.02, ax + aR * 1.03, ay + aR * 1.02), fill=(2, 4, 18, int(205 * g)))
        img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(aR * 0.08)))
        rnd = random.Random(31)
        for k in range(26):                                # flocos de frio caindo no lado escuro
            fx = ax + aR * (rnd.uniform(-0.9, 0.9) if norte else rnd.uniform(0.15, 1.1))
            fy = (ay - aR * 1.1 + ((t * rnd.uniform(40, 90) + rnd.random() * aR) % (aR * 1.05))) if norte else \
                 ay - aR * 1.1 + ((t * rnd.uniform(40, 90) + rnd.random() * aR * 2.2) % (aR * 2.2))
            r = rnd.uniform(3, 7)
            d.ellipse((fx - r, fy - r, fx + r, fy + r), fill=(200, 235, 255, int(200 * g)))
    if cena.get("batida"):                                 # um corpo do tamanho da Terra vindo de [x0, y0] e batendo no 1º astro
        x0, y0, rb_ = cena["batida"]
        g = min(1.0, t / max(0.5, dur * 0.85)) ** 2
        ang = math.atan2(ay - y0, ax - x0)
        x1, y1 = ax - math.cos(ang) * (aR + rb_ * 0.6), ay - math.sin(ang) * (aR + rb_ * 0.6)
        x, y = x0 + (x1 - x0) * g, y0 + (y1 - y0) * g
        for k in range(8, 0, -1):                          # rastro de fogo
            L = rb_ * (0.6 + k * 0.45)
            d.line((x, y, x - math.cos(ang) * L, y - math.sin(ang) * L), fill=(255, 120 + k * 12, 40, 26 + 10 * (8 - k)), width=max(4, int(rb_ * 0.22 * k / 4)))
        d.ellipse((x - rb_, y - rb_, x + rb_, y + rb_), fill=(120, 100, 88, 255))
        d.ellipse((x - rb_ * 0.85, y - rb_ * 0.9, x + rb_ * 0.45, y + rb_ * 0.4), fill=(160, 140, 122, 255))
        rnd = random.Random(4)
        for k in range(6):                                 # crateras
            cx_, cy_ = x + rnd.uniform(-0.5, 0.5) * rb_, y + rnd.uniform(-0.5, 0.5) * rb_
            rr = rb_ * rnd.uniform(0.08, 0.16)
            d.ellipse((cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr), fill=(95, 80, 70, 255))
        if g > 0.92:                                       # o choque
            f = (g - 0.92) / 0.08
            for k in range(3):
                r = aR * (0.2 + 0.5 * f) * (1 + k * 0.35)
                d.ellipse((x1 - r, y1 - r, x1 + r, y1 + r), fill=(255, 220 - k * 50, 150 - k * 50, int((170 - k * 50) * f)))
    if cena.get("arvores"):                                # pinheiros nascendo em volta do alto do 1º astro (as "árvores da Lua")
        nA = int(cena["arvores"]) if isinstance(cena["arvores"], int) and not isinstance(cena["arvores"], bool) else 7
        luzes = bool(cena.get("luzinhas"))                 # luzinhas de Natal piscando nos pinheiros
        for k in range(nA):
            ang = -math.pi / 2 + (k - (nA - 1) / 2) * (1.9 / max(1, nA - 1))
            g = min(1.0, max(0.0, (t - k * 0.12) / max(0.4, dur * 0.45)))
            g = 1 - (1 - g) ** 3
            if g <= 0.01:
                continue
            ux, uy = math.cos(ang), math.sin(ang)
            bx, by = ax + ux * aR * 0.97, ay + uy * aR * 0.97
            Ht = aR * (0.46 + 0.08 * ((k * 7) % 3)) * g
            Lw = Ht * 0.42
            px, py = -uy, ux                               # perpendicular (largura)
            d.line((bx, by, bx + ux * Ht * 0.25, by + uy * Ht * 0.25), fill=(110, 70, 40, 255), width=max(3, int(Lw * 0.22)))
            for q in range(3):                             # 3 andares de folhas, do largo (embaixo) ao fino (em cima)
                b0 = Ht * (0.18 + q * 0.24)
                tp = Ht * (0.55 + q * 0.22)
                w = Lw * (1.0 - q * 0.25)
                verde = (30 + q * 12, 120 + q * 18, 60 + q * 8, 255)
                d.polygon([(bx + ux * b0 + px * w, by + uy * b0 + py * w), (bx + ux * b0 - px * w, by + uy * b0 - py * w),
                           (bx + ux * tp, by + uy * tp)], fill=verde)
                d.line((bx + ux * b0 + px * w, by + uy * b0 + py * w, bx + ux * tp, by + uy * tp), fill=(20, 70, 40, 255), width=2)
            if luzes and g > 0.8:
                for q in range(5):
                    s = 0.25 + q * 0.13
                    off = (0.5 - ((q * 37) % 10) / 10) * Lw * (1.1 - s)
                    lx, ly = bx + ux * Ht * s + px * off, by + uy * Ht * s + py * off
                    on = (int(t * 4) + q + k) % 3 != 0
                    cor = [(255, 70, 70), (255, 214, 40), (90, 200, 255)][(q + k) % 3]
                    r = max(3, aR * 0.022)
                    d.ellipse((lx - r, ly - r, lx + r, ly + r), fill=cor + ((255,) if on else (90,)))
            if g >= 1 and luzes:                           # estrela no topo
                sx_, sy_ = bx + ux * Ht * 1.0, by + uy * Ht * 1.0
                r = aR * 0.05
                d.polygon([(sx_ + math.cos(-math.pi / 2 + q * math.pi / 5) * (r if q % 2 == 0 else r * 0.45),
                            sy_ + math.sin(-math.pi / 2 + q * math.pi / 5) * (r if q % 2 == 0 else r * 0.45)) for q in range(10)],
                          fill=(255, 220, 60, 255))
    if cena.get("sementes"):                               # a capsulinha com as sementes dando voltas no 1º astro (a Lua): [raio_x, raio_y, voltas]
        rx_, ry_, vol = cena["sementes"]
        for k in range(0, 360, 8):
            d.arc((ax - rx_, ay - ry_, ax + rx_, ay + ry_), k, k + 4, fill=(255, 214, 60, 170), width=5)
        ang = math.pi * 0.1 + 2 * math.pi * vol * min(1.0, t / max(0.4, dur * 0.9))
        cx_, cy_ = ax + math.cos(ang) * rx_, ay + math.sin(ang) * ry_
        atras = math.sin(ang) < 0 and abs(math.cos(ang)) * rx_ < aR * 0.95   # passa atrás do astro na metade de cima
        if not atras:
            dirx, diry = -math.sin(ang) * rx_, math.cos(ang) * ry_
            nn = math.hypot(dirx, diry) or 1
            dirx, diry = dirx / nn, diry / nn
            s = 58
            for k in range(6, 0, -1):                      # rastro
                d.line((cx_, cy_, cx_ - dirx * s * (0.8 + k * 0.5), cy_ - diry * s * (0.8 + k * 0.5)), fill=(200, 230, 255, 30 + 14 * (6 - k)), width=6 + k * 2)
            d.polygon([(cx_ + dirx * s, cy_ + diry * s), (cx_ - dirx * s * 0.6 - diry * s * 0.75, cy_ - diry * s * 0.6 + dirx * s * 0.75),
                       (cx_ - dirx * s * 0.6 + diry * s * 0.75, cy_ - diry * s * 0.6 - dirx * s * 0.75)], fill=(215, 220, 230, 255), outline=(120, 130, 150, 255))
            for q in range(4):                             # sementinhas brilhando em volta
                a2 = t * 3 + q * math.pi / 2
                ex_, ey_ = cx_ + math.cos(a2) * s * 1.3, cy_ + math.sin(a2) * s * 1.3
                d.ellipse((ex_ - 14, ey_ - 9, ex_ + 14, ey_ + 9), fill=(170, 120, 60, 255), outline=(255, 230, 150, 255), width=2)
    if cena.get("balanca"):                                # balança de banheiro com o número subindo: [x, y, de, até, "KG"]
        bx, by, de, ate = cena["balanca"][:4]
        un = cena["balanca"][4] if len(cena["balanca"]) > 4 else "KG"
        g = min(1.0, max(0.0, (t - 0.2) / max(0.4, dur * 0.6)))
        g = 1 - (1 - g) ** 2
        val = de + (ate - de) * g
        bw, bh = 300, 230
        d.rounded_rectangle((bx - bw / 2 + 8, by - bh / 2 + 12, bx + bw / 2 + 8, by + bh / 2 + 12), radius=46, fill=(0, 0, 0, 110))
        d.rounded_rectangle((bx - bw / 2, by - bh / 2, bx + bw / 2, by + bh / 2), radius=46, fill=(235, 238, 245, 255), outline=(150, 160, 180, 255), width=5)
        d.rounded_rectangle((bx - bw * 0.36, by - bh * 0.36, bx + bw * 0.36, by - bh * 0.02), radius=14, fill=(25, 35, 45, 255))
        fnt = ImageFont.truetype(str(FONTE), 56)
        txt = f"{int(round(val))} {un}"
        cor = (255, 80, 70, 255) if g > 0.97 and ate > de else (120, 255, 170, 255)
        d.text((bx - fnt.getlength(txt) / 2, by - bh * 0.33), txt, font=fnt, fill=cor)
        for q in (-1, 1):                                  # marcas dos pés
            d.rounded_rectangle((bx + q * bw * 0.2 - 34, by + bh * 0.08, bx + q * bw * 0.2 + 34, by + bh * 0.4), radius=30, fill=(200, 205, 215, 255))
    if cena.get("cumes"):                                  # serra no pé da tela com os picos ganhando geada branca (Plutão)
        g = min(1.0, max(0.0, (t - 0.15) / max(0.4, dur * 0.7)))
        rnd = random.Random(21)
        base = H * 0.665
        picos = [(x, base - rnd.uniform(170, 330)) for x in range(-60, W + 120, 150)]
        cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cam)
        for i, (x, y) in enumerate(picos):
            larg = rnd.uniform(130, 190)
            dc.polygon([(x - larg, base), (x, y), (x + larg, base)], fill=(92, 62, 52, 255))
            dc.polygon([(x, y), (x + larg, base), (x + larg * 0.25, base)], fill=(66, 42, 38, 255))   # lado na sombra
            if cena.get("cumes") != "sem_geada":
                cap = (base - y) * (0.12 + 0.30 * g)       # a geada desce do pico conforme o tempo passa
                f = cap / (base - y)
                ponta = [(x - larg * f, y + cap), (x, y), (x + larg * f, y + cap)]
                for q in range(4):                         # borda irregular
                    ponta.insert(1, (x - larg * f * (1 - (q + 1) / 5), y + cap * (0.75 + 0.2 * ((q * 3) % 2))))
                dc.polygon(ponta, fill=(240, 244, 255, 255))
        dc.rectangle((0, base - 2, W, base + 40), fill=(70, 46, 40, 255))
        for k in range(12):                                # névoa azulada no pé da serra (profundidade)
            yy = base - 4 - k * 6
            dc.rectangle((0, yy - 6, W, yy), fill=(150, 175, 215, int(60 * (1 - k / 12))))
        img.alpha_composite(cam)
        for k in range(14 if cena.get("cumes") != "sem_geada" else 0):   # brilhinhos da geada
            x, y = picos[k % len(picos)]
            a = (math.sin(t * 3 + k) + 1) / 2
            r = 6 + 5 * a
            d.line((x - r, y + 20, x + r, y + 20), fill=(255, 255, 255, int(220 * a * g)), width=3)
            d.line((x, y + 20 - r, x, y + 20 + r), fill=(255, 255, 255, int(220 * a * g)), width=3)
    if cena.get("terrinhas"):                              # Terrinhas enchendo o 1º astro (quantas cabem dentro), com o contador
        total = int(cena["terrinhas"]) if not isinstance(cena["terrinhas"], bool) else 1300
        g = min(1.0, max(0.0, (t - 0.15) / max(0.4, dur * 0.75)))
        rnd = random.Random(13)
        r = max(9, aR * 0.055)
        pts = []
        for k in range(900):
            px_, py_ = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
            if px_ * px_ + py_ * py_ < 0.8:
                pts.append((ax + px_ * aR, ay + py_ * aR))
        pts.sort(key=lambda p: -p[1])                      # enchem de baixo para cima
        for k, (x, y) in enumerate(pts[: int(len(pts) * g)]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=(40, 110, 230, 235), outline=(255, 255, 255, 120))
            d.ellipse((x - r * 0.5, y - r * 0.4, x + r * 0.1, y + r * 0.3), fill=(70, 170, 80, 235))
        fnt = ImageFont.truetype(str(FONTE), 92)
        txt = f"{int(total * g):,}".replace(",", ".") + " TERRAS"
        d.text((W / 2 - fnt.getlength(txt) / 2, ay - aR - 130), txt, font=fnt, fill=(255, 214, 60, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
    if cena.get("seta_quente"):                            # termômetro de altura: seta subindo "MAIS QUENTE" (Plutão: ar esquenta com a altura)
        x0 = cena["seta_quente"] if isinstance(cena["seta_quente"], (int, float)) and not isinstance(cena["seta_quente"], bool) else W * 0.80
        g = min(1.0, t / max(0.4, dur * 0.5))
        y1, y0 = H * 0.31, H * 0.62
        ym = y0 - (y0 - y1) * g
        for k in range(30):
            yy = y0 - (y0 - ym) * k / 30
            f = k / 30
            d.line((x0 - 22, yy, x0 + 22, yy), fill=(int(80 + 175 * f), int(160 - 60 * f), int(255 - 215 * f), 255), width=int((y0 - ym) / 30) + 2)
        d.polygon([(x0 - 48, ym + 10), (x0 + 48, ym + 10), (x0, ym - 60)], fill=(255, 90, 50, 255))
        fnt = ImageFont.truetype(str(FONTE), 64)
        for i, ch in enumerate(("+ QUENTE",)):
            d.text((min(W - 110 - fnt.getlength(ch), x0 - fnt.getlength(ch) / 2), ym - 120), ch, font=fnt, fill=(255, 120, 70, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255))
    if cena.get("tres_marias"):                            # as Três Marias (cinturão de Órion) e a linha tracejada apontando para o 1º astro
        pts = [(W * 0.12, H * 0.31), (W * 0.20, H * 0.335), (W * 0.28, H * 0.36)]
        for k, (x, y) in enumerate(pts):
            br = 0.75 + 0.25 * math.sin(t * 5 + k)
            d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=(170, 200, 255, int(70 * br)))
            d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(235, 242, 255, 255))
            d.line((x - 30, y, x + 30, y), fill=(235, 242, 255, 200), width=3)
            d.line((x, y - 30, x, y + 30), fill=(235, 242, 255, 200), width=3)
        x0, y0 = pts[-1][0] + 40, pts[-1][1] + 14
        x1, y1 = ax - aR * 0.95, ay - aR * 0.3
        g = min(1.0, t / max(0.4, dur * 0.6))
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        for k in range(0, int(L * g), 36):
            d.line((x0 + ux * k, y0 + uy * k, x0 + ux * min(k + 20, L * g), y0 + uy * min(k + 20, L * g)), fill=(255, 214, 60, 255), width=9)
        if g >= 1.0:
            hx, hy = x1, y1
            d.polygon([(hx + ux * 30, hy + uy * 30), (hx - uy * 22, hy + ux * 22), (hx + uy * 22, hy - ux * 22)], fill=(255, 214, 60, 255))
    if cena.get("agua"):                                   # banheira gigante: água azul cobrindo a parte de baixo do 1º astro (ele boiando)
        topo = ay + aR * 0.58 + math.sin(t * 2.2) * aR * 0.04
        fundo = min(H * 0.66, ay + aR * 1.7)
        larg = W * 0.92
        x0, x1 = W / 2 - larg / 2, W / 2 + larg / 2
        pts = [(x0, fundo)] + [(x0 + larg * k / 40, topo + math.sin(k * 0.7 + t * 3) * 10) for k in range(41)] + [(x1, fundo)]
        d.polygon(pts, fill=(60, 150, 235, 150))
        for k in range(41):
            x = x0 + larg * k / 40
            d.line((x, topo + math.sin(k * 0.7 + t * 3) * 10, x + larg / 40, topo + math.sin((k + 1) * 0.7 + t * 3) * 10), fill=(200, 235, 255, 230), width=6)
        d.rounded_rectangle((x0 - 18, topo - 30, x0 + 6, fundo + 20), 10, fill=(245, 245, 250, 255))     # borda da banheira
        d.rounded_rectangle((x1 - 6, topo - 30, x1 + 18, fundo + 20), 10, fill=(245, 245, 250, 255))
        d.rounded_rectangle((x0 - 18, fundo, x1 + 18, fundo + 26), 12, fill=(245, 245, 250, 255))
    if cena.get("cores"):                                  # pisca-pisca colorido: o ar da Terra separando as cores da luz da estrela
        paleta = [(255, 80, 80), (255, 200, 60), (80, 220, 120), (80, 160, 255), (200, 110, 255)]
        cr = paleta[int(t * 7) % len(paleta)]
        for k in range(8):
            ang = k * math.pi / 4 + t * 0.6
            L = aR * (1.35 + 0.25 * math.sin(t * 9 + k))
            d.line((ax + math.cos(ang) * aR * 1.08, ay + math.sin(ang) * aR * 1.08, ax + math.cos(ang) * L, ay + math.sin(ang) * L),
                   fill=cr + (230,), width=10)
    if cena.get("pedra"):
        x0, y0, x1, y1 = cena["pedra"]
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        _pedra(d, x, y, 26, math.atan2(y1 - y0, x1 - x0))
        for k in range(14):                                          # rastro curvo de onde veio
            g = k / 14 * u
            d.ellipse((x0 + (x1 - x0) * g - 4, y0 + (y1 - y0) * g - 4, x0 + (x1 - x0) * g + 4, y0 + (y1 - y0) * g + 4),
                      fill=(255, 214, 40, 160))
    img.alpha_composite(camada.filter(ImageFilter.GaussianBlur(0.6)))


def _botao(img: Image.Image, x: float, y: float, t: float) -> None:
    d = ImageDraw.Draw(img)
    brilho = 0.5 + 0.5 * math.sin(t * 6)
    halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((x - 260, y - 150, x + 260, y + 130), fill=(255, 40, 40, int(70 + 60 * brilho)))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(40)))
    d.rounded_rectangle((x - 210, y + 10, x + 210, y + 110), 30, fill=(60, 62, 72), outline=(20, 20, 26), width=6)
    d.ellipse((x - 150, y - 70, x + 150, y + 60), fill=(150, 15, 20), outline=(20, 10, 12), width=6)
    d.ellipse((x - 150, y - 110, x + 150, y + 30), fill=(235, 40, 40), outline=(20, 10, 12), width=6)
    d.ellipse((x - 90, y - 92, x - 10, y - 60), fill=(255, 150, 150))


def quadro_fala(quem: str, expr: str, linhas, olhar=(0, 0), lado: int = 0) -> Image.Image:
    """Close gigante: o astro ocupa a tela e vaza pelas bordas."""
    img = _ceu(W, H).convert("RGBA")
    R = 820
    a = astro(quem, R)
    cx, cy = W / 2 + lado * 180, H * 0.60
    img.alpha_composite(a, (int(cx - a.width / 2), int(cy - a.height / 2)))
    rosto(img, cx, cy, R, expr, olhar)
    legenda(img, linhas)
    return img.convert("RGB")


def quadro_aberto(cena: list[tuple[str, float, float, int, str | None]], titulo: str, pilula: str, cor=AMARELO) -> Image.Image:
    """Plano aberto: lista de (astro, x, y, raio, expressão ou None)."""
    img = _ceu(W, H).convert("RGBA")
    for nome, x, y, R, expr in cena:
        a = astro(nome, R)
        img.alpha_composite(a, (int(x - a.width / 2), int(y - a.height / 2)))
        if expr:
            rosto(img, x, y, R, expr)
    rotulo(img, titulo, pilula, int(H * 0.52), cor)
    return img.convert("RGB")


def prova(saida: str = "/tmp/astros_prova.jpg") -> None:
    q = [
        quadro_fala("lua", "triste", [("TERRA, EU VOU", (255, 255, 255)), ("EMBORA", AMARELO)], olhar=(-0.6, 0.2)),
        quadro_fala("terra", "choque", [("COMO", (255, 255, 255)), ("ASSIM?!", VERMELHO)], olhar=(0.6, -0.2)),
        quadro_aberto([("terra", 330, 700, 170, "triste"), ("lua", 800, 560, 60, "triste")],
                      "3,8 CM POR ANO", "a Lua se afasta um pouquinho todo ano"),
        quadro_fala("sol", "tedio", [("METADE DA", (255, 255, 255)), ("MINHA VIDA", AMARELO)]),
    ]
    t = Image.new("RGB", (W * 4 // 3, H // 3))
    for i, im in enumerate(q):
        t.paste(im.resize((W // 3, H // 3)), (i * W // 3, 0))
    t.save(saida, quality=90)
    print(saida)


if __name__ == "__main__":
    if sys.argv[1:2] == ["prova"]:
        prova()
