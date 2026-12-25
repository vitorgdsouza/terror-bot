"""Thumbs do canal E Se Fosse Real? (ciência). Separado do terror: identidade própria, nada de cenário ou frase do outro canal.

Usa um quadro do próprio vídeo (a cena marcada com "thumb": true, ou a primeira cena com desenho) e escreve por cima
a frase curta de "thumb_texto" (ex.: "PULARIA|NESSE BURACO?"), em branco e amarelo, com o selo do canal embaixo.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
FONTE = RAIZ / "assets" / "fontes" / "Poppins-Bold.ttf"
AMARELO, BRANCO, AZUL = (255, 196, 40), (250, 250, 252), (90, 215, 255)
SO_TEXTO = {"texto", "preto", "numero", "regra"}


def _cena(r: dict) -> tuple[dict, int]:
    cenas = r["cenas"]
    i = next((k for k, c in enumerate(cenas) if c.get("thumb")), None)
    if i is None:
        i = next((k for k, c in enumerate(cenas) if c.get("quadro") not in SO_TEXTO), 0)
    return cenas[i], i


def _fonte(txt: str, larg: float, max_px: int) -> ImageFont.FreeTypeFont:
    px = max_px
    while px > 40 and ImageFont.truetype(str(FONTE), px).getlength(txt) > larg:
        px -= 4
    return ImageFont.truetype(str(FONTE), px)


def _escreve(d, x, y, txt, f, cor):
    for dx, dy in ((0, 10), (6, 6), (-4, 4), (4, -2)):
        d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=cor, stroke_width=4, stroke_fill=(0, 0, 0))


def quadro_do_video(r: dict) -> Image.Image:
    from .voce import quadro
    c, i = _cena(r)
    c = dict(c, _paleta=r.get("paleta", "ciencia"), _hora=None, _parte=None, alerta=False, susto=False, texto_topo=None,
             _personagem=r.get("personagem"))
    if r.get("personagem") == "explorador":
        from .voce import protagonista_de
        c["_protagonista"] = protagonista_de(r)
    dur = float(c.get("thumb_t", 3.0))
    img = quadro(c, dur * float(c.get("thumb_momento", 0.7)), dur, 7 + i).convert("RGB")
    return ImageEnhance.Contrast(ImageEnhance.Brightness(img).enhance(1.12)).enhance(1.08)


def _ceu(W: int, H: int) -> Image.Image:
    import random
    yy, xx = np.mgrid[0:H, 0:W].astype("float32")
    d = np.sqrt(((xx / W - 0.5) * 1.2) ** 2 + (yy / H - 0.58) ** 2)
    a = np.array([6, 10, 32]) + np.array([20, 38, 95]) * np.exp(-d * 3.0)[..., None]
    img = Image.fromarray(a.clip(0, 255).astype("uint8"))
    dr, rnd = ImageDraw.Draw(img), random.Random(3)
    for _ in range(260):
        x, y, rr = rnd.random() * W, rnd.random() * H, rnd.choice([1, 1, 2, 2, 3])
        c = rnd.randint(150, 255)
        dr.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(c, c, 255))
    return img


ARTE_HORIZONTAL = {"conversa_jupiter", "incursao", "conversa", "venus", "lua_some", "sem_traje", "buraco_negro", "fermi", "bussola", "sinal", "megatsunami", "raio", "tunguska"}                               # artes que têm composição própria em 16:9


_THUMB_GORRO = [False]


def arte(r: dict, W: int = 1080, H: int = 1920) -> Image.Image:
    """A imagem principal da thumb: um desenho feito para ela (thumb_arte) ou um quadro do vídeo com zoom."""
    from .voce import _ESTILO
    _ESTILO["astro"] = True                                   # o "você" das thumbs: astronauta (espaço) ou explorador (Terra)
    _ESTILO["personagem"] = r.get("personagem") or "astronauta"
    _ESTILO["_n"] = 0
    _ESTILO["elenco"] = None
    _THUMB_GORRO[0] = bool(r.get("gorro"))                  # gorro de Natal só se o roteiro pedir (21/12: sai o tema Natal)
    if _ESTILO["personagem"] == "explorador":            # o mesmo protagonista do vídeo
        from .voce import protagonista_de
        _ESTILO["protagonista"] = protagonista_de(r)
    else:
        _ESTILO["protagonista"] = None
    tipo = r.get("thumb_arte", "")
    if not tipo:
        img = quadro_do_video(r)
        if (W, H) != img.size:
            return img
        # o desenho principal dos quadros fica em ~47% da altura; na thumb ele vai para o meio do espaço livre
        # entre o texto (em cima) e o selo (embaixo), em ~58%, com um pouco de zoom
        z = max(1.0, float(r.get("thumb_zoom", 1.25)))
        fx, fy = r.get("thumb_centro", [0.5, 0.47])
        alvo = float(r.get("thumb_alvo", 0.58))
        cw, ch = W / z, H / z
        x0 = min(max(0, fx * W - cw / 2), W - cw)
        y0 = min(max(0, fy * H - alvo * ch), H - ch)
        return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    img = _ceu(W, H).convert("RGBA")
    d = ImageDraw.Draw(img)
    if tipo == "terra_parada":
        t = terra(400)
        img.alpha_composite(t, (W // 2 - t.width // 2, int(H * 0.6) - t.height // 2))
        cx, cy, rr = W * 0.76, H * 0.75, 125                     # selo de "pause" vermelho
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(225, 30, 40), outline=(255, 255, 255), width=12)
        for dx in (-42, 22):
            d.rounded_rectangle((cx + dx, cy - 58, cx + dx + 22, cy + 58), radius=6, fill=(255, 255, 255))
    elif tipo == "conversa":                                    # "Os astros conversam": Terra chorando, Lua indo embora
        from .astros_falam import rosto
        deitada = W > H
        R = int(H * 0.36) if deitada else int(min(W, H * 0.62) * 0.44)
        t = terra(R)
        cx, cy = (int(W * 0.72), int(H * 0.64)) if deitada else (int(W * 0.40), int(H * 0.66))
        img.alpha_composite(t, (cx - t.width // 2, cy - t.height // 2))
        rosto(img, cx, cy, R, "choque", (0.6, -0.5))
        r2 = int(R * 0.36)
        lx, ly = (int(W * 0.91), int(H * 0.2)) if deitada else (int(W * 0.80), int(H * 0.40))
        rastro = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dr = ImageDraw.Draw(rastro)
        for k in range(3):                                      # linhas de movimento: ela está se afastando
            yy = ly - r2 * 0.5 + k * r2 * 0.5
            dr.line((lx - r2 * 2.6, yy, lx - r2 * 1.25, yy), fill=(200, 220, 255, 170), width=max(4, r2 // 10))
        img.alpha_composite(rastro)
        lu = lua(r2)
        img.alpha_composite(lu, (lx - lu.width // 2, ly - lu.height // 2))
        rosto(img, lx, ly, r2, "triste", (-0.7, 0.3))
    elif tipo == "incursao":                                    # a Terra dos Vingadores ESMAGANDO a nossa: onda de choque, fogo, destroços
        import math
        import random
        from .astros_falam import astro, galhos, rosto
        deitada = W > H
        verm = Image.new("RGBA", img.size, (0, 0, 0, 0))        # céu de perigo: vermelho subindo do contato
        dv = ImageDraw.Draw(verm)
        R = int(H * 0.26) if deitada else int(W * 0.33)
        (ax, ay), (bx, by) = (((int(W * 0.62), int(H * 0.70)), (int(W * 0.84), int(H * 0.36))) if deitada
                              else ((int(W * 0.33), int(H * 0.73)), (int(W * 0.68), int(H * 0.46))))
        mx, my = ax + (bx - ax) * 0.5, ay + (by - ay) * 0.5
        for k in range(10, 0, -1):
            rr = R * 0.35 * k
            dv.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(200, 30, 20, 9))
        img.alpha_composite(verm)
        galhos(img, 2.0, 3.0, seed=7)                             # os galhos verdes do tempo ao fundo
        lat = astro("terra2", int(R * 0.32))                      # Latvéria espiando lá atrás
        lx, ly = (int(W * 0.36), int(H * 0.2)) if deitada else (int(W * 0.18), int(H * 0.33))
        img.alpha_composite(lat, (lx - lat.width // 2, ly - lat.height // 2))
        rosto(img, lx, ly, R * 0.32, "malicia", (0.6, 0.5))
        a, b = astro("terra", R), astro("terra_616", int(R * 1.05))
        img.alpha_composite(b, (bx - b.width // 2, by - b.height // 2))
        rosto(img, bx + (bx - ax) * 0.2, by + (by - ay) * 0.2, R * 0.82, "raiva", (-0.7, 0.6))
        img.alpha_composite(a, (ax - a.width // 2, ay - a.height // 2))
        rosto(img, ax - (bx - ax) * 0.2, ay - (by - ay) * 0.2, R * 0.82, "choque", (0.7, -0.6))
        fogo = Image.new("RGBA", img.size, (0, 0, 0, 0))           # onda de choque + fogo no contato
        df = ImageDraw.Draw(fogo)
        for rr, cor in ((R * 0.6, (255, 60, 20, 90)), (R * 0.38, (255, 110, 30, 190)), (R * 0.22, (255, 190, 80, 240)),
                        (R * 0.1, (255, 250, 230, 255))):
            df.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=cor)
        img.alpha_composite(fogo.filter(ImageFilter.GaussianBlur(R * 0.1)))
        anel = Image.new("RGBA", img.size, (0, 0, 0, 0))
        da = ImageDraw.Draw(anel)
        for k, rr in enumerate((R * 0.75,)):
            da.ellipse((mx - rr, my - rr * 0.42, mx + rr, my + rr * 0.42), outline=(255, 220, 160, 200 - k * 80), width=max(4, R // 40))
        anel = anel.rotate(-30 if not deitada else -40, center=(mx, my), resample=Image.BICUBIC)
        img.alpha_composite(anel.filter(ImageFilter.GaussianBlur(2)))
        dr = ImageDraw.Draw(img)
        rnd = random.Random(5)
        for k in range(14):                                     # destroços voando
            ang = rnd.uniform(0, 2 * math.pi)
            dist = rnd.uniform(0.3, 0.8) * R
            px, py = mx + math.cos(ang) * dist, my + math.sin(ang) * dist
            sz = rnd.uniform(0.015, 0.045) * R
            dr.polygon([(px + math.cos(ang + q) * sz * rnd.uniform(0.6, 1.3), py + math.sin(ang + q) * sz * rnd.uniform(0.6, 1.3))
                        for q in (0, 1.7, 3.3, 4.6)], fill=(90, 60, 50))
            dr.line((px, py, px - math.cos(ang) * sz * 3, py - math.sin(ang) * sz * 3), fill=(255, 150, 60), width=max(2, int(sz * 0.5)))
        for k in range(8):                                      # raios saindo do contato
            ang = rnd.uniform(0, 2 * math.pi)
            px, py = mx, my
            for _ in range(6):
                ang += rnd.uniform(-0.6, 0.6)
                nx, ny = px + math.cos(ang) * R * 0.07, py + math.sin(ang) * R * 0.07
                dr.line((px, py, nx, ny), fill=(255, 240, 190), width=max(3, R // 60))
                px, py = nx, ny
    elif tipo == "lua_some":
        _lua_some(img, W, H)
    elif tipo == "sem_traje":
        _sem_traje(img, W, H)
    elif tipo == "buraco":
        R = 380
        t = terra(R)
        cx, cy = W // 2, int(H * 0.63)
        td = ImageDraw.Draw(t)                                    # o túnel atravessando o planeta de polo a polo
        c = t.width / 2
        td.rectangle((c - 26, c - R + 2, c + 26, c + R - 2), fill=(12, 6, 4, 255))
        td.rectangle((c - 26, c - R + 2, c - 18, c + R - 2), fill=(255, 140, 40, 255))
        td.rectangle((c + 18, c - R + 2, c + 26, c + R - 2), fill=(255, 140, 40, 255))
        img.alpha_composite(t, (cx - t.width // 2, cy - t.height // 2))
        from .voce import _pessoa
        _pessoa(d, cx, cy - R - 40, 150, (245, 245, 250), 0.0, "parado", fundo=(10, 16, 40))
        for k in range(3):                                        # setas amarelas: pra baixo
            y = cy - R - 150 + k * 0
            x = cx + 150
            d.polygon([(x - 40, cy - R - 120), (x + 40, cy - R - 120), (x, cy - R - 50)], fill=(255, 196, 40)) if k == 0 else None
        d.rectangle((cx + 140, cy - R - 230, cx + 160, cy - R - 120), fill=(255, 196, 40))
    elif tipo == "asteroide":
        R = 700
        t = terra(R, seed=33)
        ex, ey = W // 2, int(H * 1.08)                            # Terra enorme, só o topo aparece
        img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
        ax, ay, ar = int(W * 0.56), int(H * 0.5), 125
        ix, iy = int(W * 0.47), ey - R + 20                       # onde vai bater: brilho no planeta
        gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse((ix - 170, iy - 60, ix + 170, iy + 60), fill=(255, 120, 30, 200))
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
        cauda = Image.new("RGBA", (W, H), (0, 0, 0, 0))          # rastro de fogo vindo do alto à direita
        cd = ImageDraw.Draw(cauda)
        dx, dy = 1.0, -1.25
        for k in range(46, 0, -1):
            f = k / 46
            x, y = ax + dx * k * 16, ay + dy * k * 16
            rr = ar * (1.05 - 0.75 * f)
            cor = (255, int(240 - 170 * f), int(150 - 140 * f), int(250 * (1 - f) ** 0.7 + 10))
            cd.ellipse((x - rr, y - rr, x + rr, y + rr), fill=cor)
        img.alpha_composite(cauda.filter(ImageFilter.GaussianBlur(14)))
        halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse((ax - ar * 1.7, ay - ar * 1.7, ax + ar * 1.7, ay + ar * 1.7), fill=(255, 170, 60, 210))
        img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(30)))
        S = ar * 2 + 4                                             # a rocha, com crateras e lado quente
        X = (np.arange(S)[None, :] - S / 2) / ar
        Y = (np.arange(S)[:, None] - S / 2) / ar
        m2 = X ** 2 + Y ** 2
        rug = _ruido(S, S, 18, 5)
        borda = 1 + (rug - 0.5) * 0.25
        Z = np.sqrt(np.clip(1 - m2, 0, 1))
        luz = np.clip(-X * 0.55 + Y * 0.6 + Z * 0.6, 0, 1)
        base = (70 + 80 * rug)[..., None] * np.array([1.0, 0.85, 0.75])
        quente = np.clip((-X * 0.7 + Y * 0.7) - 0.15, 0, 1)[..., None] * 1.3   # frente em brasa (lado da descida)
        quente = np.clip(quente, 0, 1)
        cor = base * (0.35 + 0.9 * luz)[..., None] * (1 - quente) + np.array([255, 150, 50]) * quente
        a = np.clip((borda - np.sqrt(m2)) * ar * 1.2, 0, 1) * 255
        img.alpha_composite(Image.fromarray(np.dstack([cor.clip(0, 255), a]).astype("uint8"), "RGBA"), (ax - S // 2, ay - S // 2))
        img.alpha_composite(_dino_assustado(img.size, ex, ey, R, x=300))
        d = ImageDraw.Draw(img)
        fl = ImageFont.truetype(str(FONTE), 54)                    # rótulos
        for txt, x, y in (("10 KM", ax + 150, ay - 60), ("20 KM/S", ax + 150, ay + 130)):
            d.text((x, y), txt, font=fl, fill=(255, 196, 40), stroke_width=4, stroke_fill=(0, 0, 0))
    elif tipo == "buraco_negro":
        _buraco_negro_thumb(img, W, H)
    elif tipo == "fermi":
        _fermi_thumb(img, W, H)
    elif tipo == "supernova":
        import math
        R = 640
        t = terra(R, seed=44)
        ex, ey = W // 2, int(H * 1.12)
        sx, sy = int(W * 0.56), int(H * 0.50)
        for k, (rr, a) in enumerate(((560, 60), (420, 90), (300, 130), (190, 190))):     # clarão em camadas
            g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(g).ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=(255, 70 + k * 40, 30 + k * 15, a + 20))
            img.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
        raios = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(raios)
        for k in range(16):
            ang = k / 16 * 2 * math.pi + 0.1
            L = 520 if k % 2 == 0 else 330
            w = 0.05 if k % 2 == 0 else 0.035
            dr.polygon([(sx, sy), (sx + math.cos(ang - w) * L, sy + math.sin(ang - w) * L), (sx + math.cos(ang + w) * L, sy + math.sin(ang + w) * L)], fill=(255, 245, 200, 230))
        img.alpha_composite(raios.filter(ImageFilter.GaussianBlur(3)))
        d = ImageDraw.Draw(img)
        for rr, w in ((250, 10), (340, 6)):                                              # onda de choque
            d.ellipse((sx - rr, sy - rr * 0.92, sx + rr, sy + rr * 0.92), outline=(255, 196, 40), width=w)
        d.ellipse((sx - 95, sy - 95, sx + 95, sy + 95), fill=(255, 250, 230))
        img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
        d = ImageDraw.Draw(img)
        fl = ImageFont.truetype(str(FONTE), 46)
        d.text((sx - fl.getlength("BETELGEUSE") / 2, sy + 360), "BETELGEUSE", font=fl, fill=(255, 196, 40), stroke_width=4, stroke_fill=(0, 0, 0))
        from .voce import _pessoa
        px = int(W * 0.3)
        py = int(ey - math.sqrt(R * R - (px - ex) ** 2)) + 12
        _pessoa(d, px, py, 150, (245, 245, 250), 0.0, "parado", fundo=(10, 16, 40))
    elif tipo == "megatsunami":
        img = _megatsunami_thumb(W, H)
        d = ImageDraw.Draw(img)
    elif tipo == "bussola":
        _bussola_thumb(img, W, H)
    elif tipo == "sinal":
        _sinal_thumb(img, W, H)
    elif tipo == "raio":
        _raio_thumb(img, W, H)
    elif tipo == "tunguska":
        _tunguska_thumb(img, W, H)
    elif tipo == "lua_alvo":
        _lua_alvo_thumb(img, W, H)
    elif tipo == "andromeda":
        _andromeda_thumb(img, W, H)
    elif tipo == "granizo":
        _granizo_thumb(img, W, H)
    elif tipo == "supervulcao":
        _supervulcao_thumb(img, W, H)
    elif tipo == "lua_foge":
        _lua_foge_thumb(img, W, H)
    elif tipo == "krakatoa":
        _krakatoa_thumb(img, W, H)
    elif tipo == "frio":
        _frio_thumb(img, W, H)
    elif tipo == "cristais":
        _cristais_thumb(img, W, H)
    elif tipo == "voyager":
        _voyager_thumb(img, W, H)
    elif tipo == "araponga":
        _araponga_thumb(img, W, H)
    elif tipo == "quente":
        _quente_thumb(img, W, H)
    elif tipo == "cratera":
        _cratera_thumb(img, W, H)
    elif tipo == "falcao":
        _falcao_thumb(img, W, H)
    elif tipo == "ameba":
        _ameba_thumb(img, W, H)
    elif tipo == "hoba":
        _hoba_thumb(img, W, H)
    elif tipo == "camarao":
        _camarao_thumb(img, W, H)
    elif tipo == "vidro":
        _vidro_thumb(img, W, H)
    elif tipo == "besouro":
        _besouro_thumb(img, W, H)
    elif tipo == "piche":
        _piche_thumb(img, W, H)
    elif tipo == "olimpo":
        _olimpo_thumb(img, W, H)
    elif tipo == "vento":
        _vento_thumb(img, W, H)
    elif tipo == "baleia":
        _baleia_thumb(img, W, H)
    elif tipo == "andorinha":
        _andorinha_thumb(img, W, H)
    elif tipo == "chuva":
        _chuva_thumb(img, W, H)
    elif tipo == "conversa_marte":
        _conversa_marte_thumb(img, W, H)
    elif tipo == "lula":
        _lula_thumb(img, W, H)
    elif tipo == "terremoto":
        _terremoto_thumb(img, W, H)
    elif tipo == "conversa_jupiter":
        _conversa_jupiter_thumb(img, W, H)
    elif tipo == "tornado":
        _tornado_thumb(img, W, H)
    elif tipo == "conversa_saturno":
        _conversa_saturno_thumb(img, W, H)
    elif tipo == "onda_monstro":
        _onda_monstro_thumb(img, W, H)
    elif tipo == "conversa_plutao":
        _conversa_plutao_thumb(img, W, H)
    elif tipo == "cachoeira_mar":
        _cachoeira_mar_thumb(img, W, H)
    elif tipo == "catatumbo":
        _catatumbo_thumb(img, W, H)
    elif tipo == "conversa_venus":
        _conversa_venus_thumb(img, W, H)
    elif tipo == "conversa_netuno":
        _conversa_netuno_thumb(img, W, H)
    elif tipo == "tubarao_velho":
        _tubarao_velho_thumb(img, W, H)
    elif tipo == "son_doong":
        _son_doong_thumb(img, W, H)
    elif tipo == "conversa_fobos":
        _conversa_fobos_thumb(img, W, H)
    elif tipo == "pedras":
        _pedras_thumb(img, W, H)
    elif tipo == "parker":
        _parker_thumb(img, W, H)
    elif tipo == "conversa_urano":
        _conversa_urano_thumb(img, W, H)
    elif tipo == "conversa_superlua":
        _conversa_superlua_thumb(img, W, H)
    elif tipo == "conversa_mercurio":
        _conversa_mercurio_thumb(img, W, H)
    elif tipo == "conversa_perielio":
        _conversa_perielio_thumb(img, W, H)
    elif tipo == "conversa_halley":
        _conversa_halley_thumb(img, W, H)
    elif tipo == "europa_oceano":
        _europa_oceano_thumb(img, W, H)
    elif tipo == "conversa_ceres":
        _conversa_ceres_thumb(img, W, H)
    elif tipo == "conversa_tita":
        _conversa_tita_thumb(img, W, H)
    elif tipo == "conversa_conjuncao":
        _conversa_conjuncao_thumb(img, W, H)
    elif tipo == "conversa_marte_neve":
        _conversa_marte_neve_thumb(img, W, H)
    elif tipo == "conversa_natal_49h":
        _conversa_natal_49h_thumb(img, W, H)
    elif tipo == "conversa_solsticio":
        _conversa_solsticio_thumb(img, W, H)
    elif tipo == "conversa_encelado":
        _conversa_encelado_thumb(img, W, H)
    elif tipo == "conversa_polo_norte":
        _conversa_polo_norte_thumb(img, W, H)
    elif tipo == "conversa_arvores_lua":
        _conversa_arvores_lua_thumb(img, W, H)
    elif tipo == "conversa_papai_noel_jupiter":
        _conversa_papai_noel_jupiter_thumb(img, W, H)
    elif tipo == "conversa_plutao_neve":
        _conversa_plutao_neve_thumb(img, W, H)
    elif tipo == "conversa_saturno_boia":
        _conversa_saturno_boia_thumb(img, W, H)
    elif tipo == "conversa_sirius":
        _conversa_sirius_thumb(img, W, H)
    elif tipo == "conversa_lua_costas":
        _conversa_lua_costas_thumb(img, W, H)
    elif tipo == "conversa_lua_ar":
        _conversa_lua_ar_thumb(img, W, H)
    elif tipo == "conversa_sol_engolir":
        _conversa_sol_engolir_thumb(img, W, H)
    elif tipo == "conversa_segunda_lua":
        _conversa_segunda_lua_thumb(img, W, H)
    elif tipo == "conversa_netuno_diamante":
        _conversa_netuno_diamante_thumb(img, W, H)
    elif tipo == "mar_leite":
        img = _mar_leite_thumb(img, W, H)
        d = ImageDraw.Draw(img)
    elif tipo == "tardigrado":
        _tardigrado_thumb(img, W, H)
    elif tipo == "hyperion":
        _hyperion_thumb(img, W, H)
    elif tipo == "neutrons":
        _neutrons_thumb(img, W, H)
    elif tipo == "raspando":
        img = _raspando(img, W, H)
        d = ImageDraw.Draw(img)
    elif tipo == "venus":
        img = _venus_thumb(img, W, H)
        d = ImageDraw.Draw(img)
    elif tipo == "tempestade":
        img = _tempestade(img, W, H)
        d = ImageDraw.Draw(img)
    elif tipo == "mar_sobe":
        img = _mar_sobe(W, H)
        d = ImageDraw.Draw(img)
    elif tipo == "fossa":
        img = _fossa(W, H)
        d = ImageDraw.Draw(img)
    elif tipo == "pulo":
        t = terra(380)
        cy = int(H * 0.64)
        for k, rr in enumerate((470, 560, 650)):                 # ondas de impacto
            d.ellipse((W / 2 - rr, cy - rr, W / 2 + rr, cy + rr), outline=(255, 196, 40, 230 - k * 60), width=14 - k * 3)
        img.alpha_composite(t, (W // 2 - t.width // 2, cy - t.height // 2))
        from .voce import _pessoa                                 # bonecos pulando em cima do planeta
        for k, x in enumerate(range(330, 760, 70)):
            _pessoa(d, x, cy - 400 - (k % 2) * 40, 120, (245, 245, 250), 0.0, "parado", fundo=(10, 16, 40))
    return img.convert("RGB")


def gerar(r: dict, pasta: Path) -> tuple[Path, Path]:
    pasta.mkdir(parents=True, exist_ok=True)
    cena = arte(r)
    W, H = cena.size
    linhas = [l.strip().upper() for l in (r.get("thumb_texto") or r.get("titulo", "E se...?")).split("|") if l.strip()][:3]
    selo = "E SE FOSSE REAL?"

    # ---------------- vertical (9:16): texto em cima, desenho no meio, selo embaixo
    v = cena.convert("RGBA")
    som = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(som)
    for k in range(60):                                       # escurece o topo para o texto saltar
        ds.rectangle((0, int(H * 0.36 * k / 60), W, int(H * 0.36 * (k + 1) / 60)), fill=(4, 8, 24, int(215 * (1 - k / 60))))
    v.alpha_composite(som)
    d = ImageDraw.Draw(v)
    y = H * 0.07
    for n, txt in enumerate(linhas):
        f = _fonte(txt, W * 0.9, 170)
        _escreve(d, (W - f.getlength(txt)) / 2, y, txt, f, AMARELO if n == len(linhas) - 1 and len(linhas) > 1 else BRANCO)
        y += f.size * 1.12
    fs = ImageFont.truetype(str(FONTE), 46)
    lw = fs.getlength(selo)
    d.rounded_rectangle(((W - lw) / 2 - 34, H * 0.9, (W + lw) / 2 + 34, H * 0.9 + 78), radius=39, fill=(8, 14, 40))
    d.text(((W - lw) / 2, H * 0.9 + 8), selo, font=fs, fill=AZUL)
    vert = pasta / "thumb_vertical.jpg"
    v.convert("RGB").save(vert, quality=92)

    # ---------------- horizontal (16:9): texto à esquerda, desenho à direita
    if r.get("thumb_arte") in ARTE_HORIZONTAL:                # desenho refeito em 16:9, sem cortar o vertical
        hz = arte(r, 1280, 720).convert("RGBA")
        som = Image.new("RGBA", hz.size, (0, 0, 0, 0))
        ds = ImageDraw.Draw(som)
        for k in range(60):                                   # escurece a esquerda para o texto saltar
            ds.rectangle((int(700 * k / 60), 0, int(700 * (k + 1) / 60), 720), fill=(4, 8, 24, int(200 * (1 - k / 60))))
        hz.alpha_composite(som)
        hz = hz.convert("RGB")
    else:
        hz = _ceu(1280, 720).convert("RGBA")                   # céu limpo; o desenho centrado no painel da direita
        q = quadro_do_video(r)
        qw, qh = q.size
        fx, fy = r.get("thumb_centro", [0.5, 0.47])
        pw, ph = 600, 720
        cw = qw * 0.98
        ch = cw * ph / pw
        x0 = min(max(0, fx * qw - cw / 2), qw - cw)
        y0 = min(max(0, fy * qh - ch / 2), qh - ch)
        painel = q.resize((pw, ph), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
        masc = Image.new("L", (pw, ph), 255)
        dm = ImageDraw.Draw(masc)
        for k in range(140):                                  # borda esquerda esfumada, sem emenda
            dm.line((k, 0, k, ph), fill=int(255 * k / 140))
        painel.putalpha(masc)
        hz.alpha_composite(painel, (1280 - pw, 0))
        hz = hz.convert("RGB")
    dz = ImageDraw.Draw(hz)
    y = 150
    for n, txt in enumerate(linhas):
        f = _fonte(txt, 720, 120)
        _escreve(dz, 50, y, txt, f, AMARELO if n == len(linhas) - 1 and len(linhas) > 1 else BRANCO)
        y += f.size * 1.14
    fs = ImageFont.truetype(str(FONTE), 34)
    dz.rounded_rectangle((50, 600, 90 + fs.getlength(selo), 656), radius=28, fill=(8, 14, 40))
    dz.text((70, 606), selo, font=fs, fill=AZUL)
    hor = pasta / "thumb_horizontal.jpg"
    hz.save(hor, quality=92)
    return vert, hor


def _buraco_negro_thumb(img: Image.Image, W: int, H: int) -> None:
    """Buraco negro gigante sugando tudo: riscos de luz entrando, o astronauta apavorado esticando feito macarrão
    a caminho da borda, e a seta vermelha apontando para ele."""
    import math
    import random
    from .buraco_negro import desenhar
    from .voce import _astro_mini
    deitado = W > H
    if deitado:
        R, cx, cy = int(H * 0.18), W * 0.75, H * 0.62
        ang, dist, tam, est = math.radians(-60), 1.5, 0.6, 1.3
    else:
        R, cx, cy = int(W * 0.24), W * 0.5, H * 0.66
        ang, dist, tam, est = math.radians(-58), 1.5, 0.62, 1.35
    riscos = Image.new("RGBA", (W, H), (0, 0, 0, 0))             # luz e poeira caindo em espiral para dentro
    dr, rnd = ImageDraw.Draw(riscos), random.Random(8)
    for _ in range(90):
        a = rnd.random() * 2 * math.pi
        r1 = R * (1.4 + rnd.random() * 3.2)
        r2 = r1 * (0.55 + rnd.random() * 0.2)
        a2 = a + 0.35
        cor = rnd.choice([(255, 170, 70), (255, 220, 150), (120, 200, 255)])
        dr.line((cx + math.cos(a) * r1, cy + math.sin(a) * r1 * 0.8, cx + math.cos(a2) * r2, cy + math.sin(a2) * r2 * 0.8),
                fill=cor + (rnd.randint(60, 150),), width=rnd.choice([3, 4, 6]))
    img.alpha_composite(riscos.filter(ImageFilter.GaussianBlur(1.5)))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))                  # brilho quente em volta
    ImageDraw.Draw(gl).ellipse((cx - R * 3.2, cy - R * 1.6, cx + R * 3.2, cy + R * 1.6), fill=(255, 130, 40, 120))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(R * 0.6)))
    base = img.convert("RGB")
    desenhar(base, cx, cy, R, 1.3, 1.35)
    img.paste(base.convert("RGBA"))
    # o astronauta: vem do alto, esticando na direção do buraco, com rastro brilhante
    dist *= R
    px, py = cx + math.cos(ang) * dist, cy + math.sin(ang) * dist
    tam *= R
    rastro = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rastro)
    for k in range(14):
        f = k / 14
        x = px + (cx - px) * f * 0.75
        y = py + (cy - py) * f * 0.75
        rr = tam * 0.22 * (1 - f * 0.7)
        rd.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 200, 120, int(120 * (1 - f))))
    img.alpha_composite(rastro.filter(ImageFilter.GaussianBlur(10)))
    _astro_mini(img, px, py, ang, tam, est, t=0.9, medo=True)
    # seta vermelha com contorno branco, vindo de baixo à esquerda até o corpo de quem cai
    meio = tam * 1.75 * est * 0.45
    bcx, bcy = px + math.cos(ang) * meio, py + math.sin(ang) * meio
    bx, by = bcx - tam * 0.75, bcy + tam * 0.15
    ax, ay = bx - tam * 1.7, by + tam * 1.0
    sd = ImageDraw.Draw(img)
    ux, uy = bx - ax, by - ay
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    lw = tam * 0.16
    for cor, extra in (((255, 255, 255), lw * 0.5), ((228, 30, 44), 0)):
        sd.line((ax, ay, bx - ux * tam * 0.4, by - uy * tam * 0.4), fill=cor, width=int(lw + extra * 2))
        cab = tam * 0.5 + extra * 1.6
        sd.polygon([(bx + ux * extra, by + uy * extra), (bx - ux * cab - uy * cab * 0.75, by - uy * cab + ux * cab * 0.75),
                    (bx - ux * cab + uy * cab * 0.75, by - uy * cab - ux * cab * 0.75)], fill=cor)


# ---------------- Terra "de verdade" (mesmo desenho do banner do canal), para as thumbs de planeta
import numpy as np


def _ruido(w, h, cel, seed):
    r = np.random.RandomState(seed)
    out, amp, tot = np.zeros((h, w), "float32"), 1.0, 0.0
    for _ in range(5):
        g = r.rand(int(h / cel) + 3, int(w / cel) + 3).astype("float32")
        img = Image.fromarray((g * 255).astype("uint8")).resize((w + int(cel * 2), h + int(cel * 2)), Image.BICUBIC)
        out += np.asarray(img, "float32")[:h, :w] / 255 * amp
        tot += amp
        amp *= 0.5
        cel = max(cel / 2, 2)
    return out / tot


def terra(R: int, seed: int = 21) -> Image.Image:
    """Terra sombreada com continentes, gelo, nuvens, luzes de cidade e atmosfera. Devolve RGBA (2.6R x 2.6R)."""
    S = int(R * 2.6)
    c = S / 2
    X = (np.arange(S)[None, :] - c) / R
    Y = (np.arange(S)[:, None] - c) / R
    r2 = X ** 2 + Y ** 2
    Z = np.sqrt(np.clip(1 - r2, 0, 1))
    with np.errstate(invalid="ignore", divide="ignore"):
        u = np.nan_to_num(np.arcsin(np.clip(X / np.maximum(np.sqrt(np.clip(1 - Y ** 2, 0, 1)), 1e-3), -1, 1)))
        v = np.nan_to_num(np.arcsin(np.clip(Y, -1, 1)))
    TW = 2048 if R > 450 else 1024
    tex, tex2, tex3 = _ruido(TW, TW // 2, TW * 0.073, seed), _ruido(TW, TW // 2, TW * 0.034, 8), _ruido(TW, TW // 2, TW * 0.02, 30)
    iu = ((u / np.pi + 0.5) * (TW - 1) * 0.98).astype(int).clip(0, TW - 1)
    iv = ((v / np.pi + 0.5) * (TW // 2 - 1)).astype(int).clip(0, TW // 2 - 1)
    ct = np.clip((tex[iv, iu] - 0.565) * 60, 0, 1)[..., None]
    from .globo import tem_mapa, _mapa
    if tem_mapa():                                         # continentes de verdade, com o Brasil de frente
        lo = ((u - 0.9 + np.pi) % (2 * np.pi)) / (2 * np.pi) * 2047
        la = ((np.pi / 2 + v) / np.pi * 1023).clip(0, 1023)
        ct = _mapa()[la.astype(int), lo.astype(int)][..., None]
    oceano = np.stack([18 + 20 * Z, 85 + 40 * Z, 190 + 40 * Z], -1)
    mist = np.clip((tex2[iv, iu] - 0.45) * 3, 0, 1)[..., None]
    solo = np.array([62, 160, 80]) * (1 - mist) + np.array([200, 175, 110]) * mist * 0.85
    cor = solo * ct + oceano * (1 - ct)
    pc = np.clip((np.abs(Y) + (tex2[iv, iu] - 0.5) * 0.25 - 0.88) * 40, 0, 1)[..., None]
    cor = cor * (1 - pc) + np.array([235, 242, 250]) * pc
    nuv = np.clip((tex3[iv, iu] - 0.56) * 2.6, 0, 0.7)[..., None]
    cor = cor * (1 - nuv) + 255 * nuv
    L = np.array([-0.6, -0.45, 0.66])
    L /= np.linalg.norm(L)
    luz = np.clip(X * L[0] + Y * L[1] + Z * L[2], 0, 1)
    cor = cor * (0.07 + 1.1 * luz ** 1.1)[..., None]
    noite = np.clip(0.18 - luz, 0, 0.18) / 0.18
    cid = (np.random.RandomState(4).rand(S, S) > 0.985) & (ct[..., 0] > 0.5)
    cor[cid] += np.array([255, 200, 110]) * noite[cid][:, None] * 0.9
    cor += 255 * (luz ** 40 * (ct[..., 0] < 0.5))[..., None] * 0.5
    alfa = np.clip((1 - np.sqrt(r2)) * R * 1.5, 0, 1) * 255
    pl = Image.fromarray(np.dstack([cor.clip(0, 255), alfa]).astype("uint8"), "RGBA")
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    g = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((c - R * 1.12, c - R * 1.12, c + R * 1.12, c + R * 1.12), fill=(80, 180, 255, 150))
    out.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.12)))
    out.alpha_composite(pl)
    return out


def lua(R: int, apagada: float = 0.0) -> Image.Image:
    S = int(R * 2 + 4)
    X = (np.arange(S)[None, :] - S / 2) / R
    Y = (np.arange(S)[:, None] - S / 2) / R
    m2 = X ** 2 + Y ** 2
    Z = np.sqrt(np.clip(1 - m2, 0, 1))
    L = np.array([-0.6, -0.45, 0.66])
    L /= np.linalg.norm(L)
    sh = 0.15 + 0.95 * np.clip(X * L[0] + Y * L[1] + Z * L[2], 0, 1)
    base = 200 + 40 * (_ruido(S, S, max(4, R // 10), 2) - 0.5)
    for ux, uy, s in [(-0.3, -0.2, 0.25), (0.3, 0.25, 0.18), (0.05, 0.45, 0.12), (-0.4, 0.35, 0.1)]:
        base = np.where((X - ux) ** 2 + (Y - uy) ** 2 < s * s, base - 35, base)
    cor = np.stack([base, base, base + 10], -1) * sh[..., None]
    a = np.clip((1 - np.sqrt(m2)) * R * 1.5, 0, 1) * 255 * (1 - apagada)
    return Image.fromarray(np.dstack([cor.clip(0, 255), a]).astype("uint8"), "RGBA")


def _lua_desfazendo(R: int, seed: int = 5) -> Image.Image:
    """A Lua grande se desfazendo em pedaços para a direita. Devolve RGBA (R*5 x R*3), com a Lua centrada em (1.5R, 1.5R)."""
    import random
    S = R * 2 + 4
    m = lua(R).copy()
    X = (np.arange(S)[None, :] - S / 2) / R
    Y = (np.arange(S)[:, None] - S / 2) / R
    corte = 0.05 + 0.35 * Y ** 2 + 0.28 * (_ruido(S, S, max(4, R // 6), seed) - 0.5)   # borda irregular do corte
    a = np.asarray(m, "float32")[..., 3] * np.clip((corte - X) * R / 6, 0, 1)
    px = np.asarray(m).copy().astype("float32")
    borda = np.clip(1 - (corte - X) / 0.07, 0, 1)[..., None] * (a > 0)[..., None]       # a borda quebrada brilha quente
    px[..., :3] = px[..., :3] * (1 - borda * 0.75) + np.array([255, 170, 70]) * borda * 0.75
    px[..., 3] = a
    px = px.clip(0, 255).astype("uint8")
    lua_cortada = Image.fromarray(px, "RGBA")

    out = Image.new("RGBA", (R * 5, R * 3), (0, 0, 0, 0))
    cx, cy = int(R * 1.5), int(R * 1.5)
    brilho = Image.new("RGBA", out.size, (0, 0, 0, 0))                                  # halo frio da Lua
    ImageDraw.Draw(brilho).ellipse((cx - R * 1.18, cy - R * 1.18, cx + R * 1.18, cy + R * 1.18), fill=(190, 215, 255, 110))
    out.alpha_composite(brilho.filter(ImageFilter.GaussianBlur(R * 0.14)))
    d = ImageDraw.Draw(out)
    rnd = random.Random(seed)
    for _ in range(170):                                       # pedaços e poeira voando, menores quanto mais longe
        ang = rnd.uniform(-0.95, 0.95)
        y0 = rnd.uniform(-0.85, 0.85)
        x0 = 0.05 + 0.35 * y0 ** 2
        dist = rnd.random() ** 1.6 * 3.1
        x = cx + (x0 + dist * np.cos(ang * 0.45)) * R
        y = cy + (y0 + dist * np.sin(ang * 0.45) * 0.9) * R
        tam = max(2.0, R * 0.13 * (1 - dist / 3.3) * rnd.uniform(0.25, 1.0))
        tom = int(rnd.uniform(130, 210) * (1 - 0.35 * dist / 3.1))
        alfa = int(255 * (1 - 0.6 * dist / 3.1))
        pts = [(x + tam * np.cos(t) * rnd.uniform(0.6, 1.1), y + tam * np.sin(t) * rnd.uniform(0.6, 1.1))
               for t in np.linspace(0, 2 * np.pi, rnd.randint(5, 7), endpoint=False)]
        d.polygon(pts, fill=(tom, tom, tom + 8, alfa))
        if tam > R * 0.05:                                    # lado iluminado do pedaço
            d.polygon([(px_ - 0.25 * tam, py_ - 0.25 * tam) for px_, py_ in pts[:3]] + [pts[0]],
                      fill=(min(255, tom + 45),) * 3 + (alfa,))
    out.alpha_composite(lua_cortada, (cx - S // 2, cy - S // 2))
    return out


def _lua_some(img: Image.Image, W: int, H: int) -> None:
    """Thumb da Lua sumindo: a Lua enorme se desfazendo, com a Terra pequena embaixo para dar escala."""
    horizontal = W > H
    if horizontal:
        R, (lx, ly) = 235, (1010, int(H * 0.46))
        Rt, (tx, ty) = 210, (760, 820)
    else:
        R, (lx, ly) = 360, (int(W * 0.44), int(H * 0.56))
        Rt, (tx, ty) = 520, (int(W * 0.5), int(H * 1.17))
    t = terra(Rt)
    img.alpha_composite(t, (tx - t.width // 2, ty - t.height // 2))
    m = _lua_desfazendo(R)
    img.alpha_composite(m, (lx - int(R * 1.5), ly - int(R * 1.5)))


# ---------------- "E se você saísse da nave sem roupa espacial?": pessoa de roupa comum saindo da nave
def _pessoa_sem_traje(alt: int) -> Image.Image:
    """Pessoa de camiseta e jeans, braços e pernas abertos, boca aberta soltando vapor. RGBA, desenhada em 2x e reduzida."""
    k = 2
    A = alt * k
    S = int(A * 1.25)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = S / 2, S / 2 + A * 0.06
    pele, cabelo = (240, 196, 160), (70, 44, 28)
    camisa, camisa2 = (240, 84, 60), (200, 58, 44)
    jeans, jeans2 = (52, 96, 190), (38, 72, 150)
    tenis = (245, 245, 250)

    def membro(x0, y0, x1, y1, w, cor):
        d.line((x0, y0, x1, y1), fill=cor, width=int(w))
        for x, y in ((x0, y0), (x1, y1)):
            d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=cor)

    ombro, quadril = cy - A * 0.14, cy + A * 0.18
    # pernas abertas, joelho dobrado
    membro(cx - A * 0.07, quadril, cx - A * 0.2, quadril + A * 0.2, A * 0.11, jeans2)
    membro(cx - A * 0.2, quadril + A * 0.2, cx - A * 0.3, quadril + A * 0.38, A * 0.1, jeans2)
    membro(cx + A * 0.07, quadril, cx + A * 0.22, quadril + A * 0.17, A * 0.11, jeans)
    membro(cx + A * 0.22, quadril + A * 0.17, cx + A * 0.36, quadril + A * 0.3, A * 0.1, jeans)
    for x, y, ang in ((cx - A * 0.3, quadril + A * 0.38, 0), (cx + A * 0.36, quadril + A * 0.3, 0)):
        d.rounded_rectangle((x - A * 0.07, y - A * 0.04, x + A * 0.07, y + A * 0.05), radius=int(A * 0.04), fill=tenis)
    # braços pra cima, se debatendo
    membro(cx - A * 0.13, ombro + A * 0.02, cx - A * 0.3, ombro - A * 0.12, A * 0.1, camisa2)
    membro(cx - A * 0.3, ombro - A * 0.12, cx - A * 0.36, ombro - A * 0.32, A * 0.085, pele)
    membro(cx + A * 0.13, ombro + A * 0.02, cx + A * 0.32, ombro - A * 0.06, A * 0.1, camisa)
    membro(cx + A * 0.32, ombro - A * 0.06, cx + A * 0.42, ombro - A * 0.25, A * 0.085, pele)
    for x, y in ((cx - A * 0.36, ombro - A * 0.32), (cx + A * 0.42, ombro - A * 0.25)):   # mãos abertas
        d.ellipse((x - A * 0.05, y - A * 0.05, x + A * 0.05, y + A * 0.05), fill=pele)
    # tronco (camiseta) e cinto
    d.rounded_rectangle((cx - A * 0.15, ombro - A * 0.04, cx + A * 0.15, quadril + A * 0.03), radius=int(A * 0.08), fill=camisa)
    d.rounded_rectangle((cx - A * 0.15, quadril - A * 0.02, cx + A * 0.15, quadril + A * 0.06), radius=int(A * 0.03), fill=jeans)
    d.polygon([(cx - A * 0.05, ombro - A * 0.04), (cx + A * 0.05, ombro - A * 0.04), (cx, ombro + A * 0.04)], fill=pele)
    # cabeça
    hr = A * 0.13
    hx, hy = cx, ombro - A * 0.16
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=pele)
    d.pieslice((hx - hr * 1.04, hy - hr * 1.1, hx + hr * 1.04, hy + hr * 0.55), 180, 360, fill=cabelo)
    for s in (-1, 1):                                                       # olhos arregalados
        ex, ey = hx + s * hr * 0.4, hy + hr * 0.05
        d.ellipse((ex - hr * 0.24, ey - hr * 0.26, ex + hr * 0.24, ey + hr * 0.26), fill=(255, 255, 255))
        d.ellipse((ex - hr * 0.1, ey - hr * 0.08, ex + hr * 0.1, ey + hr * 0.12), fill=(20, 20, 30))
        d.line((ex - hr * 0.25, ey - hr * 0.42 - s * hr * 0.04, ex + hr * 0.25, ey - hr * 0.42 + s * hr * 0.04),
               fill=cabelo, width=int(hr * 0.1))
    d.ellipse((hx - hr * 0.2, hy + hr * 0.42, hx + hr * 0.2, hy + hr * 0.82), fill=(110, 32, 36))   # boca em "O"
    # vapor saindo da boca (a água da boca e o ar escapando)
    for j, (dx, dy, rr) in enumerate(((0.28, 0.75, 0.13), (0.5, 0.62, 0.17), (0.76, 0.5, 0.21), (1.02, 0.4, 0.15))):
        x, y, r = hx + hr * dx * 1.6, hy + hr * dy, hr * rr * 1.3
        d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 240, 255, 200 - j * 30))
    return im.resize((S // k, S // k), Image.LANCZOS)


def _nave(w: int) -> Image.Image:
    """Lateral de uma nave (casco branco), com a escotilha aberta e luz quente saindo. RGBA."""
    k = 2
    W2, H2 = w * k, int(w * 1.5) * k
    im = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W2, H2), radius=int(W2 * 0.18), fill=(214, 220, 232))
    d.rounded_rectangle((W2 * 0.06, 0, W2, H2), radius=int(W2 * 0.18), fill=(236, 240, 247))
    for y in (0.18, 0.82):                                                 # faixas e rebites
        d.rectangle((0, H2 * y - 10 * k, W2, H2 * y + 10 * k), fill=(180, 188, 206))
    d.rectangle((W2 * 0.3, H2 * 0.1, W2 * 0.95, H2 * 0.14), fill=(232, 60, 60))
    porta = (W2 * 0.3, H2 * 0.28, W2 * 0.95, H2 * 0.72)
    d.rounded_rectangle((porta[0] - 14 * k, porta[1] - 14 * k, porta[2] + 14 * k, porta[3] + 14 * k), radius=int(W2 * 0.12),
                        fill=(120, 128, 150))
    d.rounded_rectangle(porta, radius=int(W2 * 0.1), fill=(255, 214, 120))
    d.rounded_rectangle((porta[0] + 12 * k, porta[1] + 12 * k, porta[2] - 12 * k, porta[3] - 12 * k), radius=int(W2 * 0.08),
                        fill=(255, 238, 190))
    return im.resize((W2 // k, H2 // k), Image.LANCZOS)


def _capacete(r: int) -> Image.Image:
    """Capacete de astronauta vazio, flutuando para longe. RGBA."""
    k = 2
    R = r * k
    S = int(R * 2.4)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    d.ellipse((c - R, c - R, c + R, c + R), fill=(240, 243, 250))
    d.rounded_rectangle((c - R * 0.75, c - R * 0.5, c + R * 0.75, c + R * 0.5), radius=int(R * 0.45), fill=(255, 190, 60))
    d.rounded_rectangle((c - R * 0.62, c - R * 0.38, c + R * 0.62, c + R * 0.38), radius=int(R * 0.35), fill=(40, 60, 120))
    d.ellipse((c - R * 0.48, c - R * 0.3, c - R * 0.12, c - R * 0.08), fill=(150, 200, 255))
    d.rounded_rectangle((c - R * 0.7, c + R * 0.78, c + R * 0.7, c + R * 1.05), radius=int(R * 0.12), fill=(180, 188, 206))
    return im.resize((S // k, S // k), Image.LANCZOS)


def _cronometro(d, cx, cy, r, txt):
    """Selo vermelho de cronômetro com o número de segundos."""
    d.rectangle((cx - r * 0.14, cy - r * 1.28, cx + r * 0.14, cy - r * 1.02), fill=(255, 255, 255))
    d.rounded_rectangle((cx - r * 0.32, cy - r * 1.4, cx + r * 0.32, cy - r * 1.22), radius=int(r * 0.08), fill=(255, 255, 255))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(225, 30, 40), outline=(255, 255, 255), width=max(6, int(r * 0.09)))
    f = _fonte(txt, r * 1.5, int(r * 0.9))
    d.text((cx - f.getlength(txt) / 2, cy - f.size * 0.62), txt, font=f, fill=(255, 255, 255))


def _sem_traje(img: Image.Image, W: int, H: int) -> None:
    d = ImageDraw.Draw(img)
    if W > H:                                    # 16:9: texto à esquerda, cena à direita
        t = terra(250)
        img.alpha_composite(t, (1040 - t.width // 2, 930 - t.height // 2))
        nv = _nave(170)
        img.alpha_composite(nv, (1280 - nv.width + 40, 40))
        cp = _capacete(58).rotate(-25, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(cp, (700, 470))
        ps = _pessoa_sem_traje(430).rotate(18, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(ps, (990 - ps.width // 2, 330 - ps.height // 2))
        _cronometro(d, 1190, 620, 62, "15s")
    else:                                        # 9:16: texto em cima, cena no meio, Terra embaixo
        t = terra(520)
        img.alpha_composite(t, (int(W * 0.5) - t.width // 2, int(H * 1.17) - t.height // 2))
        nv = _nave(300)
        img.alpha_composite(nv, (-110, int(H * 0.41)))
        cp = _capacete(80).rotate(-25, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(cp, (10, int(H * 0.285)))
        ps = _pessoa_sem_traje(720).rotate(14, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(ps, (int(W * 0.56) - ps.width // 2, int(H * 0.56) - ps.height // 2))
        _cronometro(d, int(W * 0.2), int(H * 0.76), 110, "15s")


def _dino_assustado(tam, ex, ey, R, x):
    """Um T-rex de desenho em pé na borda da Terra, olhando para cima, de boca aberta."""
    import math
    L = Image.new("RGBA", (700, 700), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    V, VE, CL, PR = (88, 170, 72), (58, 125, 52), (190, 225, 150), (20, 30, 18)
    o = dict(outline=PR, width=8)
    d.polygon([(250, 470), (60, 560), (40, 590), (90, 585), (270, 520)], fill=V, **o)            # cauda
    d.rounded_rectangle((285, 520, 335, 640), radius=20, fill=VE, **o)                         # perna de trás
    d.ellipse((230, 360, 440, 560), fill=V, **o)                                               # corpo
    d.rounded_rectangle((370, 520, 420, 640), radius=20, fill=V, **o)                          # perna da frente
    d.ellipse((280, 420, 400, 540), fill=CL)                                                   # barriga
    d.polygon([(360, 380), (420, 220), (480, 230), (440, 400)], fill=V, **o)                   # pescoço
    d.polygon([(400, 120), (560, 90), (600, 140), (560, 175), (470, 190), (410, 220)], fill=V, **o)  # cabeça
    d.polygon([(420, 222), (470, 196), (560, 184), (575, 250), (470, 262), (430, 250)], fill=VE, **o)  # mandíbula aberta
    d.polygon([(470, 192), (560, 180), (560, 190), (470, 202)], fill=(120, 20, 20))           # boca
    for k in range(4):                                                                         # dentes
        xx = 485 + k * 20
        d.polygon([(xx, 182), (xx + 8, 196), (xx + 14, 181)], fill=(250, 250, 245))
    d.ellipse((470, 92, 530, 152), fill=(255, 255, 255), **o)                                  # olho arregalado
    d.ellipse((498, 98, 524, 124), fill=PR)
    d.line((462, 80, 520, 70), fill=PR, width=8)                                               # sobrancelha
    d.line((440, 300, 480, 330), fill=PR, width=10)                                            # bracinho
    d.line((480, 330, 500, 315), fill=PR, width=8)
    for k in range(3):                                                                         # tremedeira
        d.arc((560 + k * 22, 30 + k * 10, 640 + k * 22, 110 + k * 10), 300, 30, fill=(255, 255, 255), width=6)
    T = 560
    L = L.resize((T, T), Image.LANCZOS)
    pe = 640 / 700 * T                                                                         # altura dos pés na camada
    dy = math.sqrt(max(R * R - (x - ex) ** 2, 0))
    ang = math.degrees(math.atan2(x - ex, dy)) * 0.6                                           # inclina um pouco com a curva
    G = Image.new("RGBA", (T * 2, T * 2), (0, 0, 0, 0))
    G.alpha_composite(L, (T // 2, int(T - pe)))                                                # pés no centro da camada grande
    G = G.rotate(-ang, resample=Image.BICUBIC, center=(T, T))
    out = Image.new("RGBA", tam, (0, 0, 0, 0))
    out.alpha_composite(G, (int(x - T), int(ey - dy - T + 18)))
    return out


def _fermi_thumb(img: Image.Image, W: int, H: int) -> None:
    """A Terra pequena no escuro, soltando ondas de rádio, cercada de olhos brilhando que olham para ela."""
    import math
    import random
    from .voce import _olho
    deitado = W > H
    cx, cy = (W * 0.75, H * 0.52) if deitado else (W * 0.5, H * 0.62)
    R = int(H * 0.1) if deitado else int(W * 0.13)
    esc = Image.new("RGBA", (W, H), (0, 0, 0, 0))                   # escurece tudo em volta (floresta escura)
    de = ImageDraw.Draw(esc)
    de.rectangle((0, 0, W, H), fill=(0, 0, 0, 120))
    img.alpha_composite(esc)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))                     # halo azul da Terra
    ImageDraw.Draw(gl).ellipse((cx - R * 2, cy - R * 2, cx + R * 2, cy + R * 2), fill=(80, 170, 255, 110))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(R * 0.5)))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(3):                                               # ondas de rádio saindo
        rr = R * (1.45 + k * 0.55)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(90, 215, 255, 200 - k * 45), width=max(3, R // 18))
    t = terra(R)
    img.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(11)
    olhos = []
    n = 13
    for k in range(n * 2):                                           # posições em duas voltas em torno da Terra
        ang = (k / n) * 2 * math.pi + rnd.random() * 0.35 + (0.24 if k >= n else 0)
        dist = R * ((3.0 if k < n else 4.2) + rnd.random() * 0.6)
        x, y = cx + math.cos(ang) * dist * (1.1 if deitado else 0.95), cy + math.sin(ang) * dist * (0.85 if deitado else 1.15)
        s_ = R * (0.2 + rnd.random() * 0.16) * (1.0 if k < n else 0.8)
        if not (s_ * 2.6 < x < W - s_ * 2.6):
            continue
        if deitado and x < W * 0.58:
            continue
        if not deitado and (y < H * 0.36 or y > H * 0.86):
            continue
        olhos.append((x, y, s_, rnd.choice([(255, 205, 40), (255, 205, 40), (255, 60, 40), (110, 255, 150)]), 0.55 if k >= n else 1.0))
    brilho = Image.new("RGBA", (W, H), (0, 0, 0, 0))                 # brilho atrás de cada par de olhos
    db = ImageDraw.Draw(brilho)
    for x, y, s_, cor, f in olhos:
        db.ellipse((x - s_ * 2.6, y - s_ * 1.3, x + s_ * 2.6, y + s_ * 1.3), fill=cor + (int(120 * f),))
    img.alpha_composite(brilho.filter(ImageFilter.GaussianBlur(R * 0.12)))
    d = ImageDraw.Draw(img, "RGBA")
    for x, y, s_, cor, f in olhos:
        olhar = math.atan2(cy - y, cx - x)                           # as pupilas apontam para a Terra
        for lado in (-1, 1):
            ox = x + lado * s_ * 1.15
            a, b = s_, s_ * 0.55                                     # amêndoa: duas curvas fechando nas pontas
            pts = []
            for t_ in range(0, 361, 12):
                tt = math.radians(t_)
                yy = math.sin(tt) * b * (abs(math.sin(tt)) ** 0.25)
                pts.append((ox + math.cos(tt) * a, y + yy))
            inc = 0.35 * lado                                        # inclinação "desconfiada": cantos de dentro mais baixos
            pts = [(px, py + (px - ox) / a * inc * b * -1) for px, py in pts]
            al = int(255 * f)
            d.polygon(pts, fill=cor + (al,))
            px_, py_ = ox + math.cos(olhar) * a * 0.35, y + math.sin(olhar) * b * 0.35
            d.ellipse((px_ - a * 0.13, py_ - b * 0.85, px_ + a * 0.13, py_ + b * 0.85), fill=(10, 6, 8, al))   # pupila em fenda
            d.ellipse((ox - a * 0.45, y - b * 0.55, ox - a * 0.25, y - b * 0.2), fill=(255, 255, 255, int(170 * f)))  # brilho


def _fossa(W, H):
    """Corte do oceano: superfície clara no alto, escuridão total no fundo da fossa, o Everest cabendo lá dentro,
    o submarino lá embaixo com o farol aceso e um peixe-abissal surgindo no escuro. Régua de profundidade à esquerda."""
    import math
    yy = np.linspace(0, 1, H)[:, None]
    top, mid, bot = np.array([60, 160, 230]), np.array([12, 50, 120]), np.array([2, 4, 14])
    a = np.where(yy < 0.45, top + (mid - top) * (yy / 0.45), mid + (bot - mid) * np.clip((yy - 0.45) / 0.55, 0, 1) ** 0.7)
    a = np.repeat(a[:, None, :], W, axis=1).reshape(H, W, 3)
    img = Image.fromarray(a.clip(0, 255).astype("uint8")).convert("RGBA")
    raios = Image.new("RGBA", (W, H), (0, 0, 0, 0))              # raios de sol que somem com a profundidade
    dr = ImageDraw.Draw(raios)
    for k, x in enumerate((150, 420, 700, 930)):
        dr.polygon([(x - 40, 0), (x + 40, 0), (x + 160 - k * 30, int(H * 0.55)), (x + 60 - k * 30, int(H * 0.55))], fill=(255, 255, 255, 40))
    img.alpha_composite(raios.filter(ImageFilter.GaussianBlur(25)))
    d = ImageDraw.Draw(img)
    # paredes da fossa e o Everest dentro dela, em escala: 8,8 km de 11 km (régua de 0.30H a 0.86H)
    d.polygon([(0, int(H * 0.36)), (170, int(H * 0.38)), (200, H), (0, H)], fill=(8, 10, 18))
    d.polygon([(W, int(H * 0.34)), (900, int(H * 0.37)), (880, H), (W, H)], fill=(8, 10, 18))
    pico = int(H * (0.78 - 8.8 / 11 * 0.51))
    ev = [(190, int(H * 0.78)), (330, int(H * 0.58)), (420, int(H * 0.51)), (505, pico), (560, pico + 40), (640, int(H * 0.49)), (760, int(H * 0.61)), (890, int(H * 0.78)), (890, int(H * 0.86)), (190, int(H * 0.86))]
    d.polygon(ev, fill=(30, 36, 52))
    d.polygon([(505, pico), (560, pico + 40), (590, pico + 95), (548, pico + 78), (520, pico + 100), (470, pico + 80)], fill=(215, 225, 240))
    fl = ImageFont.truetype(str(FONTE), 44)
    d.text((585, pico - 20), "EVEREST CABE", font=fl, fill=(230, 236, 248), stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((585, pico + 30), "E SOBRA 2 KM", font=fl, fill=(255, 196, 40), stroke_width=4, stroke_fill=(0, 0, 0))
    # submarino lá embaixo, com farol
    sx, sy = 770, int(H * 0.815)
    luz = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(luz).polygon([(sx - 70, sy), (sx - 520, sy - 150), (sx - 520, sy + 150)], fill=(255, 240, 170, 120))
    img.alpha_composite(luz.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((sx - 80, sy - 40, sx + 110, sy + 40), radius=40, fill=(255, 200, 40), outline=(30, 20, 5), width=5)
    d.rounded_rectangle((sx - 10, sy - 70, sx + 45, sy - 30), radius=10, fill=(255, 200, 40), outline=(30, 20, 5), width=5)
    d.ellipse((sx - 40, sy - 18, sx - 4, sy + 18), fill=(120, 230, 255), outline=(30, 20, 5), width=4)
    d.ellipse((sx + 18, sy - 18, sx + 54, sy + 18), fill=(120, 230, 255), outline=(30, 20, 5), width=4)
    # peixe-abissal surgindo na luz
    px, py = 330, sy
    d.ellipse((px - 90, py - 60, px + 90, py + 60), fill=(35, 30, 40))
    d.polygon([(px + 80, py), (px + 150, py - 50), (px + 150, py + 50)], fill=(35, 30, 40))
    d.polygon([(px - 85, py - 5), (px - 30, py + 40), (px - 85, py + 30)], fill=(10, 5, 8))
    for k in range(5):
        tx = px - 80 + k * 11
        d.polygon([(tx, py + 2), (tx + 5, py + 18), (tx + 10, py + 2)], fill=(240, 240, 235))
    d.ellipse((px - 40, py - 30, px - 14, py - 4), fill=(255, 255, 255))
    d.ellipse((px - 32, py - 22, px - 20, py - 10), fill=(0, 0, 0))
    d.line((px - 30, py - 55, px - 70, py - 120, px - 110, py - 120), fill=(35, 30, 40), width=6)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((px - 140, py - 150, px - 80, py - 90), fill=(140, 255, 220, 230))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    d.ellipse((px - 122, py - 132, px - 98, py - 108), fill=(220, 255, 240))
    # régua de profundidade
    fr = ImageFont.truetype(str(FONTE), 40)
    x0 = 46
    d.line((x0, int(H * 0.27), x0, int(H * 0.78)), fill=(255, 255, 255), width=5)
    for frac, txt in ((0.27, "0 KM"), (0.27 + 5 / 11 * 0.51, "5 KM"), (0.78, "11 KM")):
        y = int(H * frac)
        d.line((x0 - 14, y, x0 + 14, y), fill=(255, 255, 255), width=5)
        d.text((x0 + 26, y - 26), txt, font=fr, fill=(255, 196, 40) if txt == "11 KM" else (255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return img


def _seta(d, x0, y0, x1, y1, larg=34, cor=(230, 30, 40)):
    """Seta vermelha grossa de (x0, y0) até a ponta em (x1, y1), com contorno branco."""
    import math
    a = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    cab = larg * 2.4
    bx, by = x1 - ux * cab, y1 - uy * cab
    pts = [(x0 + px * larg / 2, y0 + py * larg / 2), (bx + px * larg / 2, by + py * larg / 2), (bx + px * larg * 1.4, by + py * larg * 1.4), (x1, y1),
           (bx - px * larg * 1.4, by - py * larg * 1.4), (bx - px * larg / 2, by - py * larg / 2), (x0 - px * larg / 2, y0 - py * larg / 2)]
    d.polygon(pts, fill=cor, outline=(255, 255, 255), width=6)


def _megatsunami_thumb(W, H):
    """Parede d'água gigante subindo por trás de um arranha-céu e de um barquinho, à noite, com a seta vermelha."""
    import math
    img = _ceu(W, H).convert("RGBA")
    d = ImageDraw.Draw(img)
    mar = int(H * 0.86)
    crista = int(H * 0.34)
    pts = [(0, mar)]
    for k in range(0, 101):                                     # a parede, curvando no alto como uma onda quebrando
        u = k / 100
        x = u * W
        y = crista + (mar - crista) * (0.15 + 0.35 * (1 - math.sin(u * math.pi)) ** 2) - 60 * math.sin(u * 9)
        pts.append((x, y))
    pts.append((W, mar))
    agua = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    da = ImageDraw.Draw(agua)
    da.polygon(pts + [(W, H), (0, H)], fill=(24, 100, 190, 255))
    for k in range(1, 7):                                       # listras de profundidade
        yy = [(x, y + k * (mar - y) / 7) for x, y in pts[1:-1]]
        da.line(yy, fill=(40, 130, 220, 160), width=6)
    da.line(pts[1:-1], fill=(235, 248, 255, 255), width=22)
    img.alpha_composite(agua)
    esp = Image.new("RGBA", (W, H), (0, 0, 0, 0))                # espuma no topo
    de = ImageDraw.Draw(esp)
    import random
    rnd = random.Random(4)
    for x, y in pts[1:-1:2]:
        for _ in range(3):
            rr = rnd.randint(14, 34)
            xx, yy = x + rnd.randint(-20, 20), y + rnd.randint(-40, 6)
            de.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=(240, 250, 255, 230))
    img.alpha_composite(esp.filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(img)
    bx, alt = int(W * (0.64 if W > H else 0.3)), int((mar - crista) * 443 / 524 * 0.82)    # arranha-céu em escala com a onda
    cor = (20, 26, 44)
    d.rectangle((bx - 60, mar - alt * 0.6, bx + 60, mar), fill=cor)
    d.rectangle((bx - 42, mar - alt * 0.8, bx + 42, mar - alt * 0.6), fill=cor)
    d.rectangle((bx - 26, mar - alt * 0.92, bx + 26, mar - alt * 0.8), fill=cor)
    d.rectangle((bx - 5, mar - alt, bx + 5, mar - alt * 0.92), fill=cor)
    for yy in range(int(mar - alt * 0.6) + 10, mar, 26):
        for jx in (-36, -12, 12, 36):
            d.rectangle((bx + jx - 6, yy, bx + jx + 6, yy + 10), fill=(255, 210, 110))
    d.rectangle((0, mar, W, H), fill=(14, 40, 90))
    sx, sy = int(W * (0.84 if W > H else 0.72)), mar - 10       # barquinho na frente
    d.polygon([(sx - 70, sy - 16), (sx + 80, sy - 16), (sx + 60, sy + 18), (sx - 56, sy + 18)], fill=(232, 74, 50), outline=(0, 0, 0))
    d.rectangle((sx - 24, sy - 56, sx + 22, sy - 16), fill=(240, 240, 244), outline=(0, 0, 0))
    from .voce import _pessoa
    _pessoa(d, sx + 45, sy - 16, 60, (250, 250, 252), 0.0, "parado", fundo=(10, 16, 40))
    fl = ImageFont.truetype(str(FONTE), int(min(W, H) * 0.065))
    d.text((int(W * (0.72 if W > H else 0.56)), crista + 20), "524 m", font=fl, fill=(255, 196, 40), stroke_width=5, stroke_fill=(0, 0, 0))
    _seta(d, min(W - 40, sx + 200), mar - int(H * 0.14), sx + 60, sy - 60, larg=int(min(W, H) * 0.03))
    return img


def _bussola_thumb(img, W, H):
    """A Terra realista com as linhas do campo, e uma bússola gigante na frente com a agulha vermelha apontando pro S."""
    import math
    deitado = W > H
    R = int(H * 0.34) if deitado else int(W * 0.36)
    ex, ey = (int(W * 0.86), int(H * 0.6)) if deitado else (W // 2, int(H * 0.78))
    d = ImageDraw.Draw(img, "RGBA")
    for k, L in enumerate((1.5, 2.0, 2.7)):                      # linhas do campo, bagunçadas
        for lado in (-1, 1):
            pts = []
            for i in range(61):
                th = 0.15 + (math.pi - 0.3) * i / 60
                r = R * L * math.sin(th) ** 2
                if r < R * 1.02:
                    continue
                pts.append((ex + lado * r * math.sin(th) + math.sin(th * 6 + k) * R * 0.12, ey - r * math.cos(th) + math.cos(th * 5 + k) * R * 0.1))
            if len(pts) > 1:
                d.line(pts, fill=(90, 215, 255, 200), width=max(4, R // 40))
    t = terra(R)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    from .voce import _bussola, PALETAS
    if deitado:
        cx, cy, r = int(W * 0.77), int(H * 0.5), int(H * 0.3)
    else:
        cx, cy, r = W // 2, int(H * 0.56), int(W * 0.3)
    som = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(som).ellipse((cx - r * 1.2, cy - r * 1.1, cx + r * 1.2, cy + r * 1.3), fill=(0, 0, 0, 150))
    img.alpha_composite(som.filter(ImageFilter.GaussianBlur(r * 0.15)))
    d = ImageDraw.Draw(img)
    _bussola(d, cx, cy, r, math.pi - 0.08, PALETAS["ciencia"])
    _seta(d, cx + r * 1.25, cy + r * 1.3, cx + r * 0.12, cy + r * 0.86, larg=max(20, r // 9))


def _sinal_thumb(img, W, H):
    """Radiotelescópio na beira da Terra realista, o sinal chegando de uma estrela, e o "Wow!" em vermelho."""
    import math
    deitado = W > H
    R = int(H * 0.9) if deitado else int(W * 0.75)
    ex, ey = (int(W * 0.78), int(H * 1.55)) if deitado else (W // 2, int(H * 1.12))
    t = terra(R, seed=52)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    from .voce import _radiotelescopio, PALETAS
    p = PALETAS["ciencia"]
    s = int(H * 0.5) if deitado else int(W * 0.62)
    cx = int(W * 0.8) if deitado else int(W * 0.42)
    chao = ey - R + int(s * 0.06)
    fx, fy = _radiotelescopio(d, cx, chao, s, 0.0, p)
    sx, sy = (int(W * 0.95), int(H * 0.08)) if deitado else (int(W * 0.88), int(H * 0.36))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((sx - 60, sy - 60, sx + 60, sy + 60), fill=(255, 240, 180, 220))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((sx - 22, sy - 22, sx + 22, sy + 22), fill=(255, 250, 230))
    for k in range(6):                                           # o sinal descendo
        f = (k + 1) / 7
        x, y = sx + (fx - sx) * f, sy + (fy - sy) * f
        rr = 20 + k * 6
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(90, 215, 255, 240), width=max(5, s // 80))
    fw = ImageFont.truetype(str(FONTE), int(s * 0.32))
    wx, wy = (int(W * 0.4), int(H * 0.5)) if deitado else (int(W * 0.08), int(H * 0.36))
    d.text((wx, wy), "Wow!", font=fw, fill=(230, 30, 40), stroke_width=8, stroke_fill=(255, 255, 255))


def _rocha(ar, seed=5, luz_dir=(-0.55, -0.6)):
    S = ar * 2 + 4
    X = (np.arange(S)[None, :] - S / 2) / ar
    Y = (np.arange(S)[:, None] - S / 2) / ar
    m2 = X ** 2 + Y ** 2
    rug = _ruido(S, S, max(6, ar // 6), seed)
    borda = 1 + (rug - 0.5) * 0.3
    Z = np.sqrt(np.clip(1 - m2, 0, 1))
    luz = np.clip(X * luz_dir[0] + Y * luz_dir[1] + Z * 0.6, 0, 1)
    base = (95 + 90 * rug)[..., None] * np.array([1.0, 0.92, 0.85])
    for ux, uy, rr in ((-0.3, -0.2, 0.22), (0.25, 0.3, 0.18), (0.35, -0.35, 0.12), (-0.2, 0.45, 0.1)):
        base = np.where(((X - ux) ** 2 + (Y - uy) ** 2 < rr * rr)[..., None], base * 0.6, base)
    cor = base * (0.25 + 0.95 * luz)[..., None]
    a = np.clip((borda - np.sqrt(m2)) * ar * 1.2, 0, 1) * 255
    return Image.fromarray(np.dstack([cor.clip(0, 255), a]).astype("uint8"), "RGBA")


def _satelite(d, x, y, s, ang=0):
    import math
    c, si = math.cos(ang), math.sin(ang)
    def p(dx, dy):
        return (x + dx * c - dy * si, y + dx * si + dy * c)
    for lado in (-1, 1):
        d.polygon([p(lado * s * 0.45, -s * 0.18), p(lado * s * 1.35, -s * 0.18), p(lado * s * 1.35, s * 0.18), p(lado * s * 0.45, s * 0.18)],
                  fill=(40, 110, 220), outline=(200, 230, 255))
        d.line([p(lado * s * 0.9, -s * 0.18), p(lado * s * 0.9, s * 0.18)], fill=(200, 230, 255), width=2)
    d.polygon([p(-s * 0.4, -s * 0.35), p(s * 0.4, -s * 0.35), p(s * 0.4, s * 0.35), p(-s * 0.4, s * 0.35)], fill=(230, 190, 70), outline=(60, 40, 10))
    d.ellipse((x - s * 0.15, y - s * 0.6, x + s * 0.15, y - s * 0.3), fill=(235, 235, 240))


def _raspando(img, W, H):
    """Apophis: a rocha passando por DENTRO do anel dos satélites, rente à Terra."""
    import math
    R = 520
    t = terra(R, seed=52)
    ex, ey = W // 2, int(H * 1.0)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    ra, rb = R * 1.75, R * 1.75                                  # anel dos satélites (geoestacionários), tracejado
    for k in range(0, 180, 6):
        a0, a1 = math.radians(180 + k), math.radians(180 + k + 3.5)
        d.line([(ex + math.cos(a0) * ra, ey + math.sin(a0) * rb), (ex + math.cos(a1) * ra, ey + math.sin(a1) * rb)], fill=(120, 200, 255, 230), width=7)
    for ang in (205, 250, 300, 335):
        a = math.radians(ang)
        _satelite(d, ex + math.cos(a) * ra, ey + math.sin(a) * rb, 34, a + math.pi / 2)
    fl = ImageFont.truetype(str(FONTE), 44)
    d.text((ex - 430, ey - rb * 0.97 - 80), "SATÉLITES", font=fl, fill=(150, 215, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    ax, ay, ar = int(W * 0.6), int(ey - R * 1.36), 120                     # a rocha, DENTRO do anel
    rastro = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rastro)
    for k in range(1, 26):
        x, y = ax + k * 26, ay - k * 9
        rr = ar * (1 - k / 30)
        dr.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 255, 255, int(70 * (1 - k / 26))))
    img.alpha_composite(rastro.filter(ImageFilter.GaussianBlur(10)))
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((ax - ar * 1.6, ay - ar * 1.6, ax + ar * 1.6, ay + ar * 1.6), fill=(255, 60, 40, 120))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(35)))
    rocha = _rocha(ar)
    img.alpha_composite(rocha, (ax - rocha.width // 2, ay - rocha.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    # seta da distância até a Terra
    topo = ey - R
    d.line((ax - 190, ay + 30, ax - 190, topo - 10), fill=(255, 196, 40), width=8)
    d.polygon([(ax - 212, topo - 10), (ax - 168, topo - 10), (ax - 190, topo + 22)], fill=(255, 196, 40))
    d.polygon([(ax - 212, ay + 30), (ax - 168, ay + 30), (ax - 190, ay - 2)], fill=(255, 196, 40))
    fb = ImageFont.truetype(str(FONTE), 58)
    d.text((ax - 520, (ay + topo) / 2 - 40), "30 MIL KM", font=fb, fill=(255, 196, 40), stroke_width=5, stroke_fill=(0, 0, 0))
    # selo vermelho: a data
    fs = ImageFont.truetype(str(FONTE), 48)
    txt = "SEXTA-FEIRA 13"
    tw = fs.getlength(txt)
    y0 = int(H * 0.36)
    d.rounded_rectangle(((W - tw) / 2 - 36, y0, (W + tw) / 2 + 36, y0 + 82), radius=20, fill=(220, 30, 40))
    d.text(((W - tw) / 2, y0 + 10), txt, font=fs, fill=(255, 255, 255))
    return img


def _venus_thumb(img, W, H):
    """Vênus: o planeta gigante em brasa embaixo, você (com medo) descendo em cima dele com o traje esquentando,
    a seta vermelha em você, o número grande (464 °C) e o selo vermelho da sonda que durou só 2 horas."""
    import math
    from .planetas import planeta
    from .voce import _astro_mini
    deitado = W > H
    R = int(H * 0.75) if deitado else int(W * 0.75)
    cx, cy = (W * 0.62, H + R * 0.55) if deitado else (W * 0.5, H + R * 0.42)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))                 # calor subindo do planeta
    ImageDraw.Draw(gl).ellipse((cx - R * 1.35, cy - R * 1.35, cx + R * 1.35, cy + R * 1.35), fill=(255, 90, 20, 150))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(R * 0.18)))
    v = planeta("venus", R, 2.0)
    v = v.crop(v.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
    arr = np.asarray(v).astype(np.float32)                        # tinge de brasa: amarelo-laranja, mais vermelho na borda
    yy, xx = np.mgrid[0:v.height, 0:v.width]
    rr = np.sqrt((xx - v.width / 2) ** 2 + (yy - v.height / 2) ** 2) / (v.width / 2)
    borda = np.clip((rr - 0.55) / 0.45, 0, 1)[..., None]
    alvo = np.array([255, 150, 40]) * (1 - borda) + np.array([230, 60, 20]) * borda
    arr[..., :3] = arr[..., :3] * 0.45 + alvo * (arr[..., :3].mean(-1, keepdims=True) / 255) * 0.95 + alvo * 0.12
    v = Image.fromarray(arr.clip(0, 255).astype("uint8"), "RGBA")
    img.alpha_composite(v, (int(cx - v.width / 2), int(cy - v.height / 2)))
    # você descendo, com o traje esquentando (fumaça subindo do traje)
    if deitado:                                                   # o texto do título fica à esquerda: tudo à direita
        tam, px, py = H * 0.26, W * 0.72, cy - R + H * 0.06
    else:
        tam, px, py = W * 0.25, W * 0.75, cy - R - W * 0.02
    aura = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ad = ImageDraw.Draw(aura)
    ad.ellipse((px - tam * 0.55, py - tam * 1.6, px + tam * 0.55, py - tam * 0.1), fill=(255, 110, 30, 140))
    img.alpha_composite(aura.filter(ImageFilter.GaussianBlur(tam * 0.25)))
    fum = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fum)
    for k, dx in enumerate((-0.32, 0.0, 0.3)):
        x0 = px + dx * tam
        pts = [(x0 + math.sin(q * 0.9 + k) * tam * 0.08, py - tam * 1.82 - q * tam * 0.07) for q in range(6)]
        fd.line(pts, fill=(235, 235, 240, 190), width=max(4, int(tam * 0.05)), joint="curve")
    img.alpha_composite(fum.filter(ImageFilter.GaussianBlur(3)))
    _astro_mini(img, px, py, math.radians(-90), tam, 1.0, cor=(250, 228, 205, 255), t=0.9, medo=True)
    d = ImageDraw.Draw(img)
    # o número grande (à esquerda) e a seta vermelha saindo dele até você
    fn_ = ImageFont.truetype(str(FONTE), int(H * 0.15) if deitado else int(W * 0.19))
    txt = "464 °C"
    tw = fn_.getlength(txt)
    nx, ny = (W - tw - 30, H * 0.05) if deitado else (W * 0.04, H * 0.35)
    d.text((nx, ny), txt, font=fn_, fill=(255, 196, 40), stroke_width=8, stroke_fill=(60, 0, 0))
    if deitado:
        bx, by = px + tam * 0.45, py - tam * 0.95
        ax, ay = nx + tw * 0.85, ny + fn_.size * 1.75
    else:
        bx, by = px - tam * 0.5, py - tam * 0.8
        ax, ay = (nx + tw * 0.4, ny + fn_.size * 1.35)
    ux, uy = bx - ax, by - ay
    nn = math.hypot(ux, uy)
    ux, uy = ux / nn, uy / nn
    lw = tam * 0.16
    for cor, extra in (((255, 255, 255), lw * 0.45), ((228, 30, 44), 0)):
        d.line((ax, ay, bx - ux * tam * 0.38, by - uy * tam * 0.38), fill=cor, width=int(lw + extra * 2))
        cab = tam * 0.45 + extra * 1.6
        d.polygon([(bx + ux * extra, by + uy * extra), (bx - ux * cab - uy * cab * 0.75, by - uy * cab + ux * cab * 0.75),
                   (bx - ux * cab + uy * cab * 0.75, by - uy * cab - ux * cab * 0.75)], fill=cor)
    fs = ImageFont.truetype(str(FONTE), int(H * 0.045) if deitado else 50)
    sel = "SONDA DUROU 2 HORAS"
    sw = fs.getlength(sel)
    if not deitado:                                               # no 16:9 o título já ocupa a esquerda: sem selo
        sx, sy = (W - sw) / 2 - 30, H * 0.275
        d.rounded_rectangle((sx, sy, sx + sw + 60, sy + fs.size * 1.6), radius=18, fill=(220, 30, 40))
        d.text((sx + 30, sy + fs.size * 0.22), sel, font=fs, fill=(255, 255, 255))
    return img


def _tempestade(img, W, H):
    """Tempestade solar: o Sol cospe uma língua de fogo que bate na Terra; o lado noturno fica sem luz (cidades apagando)."""
    import math
    sx, sy, sr = int(W * 0.95), int(H * 0.36), 330
    for k, (rr, a) in enumerate(((620, 50), (480, 80), (380, 130))):
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=(255, 140 + k * 30, 30, a))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(50)))
    S = sr * 2 + 4
    X = (np.arange(S)[None, :] - S / 2) / sr
    Y = (np.arange(S)[:, None] - S / 2) / sr
    m2 = X ** 2 + Y ** 2
    gr = _ruido(S, S, 14, 9)
    cor = np.stack([255 + 0 * gr, 150 + 90 * gr, 20 + 60 * gr], -1) * (1 - 0.35 * m2)[..., None]
    a = np.clip((1 - np.sqrt(m2)) * sr * 1.2, 0, 1) * 255
    sol = Image.fromarray(np.dstack([cor.clip(0, 255), a]).astype("uint8"), "RGBA")
    img.alpha_composite(sol, (sx - S // 2, sy - S // 2))
    R = 300                                                                  # a Terra
    t = terra(R, seed=61)
    ex, ey = int(W * 0.3), int(H * 0.72)
    # a ejeção: um jato largo de plasma do Sol até a Terra
    jato = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dj = ImageDraw.Draw(jato)
    for k in range(60):
        f = k / 59
        x = sx - 260 + (ex + R * 0.9 - (sx - 260)) * f
        y = sy + 60 + (ey - R * 0.4 - (sy + 60)) * f + math.sin(f * 7) * 25
        rr = 150 - 70 * f
        dj.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, int(200 - 80 * f), 40, int(120 - 40 * f)))
    img.alpha_composite(jato.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(4):                                                       # escudo magnético (linhas de campo)
        rr = R * (1.35 + k * 0.22)
        d.arc((ex - rr * 1.2, ey - rr, ex + rr * 1.2, ey + rr), 200, 340, fill=(120, 220, 255, 170 - k * 30), width=6)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(9):                                                       # faíscas no impacto
        a_ = math.radians(-60 + k * 14)
        x0, y0 = ex + math.cos(a_) * R * 1.05, ey + math.sin(a_) * R * 1.05
        d.line((x0, y0, x0 + math.cos(a_) * 70, y0 + math.sin(a_) * 70), fill=(255, 240, 150), width=6)
    # selo: sem luz e sem internet
    fs = ImageFont.truetype(str(FONTE), 50)
    txt = "SEM LUZ E SEM INTERNET"
    tw = fs.getlength(txt)
    y0 = int(H * 0.88) - 120
    d.rounded_rectangle(((W - tw) / 2 - 36, y0, (W + tw) / 2 + 36, y0 + 84), radius=20, fill=(220, 30, 40))
    d.text(((W - tw) / 2, y0 + 10), txt, font=fs, fill=(255, 255, 255))
    return img


def _mar_sobe(W, H):
    """O mar subindo 58 m: corte de uma cidade com o prédio de 20 andares engolido e uma pessoa no telhado."""
    yy = np.linspace(0, 1, H)[:, None]
    ceu = np.array([255, 150, 80]) * (1 - yy) ** 2 + np.array([30, 40, 90]) * (1 - (1 - yy) ** 2)
    img = Image.fromarray(np.repeat(ceu[:, None, :], W, axis=1).reshape(H, W, 3).clip(0, 255).astype("uint8")).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    nivel = int(H * 0.5)
    import random
    rnd = random.Random(4)
    for x0, w, hh in ((-20, 200, 0.26), (170, 170, 0.20), (330, 230, 0.33), (760, 180, 0.22), (920, 200, 0.28)):
        top = int(H * 0.82 - H * hh)
        d.rectangle((x0, top, x0 + w, H), fill=(40, 46, 70))
        for yy_ in range(top + 30, H, 70):
            for xx in range(x0 + 22, x0 + w - 30, 52):
                d.rectangle((xx, yy_, xx + 26, yy_ + 36), fill=(255, 220, 120) if rnd.random() < 0.4 else (60, 70, 100))
    px0, px1, ptop = 560, 760, int(H * 0.44)                                 # o prédio de 20 andares
    d.rectangle((px0, ptop, px1, H), fill=(70, 78, 110), outline=(20, 22, 40), width=6)
    for k, yy_ in enumerate(range(ptop + 24, H, 62)):
        for xx in range(px0 + 22, px1 - 30, 50):
            d.rectangle((xx, yy_, xx + 26, yy_ + 34), fill=(255, 220, 120))
    from .voce import _pessoa
    _pessoa(d, (px0 + px1) // 2, ptop - 6, 120, (250, 250, 250), 0.0, "assustado" if False else "parado", fundo=(30, 40, 90))
    agua = Image.new("RGBA", (W, H), (0, 0, 0, 0))                           # a água cobrindo tudo
    da = ImageDraw.Draw(agua)
    import math
    pts = [(x, nivel + math.sin(x / 70) * 14) for x in range(0, W + 20, 20)]
    da.polygon(pts + [(W, H), (0, H)], fill=(20, 110, 200, 205))
    da.line(pts, fill=(200, 240, 255, 255), width=8)
    for k in range(30):
        x = rnd.randint(0, W)
        y = rnd.randint(nivel + 40, H)
        da.line((x, y, x + rnd.randint(30, 90), y), fill=(150, 210, 255, 90), width=3)
    img.alpha_composite(agua)
    d = ImageDraw.Draw(img, "RGBA")
    x = 120                                                                   # régua: +58 m
    d.line((x, nivel, x, H * 0.95), fill=(255, 196, 40), width=8)
    d.polygon([(x - 22, nivel + 30), (x + 22, nivel + 30), (x, nivel - 2)], fill=(255, 196, 40))
    fb = ImageFont.truetype(str(FONTE), 92)
    d.text((x + 30, nivel + 50), "+58 M", font=fb, fill=(255, 196, 40), stroke_width=6, stroke_fill=(0, 0, 0))
    fs = ImageFont.truetype(str(FONTE), 44)
    d.text((x + 34, nivel + 160), "20 ANDARES", font=fs, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    return img


def _raio_thumb(img, W, H):
    """Megaflash: a Terra realista embaixo, nuvens de tempestade e um raio horizontal atravessando a tela inteira,
    com a régua vermelha "829 KM" e você pequeno olhando para cima."""
    import math
    from .voce import _raio_pts, _pessoa
    deitado = W > H
    R = int(W * 1.1) if deitado else int(W * 0.95)
    ex, ey = (int(W * 0.62), int(H + R * 0.78)) if deitado else (W // 2, int(H * 0.8 + R * 0.86))
    t = terra(R, seed=73)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    y_raio = int(H * 0.6) if deitado else int(H * 0.5)
    nuv = Image.new("RGBA", img.size, (0, 0, 0, 0))              # nuvens de tempestade acesas pelo clarão
    dn = ImageDraw.Draw(nuv)
    import random
    for k in range(40):
        rnd = random.Random(k + 3)
        x = rnd.random() * W * 1.2 - W * 0.1
        y = y_raio + (rnd.random() - 0.5) * H * (0.22 if deitado else 0.14)
        rr = (90 + rnd.random() * 110) * (0.7 if deitado else 1)
        c = 70 + int(70 * rnd.random())
        dn.ellipse((x - rr, y - rr * 0.55, x + rr, y + rr * 0.55), fill=(c, c + 8, c + 40, 220))
    img.alpha_composite(nuv.filter(ImageFilter.GaussianBlur(6)))
    x0 = int(W * 0.42) if deitado else -40
    pts = _raio_pts(x0, y_raio + 20, W + 40, y_raio - 30, 17, n=44, amp=34 if deitado else 50)
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    dg.line(pts, fill=(150, 200, 255, 200), width=60, joint="curve")
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(img, "RGBA")
    d.line(pts, fill=(190, 225, 255, 255), width=22, joint="curve")
    d.line(pts, fill=(255, 255, 255, 255), width=10, joint="curve")
    for k in range(3, len(pts) - 2, 5):                           # galhos
        x, y = pts[k]
        g = _raio_pts(x, y, x + (k % 3 - 1) * 70, y + 90 + (k % 4) * 20, k, n=5, amp=14)
        d.line(g, fill=(230, 240, 255, 230), width=5)
    yr = y_raio + (int(H * 0.12) if deitado else int(H * 0.11))  # régua vermelha da distância
    xa, xb = (x0 + 20, W - 40) if deitado else (60, W - 60)
    d.line((xa, yr, xb, yr), fill=(230, 30, 40), width=14)
    for x in (xa, xb):
        d.line((x, yr - 40, x, yr + 40), fill=(230, 30, 40), width=14)
    fr = ImageFont.truetype(str(FONTE), int(H * 0.12) if deitado else int(W * 0.16))
    txt = "829 KM"
    tw = fr.getlength(txt)
    d.text(((xa + xb) / 2 - tw / 2, yr + 30), txt, font=fr, fill=(255, 255, 255), stroke_width=8, stroke_fill=(230, 30, 40))
    if not deitado:                                               # você pequeno no canto, olhando o raio
        px = int(W * 0.88)
        chao = int(ey - math.sqrt(max(0, R * R - (px - ex) ** 2))) + 14
        _pessoa(d, px, chao, 150, (245, 245, 250), 0.0, "parado", fundo=(10, 16, 40))


def _tunguska_thumb(img, W, H):
    """Tunguska: a Terra realista embaixo, uma bola de fogo explodindo no ar logo acima dela, a onda de choque e a seta
    vermelha apontando que embaixo não ficou cratera."""
    import math
    deitado = W > H
    R = int(W * 1.1) if deitado else int(W * 0.95)
    ex, ey = (int(W * 0.66), int(H + R * 0.72)) if deitado else (W // 2, int(H * 0.8 + R * 0.86))
    t = terra(R, seed=88)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    topo = ey - R
    bx = int(W * 0.8) if deitado else W // 2
    by = topo - (int(H * 0.2) if deitado else int(H * 0.13))
    for k, (rr, a) in enumerate(((int(H * 0.42) if deitado else 520, 70), (int(H * 0.3) if deitado else 380, 110), (int(H * 0.2) if deitado else 250, 170))):
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((bx - rr, by - rr, bx + rr, by + rr), fill=(255, 150 + k * 40, 40 + k * 50, a))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    rc = int(H * 0.09) if deitado else 120
    cauda = Image.new("RGBA", img.size, (0, 0, 0, 0))            # rastro de fogo de quem chegou do alto à direita
    dc = ImageDraw.Draw(cauda)
    for k in range(30):
        u = k / 29
        x, y = bx + u * W * 0.45, by - u * H * (0.5 if deitado else 0.3)
        rr = rc * (0.9 - 0.7 * u)
        dc.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, int(120 + 60 * u), 30, int(200 * (1 - u))))
    img.alpha_composite(cauda.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(img, "RGBA")
    for k, (q, cor) in enumerate(((1.25, (255, 90, 20)), (1.0, (255, 150, 40)), (0.72, (255, 210, 90)), (0.42, (255, 250, 220)))):
        d.ellipse((bx - rc * q, by - rc * q, bx + rc * q, by + rc * q), fill=cor)
    for k in range(3):                                            # onda de choque descendo até o chão
        rr = rc * (2.2 + k * 0.9)
        d.arc((bx - rr, by - rr * 0.8, bx + rr, by + rr * 0.8), 20, 160, fill=(255, 230, 170, 200 - k * 50), width=10)
    for k in range(9):                                            # raios de luz
        a = math.radians(200 + k * 17)
        d.line((bx + math.cos(a) * rc * 1.3, by + math.sin(a) * rc * 1.3, bx + math.cos(a) * rc * 2.2, by + math.sin(a) * rc * 2.2), fill=(255, 245, 200), width=8)
    from .voce import _pessoa
    if deitado:
        return
    px = int(W * 0.18)
    chao = int(ey - math.sqrt(max(0, R * R - (px - ex) ** 2))) + 14
    _pessoa(d, px, chao, int(H * 0.14) if deitado else 160, (245, 245, 250), 0.0, "parado", fundo=(10, 16, 40))
    _seta(d, int(W * 0.12), int(H * 0.5), bx - rc - 40, by - 10, larg=30)


def _conversa_jupiter_thumb(img, W, H):
    """"Os astros conversam" (Júpiter protege a Terra?): Júpiter enorme com cara de malícia, a fila de pedaços do
    cometa caindo nele, uma pedra saindo dele em direção à Terra pequena em choque, a seta vermelha na pedra,
    UM número (21 pedaços) e o selo vermelho."""
    from .astros_falam import astro, rosto, _pedra
    import math
    deitado = W > H
    if deitado:
        R, cx, cy = int(H * 0.36), int(W * 0.74), int(H * 0.60)
        tx, ty, r2 = int(W * 0.93), int(H * 0.17), int(H * 0.09)
        orig = (W * 0.5, -H * 0.2)
    else:
        R, cx, cy = int(W * 0.31), int(W * 0.42), int(H * 0.51)
        tx, ty, r2 = int(W * 0.84), int(H * 0.61), int(W * 0.085)
        orig = (-W * 0.2, H * 0.36)
    j = astro("jupiter", R)
    img.alpha_composite(j, (cx - j.width // 2, cy - j.height // 2))
    rosto(img, cx, cy, R, "malicia", (0.6, 0.2))
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    ang = math.atan2(cy - orig[1], cx - orig[0])                  # pedaços do cometa chegando
    for k in range(8):
        dist = R * (1.05 + 0.17 * k)
        _pedra(d, cx - math.cos(ang) * dist, cy - math.sin(ang) * dist, max(9, int(R * (0.075 - 0.005 * k))), ang)
    px, py = cx + (tx - cx) * 0.66, cy + (ty - cy) * 0.66         # a pedra que ele joga pro lado da Terra
    for k in range(9):
        g = 0.24 + 0.045 * k
        x, y = cx + (tx - cx) * g, cy + (ty - cy) * g
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 214, 40, 210))
    _pedra(d, px, py, int(R * 0.09), math.atan2(ty - cy, tx - cx))
    img.alpha_composite(cam)
    tr = astro("terra", r2)
    img.alpha_composite(tr, (tx - tr.width // 2, ty - tr.height // 2))
    rosto(img, tx, ty, r2, "choque", (-0.6, 0.3))
    d = ImageDraw.Draw(img)
    if not deitado:
        _seta(d, int(W * 0.96), int(H * 0.44), int(px + 18), int(py - 22), larg=24)
        _numero_selo(d, W, H, "21 PEDAÇOS", "ELE RASGOU UM COMETA", int(H * 0.69), int(H * 0.80))


def _conversa_saturno_thumb(img, W, H):
    """"Os astros conversam" (Saturno está perdendo os anéis?): Saturno enorme chorando, com o anel da direita
    se desfazendo em gelo que chove nele, a Terra pequena em choque, a seta vermelha no anel sumindo,
    UM número (100 milhões de anos) e o selo vermelho."""
    from .astros_falam import astro, rosto
    import math, random
    R, cx, cy = int(W * 0.27), int(W * 0.47), int(H * 0.50)
    s = astro("saturno", R)
    S = s.width                                                   # apaga o anel da metade direita, como se sumisse
    a = np.asarray(s.getchannel("A")).astype(np.float32)
    xs = np.arange(S, dtype=np.float32)[None, :] - S / 2
    ys = np.arange(S, dtype=np.float32)[:, None] - S / 2
    fora = np.sqrt(xs ** 2 + ys ** 2) > R * 1.02
    some = np.clip((xs - R * 0.9) / (R * 1.0), 0, 1)
    a = np.where(fora, a * (1 - 0.9 * some), a)
    s.putalpha(Image.fromarray(a.clip(0, 255).astype(np.uint8)))
    img.alpha_composite(s, (cx - S // 2, cy - S // 2))
    rosto(img, cx, cy, R, "triste", (0.5, 0.2))
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    rnd = random.Random(4)
    for k in range(26):                                           # o gelo do anel chovendo no planeta
        x0 = cx + R * rnd.uniform(1.25, 2.1)
        y0 = cy + R * rnd.uniform(-0.25, 0.15)
        f = rnd.uniform(0.15, 0.85)
        x1, y1 = cx + R * 0.55, cy + R * (0.55 if k % 2 else -0.55)
        x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        xb, yb = x0 + (x1 - x0) * (f - 0.1), y0 + (y1 - y0) * (f - 0.1)
        d.line((xb, yb, x, y), fill=(170, 230, 255, 230), width=8)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(230, 248, 255, 255))
    img.alpha_composite(cam)
    tx, ty, r2 = int(W * 0.84), int(H * 0.25), int(W * 0.085)
    tr = astro("terra", r2)
    img.alpha_composite(tr, (tx - tr.width // 2, ty - tr.height // 2))
    rosto(img, tx, ty, r2, "choque", (-0.6, 0.4))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.97), int(H * 0.36), int(cx + R * 1.75), int(cy - R * 0.12), larg=24)
    _numero_selo(d, W, H, "100 MI ANOS", "OS ANÉIS ESTÃO CAINDO NELE", int(H * 0.69), int(H * 0.80))


def _onda_monstro_thumb(img, W, H):
    """A onda Draupner: a parede de água gigante dobrando sobre a plataforma no mar de tempestade, você no convés com
    medo, a seta vermelha na crista, "25,6 M" e o selo "A 1ª ONDA MONSTRO COMPROVADA"."""
    from . import voce
    rgb = Image.new("RGB", (voce.W, voce.H))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._mar_noite_tempestade(rgb, d, voce.H * 0.5, 1.0, 0.3)
    base = voce.H * 0.66
    deck = voce.H * 0.52
    voce._plataforma_mar(d, voce.W * 0.76, base, deck, voce.W * 0.4, 0.3)
    voce._onda_monstro_desenho(rgb, voce.W * 0.2, base + 40, voce.H * 0.42, voce.W * 1.0, 1.0)
    d = ImageDraw.Draw(rgb, "RGBA")
    d.rectangle((0, 0, voce.W, voce.H), fill=(230, 236, 255, 18))
    voce._ESTILO["_n"] = 0
    voce._pessoa(d, voce.W * 0.88, deck - 40, 260, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    rgb = rgb.resize((W, H)) if (W, H) != rgb.size else rgb
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.98), int(H * 0.33), int(W * 0.6), int(H * 0.3), larg=26)
    _numero_selo(d, W, H, "25,6 M", "A 1ª ONDA MONSTRO COMPROVADA", int(H * 0.69), int(H * 0.80))


def _conversa_plutao_thumb(img, W, H):
    """"Os astros conversam" (Plutão quer voltar a ser planeta): Plutão enorme chorando com o coração na bochecha,
    a fila dos 8 planetas indo embora ao fundo sem ele, a Terra pequena em choque, a seta vermelha,
    UM número (76 ANOS) e o selo vermelho."""
    from .astros_falam import astro, rosto
    from .planetas import planeta
    d0 = ImageDraw.Draw(img)
    for k, nome in enumerate(["mercurio", "venus", "marte", "jupiter", "saturno", "urano", "netuno"]):   # os planetas "indo embora"
        r0 = [14, 22, 18, 46, 40, 28, 27][k]
        x0, y0 = int(W * (0.1 + 0.115 * k)), int(H * 0.30 + k * 4)
        p = planeta(nome, r0, 0.0) if nome != "saturno" else astro("saturno", r0)
        img.alpha_composite(p, (x0 - p.width // 2, y0 - p.height // 2))
    R, cx, cy = int(W * 0.30), int(W * 0.45), int(H * 0.52)
    s = astro("plutao", R)
    img.alpha_composite(s, (cx - s.width // 2, cy - s.height // 2))
    rosto(img, cx, cy, R, "triste", (0.45, -0.3))
    tx, ty, r2 = int(W * 0.84), int(H * 0.37), int(W * 0.085)
    tr = astro("terra", r2)
    img.alpha_composite(tr, (tx - tr.width // 2, ty - tr.height // 2))
    rosto(img, tx, ty, r2, "choque", (-0.6, 0.4))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.98), int(H * 0.60), int(cx + R * 0.78), int(cy + R * 0.42), larg=24)
    _numero_selo(d, W, H, "76 ANOS", "AÍ DEIXOU DE SER PLANETA", int(H * 0.69), int(H * 0.80))


def _conversa_venus_thumb(img, W, H):
    """"Os astros conversam" (Vênus, a gêmea que deu errado): Vênus enorme em brasa chorando, com o calor subindo,
    a Terra pequena (a gêmea que deu certo) em choque, a seta vermelha, UM número (+470 °C) e o selo vermelho."""
    from .astros_falam import astro, rosto
    import random
    R, cx, cy = int(W * 0.31), int(W * 0.45), int(H * 0.50)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((cx - R * 1.5, cy - R * 1.5, cx + R * 1.5, cy + R * 1.5), fill=(255, 90, 30, 120))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(R * 0.3)))
    from .astros_falam import _IRIS_ATUAL
    s = astro("venus_brasa", R)
    img.alpha_composite(s, (cx - s.width // 2, cy - s.height // 2))
    _IRIS_ATUAL[0] = "venus"
    rosto(img, cx, cy, R, "triste", (0.45, -0.3))
    _IRIS_ATUAL[0] = "terra"
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    rnd = random.Random(8)
    for k in range(26):                                           # bolhas de calor subindo
        x = cx + rnd.uniform(-0.9, 0.9) * R
        y = cy - R * rnd.uniform(0.95, 1.5)
        r = R * rnd.uniform(0.03, 0.07)
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 130, 60, 210), width=5)
    img.alpha_composite(cam)
    tx, ty, r2 = int(W * 0.84), int(H * 0.30), int(W * 0.095)
    tr = astro("terra", r2)
    img.alpha_composite(tr, (tx - tr.width // 2, ty - tr.height // 2))
    rosto(img, tx, ty, r2, "choque", (-0.6, 0.4))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.98), int(H * 0.60), int(cx + R * 0.8), int(cy + R * 0.45), larg=24)
    _numero_selo(d, W, H, "+470 °C", "MAIS QUENTE QUE MERCÚRIO", int(H * 0.69), int(H * 0.80))


def _cachoeira_mar_thumb(img, W, H):
    """A maior cachoeira do mundo, no fundo do mar: o mar em corte com a cortina de água gelada despencando pela
    encosta, você mergulhando com medo na beira, a seta vermelha na queda, "3,5 KM" e o selo."""
    from . import voce
    rgb = Image.new("RGB", (voce.W, voce.H))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._cat_corte(rgb, d, 1.3, sup=voce.H * 0.06)
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._ESTILO["_n"] = 0
    voce._pessoa(d, voce.W * 0.27, voce.H * voce._CAT_PLAT - 150, 300, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    rgb = rgb.resize((W, H)) if (W, H) != rgb.size else rgb
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.98), int(H * 0.40), int(W * 0.6), int(H * 0.56), larg=28)
    _numero_selo(d, W, H, "3,5 KM", "MAIS DE 3X A MAIOR EM TERRA", int(H * 0.66), int(H * 0.77))


def _catatumbo_thumb(img, W, H):
    """O lugar com mais raios do mundo (Catatumbo): a noite no lago com raios gigantes caindo dos dois lados, você
    com medo na varanda da palafita, a seta vermelha num raio, "300 NOITES" e o selo."""
    from . import voce
    rgb = Image.new("RGB", (voce.W, voce.H))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._maracaibo(rgb, d, 0.13, horiz=voce.H * 0.58, freq=6.0)
    d = ImageDraw.Draw(rgb, "RGBA")
    for k, (bx, sd) in enumerate([(voce.W * 0.18, 11), (voce.W * 0.8, 23), (voce.W * 0.55, 5)]):
        pts = voce._raio_pts(bx + 60, voce.H * 0.05, bx, voce.H * 0.6, sd, n=30, amp=55)
        voce._raio_desenha(d, pts, 1.0, 0.1 + k, sd, larg=14 if k < 2 else 9)
    d.rectangle((voce.W * 0.22, voce.H * 0.6, voce.W * 0.78, voce.H * 0.63), fill=(70, 52, 44))
    voce._ESTILO["_n"] = 0
    voce._pessoa(d, voce.W * 0.4, voce.H * 0.6, 330, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    rgb = rgb.resize((W, H)) if (W, H) != rgb.size else rgb
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.98), int(H * 0.44), int(W * 0.84), int(H * 0.34), larg=26)
    _numero_selo(d, W, H, "300 NOITES", "COM RAIOS POR ANO: O RECORDE", int(H * 0.66), int(H * 0.77))


def _conversa_netuno_thumb(img, W, H):
    """"Os astros conversam" (Netuno sozinho desde 1989): Netuno enorme chorando, a sonda pequenininha indo embora
    lá no alto com o rastro, a Terra pequena e longe em choque, a seta vermelha, UM número (1 VISITA) e o selo."""
    from .astros_falam import astro, rosto, _IRIS_ATUAL
    R, cx, cy = int(W * 0.31), int(W * 0.44), int(H * 0.52)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((cx - R * 1.45, cy - R * 1.45, cx + R * 1.45, cy + R * 1.45), fill=(60, 120, 255, 110))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(R * 0.3)))
    s = astro("netuno", R)
    img.alpha_composite(s, (cx - s.width // 2, cy - s.height // 2))
    _IRIS_ATUAL[0] = "netuno"
    rosto(img, cx, cy, R, "triste", (0.5, -0.5))
    _IRIS_ATUAL[0] = "terra"
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    bx, by = int(W * 0.86), int(H * 0.30)                         # a sonda indo embora, com o rastro passando perto dele
    for j in range(22):
        f = j / 21
        px = cx - R * 0.9 + (bx - (cx - R * 0.9)) * f
        py = cy - R * 1.15 - (cy - R * 1.15 - by) * f ** 1.6
        d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=(255, 214, 60, 200))
    s_ = 0.9
    d.ellipse((bx - 46 * s_, by - 46 * s_, bx + 46 * s_, by + 46 * s_), fill=(235, 235, 240, 255), outline=(150, 150, 160), width=4)
    d.ellipse((bx - 14 * s_, by - 14 * s_, bx + 14 * s_, by + 14 * s_), fill=(180, 180, 190, 255))
    d.rectangle((bx - 20 * s_, by + 40 * s_, bx + 20 * s_, by + 76 * s_), fill=(150, 120, 60, 255))
    d.line((bx + 20 * s_, by + 58 * s_, bx + 110 * s_, by + 70 * s_), fill=(210, 210, 220, 255), width=5)
    d.line((bx - 20 * s_, by + 58 * s_, bx - 90 * s_, by + 96 * s_), fill=(210, 210, 220, 255), width=5)
    img.alpha_composite(cam)
    tx, ty, r2 = int(W * 0.13), int(H * 0.33), int(W * 0.06)       # a Terra lá longe
    tr = astro("terra", r2)
    img.alpha_composite(tr, (tx - tr.width // 2, ty - tr.height // 2))
    rosto(img, tx, ty, r2, "choque", (0.6, 0.4))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.98), int(H * 0.60), int(cx + R * 0.8), int(cy + R * 0.45), larg=24)
    _numero_selo(d, W, H, "1 VISITA", "SÓ UMA SONDA FOI ATÉ LÁ", int(H * 0.69), int(H * 0.80))


def _tubarao_velho_thumb(img, W, H):
    """O tubarão-da-Groenlândia: o bicho enorme passando sob o gelo, você pequeno com medo mergulhando embaixo,
    a seta vermelha nele, "272 ANOS" e o selo "O VERTEBRADO QUE VIVE MAIS"."""
    from . import voce
    rgb = Image.new("RGB", (voce.W, voce.H))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._mar_artico(rgb, d, 0.5)
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._tubarao_bicho(d, voce.W * 0.7, voce.H * 0.44, voce.W * 1.3, 0.3, olha=-1)
    voce._ESTILO["_n"] = 0
    voce._pessoa(d, voce.W * 0.8, voce.H * 0.66, 250, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    rgb = rgb.resize((W, H)) if (W, H) != rgb.size else rgb
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.6), int(H * 0.3), int(W * 0.24), int(H * 0.4), larg=26)
    _numero_selo(d, W, H, "272 ANOS", "O VERTEBRADO QUE VIVE MAIS", int(H * 0.69), int(H * 0.80))


def _son_doong_thumb(img, W, H):
    """Son Doong: o salão gigante com a luz entrando pelo buraco do teto, a selva e a nuvem lá dentro, você
    minúsculo e com medo na beira do rio, a seta vermelha em você, "200 M" e o selo do prédio de 40 andares."""
    from . import voce
    rgb = Image.new("RGB", (voce.W, voce.H))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._caverna_salao(rgb, d, 0.8, nuvem=0.8, abertura=(0.58, 0.3))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._ESTILO["_n"] = 0
    voce._pessoa(d, voce.W * 0.2, voce.H * 0.725, 150, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    rgb = rgb.resize((W, H)) if (W, H) != rgb.size else rgb
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.5), int(H * 0.56), int(W * 0.26), int(H * 0.63), larg=24)
    _numero_selo(d, W, H, "200 M", "CABE UM PRÉDIO DE 40 ANDARES", int(H * 0.73), int(H * 0.843))


def _conversa_fobos_thumb(img, W, H):
    """"Os astros conversam" (Fobos vai cair em Marte): Marte enorme embaixo em choque, Fobos chorando em cima
    com as estrias acesas, a espiral vermelha tracejada descendo até Marte, "6.000 KM" e o selo vermelho."""
    from .astros_falam import astro, rosto, _IRIS_ATUAL
    R, cx, cy = int(W * 0.37), int(W * 0.5), int(H * 0.78)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((cx - R * 1.35, cy - R * 1.35, cx + R * 1.35, cy + R * 1.35), fill=(255, 120, 60, 110))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(R * 0.3)))
    m = astro("marte", R)
    img.alpha_composite(m, (cx - m.width // 2, cy - m.height // 2))
    _IRIS_ATUAL[0] = "marte"
    rosto(img, cx, cy, R, "choque", (-0.5, -0.6))
    fR, fx, fy = int(W * 0.16), int(W * 0.33), int(H * 0.335)
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    pts = []
    for j in range(50):                                            # a espiral de queda, de Fobos até Marte
        f = j / 49
        a = math.atan2(fy - cy, fx - cx) - f * 2 * math.pi * 0.42
        rr = math.hypot(fx - cx, fy - cy) * (1 - f) + R * 1.06 * f
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    for j in range(0, len(pts) - 1, 2):
        d.line(pts[j] + pts[j + 1], fill=(255, 70, 50, 240), width=14)
    img.alpha_composite(cam)
    f_ = astro("fobos_estrias", fR)
    img.alpha_composite(f_, (fx - f_.width // 2, fy - f_.height // 2))
    _IRIS_ATUAL[0] = "fobos"
    rosto(img, fx, fy, fR, "triste", (0.5, 0.6))
    _IRIS_ATUAL[0] = "terra"
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.94), int(H * 0.27), int(fx + fR * 1.15), int(fy - fR * 0.05), larg=24)
    _numero_selo(d, W, H, "6.000 KM", "VAI CAIR OU VIRAR ANEL", int(H * 0.405), int(H * 0.522))


def _parker_thumb(img, W, H):
    """A sonda que passou raspando no Sol: o Sol enorme à esquerda tomando metade da tela, a sonda grande com o
    escudo em brasa e o rastro de velocidade, você (astronauta) com medo embaixo, a seta vermelha na sonda,
    "692 MIL KM/H" e o selo "NADA FEITO POR NÓS FOI TÃO RÁPIDO"."""
    from . import voce
    rgb = Image.new("RGB", (voce.W, voce.H))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._espaco_fundo(rgb, d, 0.5, 1)
    voce._cola_sol(rgb, -voce.W * 0.5, voce.H * 0.48, voce.W * 0.95, 0.0)
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._sonda_parker(d, voce.W * 0.6, voce.H * 0.42, 300, 0.4, quente=1.0, rastro=1.0)
    voce._ESTILO["_n"] = 0
    voce._ESTILO["astro"] = True
    voce._ESTILO["personagem"] = "astronauta"
    voce._pessoa(d, voce.W * 0.8, voce.H * 0.68, 300, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    rgb = rgb.resize((W, H)) if (W, H) != rgb.size else rgb
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.96), int(H * 0.24), int(W * 0.72), int(H * 0.36), larg=26)
    _numero_selo(d, W, H, "692 MIL KM/H", "NADA FEITO POR NÓS FOI TÃO RÁPIDO", int(H * 0.72), int(H * 0.83))


def _conversa_urano_thumb(img, W, H):
    """"Os astros conversam" (Urano vive deitado): Urano enorme de lado, com as faixas em pé e os anéis quase
    na vertical, o eixo amarelo tracejado deitado atravessando o planeta, a Terra pequena em choque, a seta
    vermelha, UM número (98°) e o selo."""
    import math
    from .astros_falam import astro, rosto, _IRIS_ATUAL
    R, cx, cy = int(W * 0.3), int(W * 0.5), int(H * 0.5)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((cx - R * 1.5, cy - R * 1.5, cx + R * 1.5, cy + R * 1.5), fill=(90, 220, 235, 100))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(R * 0.3)))
    s = astro("urano", R)
    img.alpha_composite(s, (cx - s.width // 2, cy - s.height // 2))
    d = ImageDraw.Draw(img)
    ang = math.radians(98)                                         # o eixo quase deitado
    ux, uy = math.sin(ang), -math.cos(ang)
    L = R * 1.6
    for j in range(-10, 10):
        f0, f1 = j / 10, (j + 0.55) / 10
        d.line((cx + ux * L * f0, cy + uy * L * f0, cx + ux * L * f1, cy + uy * L * f1), fill=(255, 214, 60, 255), width=14)
    hx, hy = cx + ux * L, cy + uy * L
    d.polygon([(hx + ux * 40, hy + uy * 40), (hx - uy * 26, hy + ux * 26), (hx + uy * 26, hy - ux * 26)], fill=(255, 214, 60, 255))
    _IRIS_ATUAL[0] = "urano"
    rosto(img, cx, cy, R, "triste", (-0.5, 0.5))
    tx, ty, r2 = int(W * 0.17), int(H * 0.69), int(W * 0.075)        # a Terra pequena em choque
    tr = astro("terra", r2)
    img.alpha_composite(tr, (tx - tr.width // 2, ty - tr.height // 2))
    _IRIS_ATUAL[0] = "terra"
    rosto(img, tx, ty, r2, "choque", (0.6, -0.5))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.97), int(H * 0.30), int(cx + R * 0.85), int(cy - R * 0.55), larg=24)
    _numero_selo(d, W, H, "98°", "O PLANETA QUE GIRA DEITADO", int(H * 0.73), int(H * 0.84))


def _pedras_thumb(img, W, H):
    """As pedras que andam: o lago seco rachado, a pedra enorme no meio com o rastro comprido atrás e a poeira,
    você com medo do lado, a seta vermelha na pedra, "320 KG" e o selo "NINGUÉM TINHA VISTO ATÉ 2013"."""
    from . import voce
    rgb = Image.new("RGB", (voce.W, voce.H))
    d = ImageDraw.Draw(rgb, "RGBA")
    voce._playa(rgb, d, 0.5, chao=0.52)
    d = ImageDraw.Draw(rgb, "RGBA")
    px, py = voce.W * 0.4, voce.H * 0.8
    voce._rastro(d, voce.W * 0.42, voce.H * 0.54, px - 230, py - 30, 60, curva=-260)
    for k in range(5):
        f = k / 5
        voce._el(d, px - 330 - f * 140, py - 40 - f * 70, 40 + 60 * f, 26 + 34 * f, fill=(235, 215, 185, int(170 * (1 - f))))
    voce._pedra_playa(d, px, py, 560)
    voce._ESTILO["_n"] = 0
    voce._pessoa(d, voce.W * 0.84, voce.H * 0.84, 330, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    rgb = rgb.resize((W, H)) if (W, H) != rgb.size else rgb
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.1), int(H * 0.58), int(W * 0.28), int(H * 0.66), larg=26)
    _numero_selo(d, W, H, "320 KG", "NINGUÉM TINHA VISTO ATÉ 2013", int(H * 0.30), int(H * 0.415))


def _numero_selo(d, W, H, num, selo, y_num, y_selo, x_num=None):
    """UM número grande em amarelo e um selo vermelho com o fato mais chocante."""
    fb = _fonte(num, W * 0.9, 190)                         # número largo encolhe para não sair da tela
    x = (W - fb.getlength(num)) / 2 if x_num is None else x_num
    _escreve(d, x, y_num, num, fb, AMARELO)
    fs = ImageFont.truetype(str(FONTE), 50)
    tw = fs.getlength(selo)
    d.rounded_rectangle(((W - tw) / 2 - 36, y_selo, (W + tw) / 2 + 36, y_selo + 86), radius=20, fill=(220, 30, 40))
    d.text(((W - tw) / 2, y_selo + 10), selo, font=fs, fill=(255, 255, 255))


def _lua_alvo_thumb(img, W, H):
    """2024 YR4: a Lua enorme dentro da mira, o asteroide em brasa vindo do alto, a Terra embaixo com você assustado,
    a seta vermelha na rocha, o 4% e o selo da data."""
    import math
    R = 680
    t = terra(R, seed=61)
    ex, ey = W // 2, int(H * 1.18)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    lx, ly, lr = int(W * 0.42), int(H * 0.5), 270
    m = lua(lr)
    img.alpha_composite(m, (lx - m.width // 2, ly - m.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    rr = lr + 60                                                   # a mira vermelha na Lua
    d.ellipse((lx - rr, ly - rr, lx + rr, ly + rr), outline=(230, 30, 40), width=12)
    d.ellipse((lx - rr * 0.45, ly - rr * 0.45, lx + rr * 0.45, ly + rr * 0.45), outline=(230, 30, 40), width=8)
    for a, b in (((lx - rr - 50, ly), (lx - rr * 0.3, ly)), ((lx + rr * 0.3, ly), (lx + rr + 50, ly)),
                 ((lx, ly - rr - 50), (lx, ly - rr * 0.3)), ((lx, ly + rr * 0.3), (lx, ly + rr + 50))):
        d.line((a, b), fill=(230, 30, 40), width=10)
    ax, ay, ar = int(W * 0.8), int(H * 0.33), 85                   # a rocha chegando, com rastro de fogo
    cauda = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(cauda)
    for k in range(36, 0, -1):
        f = k / 36
        x, y = ax + k * 9, ay - k * 13
        r_ = ar * (1.0 - 0.7 * f)
        dc.ellipse((x - r_, y - r_, x + r_, y + r_), fill=(255, int(230 - 160 * f), int(140 - 130 * f), int(240 * (1 - f) ** 0.7)))
    img.alpha_composite(cauda.filter(ImageFilter.GaussianBlur(12)))
    halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((ax - ar * 1.6, ay - ar * 1.6, ax + ar * 1.6, ay + ar * 1.6), fill=(255, 140, 50, 170))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(25)))
    rocha = _rocha(ar, seed=9)
    img.alpha_composite(rocha, (ax - rocha.width // 2, ay - rocha.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.95), int(H * 0.53), ax + 30, ay + ar + 20, larg=28)
    from .voce import _pessoa
    px = int(W * 0.78)
    chao = int(ey - math.sqrt(max(0, R * R - (px - ex) ** 2))) + 12
    _pessoa(d, px, chao, 150, (245, 245, 250), 0.0, "tremendo", fundo=(10, 16, 40))
    d.line((px - 18, chao - 98, px - 60, chao - 150), fill=(245, 245, 250), width=14)       # braço apontando para a Lua
    _numero_selo(d, W, H, "4%", "22 DE DEZEMBRO DE 2032", int(H * 0.6), int(H * 0.735), x_num=int(W * 0.64))


def _andromeda_thumb(img, W, H):
    """Andrômeda enorme no céu vindo na nossa direção, a Terra embaixo com você assustado, a seta vermelha, o 50% e o
    selo "CARA OU COROA"."""
    import math
    from .voce import _galaxia, _pessoa
    gx, gy = W * 0.55, H * 0.5
    halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((gx - 560, gy - 260, gx + 560, gy + 260), fill=(150, 120, 255, 70))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(60)))
    _galaxia(img, gx, gy, 520, 3.0, inclina=0.45, giro=0.0)
    R = 640
    t = terra(R, seed=73)
    ex, ey = W // 2, int(H * 1.17)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(3):                                             # setas de aproximação amarelas
        x, y = gx - 200 - k * 70, gy + 200 + k * 70
        d.line((x, y, x - 60, y + 50), fill=(255, 196, 40), width=14)
        d.line((x - 60, y + 50, x - 70, y - 20), fill=(255, 196, 40), width=14)
    px = int(W * 0.22)
    chao = int(ey - math.sqrt(max(0, R * R - (px - ex) ** 2))) + 12
    _pessoa(d, px, chao, 160, (245, 245, 250), 0.0, "tremendo", fundo=(10, 16, 40))
    _seta(d, int(W * 0.08), int(H * 0.42), int(gx - 330), int(gy - 60), larg=28)
    fl = ImageFont.truetype(str(FONTE), 50)
    _escreve(d, gx + 60, gy + 200, "ANDRÔMEDA", fl, BRANCO)
    _numero_selo(d, W, H, "50%", "CARA OU COROA", int(H * 0.66), int(H * 0.33))


def _terra_baixo(img, W, H, R=660, seed=73, desce=1.17):
    t = terra(R, seed=seed)
    ex, ey = W // 2, int(H * desce)
    img.alpha_composite(t, (ex - t.width // 2, ey - t.height // 2))
    return ex, ey, R


def _voce_na_terra(d, ex, ey, R, px, acao="tremendo", alt=160):
    import math
    from .voce import _pessoa
    chao = int(ey - math.sqrt(max(0, R * R - (px - ex) ** 2))) + 12
    _pessoa(d, px, chao, alt, (245, 245, 250), 0.0, acao, fundo=(10, 16, 40))
    return chao


def _lula_thumb(img, W, H):
    """Lula-colossal: o mar escuro, a lula enorme com o olho gigante aceso olhando para você, a bola de futebol do
    lado do olho para dar a escala, você pequeno com medo na luz da lanterna, a seta vermelha no olho, "27 CM" e o selo."""
    import math
    from .voce import _lula_colossal, _olho_colossal, _pessoa, _el
    rgb = img.convert("RGB")
    fundo = Image.new("RGB", (W, H))
    dfun = ImageDraw.Draw(fundo)
    for y in range(H):                                                  # mar escuro em degradê
        g = y / H
        dfun.line((0, y, W, y), fill=(int(6 + 10 * (1 - g)), int(20 + 30 * (1 - g)), int(46 + 40 * (1 - g))))
    rgb.paste(fundo)
    d = ImageDraw.Draw(rgb, "RGBA")
    deitado = W > H
    s = int(H * 0.42) if deitado else int(W * 0.5)
    lx, ly = (int(W * 0.52), int(H * 0.56)) if deitado else (int(W * 0.18), int(H * 0.54))
    _lula_colossal(d, lx, ly, s, 0.6, olha=1, luz=True)
    cx = lx + s * 0.5 + s * 0.12
    ox, oy, rr = cx, ly - s * 0.02, (H * 0.13 if deitado else W * 0.15)
    for k in range(6, 0, -1):
        _el(d, ox, oy, rr * (1.3 + 0.12 * k), rr * (1.3 + 0.12 * k), fill=(255, 220, 120, 10))
    _el(d, ox, oy, rr * 1.25, rr * 1.25, fill=(176, 52, 48))
    _olho_colossal(d, ox, oy, rr, 0.4, luz=True, olha=(0.5, 0.6))
    px, chao = (int(W * 0.88), int(H * 0.92)) if deitado else (int(W * 0.8), int(H * 0.8))
    d.polygon([(px - 20, chao - 150), (ox + rr, oy + rr * 0.6), (ox + rr * 0.2, oy + rr * 1.1)], fill=(255, 250, 210, 40))
    _pessoa(d, px, chao, 200 if deitado else 260, (245, 245, 250), 0.0, "tremendo", fundo=(10, 16, 40))
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img)
    if not deitado:
        _seta(d, int(W * 0.12), int(H * 0.72), int(ox - rr * 0.9), int(oy + rr * 0.9), larg=26)
        _numero_selo(d, W, H, "27 CM", "O MAIOR OLHO DO PLANETA", int(H * 0.235), int(H * 0.345))


def _terremoto_thumb(img, W, H):
    """Terremoto de 1960: a Terra embaixo rachando em brasa com ondas de choque, casas tombando na curva do planeta,
    a linha do sismógrafo enorme cruzando o céu, você com medo, a seta vermelha na rachadura, "9,5" e o selo."""
    import math
    import random
    from .astros_falam import _rachaduras
    from .voce import _casa_tremendo
    ex, ey, R = _terra_baixo(img, W, H, seed=91, desce=1.12)
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    S = 2 * R + 40
    base = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(base).ellipse((20, 20, S - 20, S - 20), fill=(0, 0, 0, 255))
    _rachaduras(base, R)
    arr = __import__("numpy").asarray(base).copy()                    # só o brilho das rachaduras, sem o disco preto
    preto = (arr[..., 0] < 20) & (arr[..., 1] < 20) & (arr[..., 2] < 20)
    arr[preto, 3] = 0
    rach = Image.fromarray(arr, "RGBA")
    cam.alpha_composite(rach, (ex - S // 2, ey - S // 2))
    d = ImageDraw.Draw(cam)
    for k, rr in enumerate((R + 40, R + 110, R + 190)):                # ondas de choque
        d.ellipse((ex - rr, ey - rr, ex + rr, ey + rr), outline=(255, 120, 40, 200 - k * 55), width=12 - k * 3)
    img.alpha_composite(cam)
    d = ImageDraw.Draw(img, "RGBA")
    for k, a in enumerate((-0.42, -0.25, 0.22, 0.4)):                  # casas tombando na curva do planeta
        hx = ex + math.sin(a) * R
        hy = ey - math.cos(a) * R + 8
        _casa_tremendo(d, hx, hy, 46 if W < H else 34, 0.3 + k, k, forte=1.0)
    yl = H * (0.46 if W < H else 0.42)                                 # a linha do sismógrafo cruzando o céu
    pts = []
    rnd = random.Random(4)
    for k in range(90):
        x = W * k / 89
        env = math.exp(-((k - 50) / 18) ** 2)
        pts.append((x, yl + math.sin(k * 2.1) * H * 0.11 * env * (0.6 + 0.4 * rnd.random()) + math.sin(k * 0.9) * 6))
    d.line(pts, fill=(255, 60, 50), width=9 if W < H else 6)
    chao = _voce_na_terra(d, ex, ey, R, int(W * 0.5), alt=300 if W < H else 200)
    if W < H:
        _seta(d, int(W * 0.9), int(H * 0.62), int(W * 0.68), int(H * 0.79), larg=26)
        _numero_selo(d, W, H, "9,5", "O TERREMOTO MAIS FORTE JÁ MEDIDO", int(H * 0.235), int(H * 0.345))


def _granizo_thumb(img, W, H):
    """Granizo recorde: nuvem de tempestade escura, uma pedra de gelo gigante despencando sobre a Terra, você com medo
    embaixo, a seta vermelha na pedra, "1 KG" e o selo do recorde."""
    import random
    from .voce import _pedra_gelo
    ex, ey, R = _terra_baixo(img, W, H, seed=41)
    nuv = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dn = ImageDraw.Draw(nuv)
    for k in range(34):
        rnd = random.Random(k + 7)
        x, y = rnd.random() * W * 1.2 - W * 0.1, H * (0.28 + rnd.random() * 0.1)
        rr = 120 + rnd.random() * 120
        c = 50 + int(40 * rnd.random())
        dn.ellipse((x - rr, y - rr * 0.5, x + rr, y + rr * 0.5), fill=(c, c + 6, c + 26, 235))
    img.alpha_composite(nuv.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(50):                                            # granizo pequeno caindo
        rnd = random.Random(k + 70)
        x, y = rnd.random() * W, H * (0.4 + rnd.random() * 0.35)
        d.line((x - 8, y - 60, x, y), fill=(200, 220, 240, 120), width=5)
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(225, 240, 252, 240))
    gx, gy, gr = int(W * 0.5), int(H * 0.53), 200
    for k in range(1, 5):                                          # riscos de velocidade da pedra caindo
        for j in (-0.6, -0.2, 0.2, 0.6):
            x = gx + j * gr
            d.line((x, gy - gr - 40 - k * 50, x, gy - gr - 10 - k * 50 + 30), fill=(230, 240, 255, 200 - k * 40), width=8)
    _pedra_gelo(d, gx, gy, gr, 0.0, seed=8)
    _voce_na_terra(d, ex, ey, R, int(W * 0.24))
    _seta(d, int(W * 0.93), int(H * 0.72), gx + gr + 10, gy + 40, larg=30)
    _numero_selo(d, W, H, "0,9 KG", "RECORDE DOS EUA", int(H * 0.66), int(H * 0.29))


def _supervulcao_thumb(img, W, H):
    """Supervulcão: a Terra embaixo com um vulcão em erupção no topo, a coluna de cinza gigante subindo, você com medo,
    a seta vermelha na cratera, "90 CM" e o selo da cinza."""
    import random
    ex, ey, R = _terra_baixo(img, W, H, seed=52, desce=1.2)
    topo = ey - R
    vx = W // 2
    cin = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(cin)
    for k in range(60):                                            # a coluna de cinza em cogumelo
        rnd = random.Random(k)
        u = rnd.random()
        y = topo - 120 - u * H * 0.42
        largura = 80 + u * 360 if u > 0.7 else 80 + u * 160
        x = vx + (rnd.random() - 0.5) * largura * 1.6
        rr = 90 + rnd.random() * 90
        c = 90 + int(60 * rnd.random())
        dc.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(c, c - 6, c - 10, 240))
    img.alpha_composite(cin.filter(ImageFilter.GaussianBlur(4)))
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon([(vx - 300, topo + 60), (vx - 70, topo - 140), (vx + 70, topo - 140), (vx + 300, topo + 60)], fill=(70, 52, 44))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((vx - 160, topo - 230, vx + 160, topo - 50), fill=(255, 110, 30, 220))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(7):                                             # lava escorrendo
        x = vx - 60 + k * 20
        d.line((x, topo - 140, x + (k - 3) * 40, topo - 40 + (k % 3) * 30), fill=(255, 120 + k * 15, 30), width=14)
    d.ellipse((vx - 70, topo - 160, vx + 70, topo - 120), fill=(255, 210, 90))
    _voce_na_terra(d, ex, ey, R, int(W * 0.84))
    _seta(d, int(W * 0.1), int(H * 0.62), vx - 120, topo - 150, larg=30)
    _numero_selo(d, W, H, "90 CM", "DE CINZA PERTO DELE", int(H * 0.26), int(H * 0.4))


def _lua_foge_thumb(img, W, H):
    """A Lua fugindo: a Terra embaixo, a Lua grande indo embora para o alto com rastro e setas, você apontando com medo,
    a seta vermelha na Lua, "3,8 CM" e o selo "POR ANO"."""
    ex, ey, R = _terra_baixo(img, W, H, seed=61, desce=1.18)
    lx, ly, lr = int(W * 0.6), int(H * 0.42), 230
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(1, 9):                                           # rastro pontilhado da Lua saindo da Terra
        x, y = lx - lr * 0.55 - k * 38, ly + lr * 0.75 + k * 52
        r_ = 16 - k
        d.ellipse((x - r_, y - r_, x + r_, y + r_), fill=(255, 196, 40, 240 - k * 22))
    m = lua(lr)
    img.alpha_composite(m, (lx - m.width // 2, ly - m.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(3):                                              # setas amarelas: indo embora
        x, y = lx + lr + 30 + k * 50, ly - lr - 10 - k * 50
        d.line((x - 60, y + 20, x, y), fill=(255, 196, 40), width=14)
        d.line((x, y, x - 20, y + 60), fill=(255, 196, 40), width=14)
    chao = _voce_na_terra(d, ex, ey, R, int(W * 0.24))
    d.line((int(W * 0.24) + 18, chao - 98, int(W * 0.24) + 60, chao - 150), fill=(245, 245, 250), width=14)
    _seta(d, int(W * 0.1), int(H * 0.36), lx - lr - 20, ly, larg=30)
    _numero_selo(d, W, H, "3,8 CM", "POR ANO", int(H * 0.6), int(H * 0.735))


def _krakatoa_thumb(img, W, H):
    """Krakatoa: o vulcão explodindo no topo da Terra, anéis de som amarelos se abrindo pela imagem toda, você do outro
    lado tapando os ouvidos, a seta vermelha no vulcão, "4.600 KM" e o selo."""
    import random
    ex, ey, R = _terra_baixo(img, W, H, seed=33, desce=1.2)
    topo = ey - R
    vx = int(W * 0.68)
    an = Image.new("RGBA", img.size, (0, 0, 0, 0))
    da = ImageDraw.Draw(an)
    for k, rr in enumerate((260, 430, 620, 830, 1060)):                # as ondas de som
        da.ellipse((vx - rr, topo - 200 - rr * 0.8, vx + rr, topo - 200 + rr * 0.8), outline=(255, 196, 40, 240 - k * 40), width=16 - k * 2)
    img.alpha_composite(an.filter(ImageFilter.GaussianBlur(2)))
    cin = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(cin)
    for k in range(50):                                                # a coluna de cinza
        rnd = random.Random(k + 5)
        u = rnd.random()
        y = topo - 160 - u * H * 0.3
        x = vx + (rnd.random() - 0.5) * (80 + u * 280)
        rr = 70 + rnd.random() * 70
        c = 90 + int(50 * rnd.random())
        dc.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(c, c - 8, c - 12, 240))
    img.alpha_composite(cin.filter(ImageFilter.GaussianBlur(4)))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((vx - 220, topo - 300, vx + 220, topo - 40), fill=(255, 150, 40, 230))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(35)))
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon([(vx - 260, topo + 70), (vx - 60, topo - 140), (vx + 60, topo - 140), (vx + 260, topo + 70)], fill=(60, 46, 40))
    d.ellipse((vx - 60, topo - 160, vx + 60, topo - 120), fill=(255, 220, 110))
    px = int(W * 0.2)
    chao = _voce_na_terra(d, ex, ey, R, px)
    for s_ in (-1, 1):                                                 # as mãos nos ouvidos
        d.line((px + s_ * 24, chao - 100, px + s_ * 26, chao - 132), fill=(245, 245, 250), width=14)
    _seta(d, int(W * 0.97), int(H * 0.5), vx + 110, topo - 150, larg=30)
    _numero_selo(d, W, H, "4.600 KM", "OUVIDO A ESSA DISTÂNCIA", int(H * 0.27), int(H * 0.41))


def _frio_thumb(img, W, H):
    """O lugar mais frio: a Terra com a calota de gelo no topo, um termômetro gigante congelado, geada, você tremendo,
    a seta vermelha no bulbo, "-98 °C" e o selo."""
    import random
    ex, ey, R = _terra_baixo(img, W, H, seed=21, desce=1.2)
    topo = ey - R
    d = ImageDraw.Draw(img, "RGBA")
    d.chord((ex - R * 0.75, topo - 20, ex + R * 0.75, topo + R * 0.5), 180, 360, fill=(232, 242, 252))      # a calota
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((W * 0.45, H * 0.3, W * 1.05, H * 0.75), fill=(120, 210, 255, 90))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(60)))
    d = ImageDraw.Draw(img, "RGBA")
    cx, top, alt = int(W * 0.76), int(H * 0.3), int(H * 0.34)
    d.rounded_rectangle((cx - 70, top, cx + 70, top + alt), radius=70, fill=(236, 244, 252), outline=(160, 200, 240), width=8)
    d.ellipse((cx - 130, top + alt - 70, cx + 130, top + alt + 180), fill=(236, 244, 252), outline=(160, 200, 240), width=8)
    d.ellipse((cx - 100, top + alt - 40, cx + 100, top + alt + 150), fill=(70, 190, 255))
    d.rounded_rectangle((cx - 32, top + alt - 60, cx + 32, top + alt + 20), radius=30, fill=(70, 190, 255))
    for k in range(10):
        y = top + 50 + k * (alt - 100) / 9
        d.line((cx + 80, y, cx + 130, y), fill=(245, 245, 250), width=8)
    for k in range(40):                                                # flocos
        rnd = random.Random(k + 8)
        x, y = rnd.random() * W, H * (0.25 + rnd.random() * 0.45)
        r = 4 + rnd.random() * 6
        d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 248, 255, 230))
    px = int(W * 0.2)
    _voce_na_terra(d, ex, ey, R, px)
    _seta(d, int(W * 0.1), int(H * 0.56), cx - 140, top + alt + 50, larg=30)
    _numero_selo(d, W, H, "-98°C", "MEDIDO POR SATÉLITE", int(H * 0.27), int(H * 0.38), x_num=int(W * 0.03))


