"""A BABÁ ELETRÔNICA (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda, a tela da câmera e o som.
Regra escrita (a fita crepe atrás do receptor, do antigo dono): "se ouvir cantar: não responda, não vá até o quarto, ele não sai de lá".
Não existe criança na casa: o quarto do outro lado do corredor está vazio. Você responde pelo botão; a câmera vira sozinha
e mostra a porta do SEU quarto, por fora, e a maçaneta girando. O final quebra a última linha: ele saiu do quarto. Ninguém aparece."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.35, n2=.35, n3=.55, n4=2.3, n5=1.05, n6=.75, n7=1.15, n8=1.0, n9=.6); RIT = 1.03; FIM = 2.1
FONTES = [P / "cena.c", P / "texturas.py"]


def ler(arq):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={RIT}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); n = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > n * .08)[0]; i, f = max(0, v[0] - 1300), min(len(a), v[-1] + 4000); a = a[i:f].copy()
    a[:500] *= np.linspace(0, 1, 500); a[-1500:] *= np.linspace(1, 0, 1500); m = len(a) // 1102; fr = np.sqrt((a[:m * 1102].reshape(m, 1102) ** 2).mean(1)); a *= .15 / np.percentile(fr[fr > fr.max() * .12], 75); return np.tanh(a * 1.1) / 1.1, i / SR


def aperta(a, ws, maxp=.42):
    """Encurta pausas longas dentro de uma fala (a voz às vezes para 2 a 3 s no meio). Devolve o áudio e os tempos das palavras corrigidos."""
    h = 441; m = len(a) // h; en = np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)); lim = max(en.max() * .04, 1e-4); q = en < lim
    cortes = []; i = 0
    while i < m:
        if q[i]:
            j = i
            while j < m and q[j]: j += 1
            if (j - i) * h / SR > maxp and i > 0 and j < m: cortes.append((i * h + int(maxp / 2 * SR), j * h - int(maxp / 2 * SR)))
            i = j
        else: i += 1
    if not cortes: return a, ws
    partes = []; k = 0
    for c0, c1 in cortes: partes.append(a[k:c0]); k = c1
    partes.append(a[k:]); novo = np.concatenate(partes)
    def mapa(x):
        s = x * SR; tirado = sum(c1 - c0 for c0, c1 in cortes if c1 <= s) + sum(s - c0 for c0, c1 in cortes if c0 < s < c1); return (s - tirado) / SR
    return novo, [mapa(x) for x in ws]


t = 0; X = {}; voz = []
for id_, _, txt, _ in F:
    t += PAUSA[id_]; arq = V / f"{id_}.mp3"; ws = txt.split()
    if arq.exists(): a, corte = ler(arq); d = len(a) / SR
    else: a = None; corte = 0; d = len(ws) / 2.4 + .3
    p = TJ.get(id_, {}).get("palavras", [])
    w = [max(0, x["i"] / RIT - corte) for x in p] if len(p) == len(ws) else list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .95)
    if a is not None and len(p) == len(ws):   # rabo de ruído depois da última palavra: corta
        fim = int((p[-1]["f"] / RIT - corte + .45) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
LIGA = .12                                        # a telinha acende sozinha no escuro
C_BERCO = pal("n1", "a") - .12                    # tela cheia: o berço vazio
C_QUARTO = S("n2") - .05                          # os seus olhos: o quarto, a porta, o receptor na mão
C_VAZIO = pal("n2", "não") - .1                   # tela cheia: o colchão vazio, de perto
C_VIRA = pal("n3", "aparelho") - .3; VIRA0 = C_VIRA + .05   # você vira o aparelho: a fita crepe
LE = (E("n3") + .05, E("n3") + 2.0)              # tempo de ler o aviso (sem legenda)
C_FITA = LE[0]                                    # a fita, mais de perto
C_MOBILE = LE[1]; GIRA = pal("n4", "móbile") + .15   # o móbile começa a girar sozinho
C_GIRA = GIRA - .2
C_LEDS = E("n4") + .2                             # os LEDs acendem sem som nenhum
CANTO0 = S("n5") - .45                            # alguém cantarola pelo alto-falante
C_CANTA = CANTO0 - .05                            # tela cheia: o móbile girando
C_ESCUTA = pal("n5", "bem") - .12                 # você no quarto escuro, escutando
C_BOTAO = S("n6") - .12; APERTA = pal("n6", "aperta") + .18; SOLTA = E("n6") + .15
PARA_CANTO = E("n6") + .5                         # a cantoria para de uma vez (e o móbile junto)
C_OUVE = pal("n6", "quem") - .12             # tela cheia: o berço, enquanto você sussurra
C_PARA = E("n6") + .3
C_SILENCIO = E("n7") + .2                         # o receptor quieto na sua mão
C_PAN = S("n8") - .05; PAN0 = pal("n8", "vira") - .05; PAN_D = 2.5   # a câmera vira sozinha
C_PANMAO = PAN0 + .95                             # a telinha na mão, a imagem girando
C_PAN2 = C_PANMAO + 1.05
C_PORTA = S("n9") - .05                           # a sua porta, por dentro, quieta
C_FORA = pal("n9", "por") - .1                    # tela cheia: a sua porta por fora
GIRA1 = E("n9") + .25                             # na tela, a maçaneta começa a descer
C_FORA2 = GIRA1 - .15
C_MACA = GIRA1 + 1.35                             # a sua maçaneta, por dentro, descendo
SUSTO = C_MACA + 2.05                             # a porta abre de uma vez
PRETO = SUSTO + 1.15
CARTA = [PRETO + .35 + k * .3 for k in range(3)]
D = PRETO + FIM
YAW_PORTA = math.atan2(.6 - .6, 3.0) - .19
BERCO = (math.atan2(1.15, -1.08), -.50); MOB = (math.atan2(1.15, -1.08), -.14); PORTA_B = (math.pi, -.125)


# a cantoria: notas soltas, sem melodia conhecida (sorteio fixo), voz de boca fechada
_rg = np.random.default_rng(31); NOTAS = []; _t = CANTO0; _n = 0
while _t < PARA_CANTO + 1:
    du = float(_rg.choice([.42, .55, .7, .95])); _n = int(np.clip(_n + _rg.choice([-3, -2, -1, 1, 2, 3, 0]), -5, 7)); NOTAS.append((_t, _t + du, _n)); _t += du
    if _rg.random() < .25: _t += .3
def canto_env(t):
    if not (CANTO0 <= t < PARA_CANTO): return 0.
    for a, b, _ in NOTAS:
        if a <= t < b: return su((t - a) / .08) * (1 - su((t - b + .12) / .12)) * (.75 + .25 * math.sin(t * 7.3)) * su((t - CANTO0) / 1.2)
    return 0.


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


_A = {}
def movel(t):  # ângulo do móbile: gira sozinho do GIRA até a cantoria parar, e para de uma vez
    k = round(t * FPS * 2)
    if k not in _A:
        fim = min(t, PARA_CANTO); xs = np.linspace(GIRA, max(GIRA, fim), 60); vs = np.array([1.1 * su((x - GIRA) / 1.6) for x in xs]); _A[k] = float(((vs[1:] + vs[:-1]) * .5 * np.diff(xs)).sum()) if fim > GIRA else 0.
    return _A[k]


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=.6 + .006 * r(1, 1.3), cy=1.12 + .006 * r(2, 1.7), cz=-3.0, yaw=YAW_PORTA + .015 * r(3, 1.1), pitch=-.05 + .01 * r(4, 1.4), roll=.01 * r(5, .9), fov=1.12,
             modo=0, bYaw=BERCO[0], bPitch=BERCO[1], bFov=1.0, movel=movel(t), balanco=0, maca=0, abre=0, tela=0, estat=0, leds=0, botao=0, vira=0,
             rx=0, ry=-.1, rz=.3, rinc=-.35, mao=1, lua=.9 + .1 * math.sin(t * .5), ir=1, grao=.05, luzCor=1)
    # estado do mundo
    if t >= LIGA: q["tela"] = 1 if t > LIGA + .35 else (.3 + .7 * (int(t * 40) % 2))
    q["estat"] = max(cl(1 - (t - LIGA) / .45) * (t >= LIGA), .55 * cl(1 - abs(t - PARA_CANTO) / .12), .35 * cl(1 - abs(t - PAN0 - .2) / .15), .5 * cl(1 - abs(t - PAN0 - PAN_D + .1) / .1))
    if t >= PARA_CANTO: q["balanco"] = math.exp(-(t - PARA_CANTO) * 1.2) * 1.6
    elif t > GIRA: q["balanco"] = .5 * su((t - GIRA) / 1.5)
    if C_LEDS <= t < CANTO0: q["leds"] = (1 + 2.6 * abs(math.sin(t * 11.3) * math.sin(t * 4.1 + 1))) * su((t - C_LEDS - .2) / .15)   # acendem sem som
    e = canto_env(t)
    if e > 0: q["leds"] = 1 + 3.4 * e + .5 * abs(math.sin(t * 23))
    if APERTA <= t < SOLTA: q["botao"] = su((t - APERTA) / .1)
    elif SOLTA <= t < SOLTA + .2: q["botao"] = 1 - su((t - SOLTA) / .1)
    if t >= PAN0:   # o motor da câmera gira (com um tranco no fim) e depois o zoom chega na porta
        u = su((t - PAN0) / PAN_D); q.update(bYaw=mix(MOB[0], PORTA_B[0], u) + .012 * math.sin((t - PAN0) * 31) * (0 < t - PAN0 < PAN_D), bPitch=mix(MOB[1] - .05, PORTA_B[1], u), bFov=.8)
        if t > PAN0 + PAN_D: q["bYaw"] += .015 * math.exp(-(t - PAN0 - PAN_D) * 6) * math.sin((t - PAN0 - PAN_D) * 40)
    if t >= GIRA1: q["maca"] = .42 * su((t - GIRA1) / 1.25)
    if t >= C_MACA + .1: q["maca"] = .42 + .58 * su((t - C_MACA - .1) / 1.45)
    if t >= SUSTO:
        s = t - SUSTO; q["abre"] = 1.38 * su(s / .17) - (.13 * math.sin((s - .17) * 15) * math.exp(-(s - .17) * 5) if s > .17 else 0)
    # câmeras de cada plano
    c = shot(t)
    if c == "liga":       # gancho: o receptor na mão, a telinha acende
        u = su(t / C_BERCO); q.update(pitch=-.5 + .01 * r(4, 1.4), yaw=YAW_PORTA + .02 + .012 * r(3, 1.1), fov=mix(.95, .82, u), rx=.0, ry=-.005, rz=.24, rinc=-.08)
    elif c in ("berco", "vazio", "mobile", "gira", "canta", "ouve", "para", "pan", "pan2", "fora", "fora2"):
        q.update(modo=1, mao=0)
        if c == "berco": u = su((t - C_BERCO) / (C_QUARTO - C_BERCO)); q.update(bFov=mix(1.05, .85, u), bPitch=BERCO[1] + .03 * u)
        elif c == "vazio": u = su((t - C_VAZIO) / (C_VIRA - C_VAZIO)); q.update(bYaw=BERCO[0] + .06, bPitch=-.62, bFov=mix(.62, .54, u))
        elif c == "gira": u = su((t - C_GIRA) / (C_LEDS - C_GIRA)); q.update(bYaw=MOB[0], bPitch=-.2, bFov=mix(.66, .56, u))
        elif c == "fora2": u = su((t - C_FORA2) / (C_MACA - C_FORA2)); q.update(bYaw=math.atan2(.33, -4.28), bPitch=math.atan2(-.52, 4.28), bFov=mix(.26, .22, u))
        elif c == "mobile":
            u = su((t - C_MOBILE) / (C_GIRA - C_MOBILE)); q.update(bFov=mix(1.0, .9, u), bPitch=-.4)
        elif c == "canta": u = su((t - C_CANTA) / (C_ESCUTA - C_CANTA)); q.update(bYaw=MOB[0], bPitch=MOB[1], bFov=mix(.5, .42, u))
        elif c == "ouve": u = su((t - C_OUVE) / (C_PARA - C_OUVE)); q.update(bFov=mix(.95, .85, u), bPitch=-.36)
        elif c == "para": u = su((t - C_PARA) / (C_SILENCIO - C_PARA)); q.update(bYaw=MOB[0], bPitch=MOB[1] - .05, bFov=mix(.62, .56, u))
        elif c == "fora": u = su((t - C_FORA) / .9); q.update(bFov=mix(.8, .5, u), bPitch=PORTA_B[1] + .005, bYaw=PORTA_B[0] - .045 * u)
        if c in ("pan", "pan2") and t < PAN0: q.update(bYaw=MOB[0], bPitch=MOB[1] - .05, bFov=.8)
    elif c == "quarto":   # os seus olhos: a porta lá na frente, o receptor aceso embaixo
        u = su((t - C_QUARTO) / (C_VIRA - C_QUARTO)); q.update(fov=mix(1.2, 1.1, u), pitch=-.12 + .01 * r(4, 1.4), rx=.05, ry=-.105, rz=.36, rinc=-.55)
    elif c == "fita":     # a fita, mais de perto, um pouco de lado
        u = su((t - C_FITA) / (LE[1] - C_FITA)); q.update(pitch=-.42 + .005 * r(4, 1.4), yaw=YAW_PORTA + .005 * r(3, 1.1), fov=mix(.74, .68, u), rx=.0, ry=.006, rz=.17, vira=math.pi - .07, rinc=-.03, roll=.03)
    elif c == "vira":     # você vira o aparelho na mão: a fita crepe
        u = su((t - VIRA0) / .8); q.update(pitch=-.42 + .006 * r(4, 1.4), yaw=YAW_PORTA + .006 * r(3, 1.1), fov=mix(.9, .74, su((t - C_VIRA) / (LE[1] - C_VIRA))), rx=.0, ry=.0, rz=mix(.22, .155, u), vira=math.pi * u, rinc=-.05)
    elif c == "leds":     # os LEDs, de perto: acendem sem som
        u = su((t - C_LEDS) / (CANTO0 - C_LEDS)); q.update(pitch=-.45, fov=mix(.62, .55, u), rx=-.004, ry=.024, rz=.17, rinc=-.12, yaw=YAW_PORTA + .004 * r(3, 1.1))
    elif c == "escuta":   # você, no escuro, escutando; a porta fechada lá atrás
        u = su((t - C_ESCUTA) / (C_BOTAO - C_ESCUTA)); q.update(fov=mix(1.0, .92, u), pitch=-.15 + .01 * r(4, 1.4), rx=.02, ry=-.075, rz=.3, rinc=-.4)
    elif c == "botao":    # o polegar aperta FALAR
        u = su((t - C_BOTAO) / (C_PARA - C_BOTAO)); q.update(pitch=-.45 + .006 * r(4, 1.4), fov=mix(.82, .7, u), rx=.004, ry=-.005, rz=.2, rinc=-.1, yaw=YAW_PORTA + .006 * r(3, 1.1))
    elif c == "silencio": # o receptor quieto (só a telinha)
        u = su((t - C_SILENCIO) / (C_PAN - C_SILENCIO)); q.update(pitch=-.46, fov=mix(.8, .74, u), rx=.0, ry=0, rz=.22, rinc=-.08)
    elif c == "panmao":   # a telinha na mão mostra a imagem girando
        q.update(pitch=-.46 + .006 * r(4, 1.4), fov=.66, rx=.0, ry=.012, rz=.2, rinc=-.08, yaw=YAW_PORTA + .006 * r(3, 1.1))
    elif c == "porta":    # a sua porta, por dentro (o luar faz a cruz da janela nela)
        u = su((t - C_PORTA) / (C_FORA - C_PORTA)); q.update(fov=mix(.78, .62, u), pitch=-.10 + .006 * r(4, 1.4), rx=.07, ry=-.2, rz=.35, rinc=-.6)
    elif c == "maca":     # a maçaneta, de perto, descendo
        q.update(mao=0, yaw=math.atan2(-.28, 3.0) + .004 * r(3, 1.1), pitch=math.atan2(-.14, 3.0) + .004 * r(4, 1.4), fov=.30)
        if t >= SUSTO:
            s = t - SUSTO; u = su(s / .22); q.update(fov=mix(.30, 1.05, u), yaw=mix(q["yaw"], YAW_PORTA + .05, u), pitch=mix(q["pitch"], -.02, u)); q["yaw"] += .05 * math.sin(s * 47) * math.exp(-s * 3); q["roll"] += .05 * math.sin(s * 39) * math.exp(-s * 3)
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov modo bYaw bPitch bFov movel balanco maca abre tela estat leds botao vira rx ry rz rinc mao lua ir grao luzCor".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"sozinha.", "nenhuma.", "girar.", "canta.", "aí?", "para.", "fora.", "porta"}


def tela(im, t, q):  # o que a babá desenha por cima da imagem (relógio, câmera, nível do som)
    d = ImageDraw.Draw(im, "RGBA"); f = fn(46, "Poppins-Bold.ttf"); c = (200, 255, 205, 215); s = 8 + int(t)
    d.text((70, 92), "CAM 1", font=f, fill=c); d.text((1010, 92), f"03:17:{s:02d}", font=f, fill=c, anchor="ra")
    for k in range(4): d.rectangle([70 + k * 22, 200 - k * 14 - 14, 84 + k * 22, 200], fill=c if k < 3 or int(t * 3) % 2 else (200, 255, 205, 60))
    lv = q["leds"]
    for k in range(5):
        on = lv > k + .5; col = [(90, 255, 110), (90, 255, 110), (255, 220, 60), (255, 140, 40), (255, 50, 40)][k]
        d.rounded_rectangle([780 + k * 46, 160, 814 + k * 46, 200], 6, fill=col + (235,) if on else (60, 80, 60, 120))
    for x, y, sx, sy in ((40, 40, 1, 1), (1040, 40, -1, 1), (40, 1880, 1, -1), (1040, 1880, -1, -1)):
        d.line([x, y, x + 90 * sx, y], fill=c, width=6); d.line([x, y, x, y + 90 * sy], fill=c, width=6)
    if q["bYaw"] != BERCO[0] and PAN0 <= t < PAN0 + PAN_D + .3: (d.polygon([(430, 1340), (462, 1318), (462, 1362)], fill=(255, 255, 255, 200)), d.polygon([(470, 1340), (502, 1318), (502, 1362)], fill=(255, 255, 255, 200)), d.text((530, 1340), "MOTOR", font=fn(44, "Poppins-Bold.ttf"), fill=(255, 255, 255, 200), anchor="lm"))


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("ELE SAIU", 860, 150, "#f3efe2"), ("DO QUARTO", 1030, 132, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    if LE[0] <= t < LE[1]: return   # quem fala aqui é a fita
    for id_, _, _, _ in F:
        x = X[id_]
        if not (x["t"] - .02 <= t < x["t"] + x["d"] + .25): continue
        bl = []; b = []
        for k, (w, _) in enumerate(x["w"]):
            b.append(k)
            if len(b) >= 4 or sum(len(x["w"][j][0]) + 1 for j in b) >= 17 or w[-1] in ".,!?:": bl.append(b); b = []
        if b: bl.append(b)
        k = max([i for i, q in enumerate(bl) if t - x["t"] >= x["w"][q[0]][1] - .04] or [0]); ws = [x["w"][j][0] for j in bl[k]]; tx = " ".join(ws).upper(); tx = tx if tx.endswith("...") else tx.rstrip(".,:")
        z = 92
        while fn(z).getlength(tx) > 960: z -= 3
        d.text((540, 1600), tx, font=fn(z), fill="#ff4a3d" if any(w.lower() in FORTE for w in ws) else "#f6f1e2", stroke_width=11, stroke_fill="#0a0a0c", anchor="mm"); return


CENAS = [("liga", 0), ("berco", C_BERCO), ("quarto", C_QUARTO), ("vazio", C_VAZIO), ("vira", C_VIRA), ("fita", C_FITA), ("mobile", C_MOBILE), ("gira", C_GIRA), ("leds", C_LEDS), ("canta", C_CANTA), ("escuta", C_ESCUTA), ("botao", C_BOTAO), ("ouve", C_OUVE), ("para", C_PARA),
         ("silencio", C_SILENCIO), ("pan", C_PAN), ("panmao", C_PANMAO), ("pan2", C_PAN2), ("porta", C_PORTA), ("fora", C_FORA), ("fora2", C_FORA2), ("maca", C_MACA), ("final", PRETO)]
_M = []


def motor():  # compila uma vez por execução
    if not _M:
        m = Path(tempfile.mkdtemp()); subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-Wno-unused-result", str(P / "cena.c"), "-lm", "-o", str(m / "cena")], check=True); subprocess.run([sys.executable, str(P / "texturas.py"), str(m / "tx")], check=True); _M.append(m)
    return _M[0]


def quadros(ts):
    m = motor(); tmp = Path(tempfile.mkdtemp())
    ps = [par(t) for t in ts]; ent = tmp / "in"; ent.write_text("\n".join(" ".join(f"{q[k]:.5f}" for k in K) for q in ps if not q["_preto"]) + "\n")
    pr = subprocess.Popen([str(m / "cena"), str(W), str(H), str(m / "tx")], stdin=open(ent), stdout=subprocess.PIPE)
    for t, q in zip(ts, ps):
        im = Image.new("RGB", (1080, 1920), "#050506") if q["_preto"] else Image.frombytes("RGB", (W, H), pr.stdout.read(W * H * 3)).resize((1080, 1920), Image.NEAREST)
        if not q["_preto"] and q["modo"] > .5: tela(im, t, q)
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(17); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); rc = np.zeros(N)   # rc: o que sai do alto-falante do receptor
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def cantar():   # boca fechada, notas soltas com deslize entre elas; harmônicos puxados para o "mmm"
        a0 = CANTO0; n = int((PARA_CANTO - a0) * SR); ts = np.arange(n) / SR + a0; fq = np.full(n, np.nan); am = np.zeros(n)
        for a, b, st in NOTAS:
            i0, i1 = int((a - a0) * SR), min(n, int((b - a0) * SR))
            if i0 >= n: break
            fq[i0:i1] = 208 * 2 ** (st / 12); am[i0:i1] = 1
        fq = np.nan_to_num(np.interp(np.arange(n), np.nonzero(~np.isnan(fq))[0], fq[~np.isnan(fq)])); k = np.ones(2600) / 2600; fq = np.convolve(fq, k, "same"); fq[:1300] = fq[1300]; fq[-1300:] = fq[-1301]
        am = np.convolve(am, np.ones(3000) / 3000, "same") * np.minimum(1, (ts - a0) / 1.2); fq *= 1 + .006 * np.sin(2 * np.pi * 5.2 * ts) + .004 * np.sin(2 * np.pi * .7 * ts)
        fa = np.cumsum(2 * np.pi * fq / SR); s = sum(np.sin(k_ * fa + k_) * (np.exp(-((k_ * 208 - 290) / 160) ** 2) + .25 * np.exp(-((k_ * 208 - 2500) / 500) ** 2) + .06) / k_ ** .3 for k_ in range(1, 14))
        s = nor(s) * am + .05 * nor(rui(n / SR, 300, 3000)) * am
        return nor(s)
    def alto(x):   # passa pelo alto-falante pequeno da babá: faixa estreita, um pouco estourado
        f = np.fft.rfft(x); q_ = np.fft.rfftfreq(len(x), 1 / SR); f = f / (1 + (380 / np.maximum(q_, 1)) ** 4) / (1 + (q_ / 3400) ** 4); y = np.fft.irfft(f, len(x)); return np.tanh(nor(y) * 2.2) / np.tanh(2.2)
    def whir(d):   # o motor da câmera girando
        x = T_(d); f = 1150 + 90 * np.sin(2 * np.pi * 2.3 * x) + 40 * r.standard_normal(len(x)).cumsum() / np.sqrt(len(x)); fa = np.cumsum(2 * np.pi * f / SR)
        return bordas(nor(np.sign(np.sin(fa)) * .35 + np.sin(2 * fa) * .5 + .4 * nor(rui(d, 1500, 5000))) * (.7 + .3 * np.sin(2 * np.pi * 31 * x)), .04, .05)
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    # o chiado da babá, desde que a tela acende
    ch = nor(rui(D, 1200, 7000)) * .5 + nor(rui(D, 200, 900)) * .3; ch[:int(LIGA * SR)] = 0; poe(rc, ch, 0, .10)
    poe(fx, clique(1800), LIGA - .03, .45); poe(rc, nor(rui(.45, 800, 8000)) * np.linspace(1, 0, int(.45 * SR)), LIGA, .9)
    poe(mu, e("drone", PAN0, 39), 0, .08); poe(mu, e("drone", PRETO - PAN0 + .2, 43), PAN0, .11); poe(mu, e("sopro", PRETO), 0, .04)
    for a in (C_BERCO, C_VAZIO, C_MOBILE, C_GIRA, C_CANTA, C_OUVE, C_PARA, C_PAN, C_PAN2, C_FORA, C_FORA2): poe(rc, nor(rui(.07, 2000, 9000)), a - .01, .35)   # troca para a imagem da câmera
    poe(fx, nor(rui(.5, 600, 3500)) * np.hanning(int(.5 * SR)), VIRA0, .25)   # o plástico na mão
    xs = np.arange(GIRA + .5, PARA_CANTO, .52)
    for x in xs: poe(rc, clique(900), x, .18 * cl((x - GIRA) / 1.5))   # o mecanismo do móbile, pelo alto-falante
    poe(rc, cantar(), CANTO0, .42)
    poe(fx, clique(2600), APERTA, .7); poe(fx, clique(2100), SOLTA, .5); poe(rc, nor(rui(SOLTA - APERTA, 300, 5000)) * .5, APERTA, .12)   # o microfone aberto
    poe(rc, clique(700), PARA_CANTO, .5)
    poe(rc, whir(PAN_D), PAN0, .45); poe(rc, clique(500), PAN0 + PAN_D, .6)
    poe(fx, e("ranger", 1.1) * .5, GIRA1 + .1, .05)   # a maçaneta lá fora, pelo alto-falante (quase nada)
    poe(fx, e("ranger", 1.5), C_MACA + .12, .09); poe(fx, clique(1300), C_MACA + 1.5, .6)   # a sua maçaneta, de verdade, e o trinco soltando
    poe(fx, e("respira", 1.4), C_MACA + .4, .14)
    rc = alto(rc)
    pa_ = np.ones(N); i0, i1 = int((C_MACA - .05) * SR), int(SUSTO * SR); pa_[i0:i1] = .12; pa_ = np.convolve(pa_, np.ones(1323) / 1323, "same"); mu *= pa_; rc *= pa_   # silêncio antes do susto
    poe(fx, e("baque", 44), SUSTO, 1.5); poe(fx, e("estalo"), SUSTO + .02, 1.0); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .03, 1.35); poe(fx, e("baque", 36), SUSTO + .2, .6)
    poe(mu, e("drone", FIM + .2, 34), PRETO, .05); poe(fx, e("pulso"), PRETO + .5, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .35 * env) * .8 + (mu + rc * .5) * (1 - .4 * env)) * 1.25) * .92; m = m[:int(D * SR)]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; q0 = par(C_CANTA + 1.0); q0.update(modo=1, mao=0, bYaw=MOB[0], bPitch=MOB[1] - .1, bFov=.62, grao=.03, estat=0, leds=4.2, balanco=.6, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([C_CANTA + 1.0])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("QUEM CANTA", 1450, 126, "#fff8e6"), ("NO QUARTO", 1600, 126, "#fff8e6"), ("VAZIO?", 1765, 150, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
    im.save(arq, quality=92)


if __name__ == "__main__":
    print("duração", round(D, 2), {n: round(a, 2) for n, a in CENAS})
    if sys.argv[1] == "thumb": thumb(sys.argv[2])
    elif sys.argv[1] == "folha":
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 48; ts = [float(x) for x in sys.argv[4:]] or [D * (i + .5) / n for i in range(n)]; c = min(12, len(ts)); S_ = Image.new("RGB", (c * 180, -(-len(ts) // c) * 320))
        for i, im in enumerate(quadros(ts)): S_.paste(im.resize((180, 320), Image.LANCZOS), (i % c * 180, i // c * 320))
        S_.save(sys.argv[2], quality=90)
    elif sys.argv[1] == "quadro":   # um quadro em tamanho cheio: quadro saida.jpg t
        next(quadros([float(sys.argv[3])])).save(sys.argv[2], quality=90)
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:  # video saida.mp4 [pasta das cenas]
        sys.path.insert(0, str(R)); from cenas import render
        render(globals(), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else Path(sys.argv[2]).with_suffix("").as_posix() + "_cenas")
