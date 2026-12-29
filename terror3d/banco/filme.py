"""O BANCO DE TRÁS (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda e som.
Regra escrita (o aviso no para-sol): "se o cinto de trás fizer clique: não olhe no retrovisor, não pare o carro, ele desce sozinho".
O final quebra a última linha: ele desce... do banco de trás para o banco do seu lado. A criatura nunca aparece."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.3, n2=.55, n3=1.25, n4=.75, n5=2.1, n6=1.0, n7=.9, n8=1.1); RIT = 1.03; FIM = 2.0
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
    if a is not None and len(p) == len(ws):   # a gravação às vezes traz um rabo de ruído depois da última palavra: corta
        fim = int((p[-1]["f"] / RIT - corte + .45) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# direções a partir dos olhos do motorista (-.37, 1.13, -.12)
OLHO = (-.37, 1.13, -.12)
def mira(x, y, z): dx, dy, dz = x - OLHO[0], y - OLHO[1], z - OLHO[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))
CEL = mira(-.19, 1.035, .655); ESP = mira(0, 1.315, .40); DISP = mira(.10, .855, .626); VIS = (0., .34); FRENTE = (0., -.06)
# marcos
PORTA1 = .30                                   # a porta de trás bate (ninguém entrou)
RECUA = S("n1") + X["n1"]["d"] * .55           # sai do celular para o para-brisa
PARTE = E("n1") - .2                           # o carro sai
OLHA_ESP = S("n2") - .15                       # olha no retrovisor: banco vazio
CLIQUE = E("n2") + .45                         # o cinto de trás faz clique sozinho
VISEIRA = S("n4") - .35                        # baixa o para-sol: o aviso
LE = (E("n4") + .1, E("n4") + 2.3)             # tempo de ler o aviso (sem legenda)
CORTE1 = (S("n5") + X["n5"]["d"] * .5, S("n5") + X["n5"]["d"] * .5 + 1.1)   # o terço balançando
CORTE2 = (E("n5") + .55, E("n5") + 1.55)       # a luz vermelha continua acesa
FINAL = S("n6") + X["n6"]["d"] * .25           # o celular: corrida finalizada
PARA = S("n6") + X["n6"]["d"] * .62            # você para o carro
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().startswith(w))
ABRE = S("n7") + .15; FECHA = pal("n7", "fecha"); APAGA = pal("n7", "apaga") + .05
CLIQ2 = E("n8") + 1.0                          # o cinto do banco do passageiro faz clique
VIRA = CLIQ2 + .25                             # você vira a cabeça
SUSTO = VIRA + 3.3                             # o bafo na sua cara
PRETO = SUSTO + .6
CARTA = [PRETO + .35 + k * .32 for k in range(3)]
D = PRETO + FIM
import os; YR, PR, FR, CXR, CZR = (float(x) for x in os.environ.get("REVEAL", "1.75 -.62 1.25 .15 .14").split())
V_MAX = 11.5; VIA_PARA = 37.2   # o carro para com um poste do lado do passageiro


def via(t):  # metros andados (o mundo passa pela janela)
    a0, a1 = PARTE, PARTE + 2.5; b0, b1 = PARA - 2.2, PARA
    def vel(x): return V_MAX * su((x - a0) / (a1 - a0)) * (1 - su((x - b0) / (b1 - b0)))
    n = 80; xs = np.linspace(0, min(t, PARA), n); ys = np.array([vel(x) for x in xs]); s = float(((ys[1:] + ys[:-1]) * .5 * np.diff(xs)).sum()) if t > 0 else 0.
    return s


_L = {}
def via_c(t):
    k = round(t * FPS * 2)
    if k not in _L: _L[k] = via(t)
    return _L[k]
VIA_FIM = via(PARA + 1); AJ = VIA_PARA - VIA_FIM   # desloca o começo para o carro parar no ponto certo


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    vv = via_c(t); andando = PARTE < t < PARA
    q = dict(t=t, cx=-.37 + .006 * r(1, 1.3), cy=1.13 + .006 * r(2, 1.7), cz=-.12, yaw=FRENTE[0] + .018 * r(3, 1.1), pitch=FRENTE[1] + .012 * r(4, 1.4), roll=.008 * r(5, .9), fov=1.12,
             via=vv + AJ, tela=0, luzTras=0, luzFrente=0, viseira=0, afundaF=0, cintoF=0, afundaT=0, cintoT=0, vapor=0, bafo=0, luzTeto=0, poste=1, grao=.05, telaLuz=1)
    if andando: q["cy"] += .004 * math.sin(t * 23) * .5 + .003 * math.sin(t * 37); q["roll"] += .004 * math.sin(t * 5.3)
    if t >= CLIQUE: q.update(luzTras=1, cintoT=1, afundaT=1)
    if t >= VISEIRA: q["viseira"] = su((t - VISEIRA) / .45) * (1 - su((t - LE[1] - .1) / .5))
    if t > PARTE + 1: q["tela"] = 1
    if t >= FINAL: q["tela"] = 2
    if t >= ABRE: q["luzTeto"] = su((t - ABRE) / .12) * (1 - .75 * su((t - FECHA - .3) / 3.5) - .25 * su((t - SUSTO + .6) / .5))
    if t >= APAGA: q.update(luzTras=0, cintoT=0, afundaT=0)
    if t >= CLIQ2: q["luzFrente"] = 1
    # câmera
    if t < RECUA:   # abre no celular: PASSAGEIRO EMBARCOU
        u = su(t / RECUA); q.update(yaw=CEL[0] + .01 * r(3, 1.1), pitch=CEL[1] + .008 * r(4, 1.4), fov=mix(.34, .42, u), cz=-.12 + .03 * (1 - u))
    elif t < OLHA_ESP:
        u = su((t - RECUA) / .7); q.update(yaw=mix(CEL[0], FRENTE[0], u) + .018 * r(3, 1.1), pitch=mix(CEL[1], FRENTE[1], u), fov=mix(.42, 1.12, u))
    elif t < CLIQUE:   # o retrovisor: o banco de trás vazio
        u = su((t - OLHA_ESP) / .55); q.update(yaw=mix(FRENTE[0], ESP[0], u) + .01 * r(3, 1.1), pitch=mix(FRENTE[1], ESP[1], u), fov=mix(1.12, .36, u))
    elif t < CLIQUE + 1.6:  # clique: corta para o painel dos cintos, a luz de trás acende
        u = su((t - CLIQUE) / 1.6); q.update(yaw=DISP[0] + .008 * r(3, 1.1), pitch=DISP[1] + .006 * r(4, 1.4), fov=mix(.36, .30, u))
        if t - CLIQUE < .18: q["yaw"] += .01 * math.sin((t - CLIQUE) * 90)
    elif t < VISEIRA:  # de volta para a rua, olhos fixos na frente
        u = su((t - CLIQUE - 1.6) / (VISEIRA - CLIQUE - 1.6)); q.update(yaw=.02 * r(3, .8), pitch=mix(-.10, .12, u) + .01 * r(4, 1.2), fov=mix(1.0, 1.08, u))
    elif t < LE[1]:    # o para-sol desce: o aviso
        u = su((t - VISEIRA) / (LE[1] - VISEIRA)); q.update(yaw=VIS[0] + .006 * r(3, 1.1), pitch=mix(.24, VIS[1], su((t - VISEIRA) / .6)) + .006 * r(4, 1.4), fov=mix(1.1, .92, u), cz=mix(-.12, -.06, u))
    elif CORTE1[0] <= t < CORTE1[1]:   # o terço balançando, de perto
        u = su((t - CORTE1[0]) / 1.1); tz = mira(.005, 1.24, .40); q.update(yaw=tz[0], pitch=tz[1] + .02 * u, fov=mix(.30, .26, u))
    elif CORTE2[0] <= t < CORTE2[1]:   # a luz de trás continua acesa
        u = su((t - CORTE2[0]) / 1.0); q.update(yaw=DISP[0] + .006 * r(3, 1.1), pitch=DISP[1], fov=mix(.40, .32, u))
    elif t < FINAL:   # estrada: olhos na frente, o retrovisor no canto de cima
        u = su((t - LE[1]) / .8); q.update(yaw=mix(VIS[0], FRENTE[0], u) + .02 * r(3, .8), pitch=mix(VIS[1], -.17, u) + .01 * r(4, 1.2), fov=mix(.92, .98, u), cz=mix(-.06, -.10, u))
    elif PARA - 1.2 <= t < PARA + .8:   # você para o carro: o poste chega do lado
        u = su((t - PARA + 1.2) / 2.0); q.update(yaw=.25 * u + .015 * r(3, 1.1), pitch=-.05 + .01 * r(4, 1.2), fov=1.05); q["pitch"] += .012 * math.exp(-max(0, t - PARA) * 6) * (t > PARA)
    elif t < ABRE:    # o celular: corrida finalizada; você para
        u = su((t - FINAL) / .5); w_ = su((t - FINAL - .5) / (ABRE - FINAL - .5)); q.update(yaw=mix(FRENTE[0], CEL[0], u) + .006 * r(3, 1.1), pitch=mix(-.17, CEL[1], u), fov=mix(.98, .45, u) - .10 * w_)
    elif t < APAGA - .35:   # a porta de trás abre e fecha (a luz do teto acende): olhos na frente
        u = su((t - ABRE) / .8); q.update(yaw=mix(CEL[0], FRENTE[0] - .04, u) + .015 * r(3, 1.1), pitch=mix(CEL[1], -.08, u), fov=mix(.45, 1.0, u))
    elif t < APAGA + 1.0:   # a luz de trás apaga
        u = su((t - APAGA + .35) / 1.35); q.update(yaw=DISP[0] + .006 * r(3, 1.1), pitch=DISP[1], fov=mix(.44, .36, u))
    elif APAGA + 2.2 <= t < APAGA + 3.2:   # o terço parado (o carro parou)
        u = su((t - APAGA - 2.2) / 1.0); tz = mira(.005, 1.24, .40); q.update(yaw=tz[0], pitch=tz[1] + .02 * u, fov=mix(.32, .27, u))
    elif t < VIRA:    # alívio: de volta para a rua parada
        u = su((t - APAGA - 1.0) / (VIRA - APAGA - 1.0)); q.update(yaw=mix(0, ESP[0] * .55, u) + .02 * r(3, .7), pitch=mix(-.06, ESP[1] * .6, u) + .01 * r(4, .9), fov=mix(1.08, .78, u))   # a vontade de olhar no retrovisor
    else:             # você vira para o banco do passageiro
        u = su((t - VIRA) / 1.25); q.update(yaw=mix(ESP[0] * .55, YR, u) + .015 * r(3, 1.1), pitch=mix(ESP[1] * .6, PR, u) + .008 * r(4, 1.4), fov=mix(.78, FR, u), cx=-.37 + CXR * u, cz=-.12 + CZR * u)
        q["cintoF"] = .55 * su((t - VIRA - .35) / .35) + .45 * su((t - VIRA - 1.15) / .3);   # o cinto puxa em dois trancos q["afundaF"] = .6 * su((t - VIRA - .1) / .3) + .4 * su((t - VIRA - 1.2) / .5)
        b = t - VIRA - 1.6; q["vapor"] = cl(b / .4) * (.55 + .45 * math.sin(b * 3.9 - 1.2)) if b > 0 else 0
        if t >= SUSTO:
            s = t - SUSTO; q.update(bafo=su(s / .18) * (.8 + .15 * math.sin(s * 14)), vapor=1); q["yaw"] += .05 * math.sin(s * 47) * math.exp(-s * 3); q["roll"] += .04 * math.sin(s * 39) * math.exp(-s * 3); q["fov"] -= .1 * su(s / .3)
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov via tela luzTras luzFrente viseira afundaF cintoF afundaT cintoT vapor bafo luzTeto poste grao telaLuz".split()
fn = lambda z: ImageFont.truetype(str(R.parent / "assets/fontes/ArchivoBlack-Regular.ttf"), z)
FORTE = {"ninguém", "clique.", "olha.", "finalizada.", "apaga.", "desceu.", "trás."}


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("ELE SENTOU", 860, 128, "#f3efe2"), ("DO SEU LADO", 1020, 128, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    if LE[0] <= t < LE[1]: return   # quem fala aqui é o aviso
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


CENAS = [("celular", 0), ("rua", RECUA), ("retrovisor", OLHA_ESP), ("clique", CLIQUE), ("olhos", CLIQUE + 1.6), ("aviso", VISEIRA), ("dirige", LE[1]), ("terco", CORTE1[0]), ("estrada", CORTE1[1]), ("luz", CORTE2[0]), ("estrada2", CORTE2[1]),
         ("finalizada", FINAL), ("para", PARA - 1.2), ("celular2", PARA + .8), ("porta", ABRE), ("apaga", APAGA - .35), ("alivio", APAGA + 1.0), ("terco2", APAGA + 2.2), ("alivio2", APAGA + 3.2), ("vira", VIRA), ("bafo", SUSTO), ("final", PRETO)]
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
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(13); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique():  # a lingueta do cinto entrando na fivela
        x = T_(.25); return nor(np.where(x < .012, rui(.25, 2500, 9000) * 1.0, 0) + np.where(x > .045, np.sin(2 * np.pi * 2900 * x) * np.exp(-(x - .045) * 160), 0) * .8 + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 60) * .4)
    def porta(): x = T_(.9); return nor(np.sin(2 * np.pi * 62 * x * (1 - .15 * np.minimum(1, x * 3))) * np.exp(-x * 7) + .7 * nor(rui(.9, 80, 1200)) * np.exp(-x * 18) + .3 * nor(rui(.9, 1500, 6000)) * np.exp(-x * 60))
    def trinco(): x = T_(.3); return nor(nor(rui(.3, 900, 5000)) * np.exp(-x * 45) + .5 * np.sin(2 * np.pi * 1400 * x) * np.exp(-x * 70))
    def notif(): x = T_(.9); return nor(np.sin(2 * np.pi * 1318 * x) * np.exp(-x * 7) + np.where(x > .12, np.sin(2 * np.pi * 1760 * (x - .12)) * np.exp(-(x - .12) * 6), 0))
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    # o motor e a rua: sobem com a velocidade
    ts = np.arange(N) / SR; vel = np.gradient(np.array([via_c(x) for x in np.arange(0, D + 1, 1 / FPS)]), 1 / FPS); vel = np.interp(ts, np.arange(len(vel)) / FPS, vel) / V_MAX
    marcha = np.cumsum(2 * np.pi * (34 + 30 * vel) / SR); motor_ = (np.sin(marcha) + .5 * np.sin(2 * marcha + 1) + .25 * np.sin(3.02 * marcha)) * (.5 + .5 * vel)
    estrada = nor(rui(len(ts) / SR, 60, 900)) * vel ** 1.3
    liga = (ts < PRETO).astype(float); poe(mu, (motor_ * .10 + estrada * .16) * liga, 0)
    poe(mu, e("drone", PRETO, 41), 0, .07)
    poe(fx, notif(), .05, .35); poe(fx, porta(), PORTA1, .8)
    poe(fx, clique(), CLIQUE, 1.0); poe(mu, e("drone", PRETO - CLIQUE, 52), CLIQUE, .06)
    poe(fx, e("estalo"), VISEIRA + .4, .25)
    poe(fx, e("respira", FINAL - LE[1]), LE[1], .10)   # alguém respira atrás de você
    poe(fx, notif(), FINAL, .45)
    poe(fx, trinco(), ABRE - .05, .5); poe(fx, porta(), FECHA, .9)
    poe(fx, clique(), CLIQ2, 1.1); poe(fx, e("pisada"), CLIQ2 - .55, .35)   # o banco do passageiro range: alguém sentou
    poe(fx, e("ranger", 1.2), VIRA + .1, .08); poe(fx, e("sopro", SUSTO - VIRA), VIRA, .10)
    poe(fx, e("respira", SUSTO - VIRA - 1.5), VIRA + 1.5, .34); poe(fx, e("agudo", SUSTO - VIRA - .8), VIRA + .8, .10)
    pa_ = np.ones(N); i0, i1 = int((SUSTO - .75) * SR), int(SUSTO * SR); pa_[i0:i1] = .15; pa_ = np.convolve(pa_, np.ones(1323) / 1323, "same"); fx *= pa_; mu *= pa_   # silêncio antes do susto
    poe(fx, e("respira", .75), SUSTO - .75, .42)
    poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO, .95); poe(fx, e("baque", 40), SUSTO, 1.); poe(fx, e("ofega", .8), SUSTO, .5)
    poe(mu, e("drone", FIM + .2, 36), PRETO, .05); poe(fx, e("estalo"), PARA, .35); poe(fx, e("corredica", .35), PARA + .25, .25)   # rabo do drone na cartela; freio de mão
    poe(fx, e("pulso"), PRETO + .5, .5); [poe(fx, clique(), c, .8) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .35 * env) * .8 + mu * (1 - .35 * env)) * 1.25) * .92; m = m[:int(D * SR)]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; q0 = par(SUSTO - .2); q0.update(yaw=1.70, pitch=-.36, fov=1.18, cintoF=1, afundaF=1, vapor=.9, luzTeto=.6, luzFrente=1, bafo=0, grao=.03, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([1.])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("QUEM SENTOU", 1500, 112, "#fff8e6"), ("DO SEU LADO?", 1660, 112, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
    im.save(arq, quality=92)


if __name__ == "__main__":
    print("duração", round(D, 2), {k: round(v, 2) for k, v in dict(RECUA=RECUA, CLIQUE=CLIQUE, VISEIRA=VISEIRA, FINAL=FINAL, PARA=PARA, ABRE=ABRE, APAGA=APAGA, CLIQ2=CLIQ2, SUSTO=SUSTO, PRETO=PRETO).items()})
    if sys.argv[1] == "thumb": thumb(sys.argv[2])
    elif sys.argv[1] == "folha":
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 48; ts = [float(x) for x in sys.argv[4:]] or [D * (i + .5) / n for i in range(n)]; c = min(12, len(ts)); S_ = Image.new("RGB", (c * 180, -(-len(ts) // c) * 320))
        for i, im in enumerate(quadros(ts)): S_.paste(im.resize((180, 320), Image.LANCZOS), (i % c * 180, i // c * 320))
        S_.save(sys.argv[2], quality=90)
    elif sys.argv[1] == "quadro":
        next(quadros([float(sys.argv[3])])).save(sys.argv[2], quality=90)
    else:  # video saida.mp4 [pasta das cenas]
        sys.path.insert(0, str(R)); from cenas import render
        render(globals(), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else Path(sys.argv[2]).with_suffix("").as_posix() + "_cenas")