def _cristais_thumb(img, W, H):
    """A caverna dos cristais: um corte redondo na Terra mostrando a caverna com vigas de cristal enormes (saindo para
    fora do corte), você pequeno lá dentro, a seta vermelha, "11 M" e o selo."""
    import math
    from .voce import _cristal, _pessoa
    ex, ey, R = _terra_baixo(img, W, H, seed=27, desce=1.15)
    cx, cy, rr = W // 2, int(H * 0.58), 330
    jan = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dj = ImageDraw.Draw(jan, "RGBA")
    dj.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(80, 44, 26))
    dj.ellipse((cx - rr * 0.8, cy - rr * 0.7, cx + rr * 0.8, cy + rr * 0.7), fill=(255, 170, 70, 110))
    for a0, a1, lg in ((-0.2, 2.9, 70), (0.5, 3.6, 60), (1.3, 4.4, 80), (2.0, 5.2, 55), (-0.8, 2.3, 50)):
        _cristal(dj, cx + math.cos(a0) * rr * 1.25, cy + math.sin(a0) * rr * 1.25, cx + math.cos(a1) * rr * 0.9, cy + math.sin(a1) * rr * 0.9, lg)
    _pessoa(dj, cx - 40, cy + 170, 110, (245, 245, 250), 0.0, "tremendo", fundo=(10, 16, 40))
    halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((cx - rr - 60, cy - rr - 60, cx + rr + 60, cy + rr + 60), fill=(255, 180, 80, 150))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(40)))
    img.alpha_composite(jan)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 220, 140), width=12)
    _seta(d, int(W * 0.06), int(H * 0.36), cx - 160, cy - 120, larg=30)
    _numero_selo(d, W, H, "11 M", "300 M DEBAIXO DA TERRA", int(H * 0.25), int(H * 0.86) - 120)


