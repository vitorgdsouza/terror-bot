"""A CASA DE PRAIA ALUGADA (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda, luz e o som.
Sem aviso escrito: a regra chega num áudio do dono da casa no celular: "de noite, fecha a cortina do vidro da varanda, tá?".
Você dorme no sofá antes de fechar. Às 2h o vidro escuro vira espelho da sala. No reflexo, a porta do quarto está aberta; você olha
para trás e ela está fechada. No reflexo, alguém em pé atrás do sofá; você vira e não há ninguém. O abajur pisca, volta, e no reflexo
ela está curvada por cima do encosto, a cabeça colada no seu ombro. A cortina corre sozinha e fecha o vidro.
A figura só existe no reflexo (cabelo molhado na frente do rosto, as mãos escondidas atrás do encosto). Um único susto."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(d1=.3, n1=.3, n2=.25, n3=.35, n4=.3, n5=.35, n6=.3, n7=.32, n8=.32, n9=.3, n10=.4, n12=1.45); RIT = 1.07; FIM = 1.8
FONTES = [P / "cena.c", P / "texturas.py"]
DONO = "aresample=44100,asetrate=46300,aresample=44100,atempo=0.9525,highpass=f=380,lowpass=f=3300,acompressor=threshold=0.08:ratio=6:attack=5:release=60,volume=1.6"


def ler(arq, filtro=None):
    af = f"atempo={RIT}" + ("," + filtro if filtro else "")
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", af, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); n = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > n * .08)[0]; i, f = max(0, v[0] - 1300), min(len(a), v[-1] + 4000); a = a[i:f].copy()
    a[:500] *= np.linspace(0, 1, 500); a[-1500:] *= np.linspace(1, 0, 1500); m = len(a) // 1102; fr = np.sqrt((a[:m * 1102].reshape(m, 1102) ** 2).mean(1)); a *= .15 / np.percentile(fr[fr > fr.max() * .12], 75); return np.tanh(a * 1.1) / 1.1, i / SR


def aperta(a, ws, maxp=.32):
    """Encurta pausas longas dentro de uma fala. Devolve o áudio e os tempos das palavras corrigidos."""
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
    if arq.exists(): a, corte = ler(arq, DONO if id_ == "d1" else None); d = len(a) / SR
    else: a = None; corte = 0; d = len(ws) / 2.4 + .3
    p = TJ.get(id_, {}).get("palavras", [])
    w = [max(0, x["i"] / RIT - corte) for x in p] if len(p) == len(ws) else list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .95)
    if a is not None and len(p) == len(ws):
        fim = int((p[-1]["f"] / RIT - corte + .45) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((id_, t, a)); t += d
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
C_AUDIO = pal("d1", "fecha") - .12                # perto: a onda do áudio tocando
C_SALA = S("n1") - .15                            # a sala inteira, da entrada: o vidro, a cortina recolhida
C_CORT = S("n2") - .1                             # a cortina recolhida no canto, a cordinha
C_ACORDA = S("n3") - .2                           # deitado no sofá: você acorda (pálpebra)
C_VIDRO = S("n4") - .1                            # sentado: o vidro escuro devolve a sala
C_REFL = S("n5") - .1                             # no reflexo, a porta do quarto aberta
C_OLHA = S("n6") - .05                            # você vira para trás
C_FECH = S("n7") - .15                            # a porta de verdade: fechada
C_VOLTA = S("n8") - .1                            # de volta ao vidro
APARECE = E("n8") - .1                            # no reflexo: alguém atrás do sofá
C_FIG = S("n9") - .1                              # perto: ela em pé atrás do sofá
C_VIRA = S("n10") - .05                           # você vira
C_NING = E("n10") + .2                           # ninguém atrás do sofá (silêncio)
C_DENOVO = S("n12") - .1                          # você volta para o vidro, devagar
APAGA = E("n12") + .45                            # o abajur apaga
SUSTO = APAGA + .85                               # volta: ela no seu ombro, no reflexo
CORRE = SUSTO + .55                               # a cortina corre sozinha
C_FINAL = CORRE + .75                             # a cortina fechada, balançando
PRETO = C_FINAL + 1.05
CARTA = [PRETO + .35 + k * .3 for k in range(3)]
D = PRETO + FIM
CEL = (.12, .452, .98); EU = (-.15, -.4); OLHO = (EU[0], 1.22, EU[1] + .07)


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):   # yaw e pitch de c para o alvo
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def espelho(p):   # onde um ponto da sala aparece no vidro (z=3.4)
    return (p[0], p[1], 2 * 3.4 - p[2])


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.1, cort=0, onda=0, portaR=0, porta=0, fvis=0, fpos=0, prog=0, cel=0, lamp=1, refl=1, eu=1, ex=EU[0], ez=EU[1], eyaw=0, grao=.05)
    if t < C_ACORDA + .4: q["cel"] = .9; q["prog"] = cl((t - S("d1") + .1) / (X["d1"]["d"] + .1))
    if t >= C_REFL: q["portaR"] = mix(.45, .6, su((t - C_REFL) / 3))
    if t >= APARECE: q["fvis"] = 1
    if t >= C_DENOVO: q["fpos"] = 1; q["fvis"] = 0
    if t >= SUSTO - .02: q["fvis"] = 1
    if C_NING + .5 <= t < C_NING + .62: q["lamp"] = .25   # o abajur engasga
    if APAGA <= t < SUSTO: q["lamp"] = .06 if t > APAGA + .09 else .5
    if SUSTO <= t < SUSTO + .12: q["lamp"] = 1.6 if int(t * 40) % 2 else .5
    elif SUSTO + .12 <= t < PRETO: q["lamp"] = 1.2
    if t >= CORRE: u = (t - CORRE) / .5; q["cort"] = su(u) if u < 1 else 1; q["onda"] = math.exp(-max(0, t - CORRE - .5) * 1.6) * (1 if u > .3 else u / .3)
    c = shot(t)
    def P_(cam, alvo, fov, eu=None):
        y, p = olha(cam, alvo); q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=y + .01 * r(3, 1.1), pitch=p + .01 * r(4, 1.3), fov=fov)
        if eu == 2: q.update(eu=2, ex=cam[0], ez=cam[2] - .05, eyaw=y)
    def gira(cam, a, b, u, fov):   # vira a cabeça de um alvo para outro
        y0, p0 = olha(cam, a); y1, p1 = olha(cam, b)
        if y1 - y0 > math.pi: y1 -= 2 * math.pi
        if y0 - y1 > math.pi: y1 += 2 * math.pi
        q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=mix(y0, y1, u) + .01 * r(3, 1.1), pitch=mix(p0, p1, u), fov=fov)
    VIDRO = (EU[0] + .1, 1.05, 3.4); ATRAS = (.45, 1.0, -1.6); PORTA = (-1.3, 1.05, -3.0)
    if c == "gancho":     # o celular na mesinha tocando o áudio; o vidro escuro atrás
        u = su(t / C_SALA); P_((mix(.11, .12, u), mix(.86, .8, u), mix(.66, .7, u)), (.12, .45, mix(.99, .975, u)), mix(.74, .68, u), eu=2)
    elif c == "audio":    # perto da tela: a onda do áudio andando
        u = su((t - C_AUDIO) / (C_SALA - C_AUDIO)); P_((mix(.125, .13, u), mix(.7, .66, u), mix(.86, .88, u)), (.12, .45, mix(1.0, .99, u)), mix(.6, .54, u), eu=2)
    elif c == "sala":     # da entrada: a sala, o sofá, o abajur, o vidro e a cortina recolhida
        u = su((t - C_SALA) / (C_CORT - C_SALA)); P_((mix(-1.9, -1.55, u), 1.62, mix(-2.55, -2.15, u)), (.5, 1.0, 3.4), mix(1.12, 1.04, u), eu=2)
    elif c == "cort":     # a cortina recolhida no canto, a cordinha parada
        u = su((t - C_CORT) / (C_ACORDA - C_CORT)); P_((mix(-.25, -.05, u), 1.5, mix(1.1, 1.35, u)), (mix(1.35, 1.55, u), mix(1.3, 1.2, u), 3.3), mix(.95, .88, u), eu=2)
    elif c == "acorda":   # deitado no sofá, de lado; você se senta
        u = su((t - C_ACORDA) / (C_VIDRO - C_ACORDA)); cam = (mix(-.75, OLHO[0], u), mix(.72, OLHO[1], u), mix(-.28, OLHO[2], u)); P_(cam, (mix(.3, VIDRO[0], u), mix(.9, VIDRO[1], u), 3.4), 1.05); q["roll"] += mix(1.25, 0, su(u * 1.15))
    elif c == "vidro":    # o vidro escuro: a sala de volta, você sentado nela
        u = su((t - C_VIDRO) / (C_REFL - C_VIDRO)); P_(OLHO, (EU[0] + .1, mix(1.1, 1.0, u), 3.4), mix(1.08, .95, u))
    elif c == "refl":     # perto, no reflexo: a porta do quarto aberta
        u = su((t - C_REFL) / (C_OLHA - C_REFL)); P_(OLHO, espelho((mix(-1.05, -1.25, u), 1.05, -3.0)), mix(.55, .42, u))
    elif c == "olha":     # você vira para trás
        u = su((t - C_OLHA) / .5); gira(OLHO, espelho(PORTA), PORTA, u, mix(.6, .85, su(u)))
    elif c == "fech":     # a porta de verdade: fechada
        u = su((t - C_FECH) / (C_VOLTA - C_FECH)); P_(OLHO, (-1.3, 1.05, -3.0), mix(.82, .7, u))
    elif c == "volta":    # de volta ao vidro
        u = su((t - C_VOLTA) / .55); gira(OLHO, PORTA, espelho((-.45, 1.25, -1.4)), u, mix(.75, .85, u))
    elif c == "fig":      # perto: alguém em pé atrás do sofá, no reflexo
        u = su((t - C_FIG) / (C_VIRA - C_FIG)); P_(OLHO, espelho((-.5, mix(1.35, 1.45, u), -1.4)), mix(.55, .42, u))
    elif c == "vira":     # você vira: atrás do sofá
        u = su((t - C_VIRA) / .42); gira(OLHO, espelho(ATRAS), ATRAS, u, 1.1)
    elif c == "ning":     # ninguém; o abajur engasga
        u = su((t - C_NING) / (C_DENOVO - C_NING)); P_(OLHO, (mix(.45, .25, u), mix(1.0, .95, u), -1.6), mix(1.1, 1.0, u))
    elif c == "denovo":   # devagar, de volta para o vidro; o abajur apaga
        u = su((t - C_DENOVO) / (APAGA - C_DENOVO)); gira(OLHO, ATRAS, (EU[0] + .05, 1.1, 3.4), u, mix(.95, .9, u))
        if t > APAGA: P_(OLHO, (EU[0] + .05, 1.1, 3.4), mix(.9, .8, su((t - APAGA) / .85)))
    elif c == "susto":    # a luz volta: no reflexo, ela curvada por cima do encosto, a cabeça no seu ombro
        s = t - SUSTO; P_(OLHO, espelho((-.3, 1.2, -.48)), mix(.36, .32, su(s / .5))); q["roll"] += .07 * math.sin(s * 47) * math.exp(-s * 3); q["yaw"] += .04 * math.sin(s * 39) * math.exp(-s * 3)
    elif c == "final":    # a cortina fechada, ainda balançando
        s = t - C_FINAL; P_((OLHO[0], OLHO[1], OLHO[2]), (EU[0] + .1, 1.15, 3.2), mix(.62, .68, su(s)))
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov cort onda portaR porta fvis fpos prog cel lamp refl eu ex ez eyaw grao".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"cortina", "varanda,", "espelho.", "aberta.", "fechada.", "alguém", "sofá.", "vidro"}


def palpebra(im, t):   # acordando: as pálpebras abrem e piscam
    u = (t - C_ACORDA) / 1.1
    if u >= 1: return im
    ab = su(u * 1.6) * (1 - .8 * math.exp(-((u - .55) / .07) ** 2)); h = int(960 * (1 - ab)) + 2
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 1080, h], fill="#030304"); d.rectangle([0, 1920 - h, 1080, 1920], fill="#030304"); return im


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("VOCÊ ABRIRIA", 860, 104, "#f3efe2"), ("A CORTINA?", 1020, 132, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    if t >= APAGA: return   # silêncio antes do susto, e o susto limpo
    if t < C_SALA:   # gancho: o aviso do áudio, já no 1º quadro
        for tx, y, z, c in (("ÁUDIO DO DONO", 92, 64, "#f6f1e2"), ("DA CASA DE PRAIA", 168, 64, "#f6f1e2")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=10, stroke_fill="#0a0a0c", anchor="mm")
    for id_, _, _, _ in F:
        x = X[id_]
        if not (x["t"] - .02 <= t < x["t"] + x["d"] + .25): continue
        bl = []; b = []
        for k, (w, _) in enumerate(x["w"]):
            b.append(k)
            if len(b) >= 4 or sum(len(x["w"][j][0]) + 1 for j in b) >= 17 or w[-1] in ".,!?:": bl.append(b); b = []
        if b: bl.append(b)
        k = max([i for i, q in enumerate(bl) if t - x["t"] >= x["w"][q[0]][1] - .04] or [0]); ws = [x["w"][j][0] for j in bl[k]]; tx = " ".join(ws).upper(); tx = tx if tx.endswith("...") else tx.rstrip(".,:")
        if id_ == "d1": tx = "“" + tx.rstrip("?") + ("?”" if ws[-1].endswith("?") else "”")
        z = 92
        while fn(z).getlength(tx) > 960: z -= 3
        cor = "#8ff0b4" if id_ == "d1" else ("#ff4a3d" if any(w.lower() in FORTE for w in ws) else "#f6f1e2")
        d.text((540, 1600), tx, font=fn(z), fill=cor, stroke_width=11, stroke_fill="#0a0a0c", anchor="mm"); return


CENAS = [("gancho", 0), ("audio", C_AUDIO), ("sala", C_SALA), ("cort", C_CORT), ("acorda", C_ACORDA), ("vidro", C_VIDRO), ("refl", C_REFL), ("olha", C_OLHA), ("fech", C_FECH), ("volta", C_VOLTA),
         ("fig", C_FIG), ("vira", C_VIRA), ("ning", C_NING), ("denovo", C_DENOVO), ("susto", SUSTO), ("final", C_FINAL), ("preto", PRETO)]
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
        if not q["_preto"] and C_ACORDA <= t < C_VIDRO: im = palpebra(im, t)
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(31); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); amb = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def mar(d):   # as ondas do mar lá fora, atrás do vidro (abafadas)
        x = T_(d); env = sum(np.maximum(0, np.sin(2 * np.pi * (x - o) / 7.3)) ** 3 * a for o, a in ((0, 1), (2.9, .7), (5.1, .5))); return bordas(nor(rui(d, 60, 700) * (.25 + env)), 1, 1)
    def vento(d): x = T_(d); return bordas(nor(rui(d, 500, 1400) * (.5 + .5 * np.sin(2 * np.pi * .11 * x) ** 2) + .15 * np.sin(2 * np.pi * (620 + 40 * np.sin(x * .7)) * x) * (np.sin(2 * np.pi * .07 * x) > .6)), 1, 1)
    def geladeira(d): x = T_(d); return bordas(nor(np.sin(2 * np.pi * 50 * x) + .4 * np.sin(2 * np.pi * 100 * x) + .3 * nor(rui(d, 80, 300))), .3, .3)
    def argolas(d):   # as argolas da cortina correndo no trilho, e o pano
        x = T_(d); s = nor(rui(d, 400, 4000)) * np.minimum(1, x / .05) * np.exp(-np.maximum(0, x - d * .7) * 12)
        for a in np.cumsum(r.uniform(.018, .04, 40)):
            if a < d * .9: s += np.where(x > a, np.sin(2 * np.pi * (2600 + 900 * r.random()) * (x - a)) * np.exp(-(x - a) * 90), 0) * .9
        return nor(s)
    def bip(): x = T_(.14); return nor(np.sin(2 * np.pi * 1320 * x) * np.exp(-x * 30))
    def zumbido(d): x = T_(d); return bordas(nor(np.sin(2 * np.pi * 120 * x) + .5 * np.sin(2 * np.pi * 240 * x) + .4 * nor(rui(d, 2000, 6000))), .01, .02)
    for id_, tt, a in voz:
        if a is not None: poe(vz, a * (.9 if id_ == "d1" else 1), tt)
    poe(amb, mar(D), 0, .12); poe(amb, vento(D), 0, .035); poe(amb, geladeira(D), 0, .025)
    poe(fx, bip(), S("d1") - .2, .25); poe(fx, clique(1800), E("d1") + .05, .25)        # o áudio começa e termina
    poe(mu, e("drone", C_REFL - C_ACORDA + .3, 46), C_ACORDA, .04); poe(mu, e("drone", APAGA - C_REFL + .2, 41), C_REFL, .08)
    poe(fx, e("sopro", 1.2), C_OLHA, .25); poe(fx, e("sopro", .9), C_VOLTA, .2); poe(fx, e("sopro", .9), C_VIRA, .3)
    poe(fx, e("pulso"), APARECE + .05, .5); poe(fx, e("agudo", 1.6) * .5, APARECE, .05)
    poe(fx, zumbido(.12), C_NING + .5, .3)
    poe(fx, clique(700), APAGA, .6); poe(fx, zumbido(.09), APAGA, .3)
    cala = np.ones(N); i0, i1 = int((APAGA + .1) * SR), int((SUSTO - .02) * SR); cala[i0:i1] = .05; cala = np.convolve(cala, np.ones(661) / 661, "same"); mu *= cala; amb *= np.maximum(cala, .5)
    poe(fx, clique(700), SUSTO - .02, .6); poe(fx, e("baque", 44), SUSTO, 1.2); poe(fx, e("agudo", .6), SUSTO - .02, .5); poe(fx, e("grito", .5) * .6, SUSTO + .02, .55)
    poe(fx, argolas(.6), CORRE, 1.0); poe(fx, e("baque", 80) * .5, CORRE + .5, .35)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .5, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for _, tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + (fx + amb) * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = C_FIG + 1.2; q0 = par(tq); q0.update(grao=.02, _preto=False, fov=.62)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("QUEM ESTAVA", 1450, 128, "#fff8e6"), ("NO VIDRO", 1600, 140, "#fff8e6"), ("DA VARANDA?", 1765, 128, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
    im.save(arq, quality=92)


if __name__ == "__main__":
    print("duração", round(D, 2), {n: round(a, 2) for n, a in CENAS})
    if sys.argv[1] == "meio": print(" ".join(f"{(a + ([b for _, b in CENAS[i + 1:]] or [D])[0]) / 2:.2f}" for i, (_, a) in enumerate(CENAS)))
    elif sys.argv[1] == "thumb": thumb(sys.argv[2])
    elif sys.argv[1] == "folha":
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 48; ts = [float(x) for x in sys.argv[4:]] or [D * (i + .5) / n for i in range(n)]; c = min(12, len(ts)); S_ = Image.new("RGB", (c * 180, -(-len(ts) // c) * 320))
        for i, im in enumerate(quadros(ts)): S_.paste(im.resize((180, 320), Image.LANCZOS), (i % c * 180, i // c * 320))
        S_.save(sys.argv[2], quality=90)
    elif sys.argv[1] == "quadro":
        next(quadros([float(sys.argv[3])])).save(sys.argv[2], quality=90)
    elif sys.argv[1] == "som": som(sys.argv[2])
    else:
        sys.path.insert(0, str(R)); from cenas import render
        render(globals(), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else Path(sys.argv[2]).with_suffix("").as_posix() + "_cenas")
