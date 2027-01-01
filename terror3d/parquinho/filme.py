"""O PARQUINHO (isca, Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640; aqui entram câmera, tempo, os dois balanços, legenda e o som.
Regra escrita (placa de metal na grade do parquinho, adendo à mão embaixo): "se o balanço estiver mexendo sozinho: não segure; não sente no outro".
De madrugada, você corta caminho pela praça; neblina parada, gangorra parada, e o balanço da esquerda vai e volta sozinho, cada vez mais alto.
Aí o da direita, vazio, começa no mesmo ritmo, como um convite. Os dois param juntos, no alto, no ar, e caem. Na areia, marquinhas de pé descalço
vêm na sua direção. O assento da direita é puxado para trás por ninguém; um sussurro ("sua vez"); silêncio; ele vem direto na lente e para no ar.
Ninguém aparece: só o balanço, as marcas e o som."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.25, n2=.2, n3=.2, n4=.25, n5=.4); RIT = 1.03; FIM = 1.15
FONTES = [P / "cena.c", P / "texturas.py"]
FILTRO = dict(n6="aresample=44100,asetrate=49500,aresample=44100,atempo=0.92,highpass=f=250,lowpass=f=3200")   # o sussurro: um pouco mais agudo e abafado


def ler(arq, fx=""):
    af = f"atempo={RIT}" + ("," + fx if fx else "")
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", af, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); n = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > n * .08)[0]; i, f = max(0, v[0] - 1300), min(len(a), v[-1] + 4000); a = a[i:f].copy()
    a[:500] *= np.linspace(0, 1, 500); a[-1500:] *= np.linspace(1, 0, 1500); m = len(a) // 1102; fr = np.sqrt((a[:m * 1102].reshape(m, 1102) ** 2).mean(1)); a *= .15 / np.percentile(fr[fr > fr.max() * .12], 75); return np.tanh(a * 1.1) / 1.1, i / SR


def aperta(a, ws, maxp=.42):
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


def carrega(id_, txt):
    arq = V / f"{id_}.mp3"; ws = txt.split()
    if not arq.exists(): d = len(ws) / 2.4 + .3; return None, d, list(np.linspace(0, d * .8, len(ws), endpoint=False))
    if id_ in FILTRO:   # fala com filtro: os tempos do Whisper não valem mais, reparte pelo tamanho
        a, _ = ler(arq, FILTRO[id_]); d = len(a) / SR; w = list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .8 + .05); return a, d, w
    a, corte = ler(arq); d = len(a) / SR; p = TJ.get(id_, {}).get("palavras", [])
    w = [max(0, x["i"] / RIT - corte) for x in p] if len(p) == len(ws) else list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .95)
    if len(p) == len(ws):
        fim = int((p[-1]["f"] / RIT - corte + .45) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
        if w[0] > .6: c0 = w[0] - .25; a = a[int(c0 * SR):].copy(); a[:500] *= np.linspace(0, 1, 500); w = [x - c0 for x in w]   # ruído antes da 1ª palavra: corta
    a, w = aperta(a, w); return a, len(a) / SR, w


t = 0; X = {}; voz = []
for id_, _, txt, _ in F:
    if id_ == "n6": continue   # o sussurro entra no susto, mais abaixo
    t += PAUSA[id_]; a, d, w = carrega(id_, txt)
    X[id_] = dict(t=t, d=d, w=list(zip(txt.split(), w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += 2.35   # tempo de ler a placa
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
C_PRACA = pal("n1", "praça") - .1                 # a praça na neblina: o caminho, o poste, a grade do parquinho
C_AVISO0 = S("n2") - .1                           # chegando na grade: a placa
LE = (E("n2") + .05, E("n2") + 2.35)              # tempo de ler a placa (sem legenda)
C_PLACA = LE[0] - .3
C_BAL = LE[1]                                     # por cima da grade: o balanço da esquerda indo sozinho
C_VAZIO = pal("n3", "indo") - .1                  # de perto: o assento vazio passando, cada vez mais alto
C_GANG = E("n3") - .05                            # a gangorra parada, a neblina parada: não tem vento
OUTRO = pal("n4", "outro") + .05                  # o da direita começa
C_OUTRO = pal("n4", "outro") - .2                 # os dois, de frente
C_CONVITE = E("n4") + .15                         # de frente para o da direita: ele vem até você, vazio
PARA = pal("n5", "pararam") + .25                 # os dois param juntos, no alto
C_PARA = PARA - .45
C_ALTO = pal("n5", "no") - .1                     # de baixo: os dois parados no ar
CAI = E("n5") + .25                               # e caem
C_AREIA = CAI + .5                                # a areia embaixo do da direita: as marquinhas de pé vindo
PE = [C_AREIA + .15 + k * .17 for k in range(6)]
C_SUSTO = PE[-1] + .3                             # de frente para ele: o assento puxado para trás por ninguém
SUS, SUS_D = C_SUSTO + .2, 0                      # o sussurro (a duração vem do áudio)
_a6 = carrega("n6", dict((i, t_) for i, _, t_, _ in F)["n6"]); SUS_D = _a6[1]; X["n6"] = dict(t=SUS, d=SUS_D, w=list(zip("Sua vez.".split(), _a6[2])), mudo=_a6[0] is None); voz.append((SUS, _a6[0]))
SUSTO = SUS + SUS_D + .45                         # silêncio total 0,35 s; ele vem direto na lente e para no ar
VEM = SUSTO - .3
PRETO = SUSTO + 1.1
CARTA = [PRETO + .15 + k * .3 for k in range(3)]
D = PRETO + FIM
TP = 2.3; OM = 2 * math.pi / TP; PY_, PZ_, LC_ = 2.25, 3.0, 1.8


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


AMP = lambda t: .72 + .42 * su(t / PARA)           # cada vez mais alto
A_TOPO = AMP(PARA)
_s = C_SUSTO - CAI; R0 = A_TOPO * math.cos(OM * 1.15 * _s) * math.exp(-_s * 2.6) * .97


def balancos(t):
    """(esquerda, direita): ângulos das correntes (positivo = para o seu lado)."""
    if t < PARA:
        fi = OM * (t - PARA) + math.pi / 2; l = AMP(t) * math.sin(fi); r = AMP(t) * su((t - OUTRO) / 1.5) * math.sin(fi) if t > OUTRO else 0; return l, r
    if t < CAI:   # parados no alto, no ar
        k = .004 * math.sin(t * 43); return A_TOPO + k, A_TOPO - k
    s = t - CAI; c = A_TOPO * math.cos(OM * 1.15 * s) * math.exp(-s * 2.6); l = c; r = c * .97
    if t >= C_SUSTO:   # o da direita, puxado para trás por ninguém; depois vem direto em você e para no ar
        if t < VEM: u = su((t - C_SUSTO) / .5); r = mix(R0, -.95, u) + .03 * u * math.sin(t * 29)   # puxado para trás, e segura tremendo
        else: u = cl((t - VEM) / .3); r = -.95 + 1.46 * u * u
        if t >= SUSTO: s2 = t - SUSTO; r = .51 + .05 * math.sin(s2 * 38) * math.exp(-s2 * 5)
    return l, r


def viradas(lado):   # quando o balanço inverte (para o som da corrente rangendo): (tempo, amplitude)
    ts = np.arange(0, D, 1 / 240); a = np.array([balancos(x)[lado] for x in ts]); dv = np.diff(a); out = []
    for i in range(1, len(dv)):
        if dv[i - 1] * dv[i] < 0 and abs(a[i]) > .15 and ts[i] < PARA + .05: out.append((ts[i], abs(a[i])))
    return out


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    l, rr = balancos(t); fl = 1 - .04 * (math.sin(t * 17.3) > .95)
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.0, aL=l, aR=rr, pe=0, peso=0, luz=fl, grao=.05)
    q["pe"] = sum(min(1, max(0, (t - a) / .12)) for a in PE)
    if t >= SUSTO: q["peso"] = 1; q["luz"] = 1.25 if t < SUSTO + .12 else (.35 if int(t * 20) % 4 == 0 else 1)
    c = shot(t); Pq = lambda cam, alvo, fov: q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=olha(cam, alvo)[0] + .01 * r(3, 1.1), pitch=olha(cam, alvo)[1] + .01 * r(4, 1.3), fov=fov)
    bob = .018 * abs(math.sin(t * 6.2))
    if c == "gancho":     # de perto: a corrente rangendo, o assento indo e voltando no vazio
        u = su(t / C_PRACA); Pq((-.6, mix(1.0, .95, u), mix(1.0, 1.1, u)), (-.55, .95, 3.0), mix(.92, .86, u))
    elif c == "praca":    # atravessando a praça: o caminho, o poste, a neblina, o parquinho lá na frente
        u = (t - C_PRACA) / (C_AVISO0 - C_PRACA); Pq((mix(-.5, -.25, u) + .03 * math.sin(t * 3.1), 1.6 + 1.6 * bob, mix(-4.8, -2.9, u)), (mix(.9, -.2, su(u)), mix(1.5, 1.0, su(u)), 3.0), mix(1.08, .98, u)); q["roll"] += .015 * math.sin(t * 3.1)
    elif c == "aviso0":   # chegando na grade
        u = su((t - C_AVISO0) / (C_PLACA - C_AVISO0)); Pq((mix(-1.15, -1.05, u), 1.5 + bob * .6, mix(-1.5, -1.05, u)), (-1.0, .62, .485), .95)
    elif c == "placa":    # a placa, de perto: tempo de ler
        u = su((t - C_PLACA) / (C_BAL - C_PLACA)); Pq((-1.0, .68, mix(-.5, -.44, u)), (-1.0, .62, .485), mix(.9, .87, u))
    elif c == "balanco":  # por cima da grade: o da esquerda indo sozinho
        u = su((t - C_BAL) / (C_VAZIO - C_BAL)); Pq((mix(-.15, -.25, u), 1.55, mix(-.05, .1, u)), (-.45, 1.05, 3.0), mix(1.0, .92, u))
    elif c == "vazio":    # de lado, baixo: o assento vazio passando, cada vez mais alto
        u = su((t - C_VAZIO) / (C_GANG - C_VAZIO)); sy, sz = PY_ - LC_ * math.cos(l), PZ_ - LC_ * math.sin(l); Pq((-1.35, .62, mix(2.95, 3.0, u)), (-.55, mix(.55, sy, .5), mix(3.0, sz, .55)), 1.0)
    elif c == "gangorra": # a gangorra parada, a neblina parada; lá atrás, o balanço
        u = su((t - C_GANG) / (C_OUTRO - C_GANG)); Pq((mix(4.75, 4.65, u), .9, mix(1.55, 1.6, u)), (-.55, .85, 3.0), mix(1.05, 1.0, u))
    elif c == "outro":    # os dois, de frente: o da direita começa
        u = su((t - C_OUTRO) / (C_CONVITE - C_OUTRO)); Pq((.15, 1.5, mix(.05, .2, u)), (0, 1.0, 3.0), mix(1.05, .98, u))
    elif c == "convite":  # de frente para o da direita: ele vem até você, vazio, no mesmo ritmo
        u = su((t - C_CONVITE) / (C_PARA - C_CONVITE)); Pq((.62, 1.2, mix(.4, .5, u)), (.55, 1.0, 3.0), mix(.9, .85, u))
    elif c == "para":     # os dois param juntos, no alto
        u = su((t - C_PARA) / (C_ALTO - C_PARA)); Pq((-.05, 1.45, mix(-.35, -.25, u)), (0, 1.8, 2.4), mix(1.04, 1.0, u))
    elif c == "alto":     # de frente, na altura do peito: o da direita parado no ar, as correntes esticadas até a trave... e caem
        u = su((t - C_ALTO) / (C_AREIA - C_ALTO)); Pq((.6, 1.62, mix(.5, .62, u)), (.5, 1.62, 2.2), mix(1.05, 1.0, u))
        if t > CAI: s = t - CAI; q["roll"] += .03 * math.sin(s * 30) * math.exp(-s * 4)
    elif c == "areia":    # a areia: marquinhas de pé descalço vindo na sua direção
        u = su((t - C_AREIA) / (C_SUSTO - C_AREIA)); Pq((.62, 1.0, mix(.9, 1.0, u)), (.55, .0, mix(2.2, 2.0, u)), mix(.95, .9, u))
    elif c in ("susto", "final"):   # de frente para ele, um pouco de lado: puxado para trás, e vem direto na lente
        w = su((t - VEM) / .3); sy, sz = PY_ - LC_ * math.cos(rr), PZ_ - LC_ * math.sin(rr)
        Pq((mix(.85, .58, w), .88, 1.32), (mix(.55, .55, w), mix(mix(1.15, sy, .5), .68, w), mix(mix(3.0, sz, .5), 2.12, w)), .98)
        if t >= SUSTO: s = t - SUSTO; q["roll"] += .08 * math.sin(s * 47) * math.exp(-s * 3); q["yaw"] += .05 * math.sin(s * 39) * math.exp(-s * 3); q["cz"] -= .06 * su(s / .1); q["cy"] -= .04 * su(s / .1)
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov aL aR pe peso luz grao".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"sozinho.", "outro", "alto.", "sua", "vez."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .15:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("ELE GUARDOU", 840, 120, "#f3efe2"), ("O SEU LUGAR", 1000, 120, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        if t >= PRETO + .4:
            for tx, y in (("VOCÊ SENTARIA", 1230), ("NO OUTRO?", 1330)): d.text((540, y), tx, font=fn(80), fill="#f3efe2", anchor="mm")
        return
    if t >= SUSTO - .4: return   # silêncio e susto: nada por cima
    if LE[0] <= t < LE[1]: return   # quem fala aqui é a placa
    for id_ in X:
        x = X[id_]
        if not (x["t"] - .02 <= t < x["t"] + x["d"] + .25): continue
        bl = []; b = []
        for k, (w, _) in enumerate(x["w"]):
            b.append(k)
            if len(b) >= 4 or sum(len(x["w"][j][0]) + 1 for j in b) >= 17 or w[-1] in ".,!?:": bl.append(b); b = []
        if b: bl.append(b)
        k = max([i for i, q in enumerate(bl) if t - x["t"] >= x["w"][q[0]][1] - .04] or [0]); ws = [x["w"][j][0] for j in bl[k]]; tx = " ".join(ws).upper(); tx = tx if tx.endswith("...") else tx.rstrip(".,:")
        z = 92 if id_ != "n6" else 70
        while fn(z).getlength(tx) > 960: z -= 3
        d.text((540, 1600), tx, font=fn(z), fill="#ff4a3d" if any(w.lower() in FORTE for w in ws) else "#f6f1e2", stroke_width=11, stroke_fill="#0a0a0c", anchor="mm"); return


CENAS = [("gancho", 0), ("praca", C_PRACA), ("aviso0", C_AVISO0), ("placa", C_PLACA), ("balanco", C_BAL), ("vazio", C_VAZIO), ("gangorra", C_GANG), ("outro", C_OUTRO),
         ("convite", C_CONVITE), ("para", C_PARA), ("alto", C_ALTO), ("areia", C_AREIA), ("susto", C_SUSTO), ("final", PRETO)]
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
        if not q["_preto"] and SUSTO <= t < SUSTO + .07: im = Image.blend(im, Image.new("RGB", im.size, "#fff2e0"), .5 * (1 - (t - SUSTO) / .07))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(37); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); amb = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def rangido(a, f0=520):   # a corrente e o gancho rangendo na virada do balanço
        d = .45; x = T_(d); f = f0 * (1 + .25 * a) + 90 * np.sin(2 * np.pi * 3.1 * x) - 160 * x
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)) * .4 + .5 * nor(rui(d, 1500, 5000)) * (np.sin(2 * np.pi * 37 * x) > 0)
        return nor(s * np.sin(np.pi * x / d) ** 1.5)
    def elos(): x = T_(.35); return nor(sum(np.sin(2 * np.pi * f * x) * np.exp(-np.maximum(0, x - a) * 35) * (x > a) for a, f in ((0, 2900), (.04, 3400), (.09, 2600), (.15, 3800))) + .4 * nor(rui(.35, 3000, 9000)) * np.exp(-x * 30))   # correntes batendo
    def areia(): x = T_(.22); return nor(rui(.22, 400, 3500) * np.exp(-x * 16) * np.minimum(1, x * 80))
    def carro(d): x = T_(d); return bordas(nor(rui(d, 60, 400)) * (.4 + .6 * np.exp(-((x - d * .6) / (d * .25)) ** 2)), .5, .5)   # um carro passando longe
    def zumbido(d): x = T_(d); return bordas(nor(np.sin(2 * np.pi * 60 * x) + .4 * np.sin(2 * np.pi * 180 * x) + .3 * nor(rui(d, 2000, 6000))), .1, .2)   # o poste de sódio
    for tt, a in voz:
        if a is not None:
            if a is _a6[0]: a = a + .35 * np.concatenate([np.zeros(2600), a[:-2600]])   # o sussurro com um eco curto
            poe(vz, a, tt)
    poe(amb, e("sopro", D), 0, .05); poe(amb, carro(6), 1.5, .05); poe(mu, zumbido(D), 0, .025)
    poe(mu, e("drone", PARA + .2, 43), 0, .05); poe(mu, e("drone", PRETO - PARA + .3, 37), PARA - .1, .09)
    for x in np.arange(C_PRACA, C_PLACA, .5): poe(fx, e("pisada"), x, .17)
    for lado, f0, v0 in ((0, 520, .34), (1, 560, .3)):
        for tt, a in viradas(lado): poe(fx, rangido(a, f0), tt - .2, v0 * (.5 + .5 * a))
    poe(fx, clique(1300), PARA, .6); poe(fx, elos() * .6, PARA + .01, .35)   # param no ar: o clique seco e as correntes esticando
    poe(fx, e("sopro", .7) * np.linspace(0, 1, int(.7 * SR)), CAI - .1, .25); poe(fx, elos(), CAI + .22, .55); poe(fx, e("baque", 70) * .4, CAI + .22, .3)   # e caem
    for k, a in enumerate(PE): poe(fx, areia(), a, .22 + .02 * k)
    poe(fx, e("ranger", .6), C_SUSTO + .02, .3)   # puxado para trás, rangendo
    cala = np.ones(N); i0, i1 = int((SUSTO - .37) * SR), int((SUSTO - .02) * SR); cala[i0:i1] = 0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; mu *= cala; amb *= cala
    poe(fx, e("baque", 44), SUSTO, 1.4); poe(fx, elos(), SUSTO, 1.2); poe(fx, e("estalo"), SUSTO + .01, .9); poe(fx, e("agudo", .4) * .5, SUSTO + .02, .35); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .03, 1.15)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .4, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + (fx + amb) * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = PARA + .35; q0 = par(tq); q0.update(grao=.02, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("O BALANÇO", 1450, 130, "#fff8e6"), ("PAROU NO AR", 1600, 124, "#ff3a2e"), ("VOCÊ SENTARIA?", 1765, 104, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