def _voyager_thumb(img, W, H):
    """Voyager 1: a Terra embaixo, você pequeno acenando, o raio de luz pontilhado subindo até a sonda lá longe (grande,
    com a antena virada para nós), a seta vermelha na sonda, "24 H" e o selo."""
    from .voce import _sonda
    ex, ey, R = _terra_baixo(img, W, H, seed=41, desce=1.22)
    topo = ey - R
    sx, sy = int(W * 0.68), int(H * 0.5)
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    for k in range(18):                                               # o raio de luz até a sonda
        u = (k + 0.5) / 18
        x, y = W * 0.15 + (sx - 120 - W * 0.15) * u, topo - 40 + (sy - topo + 40) * u
        dg.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 236, 140, 230))
    dg.ellipse((sx - 260, sy - 260, sx + 260, sy + 260), fill=(140, 180, 255, 70))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(img, "RGBA")
    _sonda(d, sx, sy, 260, 0.5)
    _voce_na_terra(d, ex, ey, R, int(W * 0.13), acao="parado", alt=190)
    _seta(d, int(W * 0.97), int(H * 0.8), sx + 140, sy + 130, larg=30)
    _numero_selo(d, W, H, "24 H", "A LUZ LEVA ISSO ATÉ ELA", int(H * 0.25), int(H * 0.86) - 110)


def _araponga_thumb(img, W, H):
    """Araponga: o pássaro branco enorme gritando no topo da Terra, anéis de som amarelos, você tapando os ouvidos,
    a seta vermelha no bico, "125 dB" e o selo."""
    from .voce import _araponga_ave, _anel_som
    ex, ey, R = _terra_baixo(img, W, H, seed=55, desce=1.2)
    topo = ey - R
    bx, by = int(W * 0.64), int(H * 0.56)
    an = Image.new("RGBA", img.size, (0, 0, 0, 0))
    da = ImageDraw.Draw(an)
    for k, rr in enumerate((180, 320, 470, 640)):
        da.ellipse((bx - 330 - rr, by - 220 - rr, bx - 330 + rr, by - 220 + rr), outline=(255, 196, 40, 240 - k * 45), width=16 - k * 3)
    img.alpha_composite(an.filter(ImageFilter.GaussianBlur(2)))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle((bx - 420, by + 190, W + 40, by + 230), radius=20, fill=(110, 70, 40))   # o galho
    _araponga_ave(d, bx, by, 420, 0.3, olha=-1, grita=1.0)
    px = int(W * 0.13)
    chao = _voce_na_terra(d, ex, ey, R, px, alt=190)
    for s_ in (-1, 1):
        d.line((px + s_ * 24, chao - 100, px + s_ * 26, chao - 132), fill=(245, 245, 250), width=14)
    _seta(d, int(W * 0.08), int(H * 0.5), bx - 260, by - 200, larg=30)
    _numero_selo(d, W, H, "125 dB", "MAIS ALTO QUE BRITADEIRA", int(H * 0.25), int(H * 0.86) - 110)


def _quente_thumb(img, W, H):
    """O chão mais quente: a Terra com uma mancha escura e vermelha de calor no topo, o sol enorme, ondas de calor,
    você no chão quente, o termômetro estourando, a seta, "70,7°C" e o selo."""
    import math
    import random
    ex, ey, R = _terra_baixo(img, W, H, seed=63, desce=1.2)
    topo = ey - R
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    dg.ellipse((W * 0.6, H * 0.36, W * 1.15, H * 0.66), fill=(255, 150, 40, 200))
    dg.ellipse((ex - R * 0.7, topo - 120, ex + R * 0.7, topo + 220), fill=(255, 80, 30, 150))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(50)))
    d = ImageDraw.Draw(img, "RGBA")
    d.chord((ex - R * 0.62, topo + 2, ex + R * 0.62, topo + R * 0.42), 180, 360, fill=(70, 50, 40))   # o deserto escuro
    for k in range(70):
        rnd = random.Random(k + 3)
        a = math.pi * (1.15 + rnd.random() * 0.7)
        rr = R * (0.85 + rnd.random() * 0.14)
        x, y = ex + math.cos(a) * rr, ey + math.sin(a) * rr
        r = 6 + rnd.random() * 10
        d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(36, 28, 26))
    sx, sy = int(W * 0.86), int(H * 0.5)                                   # o sol
    d.ellipse((sx - 150, sy - 150, sx + 150, sy + 150), fill=(255, 220, 90))
    for k in range(6):                                                    # ondas de calor
        y = topo - 60 - k * 40
        pts = [(x, y + math.sin(x / 50 + k) * 12) for x in range(int(W * 0.15), int(W * 0.7), 16)]
        d.line(pts, fill=(255, 210, 160, 150), width=6)
    cx, top, alt = int(W * 0.5), int(H * 0.33), int(H * 0.22)              # termômetro vermelho no máximo
    d.rounded_rectangle((cx - 60, top, cx + 60, top + alt), radius=60, fill=(246, 246, 250), outline=(255, 120, 90), width=8)
    d.ellipse((cx - 110, top + alt - 60, cx + 110, top + alt + 150), fill=(246, 246, 250), outline=(255, 120, 90), width=8)
    d.ellipse((cx - 84, top + alt - 34, cx + 84, top + alt + 124), fill=(230, 30, 40))
    d.rounded_rectangle((cx - 28, top + 20, cx + 28, top + alt + 10), radius=26, fill=(230, 30, 40))
    _voce_na_terra(d, ex, ey, R, int(W * 0.13), alt=190)
    _seta(d, int(W * 0.2), int(H * 0.47), int(ex + R * 0.25), int(topo + 30), larg=28)
    _numero_selo(d, W, H, "70,7°C", "O CHÃO, MEDIDO DO ESPAÇO", int(H * 0.235), int(H * 0.86) - 110)


def _cratera_thumb(img, W, H):
    """Vredefort: a rocha gigante em brasa caindo sobre a Terra, um anel de cratera enorme marcado no topo do planeta,
    você pequeno com medo, a seta vermelha na rocha, "250 KM" e o selo."""
    from .voce import _bola_fogo
    ex, ey, R = _terra_baixo(img, W, H, seed=47, desce=1.2)
    topo = ey - R
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    dg.ellipse((W * 0.45, H * 0.3, W * 1.05, H * 0.62), fill=(255, 120, 40, 170))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(50)))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((ex - R * 0.55, topo + 10, ex + R * 0.55, topo + 150), outline=(230, 30, 40), width=12)   # o anel da cratera
    d.ellipse((ex - R * 0.48, topo + 24, ex + R * 0.48, topo + 136), fill=(90, 60, 40, 200))
    _bola_fogo(d, int(W * 0.72), int(H * 0.47), 150, 0.4, ang=-0.9, cauda=8)
    _voce_na_terra(d, ex, ey, R, int(W * 0.13), alt=190)
    _seta(d, int(W * 0.18), int(H * 0.52), int(W * 0.72) - 170, int(H * 0.47), larg=30)
    _numero_selo(d, W, H, "250 KM", "A MAIOR CRATERA DA TERRA", int(H * 0.235), int(H * 0.86) - 110)


def _falcao_thumb(img, W, H):
    """Falcão-peregrino: o falcão enorme em mergulho caindo sobre a Terra, riscos de velocidade, você olhando para
    cima, a seta vermelha, "389 KM/H" e o selo."""
    import random
    from .voce import _falcao_ave
    ex, ey, R = _terra_baixo(img, W, H, seed=29, desce=1.22)
    d = ImageDraw.Draw(img, "RGBA")
    fx, fy = int(W * 0.62), int(H * 0.5)
    for k in range(16):                                               # riscos de velocidade
        rnd = random.Random(k + 4)
        x = fx + (rnd.random() - 0.5) * 360
        y0 = fy - 260 - rnd.random() * 300
        d.line((x, y0, x, y0 + 160 + rnd.random() * 120), fill=(255, 255, 255, 170), width=8)
    ave = Image.new("RGBA", (900, 900), (0, 0, 0, 0))               # de lado, asas abertas, apontando para baixo
    _falcao_ave(ImageDraw.Draw(ave, "RGBA"), 450, 470, 330, 0.0, "voo", olha=1)
    ave = ave.rotate(-55, resample=Image.BICUBIC)
    img.alpha_composite(ave, (fx - 450, fy - 450))
    d = ImageDraw.Draw(img, "RGBA")
    chao = _voce_na_terra(d, ex, ey, R, int(W * 0.15), acao="parado", alt=190)
    d.line((int(W * 0.15) + 18, chao - 120, int(W * 0.15) + 60, chao - 175), fill=(245, 245, 250), width=14)
    _seta(d, int(W * 0.12), int(H * 0.42), fx - 120, fy, larg=30)
    _numero_selo(d, W, H, "389 KM/H", "O ANIMAL MAIS RÁPIDO", int(H * 0.235), int(H * 0.86) - 110)


def _ameba_thumb(img, W, H):
    """Ameba de fogo: a fonte quente fumegando no topo da Terra, a lente gigante com a ameba, o termômetro vermelho,
    você na beira, a seta vermelha, "63°C" e o selo."""
    from .voce import _ameba_forma
    ex, ey, R = _terra_baixo(img, W, H, seed=37, desce=1.2)
    topo = ey - R
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((ex - 220, topo - 10, ex + 220, topo + 70), fill=(60, 170, 190))
    vap = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dv = ImageDraw.Draw(vap)
    for k in range(7):
        x, y = ex - 180 + k * 60, topo - 60 - (k % 3) * 70
        dv.ellipse((x - 70, y - 70, x + 70, y + 70), fill=(255, 255, 255, 120))
    img.alpha_composite(vap.filter(ImageFilter.GaussianBlur(14)))
    lx, ly, lr = int(W * 0.6), int(H * 0.47), 230
    lente = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dl = ImageDraw.Draw(lente, "RGBA")
    dl.ellipse((lx - lr, ly - lr, lx + lr, ly + lr), fill=(200, 236, 220, 255))
    _ameba_forma(dl, lx, ly, 150, 0.6)
    img.alpha_composite(lente)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((lx - lr, ly - lr, lx + lr, ly + lr), outline=(30, 34, 44), width=22)
    d.line((lx - 60, ly + lr, ex + 40, topo + 10), fill=(255, 255, 255, 150), width=6)
    cx, top, alt = int(W * 0.16), int(H * 0.33), int(H * 0.2)             # termômetro vermelho
    d.rounded_rectangle((cx - 45, top, cx + 45, top + alt), radius=45, fill=(246, 246, 250))
    d.ellipse((cx - 80, top + alt - 40, cx + 80, top + alt + 120), fill=(246, 246, 250))
    d.ellipse((cx - 60, top + alt - 20, cx + 60, top + alt + 100), fill=(230, 30, 40))
    d.rounded_rectangle((cx - 20, top + 40, cx + 20, top + alt + 10), radius=20, fill=(230, 30, 40))
    _voce_na_terra(d, ex, ey, R, int(W * 0.1), acao="parado", alt=170)
    _seta(d, int(W * 0.97), int(H * 0.78), lx + 120, ly + lr - 30, larg=30)
    _numero_selo(d, W, H, "63°C", "RECORDE DA VIDA COMPLEXA", int(H * 0.235), int(H * 0.86) - 110)


def _hoba_thumb(img, W, H):
    """Hoba: o bloco de ferro gigante caído no topo da Terra, você pequeno do lado com medo, o rastro de fogo de
    onde ele veio, a seta vermelha, "60 T" e o selo."""
    from .voce import _hoba_bloco
    ex, ey, R = _terra_baixo(img, W, H, seed=53, desce=1.2)
    topo = ey - R
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    for k in range(10):                                               # o rastro de fogo do céu até o bloco
        f = k / 9
        x, y = W * (1.05 - 0.45 * f), H * (0.3 + 0.27 * f)
        r = 90 + 80 * f
        dg.ellipse((x - r, y - r, x + r, y + r), fill=(255, int(200 - 80 * f), 80, int(60 + 80 * f)))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(img, "RGBA")
    _hoba_bloco(d, int(W * 0.52), int(H * 0.66), 680, 0.4)          # o bloco caindo, já perto do chão
    _voce_na_terra(d, ex, ey, R, int(W * 0.14), alt=190)
    _seta(d, int(W * 0.1), int(H * 0.36), int(W * 0.26), int(H * 0.52), larg=30)
    _numero_selo(d, W, H, "60 T", "O MAIOR METEORITO DA TERRA", int(H * 0.235), int(H * 0.86) - 110)


def _camarao_thumb(img, W, H):
    """Camarão-pistola: o camarão enorme no topo da Terra, a garra soltando a bolha em brasa e os anéis do estalo,
    você tapando os ouvidos, a seta vermelha, "200 dB" e o selo."""
    from .voce import _camarao_bicho, _bolha
    ex, ey, R = _terra_baixo(img, W, H, seed=19, desce=1.2)
    topo = ey - R
    d = ImageDraw.Draw(img, "RGBA")
    px, py = _camarao_bicho(d, int(W * 0.34), int(H * 0.55), 560, 0.3, 0.0)
    for k, rr in enumerate((180, 280, 380)):
        d.ellipse((px - rr, py - rr, px + rr, py + rr), outline=(255, 255, 255, 220 - k * 60), width=12 - k * 3)
    _bolha(d, px + 40, py, 90, 1.0)
    _voce_na_terra(d, ex, ey, R, int(W * 0.14), acao="tremendo", alt=180)
    _seta(d, int(W * 0.5), int(H * 0.36), px - 60, py - 70, larg=30)
    _numero_selo(d, W, H, "200 dB", "BOLHA QUENTE COMO O SOL", int(H * 0.235), int(H * 0.86) - 110)


def _vidro_thumb(img, W, H):
    """HD 189733 b: o planeta azul enorme com os cacos de vidro voando de lado, a estrela queimando no canto, você na
    Terra lá embaixo com medo, a seta vermelha, "8.600 KM/H" e o selo."""
    import random
    from .voce import _gigante
    ex, ey, R = _terra_baixo(img, W, H, seed=61, desce=1.25)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((W * 0.78, H * 0.28, W * 1.3, H * 0.6), fill=(255, 200, 90, 230))
    cx, cy, r = int(W * 0.55), int(H * 0.52), 280
    _gigante(img, cx, cy, r, 0.3, ventania=0)
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(30):                                               # cacos de vidro voando de lado
        rnd = random.Random(k + 9)
        x, y = W * (0.05 + rnd.random() * 0.9), H * (0.34 + rnd.random() * 0.38)
        s = 16 + rnd.random() * 20
        d.line((x - 120, y - 8, x, y), fill=(200, 245, 255, 150), width=4)
        d.polygon([(x, y - s), (x + s * 1.6, y), (x, y + s * 0.6), (x - s * 0.4, y)], fill=(225, 252, 255, 240))
    _voce_na_terra(d, ex, ey, R, int(W * 0.18), alt=170)
    _seta(d, int(W * 0.12), int(H * 0.4), cx - r + 20, cy - 40, larg=30)
    _numero_selo(d, W, H, "8.600 KM/H", "E PODE CHOVER VIDRO DE LADO", int(H * 0.235), int(H * 0.86) - 110)


def _besouro_thumb(img, W, H):
    """Besouro-bombardeiro: o besouro gigante no topo da Terra disparando o jato fervendo na sua direção, com vapor,
    você com medo, a seta vermelha, "100 °C" e o selo."""
    import math
    from .voce import _besouro_bicho, _jato_quente
    ex, ey, R = _terra_baixo(img, W, H, seed=29, desce=1.2)
    d = ImageDraw.Draw(img, "RGBA")
    px, py = _besouro_bicho(d, int(W * 0.7), int(H * 0.52), 600, 0.0)
    rgb = img.convert("RGB")                                         # desenha com transparência sobre o fundo já pronto
    _jato_quente(ImageDraw.Draw(rgb, "RGBA"), px, py, math.pi - 0.62, 0.37, comp=int(W * 0.42), pulsos=False, larg=60)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _voce_na_terra(d, ex, ey, R, int(W * 0.2), alt=400)
    _seta(d, int(W * 0.66), int(H * 0.43), px + 20, py - 60, larg=30)
    _numero_selo(d, W, H, "100 °C", "UM JATO FERVENDO", int(H * 0.235), int(H * 0.365))


def _hyperion_thumb(img, W, H):
    """Hyperion: a sequoia enorme subindo da Terra até o alto, a régua amarela do lado, você minúsculo no pé dela,
    a seta vermelha, "116 M" e o selo."""
    from .voce import _sequoia
    ex, ey, R = _terra_baixo(img, W, H, seed=37, desce=1.2)
    d = ImageDraw.Draw(img, "RGBA")
    topo = ey - R
    base = topo + 30
    _sequoia(d, int(W * 0.55), base, int(H * 0.62), 0.0, larg=90)
    for x, h in ((W * 0.3, 0.22), (W * 0.8, 0.26), (W * 0.2, 0.16)):
        _sequoia(d, int(x), base + 20, int(H * h), 0.0, larg=30, cor_tronco=(96, 50, 36), cor_copa=(18, 60, 40))
    rx = int(W * 0.72)
    d.line((rx, base - int(H * 0.62), rx, base), fill=(255, 196, 40), width=10)
    for y in (base - int(H * 0.62), base):
        d.line((rx - 30, y, rx + 30, y), fill=(255, 196, 40), width=10)
    _voce_na_terra(d, ex, ey, R, int(W * 0.24), alt=300, acao="apontando")
    _seta(d, int(W * 0.95), int(H * 0.64), int(W * 0.66), int(H * 0.66), larg=26)
    _numero_selo(d, W, H, "116 M", "A ÁRVORE MAIS ALTA DO MUNDO", int(H * 0.43), int(H * 0.56), x_num=int(W * 0.04))


def _neutrons_thumb(img, W, H):
    """Estrela de nêutrons: a estrela girando com os feixes no céu, você na Terra segurando a colher brilhando que
    racha o chão, a seta vermelha, "1 BILHÃO DE T" e o selo."""
    from .voce import _neutrons_bola, _colher, _pessoa
    ex, ey, R = _terra_baixo(img, W, H, seed=43, desce=1.2)
    rgb = img.convert("RGB")                                         # brilho e feixes com transparência sobre o fundo
    _neutrons_bola(ImageDraw.Draw(rgb, "RGBA"), int(W * 0.74), int(H * 0.46), 60, 0.35)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    import math
    topo = ey - R + 10
    from .voce import _ESTILO
    _pessoa(d, int(W * 0.3), topo, 460, (245, 245, 250), 0.0, "segurando", fundo=(10, 16, 40))
    mx, my = _ESTILO["mao"]                                          # a colher sai da luva
    cs, ca = 320, math.pi + 0.35
    bx, by = mx - math.cos(ca) * cs * 0.85, my - math.sin(ca) * cs * 0.85
    rgb = img.convert("RGB")
    _colher(ImageDraw.Draw(rgb, "RGBA"), bx, by, cs, ang=ca)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _el_ = lambda x, y, r: d.ellipse((x - r, y - r, x + r, y + r), fill=(176, 186, 206))
    _el_(mx, my, 27 * 460 / 400)                                     # a luva por cima do cabo
    for k in range(4):
        d.line((bx, topo + 6, bx + (k - 1.5) * 80, topo + 70 + k * 8), fill=(20, 24, 34), width=8)
    _seta(d, int(W * 0.95), int(H * 0.66), int(bx) + 70, int(by) + 10, larg=30)
    _numero_selo(d, W, H, "1 BILHÃO DE T", "UMA COLHER DISSO PESA", int(H * 0.235), int(H * 0.335))


def _tardigrado_thumb(img, W, H):
    """Tardígrado: o urso-d'água gigante flutuando no espaço sobre a Terra, inteiro e vivo, você de capacete com medo
    em cima do planeta, a seta vermelha, "10 DIAS" e o selo."""
    from .voce import _tardigrado_bicho
    ex, ey, R = _terra_baixo(img, W, H, seed=47, desce=1.2)
    rgb = img.convert("RGB")
    dr = ImageDraw.Draw(rgb, "RGBA")
    bx, by = int(W * 0.5), int(H * 0.53)
    for k in range(6, 0, -1):                                        # brilho em volta do bicho
        dr.ellipse((bx - 330 - k * 30, by - 170 - k * 24, bx + 330 + k * 30, by + 170 + k * 24), fill=(120, 200, 255, 10))
    _tardigrado_bicho(dr, bx, by, 640, 0.0)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _voce_na_terra(d, ex, ey, R, int(W * 0.24), alt=380)
    _seta(d, int(W * 0.95), int(H * 0.42), bx + 230, by - 50, larg=30)
    _numero_selo(d, W, H, "10 DIAS", "NO VÁCUO DO ESPAÇO", int(H * 0.235), int(H * 0.345))


def _piche_thumb(img, W, H):
    """Gota de piche: o funil gigante de piche preto em cima da Terra, com a gota pendurada quase caindo, você com
    medo do lado, o relógio, a seta vermelha na gota, "9 GOTAS" e o selo."""
    from .voce import _funil_piche, _relogio_parede
    ex, ey, R = _terra_baixo(img, W, H, seed=53, desce=1.2)
    rgb = img.convert("RGB")
    dr = ImageDraw.Draw(rgb, "RGBA")
    s = 640
    top = int(ey - R + 40 - s * 1.45)
    for k in range(6, 0, -1):
        dr.ellipse((W * 0.58 - 380 - k * 26, top - 60 - k * 26, W * 0.58 + 380 + k * 26, top + s * 1.5 + k * 26), fill=(255, 210, 120, 9))
    gx, gy = _funil_piche(dr, int(W * 0.58), top, s, 0.0, gota=0.95)
    _relogio_parede(dr, int(W * 0.17), int(H * 0.47), 90, 0.35)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _voce_na_terra(d, ex, ey, R, int(W * 0.18), alt=360)
    _seta(d, int(W * 0.97), int(gy + 40), int(gx + 70), int(gy - 20), larg=30)
    _numero_selo(d, W, H, "9 GOTAS", "EM QUASE 100 ANOS", int(H * 0.215), int(H * 0.325))


def _olimpo_thumb(img, W, H):
    """Monte Olimpo: Marte embaixo e, em cima dele, o vulcão gigante com o paredão, o Everest pequenininho do lado
    para comparar, você com medo no pé, a seta vermelha, "3x EVEREST" e o selo."""
    from .planetas import planeta
    from .voce import _olimpo_perfil, _pessoa
    R = 700
    mr = planeta("marte", R, 0.3)
    ex, ey = W // 2, int(H * 1.22)
    img.alpha_composite(mr, (ex - mr.width // 2, ey - mr.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    base = ey - R + 30
    topo, _ = _olimpo_perfil(d, int(W * 0.6), base, int(W * 1.15), int(H * 0.36), cor=(176, 96, 62))
    evx = int(W * 0.08)                                              # o Everest em escala (8,8 de 25 km)
    ea = int(H * 0.36 * 8.8 / 25)
    d.polygon([(evx - 70, base + 10), (evx, base - ea), (evx + 70, base + 10)], fill=(130, 130, 146))
    d.polygon([(evx - 22, base - ea * 0.7), (evx, base - ea), (evx + 22, base - ea * 0.7)], fill=(245, 248, 252))
    _pessoa(d, int(W * 0.3), base + 30, 270, (245, 245, 250), 0.0, "tremendo", fundo=(10, 16, 40))
    _seta(d, int(W * 0.95), int(topo - 140), int(W * 0.72), int(topo + 10), larg=30)
    _numero_selo(d, W, H, "3x EVEREST", "O MAIOR VULCÃO DO SISTEMA SOLAR", int(H * 0.235), int(H * 0.345))


def _vento_thumb(img, W, H):
    """Rajada recorde: um ciclone gigante girando em cima da Terra, palmeira deitada, você com medo segurando o
    chapéu, chuva de lado, a seta vermelha no olho do ciclone, "408 KM/H" e o selo."""
    import math
    import random
    from .voce import _ciclone_cima, _palmeira_vento
    ex, ey, R = _terra_baixo(img, W, H, seed=61, desce=1.2)
    rgb = img.convert("RGB")
    dr = ImageDraw.Draw(rgb, "RGBA")
    cx, cy = int(W * 0.52), int(H * 0.5)
    for k in range(6, 0, -1):
        dr.ellipse((cx - 420 - k * 26, cy - 400 - k * 26, cx + 420 + k * 26, cy + 400 + k * 26), fill=(160, 200, 255, 8))
    _ciclone_cima(dr, cx, cy, 440, 0.4)
    for k in range(70):                                              # chuva de lado
        rnd = random.Random(k + 91)
        x, y = rnd.random() * W, H * (0.38 + rnd.random() * 0.4)
        dr.line((x, y, x + 120, y + 22), fill=(220, 232, 245, 130), width=4)
    px = int(W * 0.6)
    chao = int(ey - math.sqrt(max(0, R * R - (px - ex) ** 2))) + 20
    _palmeira_vento(dr, px, chao, 460, 0.0)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _voce_na_terra(d, ex, ey, R, int(W * 0.24), alt=380)
    _seta(d, int(W * 0.96), int(H * 0.44), cx + 70, cy - 10, larg=30)
    _numero_selo(d, W, H, "408 KM/H", "O VENTO MAIS FORTE JÁ MEDIDO", int(H * 0.235), int(H * 0.345))


def _tornado_thumb(img, W, H):
    """Tornado mais largo (El Reno, 2013): o funil de cunha gigante em pé sobre a Terra, com a nuvem escura em cima,
    você pequeno com medo na frente, a seta vermelha no funil, "4,2 KM" e o selo."""
    import math
    from .voce import _funil
    ex, ey, R = _terra_baixo(img, W, H, seed=71, desce=1.12)
    rgb = img.convert("RGB")
    dr = ImageDraw.Draw(rgb, "RGBA")
    cx = int(W * 0.56)
    chao = int(ey - math.sqrt(max(0, R * R - (cx - ex) ** 2))) + 30
    for k in range(6, 0, -1):                                        # brilho frio atrás do funil
        dr.ellipse((cx - 470 - k * 26, chao - 900 - k * 26, cx + 470 + k * 26, chao + k * 26), fill=(190, 215, 240, 16))
    _funil(rgb, cx, chao, int(W * 0.42), int(W * 0.95), 0.6, cor=(112, 118, 132))
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _voce_na_terra(d, ex, ey, R, int(W * 0.17), alt=330)
    _seta(d, int(W * 0.97), int(H * 0.42), cx + 200, chao - 420, larg=30)
    _numero_selo(d, W, H, "4,2 KM", "O MAIS LARGO JÁ REGISTRADO", int(H * 0.235), int(H * 0.345))


def _baleia_thumb(img, W, H):
    """Baleia-azul: a baleia gigante nadando sobre a Terra (maior que o "chão" inteiro), você pequenininho com medo
    embaixo, a seta vermelha na baleia, "200 TONELADAS" e o selo."""
    from .voce import _baleia_bicho
    ex, ey, R = _terra_baixo(img, W, H, seed=67, desce=1.2)
    rgb = img.convert("RGB")
    dr = ImageDraw.Draw(rgb, "RGBA")
    bx, by = int(W * 0.5), int(H * 0.56)
    for k in range(6, 0, -1):                                        # brilho azul em volta
        dr.ellipse((bx - 520 - k * 30, by - 200 - k * 30, bx + 520 + k * 30, by + 200 + k * 30), fill=(90, 180, 255, 16))
    _baleia_bicho(dr, bx, by, int(W * 0.98), 0.6, cor=(96, 146, 196))
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _voce_na_terra(d, ex, ey, R, int(W * 0.3), alt=330)
    _seta(d, int(W * 0.95), int(H * 0.43), int(W * 0.7), by - 50, larg=30)
    _numero_selo(d, W, H, "200 TONELADAS", "O MAIOR ANIMAL QUE JÁ EXISTIU", int(H * 0.235), int(H * 0.345))


def _conversa_marte_thumb(img, W, H):
    """"Os astros conversam" (Marte já foi azul): Marte enorme chorando, a água escapando em gotas para o espaço,
    o Marte azul de antigamente pequeno (a lembrança) e a Terra em choque; UM número (87%) e o selo vermelho."""
    import random
    from .astros_falam import astro, rosto
    deitado = W > H
    R = int(H * 0.34) if deitado else int(W * 0.335)
    cx, cy = (int(W * 0.70), int(H * 0.62)) if deitado else (int(W * 0.60), int(H * 0.50))
    # gotas azuis subindo de Marte para o espaço (a água que foi embora)
    gotas = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gotas)
    rnd = random.Random(8)
    for k in range(26):
        f = k / 26
        x = cx + R * (0.45 + 0.9 * f) + rnd.uniform(-30, 30)
        y = cy - R * (0.7 + 0.5 * f) + rnd.uniform(-30, 30)
        rr = max(6, int(R * (0.075 - 0.05 * f)))
        dg.ellipse((x - rr, y - rr * 0.8, x + rr, y + rr * 1.2), fill=(90, 190, 255, int(235 - 150 * f)))
        dg.polygon([(x - rr * 0.8, y - rr * 0.3), (x + rr * 0.8, y - rr * 0.3), (x - rr * 0.4, y - rr * 2.2)],
                   fill=(90, 190, 255, int(235 - 150 * f)))
    img.alpha_composite(gotas.filter(ImageFilter.GaussianBlur(1.5)))
    m = astro("marte", R)
    img.alpha_composite(m, (cx - m.width // 2, cy - m.height // 2))
    rosto(img, cx, cy, R, "triste", (0.5, -0.4))
    # a lembrança: o Marte azul pequeno, feliz, num balão
    r2 = int(R * 0.30)
    bx, by = (int(W * 0.30), int(H * 0.28)) if deitado else (int(W * 0.17), int(H * 0.37))
    bal = Image.new("RGBA", img.size, (0, 0, 0, 0))
    db = ImageDraw.Draw(bal)
    db.ellipse((bx - r2 * 1.55, by - r2 * 1.55, bx + r2 * 1.55, by + r2 * 1.55), fill=(255, 255, 255, 60), outline=(255, 255, 255, 200), width=6)
    for k, (dx, dy, rr) in enumerate([(1.25, 1.45, 0.2), (1.7, 1.85, 0.13)]):
        db.ellipse((bx + r2 * dx - r2 * rr, by + r2 * dy - r2 * rr, bx + r2 * dx + r2 * rr, by + r2 * dy + r2 * rr),
                   fill=(255, 255, 255, 120), outline=(255, 255, 255, 200), width=4)
    img.alpha_composite(bal)
    ma = astro("marte_azul", r2)
    img.alpha_composite(ma, (bx - ma.width // 2, by - ma.height // 2))
    rosto(img, bx, by, r2, "feliz")
    if not deitado:
        d = ImageDraw.Draw(img)
        _numero_selo(d, W, H, "87%", "DA ÁGUA FOI PRO ESPAÇO", int(H * 0.695), int(H * 0.815))


def _chuva_thumb(img, W, H):
    """A maior chuva em 24 h: nuvem de temporal despejando sobre a Terra, um tanque de vidro gigante em cima do planeta
    com você dentro e a água já no queixo, a seta vermelha na água, "1,8 METRO" e o selo "DE CHUVA EM 24 HORAS"."""
    import random
    from .voce import _pessoa
    ex, ey, R = _terra_baixo(img, W, H, seed=59, desce=1.2)
    chao = int(ey - R) + 40
    nuv = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dn = ImageDraw.Draw(nuv)
    for k in range(34):                                              # nuvem de temporal
        rnd = random.Random(k + 31)
        x, y = rnd.random() * W * 1.2 - W * 0.1, H * (0.33 + rnd.random() * 0.06)
        rr = 120 + rnd.random() * 120
        c = 46 + int(40 * rnd.random())
        dn.ellipse((x - rr, y - rr * 0.45, x + rr, y + rr * 0.45), fill=(c, c + 8, c + 24, 240))
    img.alpha_composite(nuv.filter(ImageFilter.GaussianBlur(5)))
    rgb = img.convert("RGB")
    dr = ImageDraw.Draw(rgb, "RGBA")
    for k in range(150):                                             # chuva torrencial
        rnd = random.Random(k + 77)
        x = rnd.random() * W
        y = H * (0.38 + rnd.random() * 0.4)
        comp = 60 + rnd.random() * 90
        dr.line((x, y, x + comp * 0.12, y + comp), fill=(200, 225, 250, int(110 + 120 * rnd.random())), width=3 + int(3 * rnd.random()))
    tx, larg, alt = W // 2, int(W * 0.5), int(H * 0.3)
    topo = chao - alt
    pessoa = int(alt * 0.86)
    _pessoa(dr, tx, chao - 8, pessoa, (245, 245, 250), 0.0, "tremendo", fundo=(10, 16, 40))
    nivel = chao - int(pessoa * 0.86)
    dr.rectangle((tx - larg / 2, nivel, tx + larg / 2, chao), fill=(60, 150, 235, 150))
    dr.rectangle((tx - larg / 2, nivel, tx + larg / 2, nivel + 12), fill=(210, 235, 255, 220))
    for k in range(6):                                               # bolhas
        dr.ellipse((tx + 150 + k * 6, nivel - 40 - k * 36, tx + 172 + k * 6, nivel - 18 - k * 36), outline=(230, 245, 255, 230), width=4)
    dr.rectangle((tx - larg / 2, topo, tx + larg / 2, chao), outline=(235, 244, 252), width=8)
    dr.line((tx - larg / 2 + 22, topo + 24, tx - larg / 2 + 22, chao - 24), fill=(255, 255, 255, 110), width=10)
    for k in range(11):
        y = chao - alt * k / 10
        dr.line((tx + larg / 2, y, tx + larg / 2 + (40 if k % 5 == 0 else 22), y), fill=(255, 255, 255), width=5)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.08), int(H * 0.47), tx - larg // 2 - 10, nivel + 30, larg=30)
    _numero_selo(d, W, H, "1,8 METRO", "DE CHUVA EM 24 HORAS", int(H * 0.235), int(H * 0.345))


def _andorinha_thumb(img, W, H):
    """Andorinha-do-ártico: a ave gigante voando sobre a Terra com o rastro da rota em volta do planeta, você pequeno
    com medo embaixo, a seta vermelha na ave, "96 MIL KM" e o selo "EM 1 ANO, COM SÓ 100 GRAMAS"."""
    from .voce import _andorinha_ave
    ex, ey, R = _terra_baixo(img, W, H, seed=83, desce=1.2)
    rgb = img.convert("RGB")
    dr = ImageDraw.Draw(rgb, "RGBA")
    pts = []                                                         # o rastro amarelo da viagem, dando a volta
    import math
    for k in range(80):
        a = math.pi * (1.05 + 0.9 * k / 79)
        pts.append((ex + math.cos(a) * R * 1.25, ey + math.sin(a) * R * 1.12))
    for k in range(0, 78, 2):
        dr.line(pts[k] + pts[k + 1], fill=(255, 214, 40, 230), width=12)
    bx, by = int(W * 0.52), int(H * 0.5)
    for k in range(6, 0, -1):
        dr.ellipse((bx - 380 - k * 30, by - 170 - k * 30, bx + 380 + k * 30, by + 170 + k * 30), fill=(255, 255, 255, 12))
    _andorinha_ave(dr, bx, by, int(W * 0.95), 0.2)
    img.paste(rgb.convert("RGBA"))
    d = ImageDraw.Draw(img, "RGBA")
    _voce_na_terra(d, ex, ey, R, int(W * 0.24), alt=300)
    _seta(d, int(W * 0.95), int(H * 0.68), int(W * 0.72), by + 90, larg=30)
    _numero_selo(d, W, H, "96 MIL KM", "EM 1 ANO, COM SÓ 100 GRAMAS", int(H * 0.235), int(H * 0.345))


def _glow(img, cx, cy, R, cor):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - R, cy - R, cx + R, cy + R), fill=cor)
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.25)))


def _astro_com_rosto(img, nome, cx, cy, R, expr, olhar):
    from .astros_falam import astro, rosto, _IRIS_ATUAL, _iluminar, IRIS
    s = astro(nome, R)
    if not nome.startswith(("sol", "halley")):
        s = _iluminar(s, nome, R)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))
    _IRIS_ATUAL[0] = nome if nome in IRIS else nome.split("_")[0]
    rosto(img, cx, cy, R, expr, olhar)


def _conversa_superlua_thumb(img, W, H):
    """"Os astros conversam" (superlua de Natal): a Lua enorme e feliz chegando perto, com um gorro de Natal, a Terra
    pequena em choque embaixo, a seta vermelha, UM número (356.740 KM) e o selo."""
    R, cx, cy = int(W * 0.27), int(W * 0.56), int(H * 0.52)
    _glow(img, cx, cy, R * 1.45, (230, 235, 255, 110))
    _astro_com_rosto(img, "lua", cx, cy, R, "feliz", (-0.5, 0.5))
    d = ImageDraw.Draw(img)
    hx, hy = cx + R * 0.15, cy - R * 0.86                              # gorro de Natal torto na cabeça
    d.polygon([(hx - R * 0.62, hy + R * 0.12), (hx + R * 0.55, hy + R * 0.02), (hx + R * 0.95, hy - R * 0.55), (hx + R * 0.15, hy - R * 0.6)], fill=(210, 30, 40))
    d.polygon([(hx + R * 0.15, hy - R * 0.6), (hx + R * 0.95, hy - R * 0.55), (hx + R * 0.5, hy - R * 0.3)], fill=(160, 20, 30))
    d.rounded_rectangle((hx - R * 0.7, hy - R * 0.02, hx + R * 0.62, hy + R * 0.2), radius=int(R * 0.1), fill=(250, 250, 250))
    d.ellipse((hx + R * 0.82, hy - R * 0.7, hx + R * 1.1, hy - R * 0.42), fill=(250, 250, 250))
    tx, ty, r2 = int(W * 0.18), int(H * 0.67), int(W * 0.085)
    _astro_com_rosto(img, "terra", tx, ty, r2, "choque", (0.6, -0.5))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.06), int(H * 0.36), int(cx - R * 0.95), int(cy - R * 0.1), larg=24)
    _numero_selo(d, W, H, "356.740 KM", "A LUA CHEIA MAIS PERTO DESDE 2018", int(H * 0.73), int(H * 0.84))


def _conversa_mercurio_thumb(img, W, H):
    """"Os astros conversam" (Mercúrio x Vênus): Vênus em brasa enorme, debochando, e Mercúrio menor com raiva e
    bolhas de calor, a seta vermelha em Vênus, UM número (480 °C) e o selo."""
    R, cx, cy = int(W * 0.3), int(W * 0.62), int(H * 0.43)
    _glow(img, cx, cy, R * 1.5, (255, 140, 40, 130))
    _astro_com_rosto(img, "venus_brasa", cx, cy, R, "malicia", (-0.6, 0.4))
    mx, my, mr = int(W * 0.22), int(H * 0.62), int(W * 0.14)
    _astro_com_rosto(img, "mercurio", mx, my, mr, "raiva", (0.6, -0.5))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(9):                                                 # bolhas de calor de Mercúrio
        a = -math.pi / 2 + (k - 4) * 0.25
        x, y = mx + math.cos(a) * mr * 1.25, my + math.sin(a) * mr * (1.25 + 0.15 * (k % 3))
        d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=(255, 120, 60, 220), width=4)
    _seta(d, int(W * 0.97), int(H * 0.68), int(cx + R * 0.55), int(cy + R * 0.75), larg=24)
    _numero_selo(d, W, H, "480 °C", "VÊNUS É MAIS QUENTE QUE MERCÚRIO", int(H * 0.73), int(H * 0.84))


def _conversa_perielio_thumb(img, W, H):
    """"Os astros conversam" (periélio): o Sol enorme debochando no canto, a Terra grande em choque com o eixo
    inclinado amarelo, a seta vermelha no eixo, UM número (23,5°) e o selo "NÃO É A DISTÂNCIA!"."""
    _glow(img, int(W * 0.12), int(H * 0.33), W * 0.55, (255, 190, 60, 150))
    _astro_com_rosto(img, "sol", int(W * 0.1), int(H * 0.34), int(W * 0.34), "malicia", (0.6, 0.3))
    R, cx, cy = int(W * 0.25), int(W * 0.66), int(H * 0.53)
    _astro_com_rosto(img, "terra", cx, cy, R, "choque", (-0.5, -0.3))
    d = ImageDraw.Draw(img)
    ang = math.radians(23.5)
    ux, uy = math.sin(ang), -math.cos(ang)
    L = R * 1.45
    for j in range(-10, 10):
        f0, f1 = j / 10, (j + 0.55) / 10
        d.line((cx + ux * L * f0, cy + uy * L * f0, cx + ux * L * f1, cy + uy * L * f1), fill=(255, 214, 60, 255), width=12)
    hx, hy = cx + ux * L, cy + uy * L
    d.polygon([(hx + ux * 36, hy + uy * 36), (hx - uy * 24, hy + ux * 24), (hx + uy * 24, hy - ux * 24)], fill=(255, 214, 60, 255))
    _seta(d, int(W * 0.98), int(H * 0.25), int(hx + 30), int(hy + 40), larg=22)
    _numero_selo(d, W, H, "23,5°", "NÃO É A DISTÂNCIA!", int(H * 0.73), int(H * 0.84))


def _conversa_halley_thumb(img, W, H):
    """"Os astros conversam" (Halley voltando): o cometa enorme e feliz com as caudas atravessando a tela, a Terra
    pequena em choque embaixo, a seta vermelha, UM número (2061) e o selo."""
    R, cx, cy = int(W * 0.17), int(W * 0.42), int(H * 0.5)
    _glow(img, cx, cy, R * 1.6, (140, 210, 255, 120))
    _astro_com_rosto(img, "halley", cx, cy, R, "feliz", (-0.5, 0.5))
    tx, ty, r2 = int(W * 0.8), int(H * 0.66), int(W * 0.09)
    _astro_com_rosto(img, "terra", tx, ty, r2, "choque", (-0.6, -0.5))
    d = ImageDraw.Draw(img)
    _seta(d, int(W * 0.04), int(H * 0.68), int(cx - R * 0.8), int(cy + R * 0.6), larg=24)
    _numero_selo(d, W, H, "2061", "ELE JÁ DEU MEIA-VOLTA", int(H * 0.73), int(H * 0.84))


def _europa_oceano_thumb(img, W, H):
    """Europa: Júpiter no fundo, Europa grande com um corte mostrando a casca de gelo, o oceano azul e a rocha,
    você (astronauta) com medo, a seta vermelha no oceano, UM número (2X) e o selo."""
    from .planetas import planeta
    from . import voce
    jp = planeta("jupiter", int(W * 0.5), 0.0)
    img.alpha_composite(jp, (int(W * 0.92 - jp.width / 2), int(H * 0.3 - jp.height / 2)))
    R, cx, cy = int(W * 0.3), int(W * 0.45), int(H * 0.5)
    eu = planeta("europa", R, 0.0)
    img.alpha_composite(eu, (cx - eu.width // 2, cy - eu.height // 2))
    d = ImageDraw.Draw(img, "RGBA")
    a0, a1 = -10, 80                                                   # o corte (fatia) mostrando as camadas
    for rr, cor in ((R, (232, 242, 252)), (R * 0.9, (40, 140, 230)), (R * 0.55, (110, 84, 66)), (R * 0.25, (150, 90, 60))):
        d.pieslice((cx - rr, cy - rr, cx + rr, cy + rr), a0, a1, fill=cor)
    d.line((cx, cy, cx + R * math.cos(math.radians(a0)), cy + R * math.sin(math.radians(a0))), fill=(20, 30, 60), width=4)
    d.line((cx, cy, cx + R * math.cos(math.radians(a1)), cy + R * math.sin(math.radians(a1))), fill=(20, 30, 60), width=4)
    for k in range(4):                                                 # brilho no oceano
        aa = math.radians(5 + k * 18)
        x, y = cx + math.cos(aa) * R * 0.72, cy + math.sin(aa) * R * 0.72
        d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(200, 240, 255, 200))
    voce._ESTILO["_n"] = 0
    voce._pessoa(d, W * 0.14, H * 0.7, 300, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    aa = math.radians(35)
    _seta(d, int(W * 0.98), int(H * 0.66), int(cx + math.cos(aa) * R * 0.75), int(cy + math.sin(aa) * R * 0.75), larg=24)
    _numero_selo(d, W, H, "2X", "MAIS ÁGUA QUE OS OCEANOS DA TERRA", int(H * 0.73), int(H * 0.84))


def _conversa_ceres_thumb(img, W, H):
    """"Os astros conversam" (Ceres x Plutão): Ceres enorme chorando com as manchas de sal acesas, Plutão pequeno em
    choque, a faixa de asteroides atrás, a seta vermelha nas manchas, UM número (1801) e o selo."""
    d = ImageDraw.Draw(img, "RGBA")
    import random as _r
    rnd = _r.Random(7)
    for k in range(70):                                                # o cinturão de asteroides atrás, em diagonal
        f = rnd.random()
        x = W * (-0.1 + 1.2 * f)
        y = H * (0.62 - 0.38 * f) + rnd.uniform(-60, 60)
        r_ = rnd.uniform(4, 16)
        d.ellipse((x - r_, y - r_ * 0.8, x + r_, y + r_ * 0.8), fill=(130, 120, 110, 220))
    R, cx, cy = int(W * 0.3), int(W * 0.58), int(H * 0.45)
    _glow(img, cx, cy, R * 1.5, (200, 225, 255, 110))
    _astro_com_rosto(img, "ceres_sal", cx, cy, R, "triste", (-0.5, 0.4))
    px, py, pr = int(W * 0.2), int(H * 0.64), int(W * 0.13)
    _astro_com_rosto(img, "plutao", px, py, pr, "choque", (0.6, -0.5))
    d = ImageDraw.Draw(img, "RGBA")
    sx, sy = cx - R * 0.72, cy + R * 0.18                              # onde ficam as manchas de sal (lado esquerdo)
    _seta(d, int(W * 0.06), int(H * 0.3), int(sx - 10), int(sy - 10), larg=22)
    _numero_selo(d, W, H, "1801", "JÁ FOI PLANETA ANTES DO PLUTÃO", int(H * 0.73), int(H * 0.84))


def _conversa_tita_thumb(img, W, H):
    """"Os astros conversam" (Titã x Terra): Titã enorme e laranja com malícia, Saturno atrás, gotas de chuva de
    metano caindo, a Terra pequena em choque, a seta vermelha, UM número (−179 °C) e o selo."""
    from .astros_falam import astro
    sat = astro("saturno", int(W * 0.13))
    img.alpha_composite(sat, (int(W * 0.84 - sat.width / 2), int(H * 0.2 - sat.height / 2)))
    R, cx, cy = int(W * 0.3), int(W * 0.56), int(H * 0.45)
    _glow(img, cx, cy, R * 1.5, (255, 170, 70, 130))
    _astro_com_rosto(img, "tita", cx, cy, R, "malicia", (-0.6, 0.4))
    d = ImageDraw.Draw(img, "RGBA")
    import random as _r
    rnd = _r.Random(11)
    for k in range(40):                                                # chuva caindo na frente de Titã
        x, y = cx + rnd.uniform(-1.1, 1.1) * R, cy + rnd.uniform(-0.9, 1.0) * R
        d.line((x, y, x - 8, y + 34), fill=(255, 220, 150, 170), width=4)
    tx, ty, tr = int(W * 0.18), int(H * 0.64), int(W * 0.12)
    _astro_com_rosto(img, "terra", tx, ty, tr, "choque", (0.6, -0.5))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.97), int(H * 0.66), int(cx + R * 0.55), int(cy + R * 0.75), larg=24)
    _numero_selo(d, W, H, "−179 °C", "E CHOVE METANO", int(H * 0.73), int(H * 0.84))


def _mar_leite_thumb(img, W, H):
    """O mar de leite: o mar inteiro aceso à noite, o veleiro em contraluz, você com medo no convés, a seta vermelha
    no brilho, UM número (100 MIL KM²) e o selo."""
    from . import voce
    base = Image.new("RGB", (voce.W, voce.H))
    voce._ESTILO.update({"astro": True, "personagem": "explorador", "protagonista": "pesquisadora_cachos", "_n": 0, "elenco": None})
    dd = ImageDraw.Draw(base, "RGBA")
    dd = voce._mar_brilho(base, dd, voce.H * 0.34, 0.5, 1.0)
    voce._iate(dd, voce.W * 0.62, voce.H * 0.6, 320, 0.3)
    voce._pessoa(dd, voce.W * 0.4, voce.H * 0.6 - 320 * 0.11, 300, (245, 247, 252), 0.4, "tremendo", fundo=(8, 18, 46))
    out = base.resize((W, H)).convert("RGBA")
    d = ImageDraw.Draw(out, "RGBA")
    _seta(d, int(W * 0.06), int(H * 0.52), int(W * 0.2), int(H * 0.68), larg=24)
    _numero_selo(d, W, H, "100 MIL KM²", "O MAR BRILHOU A NOITE TODA", int(H * 0.73), int(H * 0.84))
    return out


def _astro_gorro(img, nome, cx, cy, R, expr, olhar):
    """Astro com rosto e o gorro de Natal do vídeo (o mesmo `_com_gorro` de src/astros_falam.py)."""
    from .astros_falam import astro, rosto, _IRIS_ATUAL, _iluminar, IRIS, _com_gorro
    s = astro(nome, R)
    if not nome.startswith(("sol", "halley")):
        s = _iluminar(s, nome, R)
    if _THUMB_GORRO[0]:
        s = _com_gorro(s, R)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))
    _IRIS_ATUAL[0] = nome if nome in IRIS else nome.split("_")[0]
    rosto(img, cx, cy, R, expr, olhar)


def _conversa_conjuncao_thumb(img, W, H):
    """"Os astros conversam" (grande conjunção de 21/12/2020): Júpiter enorme e envergonhado e Saturno de lado,
    os dois de gorro e quase encostando, um coração e um brilho de estrela entre eles, UM número (0,1°) e o selo."""
    R1, x1, y1 = int(W * 0.26), int(W * 0.31), int(H * 0.54)
    R2, x2, y2 = int(W * 0.17), int(W * 0.80), int(H * 0.48)
    _glow(img, int(W * 0.56), int(H * 0.46), W * 0.5, (255, 220, 140, 120))
    _astro_gorro(img, "saturno", x2, y2, R2, "malicia", (-0.7, 0.2))
    _astro_gorro(img, "jupiter", x1, y1, R1, "choque", (0.7, -0.2))
    d = ImageDraw.Draw(img, "RGBA")
    hx, hy, hr = int(W * 0.58), int(H * 0.33), 46                           # coraçãozinho entre os dois
    d.ellipse((hx - hr, hy - hr, hx, hy), fill=(235, 40, 70, 255))
    d.ellipse((hx, hy - hr, hx + hr, hy), fill=(235, 40, 70, 255))
    d.polygon([(hx - hr, hy - hr * 0.45), (hx + hr, hy - hr * 0.45), (hx, hy + hr * 0.95)], fill=(235, 40, 70, 255))
    for k in range(4):                                                     # brilho de estrela (o "ponto só" visto da Terra)
        a = k * math.pi / 4
        L = 70 if k % 2 == 0 else 40
        d.line((hx - math.cos(a) * L, hy + 120 - math.sin(a) * L, hx + math.cos(a) * L, hy + 120 + math.sin(a) * L), fill=(255, 240, 180, 230), width=6)
    _numero_selo(d, W, H, "0,1°", "TÃO PERTO ASSIM SÓ DE NOVO EM 2080", int(H * 0.73), int(H * 0.84))


def _cubo_neve(d, x, y, r, inc=0.0):
    """Floco de gelo seco em cubinho 3D (topo claro, lados mais escuros)."""
    a0 = -math.pi / 2 + inc
    v = [(x + math.cos(a0 + q * math.pi / 3) * r, y + math.sin(a0 + q * math.pi / 3) * r) for q in range(6)]
    d.polygon([(x, y), v[5], v[0], v[1]], fill=(240, 248, 255, 250))
    d.polygon([(x, y), v[1], v[2], v[3]], fill=(170, 205, 240, 250))
    d.polygon([(x, y), v[3], v[4], v[5]], fill=(120, 160, 215, 250))
    d.polygon(v, outline=(70, 110, 180, 255), width=3)


def _conversa_marte_neve_thumb(img, W, H):
    """"Os astros conversam" (neve em Marte): Marte enorme de gorro, com malícia, segurando a "neve" de cubinhos
    caindo em volta, a Terra pequena em choque, um cubo gigante com a seta, UM número (−123 °C) e o selo."""
    import random as _r
    R, cx, cy = int(W * 0.29), int(W * 0.58), int(H * 0.52)
    _glow(img, cx, cy, R * 1.45, (150, 200, 255, 110))
    _astro_gorro(img, "marte", cx, cy, R, "malicia", (-0.5, 0.3))
    _astro_com_rosto(img, "terra", int(W * 0.16), int(H * 0.66), int(W * 0.09), "choque", (0.6, -0.5))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = _r.Random(8)
    for k in range(26):
        x, y = rnd.uniform(30, W - 30), rnd.uniform(H * 0.27, H * 0.70)
        if (abs(x - cx) < R * 0.75 and abs(y - cy) < R * 0.6) or (abs(x - W * 0.16) < W * 0.13 and abs(y - H * 0.66) < W * 0.13):
            continue                                                   # não cobre os rostos
        _cubo_neve(d, x, y, rnd.uniform(14, 26), rnd.uniform(-0.4, 0.4))
    bx, by = int(W * 0.17), int(H * 0.40)
    _cubo_neve(d, bx, by, 82, 0.15)                                    # o cubo grande, em destaque
    _seta(d, int(W * 0.17), int(H * 0.53), bx + 10, by + 95, larg=26)
    _numero_selo(d, W, H, "−123 °C", "A NEVE DE MARTE CAI EM CUBINHOS", int(H * 0.73), int(H * 0.84))


def _relogio_thumb(d, cx, cy, r, horas=49):
    """Relógio de parede com o ponteiro dando volta (o dia que não acaba)."""
    d.ellipse((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), fill=(200, 30, 40, 255))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(250, 248, 240, 255))
    for k in range(12):
        a = k * math.pi / 6
        d.line((cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8, cx + math.cos(a) * r * 0.92, cy + math.sin(a) * r * 0.92), fill=(30, 30, 40, 255), width=6)
    d.arc((cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62), -90, 250, fill=(255, 190, 30, 255), width=12)
    d.line((cx, cy, cx, cy - r * 0.72), fill=(30, 30, 40, 255), width=10)
    d.line((cx, cy, cx + r * 0.45, cy + r * 0.12), fill=(30, 30, 40, 255), width=12)
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=(200, 30, 40, 255))


def _conversa_natal_49h_thumb(img, W, H):
    """"Os astros conversam" (o Natal de 49 horas): a Terra enorme de gorro, em choque, com o alfinete vermelho na
    ilha de Kiritimati, a Lua pequena de gorro contando, um relógio vermelho, UM número (49 HORAS) e o selo."""
    R, cx, cy = int(W * 0.30), int(W * 0.56), int(H * 0.53)
    _glow(img, cx, cy, R * 1.45, (120, 180, 255, 110))
    _astro_gorro(img, "terra", cx, cy, R, "choque", (-0.5, -0.3))
    _astro_gorro(img, "lua", int(W * 0.84), int(H * 0.31), int(W * 0.085), "malicia", (-0.6, 0.5))
    d = ImageDraw.Draw(img, "RGBA")
    px, py, pr = cx - R * 0.8, cy + R * 0.3, 26                       # alfinete na ilha (Pacífico)
    d.polygon([(px - pr * 0.8, py - pr * 1.6), (px + pr * 0.8, py - pr * 1.6), (px, py)], fill=(220, 30, 40, 255))
    d.ellipse((px - pr, py - pr * 2.6, px + pr, py - pr * 0.8), fill=(235, 40, 50, 255), outline=(255, 255, 255, 255), width=4)
    _relogio_thumb(d, int(W * 0.17), int(H * 0.36), 105)
    _numero_selo(d, W, H, "49 HORAS", "O 1º LUGAR A TER NATAL SE CHAMA NATAL", int(H * 0.73), int(H * 0.84))


def _conversa_solsticio_thumb(img, W, H):
    """"Os astros conversam" (solstício de 21/12): o Sol enorme de gorro "parado" com malícia no alto, a Terra de gorro
    em choque com a metade de cima (o Ártico) no escuro e neve, o símbolo de pausa, UM número (21/12) e o selo."""
    import random as _r
    _glow(img, int(W * 0.2), int(H * 0.36), W * 0.55, (255, 190, 60, 150))
    _astro_gorro(img, "sol", int(W * 0.24), int(H * 0.38), int(W * 0.21), "malicia", (0.6, 0.4))
    R, cx, cy = int(W * 0.25), int(W * 0.66), int(H * 0.58)
    _astro_com_rosto(img, "terra", cx, cy, R, "choque", (-0.5, -0.4))
    sombra = Image.new("RGBA", img.size, (0, 0, 0, 0))
    msk = Image.new("L", img.size, 0)
    ImageDraw.Draw(msk).ellipse((cx - R, cy - R, cx + R, cy + R), fill=255)
    ImageDraw.Draw(msk).rectangle((0, cy - R * 0.45, W, H), fill=0)
    sombra.paste((2, 4, 18, 215), (0, 0), msk)
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(10)))
    from .astros_falam import astro, _com_gorro
    base = astro("terra", R)
    gorro = _com_gorro(Image.new("RGBA", base.size, (0, 0, 0, 0)), R)      # só o gorro, por cima da sombra
    img.alpha_composite(gorro, (int(cx - gorro.width / 2), int(cy - gorro.height / 2)))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = _r.Random(3)
    for k in range(22):
        x, y = cx + rnd.uniform(-R, R), cy - R * rnd.uniform(0.5, 1.5)
        r = rnd.uniform(6, 12)
        for q in range(3):
            a = q * math.pi / 3
            d.line((x - math.cos(a) * r, y - math.sin(a) * r, x + math.cos(a) * r, y + math.sin(a) * r), fill=(235, 245, 255, 230), width=3)
    px, py = int(W * 0.12), int(H * 0.53)                              # símbolo de pausa: o Sol "parado"
    d.rounded_rectangle((px - 60, py - 70, px + 60, py + 70), radius=26, fill=(230, 30, 40, 240))
    d.rectangle((px - 30, py - 40, px - 8, py + 40), fill=(255, 255, 255, 255))
    d.rectangle((px + 8, py - 40, px + 30, py + 40), fill=(255, 255, 255, 255))
    _numero_selo(d, W, H, "21/12", "NO POLO NORTE O SOL NEM NASCE", int(H * 0.73), int(H * 0.84))


def _conversa_encelado_thumb(img, W, H):
    """"Os astros conversam" (Encélado, a bola de neve): Encélado enorme e branco de gorro, feliz, com os jatos de gelo
    saindo do polo sul e neve em volta, Saturno de gorro atrás em choque, UM número (−201 °C) e o selo."""
    import random as _r
    _astro_gorro(img, "saturno", int(W * 0.2), int(H * 0.33), int(W * 0.11), "choque", (0.6, 0.5))
    R, cx, cy = int(W * 0.27), int(W * 0.58), int(H * 0.49)
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(cam)
    for k in range(7):                                                 # jatos em leque para baixo
        a = math.pi / 2 + (k - 3) * 0.17
        x0, y0, L, w = cx + R * (k - 3) * 0.1, cy + R * 0.85, R * 1.0, R * 0.16
        dc.polygon([(x0 - 6, y0), (x0 + 6, y0), (x0 + math.cos(a) * L + w, y0 + math.sin(a) * L), (x0 + math.cos(a) * L - w, y0 + math.sin(a) * L)], fill=(225, 240, 255, 130))
    img.alpha_composite(cam.filter(ImageFilter.GaussianBlur(14)))
    _glow(img, cx, cy, R * 1.5, (220, 240, 255, 130))
    _astro_gorro(img, "encelado", cx, cy, R, "feliz", (-0.4, 0.3))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = _r.Random(9)
    for k in range(26):                                                # flocos
        x, y = rnd.uniform(30, W - 30), rnd.uniform(H * 0.25, H * 0.7)
        if (x - cx) ** 2 + (y - cy) ** 2 < (R * 1.05) ** 2:
            continue
        r = rnd.uniform(7, 14)
        for q in range(3):
            a = q * math.pi / 3
            d.line((x - math.cos(a) * r, y - math.sin(a) * r, x + math.cos(a) * r, y + math.sin(a) * r), fill=(235, 245, 255, 235), width=3)
    _numero_selo(d, W, H, "−201 °C", "O MAIS BRANCO DO SISTEMA SOLAR", int(H * 0.73), int(H * 0.84))


def _conversa_polo_norte_thumb(img, W, H):
    """"Os astros conversam" (o Polo Norte não tem chão): a Terra enorme em choque com a calota de gelo e o poste
    listrado do Polo Norte no alto, um corte do mar embaixo do gelo ao lado (gelo fino, mar fundo), Júpiter de gorro
    perguntando, UM número (4.000 M) e o selo."""
    R, cx, cy = int(W * 0.27), int(W * 0.4), int(H * 0.53)
    _glow(img, cx, cy, R * 1.45, (150, 200, 255, 110))
    _astro_com_rosto(img, "terra", cx, cy, R, "choque", (0.4, -0.4))
    d = ImageDraw.Draw(img, "RGBA")
    cy_ = cy - R * 0.86
    d.ellipse((cx - R * 0.5, cy_ - R * 0.16, cx + R * 0.5, cy_ + R * 0.16), fill=(240, 248, 255, 250))
    top, wp = cy_ - R * 0.6, R * 0.04
    for k in range(7):
        y0, y1 = top + (cy_ - top) * k / 7, top + (cy_ - top) * (k + 1) / 7
        d.rectangle((cx - wp, y0, cx + wp, y1), fill=(220, 30, 40, 255) if k % 2 == 0 else (250, 250, 250, 255))
    d.ellipse((cx - wp * 2, top - wp * 3.6, cx + wp * 2, top + wp * 0.4), fill=(255, 214, 60, 255))
    x0, x1, y0 = int(W * 0.72), int(W * 0.96), int(H * 0.40)            # corte: placa fina de gelo e o mar fundo
    d.rectangle((x0, y0, x1, y0 + 26), fill=(240, 248, 255, 255))
    for k in range(40):
        y = y0 + 26 + k * 12
        d.rectangle((x0, y, x1, y + 12), fill=(20, 70 - k, 150 - k * 2, 255))
    d.line((x0 - 14, y0 + 26, x0 - 14, y0 + 26 + 480), fill=(255, 214, 60, 255), width=6)
    _astro_gorro(img, "jupiter", int(W * 0.84), int(H * 0.30), int(W * 0.08), "choque", (-0.6, 0.5))
    d = ImageDraw.Draw(img, "RGBA")
    _numero_selo(d, W, H, "4.000 M", "EMBAIXO DO GELO, SÓ MAR", int(H * 0.73), int(H * 0.84))


def _efeito_video(img, cena, t=9.0, dur=1.0):
    """Reaproveita um efeito do plano aberto do vídeo (src/astros_falam.py) na thumb vertical (1080x1920)."""
    from .astros_falam import _extras_aberto
    _extras_aberto(img, dict(cena), t, dur)


def _conversa_arvores_lua_thumb(img, W, H):
    """"Os astros conversam" (as árvores da Lua): a Terra enorme em choque com pinheiros de luzinhas nascendo no alto,
    a Lua de gorro contando, com a capsulinha das sementes dando a volta nela, a seta vermelha, UM número (1971) e o selo."""
    R, cx, cy = int(W * 0.25), int(W * 0.42), int(H * 0.56)
    _glow(img, cx, cy, R * 1.45, (120, 200, 140, 110))
    _astro_com_rosto(img, "terra", cx, cy, R, "choque", (0.5, -0.4))
    _efeito_video(img, {"astros": [["terra", cx, cy, R, None]], "arvores": 7, "luzinhas": True})
    lx, ly, lr = int(W * 0.80), int(H * 0.33), int(W * 0.11)
    _astro_gorro(img, "lua", lx, ly, lr, "malicia", (-0.6, 0.5))
    _efeito_video(img, {"astros": [["lua", lx, ly, lr, None]], "sementes": [lr * 1.7, lr * 0.6, 1]}, t=0.62, dur=1.1)
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.10), int(H * 0.30), int(cx - R * 0.55), int(cy - R * 1.05), larg=24)
    _numero_selo(d, W, H, "1971", "ELAS DERAM A VOLTA NA LUA", int(H * 0.73), int(H * 0.84))


def _conversa_papai_noel_jupiter_thumb(img, W, H):
    """"Os astros conversam" (o Papai Noel em Júpiter): Júpiter enorme de gorro, com malícia, a balança de banheiro
    gigante no vermelho, Marte pequeno de gorro em choque, a seta vermelha na balança, UM número (240 KG) e o selo."""
    R, cx, cy = int(W * 0.27), int(W * 0.60), int(H * 0.47)
    _glow(img, cx, cy, R * 1.45, (255, 190, 120, 110))
    _astro_gorro(img, "jupiter", cx, cy, R, "malicia", (-0.6, 0.4))
    _astro_gorro(img, "marte", int(W * 0.16), int(H * 0.33), int(W * 0.09), "choque", (0.6, 0.4))
    _efeito_video(img, {"astros": [["jupiter", cx, cy, R, None]], "balanca": [int(W * 0.24), int(H * 0.62), 100, 240]})
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.06), int(H * 0.47), int(W * 0.16), int(H * 0.58), larg=24)
    _numero_selo(d, W, H, "240 KG", "MAIS QUE O DOBRO DO PESO", int(H * 0.73), int(H * 0.84))


def _conversa_plutao_neve_thumb(img, W, H):
    """"Os astros conversam" (neve em Plutão): Plutão enorme de gorro, com malícia, a serra de picos brancos embaixo,
    a Terra pequena de gorro em choque, a seta vermelha num pico, UM número (4 KM) e o selo."""
    R, cx, cy = int(W * 0.25), int(W * 0.60), int(H * 0.42)
    _glow(img, cx, cy, R * 1.45, (200, 220, 255, 110))
    _astro_gorro(img, "plutao", cx, cy, R, "malicia", (-0.6, 0.4))
    _astro_gorro(img, "terra", int(W * 0.16), int(H * 0.33), int(W * 0.085), "choque", (0.6, 0.4))
    _efeito_video(img, {"astros": [["plutao", cx, cy, R, None]], "cumes": True})
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.08), int(H * 0.45), int(W * 0.17), int(H * 0.53), larg=24)
    _numero_selo(d, W, H, "4 KM", "O BRANCO NÃO É NEVE: É METANO", int(H * 0.73), int(H * 0.84))


def _conversa_lua_costas_thumb(img, W, H):
    """"Os astros conversam" (a Lua nunca dá as costas): a Lua enorme de gorro, com malícia, metade de trás
    num degradê escuro com "?" (o lado que ninguém vê daqui), a Terra pequena de gorro em choque, a seta vermelha,
    UM número (59%) e o selo."""
    R, cx, cy = int(W * 0.27), int(W * 0.58), int(H * 0.45)
    _glow(img, cx, cy, R * 1.45, (220, 225, 240, 110))
    _astro_gorro(img, "lua", cx, cy, R, "malicia", (-0.6, 0.4))
    _astro_gorro(img, "terra", int(W * 0.16), int(H * 0.30), int(W * 0.085), "choque", (0.6, 0.4))
    d = ImageDraw.Draw(img, "RGBA")
    f = ImageFont.truetype(str(FONTE), int(R * 0.55))
    d.text((cx + R * 0.95, cy - R * 1.05), "?", font=f, fill=(255, 214, 60, 255), stroke_width=8, stroke_fill=(0, 0, 0, 255))
    _seta(d, int(W * 0.08), int(H * 0.50), int(cx - R * 0.95), int(cy + R * 0.1), larg=24)
    _numero_selo(d, W, H, "59%", "É O MÁXIMO QUE VOCÊ VÊ DELA", int(H * 0.73), int(H * 0.84))


def _conversa_lua_ar_thumb(img, W, H):
    """"Os astros conversam" (a Lua já teve ar?): a Lua enorme com malícia, envolta no halo dourado do ar antigo e
    com os vulcões cuspindo gás, a Terra pequena em choque, a seta vermelha, UM número (70 MILHÕES) e o selo."""
    R, cx, cy = int(W * 0.26), int(W * 0.58), int(H * 0.45)
    _glow(img, cx, cy, R * 1.5, (255, 210, 140, 120))
    _astro_gorro(img, "lua", cx, cy, R, "malicia", (-0.6, 0.4))
    _efeito_video(img, {"astros": [["lua", cx, cy, R, None]], "vulcoes": True, "ar_lua": "cheio"}, t=1.2)
    _astro_gorro(img, "terra", int(W * 0.16), int(H * 0.30), int(W * 0.085), "choque", (0.6, 0.4))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.08), int(H * 0.50), int(cx - R * 0.95), int(cy + R * 0.1), larg=24)
    _numero_selo(d, W, H, "70 MILHÕES", "DE ANOS COM AR", int(H * 0.73), int(H * 0.84))


def _conversa_sirius_thumb(img, W, H):
    """"Os astros conversam" (Sirius, a estrela da noite de Natal): Sirius enorme, branco-azulada, de gorro e com malícia,
    o pisca-pisca colorido em volta, as Três Marias apontando para ela, o Sol pequeno de gorro em choque,
    UM número (25X) e o selo."""
    R, cx, cy = int(W * 0.25), int(W * 0.60), int(H * 0.47)
    _glow(img, cx, cy, R * 1.6, (150, 190, 255, 130))
    _efeito_video(img, {"astros": [["sirius", cx, cy, R, None]], "cores": True}, t=0.0)
    _efeito_video(img, {"astros": [["sirius", cx, cy, R, None]], "tres_marias": True}, t=2.0, dur=1.0)
    _astro_gorro(img, "sirius", cx, cy, R, "malicia", (-0.6, 0.4))
    _astro_gorro(img, "sol", int(W * 0.17), int(H * 0.60), int(W * 0.10), "choque", (0.6, -0.4))
    d = ImageDraw.Draw(img, "RGBA")
    _numero_selo(d, W, H, "25X", "MAIS LUZ QUE O SOL", int(H * 0.73), int(H * 0.84))


def _conversa_saturno_boia_thumb(img, W, H):
    """"Os astros conversam" (Saturno boiaria): Saturno enorme de gorro, com malícia, boiando numa banheira gigante,
    a Terra pequena de gorro em choque, a seta vermelha na água, UM número (0,687) e o selo."""
    R, cx, cy = int(W * 0.17), int(W * 0.55), int(H * 0.46)
    _astro_gorro(img, "saturno", cx, cy, R, "malicia", (-0.6, 0.4))
    _efeito_video(img, {"astros": [["saturno", cx, cy, R, None]], "agua": True}, t=0.0)
    _astro_gorro(img, "terra", int(W * 0.16), int(H * 0.29), int(W * 0.085), "choque", (0.6, 0.4))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.10), int(H * 0.40), int(W * 0.24), int(H * 0.50), larg=24)
    _numero_selo(d, W, H, "0,687", "MAIS LEVE QUE A ÁGUA", int(H * 0.73), int(H * 0.84))


def _conversa_sol_engolir_thumb(img, W, H):
    """"Os astros conversam" (o Sol vai engolir a Terra?): o Sol gigante vermelho enorme, com malícia, vazando pela
    borda, a Terra pequena em choque bem na frente dele, a seta vermelha na Terra, UM número (5 BILHÕES) e o selo."""
    R, cx, cy = int(W * 0.42), int(W * 0.78), int(H * 0.47)
    _glow(img, cx, cy, R * 1.35, (255, 90, 40, 120))
    _astro_gorro(img, "gigante", cx, cy, R, "malicia", (-0.7, 0.2))
    _efeito_video(img, {"astros": [["gigante", cx, cy, R, None]], "calor": True}, t=1.5, dur=3.0)
    tx, ty, tR = int(W * 0.22), int(H * 0.50), int(W * 0.10)
    _astro_gorro(img, "terra", tx, ty, tR, "choque", (0.7, 0.0))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.06), int(H * 0.36), int(tx - tR * 0.5), int(ty - tR * 0.9), larg=24)
    _numero_selo(d, W, H, "5 BILHÕES", "DE ANOS ATÉ O SOL VIRAR GIGANTE", int(H * 0.73), int(H * 0.84))


def _conversa_segunda_lua_thumb(img, W, H):
    """"Os astros conversam" (a Terra tem uma 2ª lua?): a Terra enorme em choque, a Lua de um lado e a quase-lua
    Kamo'oalewa (rochinha) do outro, com malícia e a seta vermelha nela, UM número (2 LUAS?) e o selo."""
    R, cx, cy = int(W * 0.24), int(W * 0.40), int(H * 0.50)
    _glow(img, cx, cy, R * 1.4, (120, 180, 255, 110))
    _astro_gorro(img, "terra", cx, cy, R, "choque", (0.6, -0.3))
    _astro_gorro(img, "lua", int(W * 0.15), int(H * 0.28), int(W * 0.07), "tedio", (0.6, 0.4))
    kx, ky, kR = int(W * 0.80), int(H * 0.36), int(W * 0.12)
    _glow(img, kx, ky, kR * 1.5, (255, 220, 120, 90))
    _astro_gorro(img, "kamooalewa", kx, ky, kR, "malicia", (-0.6, 0.4))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.94), int(H * 0.52), int(kx + kR * 0.2), int(ky + kR * 0.95), larg=24)
    _numero_selo(d, W, H, "58 M", "E PODE SER UM PEDAÇO DA LUA", int(H * 0.73), int(H * 0.84))


def _conversa_netuno_diamante_thumb(img, W, H):
    """"Os astros conversam" (chove diamante em Netuno?): Netuno enorme com malícia, a chuva de diamantes brilhando
    em volta, a Terra pequena em choque, a seta vermelha num diamante, UM número (8.000 KM) e o selo."""
    R, cx, cy = int(W * 0.27), int(W * 0.58), int(H * 0.47)
    _glow(img, cx, cy, R * 1.45, (90, 150, 255, 130))
    _astro_gorro(img, "netuno", cx, cy, R, "malicia", (-0.6, 0.4))
    _efeito_video(img, {"astros": [["netuno", cx, cy, R, None]], "diamantes": True}, t=2.0, dur=3.0)
    _astro_gorro(img, "terra", int(W * 0.16), int(H * 0.31), int(W * 0.085), "choque", (0.6, 0.4))
    d = ImageDraw.Draw(img, "RGBA")
    _seta(d, int(W * 0.08), int(H * 0.47), int(W * 0.24), int(H * 0.56), larg=24)
    _numero_selo(d, W, H, "8.000 KM", "LÁ DENTRO CHOVE DIAMANTE", int(H * 0.73), int(H * 0.84))
