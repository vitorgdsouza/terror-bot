"""A LAVANDERIA (isca, Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640; aqui entram câmera, tempo, legenda e o som.
Regra escrita (aviso na tampa da máquina do meio): "se ela ligar sozinha: não abra a porta, espere acabar". Ela liga sozinha às 3h;
você espera acabar. O visor chega a 0:00... e ela não para: treme, anda na sua direção, e alguém bate no vidro por dentro. Ninguém aparece."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.35, n2=.25, n3=.3, n4=.6, n5=.7); RIT = 1.03; FIM = 1.7
FONTES = [P / "cena.c", P / "texturas.py"]


def ler(arq):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={RIT}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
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


t = 0; X = {}; voz = []
for id_, _, txt, _ in F:
    t += PAUSA[id_]; arq = V / f"{id_}.mp3"; ws = txt.split()
    if arq.exists(): a, corte = ler(arq); d = len(a) / SR
    else: a = None; corte = 0; d = len(ws) / 2.4 + .3
    p = TJ.get(id_, {}).get("palavras", [])
    w = [max(0, x["i"] / RIT - corte) for x in p] if len(p) == len(ws) else list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .95)
    if a is not None and len(p) == len(ws):
        fim = int((p[-1]["f"] / RIT - corte + .45) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
    if a is not None and len(p) == len(ws) and w[0] > .6:   # ruído antes da 1ª palavra: corta
        c0 = w[0] - .25; a = a[int(c0 * SR):].copy(); a[:500] *= np.linspace(0, 1, 500); w = [x - c0 for x in w]
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += 2.2   # tempo de ler o aviso
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
C_SALA = pal("n1", "três") - .1                   # a lavanderia: três máquinas, a fluorescente
C_AVISO0 = S("n2") - .1                           # chegando na máquina do meio
LE = (E("n2") + .05, E("n2") + 2.2)              # tempo de ler o aviso (sem legenda)
C_AVISO = LE[0] - .25
C_LIGA = LE[1]; LIGA = pal("n3", "ligou") + .05   # o painel acende sozinho e o tambor começa a girar
C_ESPERA = S("n4") - .1                           # você recua e espera; o visor desce
C_VISOR = S("n5") - .15; ZERO = pal("n5", "acabou") - .05   # 0:00, bipe
C_ANDA = pal("n5", "mas") - .1; ANDA = pal("n5", "para") + .1   # ela não para: treme e anda na sua direção
SUSTO = E("n5") + 1.35                            # alguém bate no vidro por dentro
C_SUSTO = SUSTO - .5
PRETO = SUSTO + 1.15
CARTA = [PRETO + .3 + k * .3 for k in range(3)]
D = PRETO + FIM
PORT = (0, .45, 1.77)


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def giro(t):   # ângulo do tambor: gira desde LIGA; no 0:00 quase para e volta com tudo
    if t < LIGA: return 0.
    a = 0.; x = LIGA; dt = .02
    while x < t:
        w = 7 * su((x - LIGA) / 1.2)
        if x > ZERO - .3: w *= max(.08, 1 - (x - ZERO + .3) / .6)
        if x > ANDA - .3: w = 7 + 9 * su((x - ANDA + .3) / .8)
        a += w * dt; x += dt
    return a


def mz(t):     # a máquina anda aos trancos na sua direção
    if t < ANDA: return 0.
    n = (t - ANDA) / .42; k = math.floor(n); f = n - k; return -min(.95, .1 * (k + su(f / .25)))


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    fl = 1 - .6 * (math.sin(t * 13.7) > .9) - .5 * (math.sin(t * 7.1 + 1) > .93)
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.0, giro=giro(t), treme=0, mz=mz(t), disp=0, luz=.36 * fl, racha=0, liga=0, grao=.05)
    if t >= LIGA: q["liga"] = 1 if t > LIGA + .2 else .5 * (int(t * 30) % 2)
    if t >= C_ESPERA: q["disp"] = min(2, 1 + int((t - C_ESPERA) / max(.5, (C_VISOR - C_ESPERA) / 2)))
    if t >= ZERO: q["disp"] = 3
    if t >= LIGA: q["treme"] = .15
    if t >= ANDA - .2: q["treme"] = .5 + 1.5 * su((t - ANDA) / 1.2)
    if t >= SUSTO: q["racha"] = su((t - SUSTO) / .06) + su((t - SUSTO - .2) / .8); q["mz"] -= .08 * su((t - SUSTO) / .05); q["luz"] = .45 if t < SUSTO + .3 else (.08 if int(t * 22) % 3 == 0 else .4)
    c = shot(t); Pq = lambda cam, alvo, fov: q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=olha(cam, alvo)[0] + .01 * r(3, 1.1), pitch=olha(cam, alvo)[1] + .01 * r(4, 1.3), fov=fov)
    if c == "gancho":   # gancho: o vidro da máquina, o tambor girando sozinho e a máquina tremendo
        u = su(t / C_SALA); q.update(giro=t * 9, treme=1.6, liga=1, disp=3); Pq((.12, .72, mix(.95, 1.05, u)), (.06, .6, 1.77), mix(.95, .88, u))
    elif c == "sala":
        u = su((t - C_SALA) / (C_AVISO0 - C_SALA)); Pq((mix(.7, .35, u), 1.6 + .015 * abs(math.sin(t * 6)), mix(-1.6, -.9, u)), (0, .6, 2.0), mix(1.15, 1.05, u))
    elif c == "aviso0":
        u = su((t - C_AVISO0) / (C_AVISO - C_AVISO0)); Pq((.08, 1.5, mix(.7, 1.2, u)), (0, .85, 1.97), mix(.95, .85, u))
    elif c == "aviso":  # o aviso na tampa, de cima: tempo de ler
        u = su((t - C_AVISO) / (C_LIGA - C_AVISO)); Pq((0, mix(1.47, 1.42, u), 1.6), (0, .853, 1.99), mix(.78, .74, u))
    elif c == "liga":   # o painel acende, o tambor começa
        u = su((t - C_LIGA) / (C_ESPERA - C_LIGA)); Pq((.12, .76, mix(1.12, 1.2, u)), (.06, .62, 1.77), mix(.82, .74, u))
    elif c == "espera": # você recua e espera
        u = su((t - C_ESPERA) / (C_VISOR - C_ESPERA)); Pq((-.45, 1.55, mix(.35, .1, u)), (0, .5, 2.0), mix(.95, .9, u))
    elif c == "visor":  # o visor: 0:00
        u = su((t - C_VISOR) / (C_ANDA - C_VISOR)); Pq((.13, .92, 1.42), (.1, .73, 1.77), mix(.55, .5, u))
    elif c == "anda":   # ela não para: anda na sua direção, você recua
        u = su((t - C_ANDA) / (C_SUSTO - C_ANDA)); Pq((-.15, 1.45, .25), (0, .55, 1.9), .95)
    elif c in ("susto", "final"):   # o vidro, de perto: alguém bate por dentro
        z = 2.07 + q["mz"] - .3; Pq((.03, .53, z - .55), (0, .45, z), .75)
        if t >= SUSTO: s = t - SUSTO; q["roll"] += .08 * math.sin(s * 47) * math.exp(-s * 3); q["yaw"] += .05 * math.sin(s * 39) * math.exp(-s * 3); q["cz"] -= .12 * su(s / .1)
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov giro treme mz disp luz racha liga grao".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"sozinha.", "acabar.", "acabou.", "para."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("TEM ALGUÉM", 860, 122, "#f3efe2"), ("LÁ DENTRO", 1020, 132, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        if t >= PRETO + .75: d.text((540, 1250), "VOCÊ ABRIRIA?", font=fn(74), fill="#f3efe2", anchor="mm")
        return
    if t >= SUSTO and t < PRETO:   # a pancada no vidro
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


CENAS = [("gancho", 0), ("sala", C_SALA), ("aviso0", C_AVISO0), ("aviso", C_AVISO), ("liga", C_LIGA), ("espera", C_ESPERA), ("visor", C_VISOR), ("anda", C_ANDA), ("susto", C_SUSTO), ("final", PRETO)]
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
        if not q["_preto"] and SUSTO <= t < SUSTO + .08: im = Image.blend(im, Image.new("RGB", im.size, "#eef6ff"), .55 * (1 - (t - SUSTO) / .08))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(31); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def bipe(): x = T_(.9); return nor(sum(np.sin(2 * np.pi * 2100 * x) * ((x > a) & (x < a + .14)) for a in (0, .3, .6)))
    def tambor(a, b):   # o motor e a roupa batendo no tambor, seguindo a velocidade
        n = int((b - a) * SR); ts = a + np.arange(n) / SR; w = np.array([giro(x + .01) - giro(x) for x in ts[::441]]) * 100; w = np.interp(np.arange(n), np.arange(len(w)) * 441, w)
        ph = np.cumsum(w / SR); s = nor(rui(b - a, 60, 700)) * (.3 + .7 * np.clip(w / 9, 0, 1.5)) * (1 + .6 * np.sin(2 * np.pi * ph)) + .3 * np.sin(2 * np.pi * np.cumsum(30 + 9 * w) / SR) * np.clip(w / 9, 0, 1)
        return bordas(nor(s), .2, .3)
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(mu, e("neon", D), 0, .06); poe(mu, e("drone", D, 41), 0, .06)
    poe(fx, tambor(0, C_SALA) * .7, 0, .35); poe(fx, e("baque", 50) * .5, .3, .3); poe(fx, e("baque", 50) * .5, .75, .3)
    for x in np.arange(C_SALA, C_AVISO0 + .6, .5): poe(fx, e("pisada"), x, .16)
    poe(fx, clique(1800), LIGA - .02, .6); poe(fx, bipe()[:int(.15 * SR)], LIGA + .05, .25); poe(fx, nor(rui(1.5, 300, 3000)) * np.linspace(1, 0, int(1.5 * SR)), LIGA + .3, .12)   # água entrando
    poe(fx, tambor(LIGA, SUSTO), LIGA, .5); poe(fx, bipe(), ZERO, .35)
    k = 0
    for x in np.arange(ANDA, SUSTO, .42): poe(fx, e("baque", 42 + 6 * (k % 2)), x, .55 + .05 * k); poe(fx, e("estalo") * .5, x + .02, .3); k += 1   # a máquina batendo no chão
    cala = np.ones(N); i0, i1 = int((SUSTO - .4) * SR), int((SUSTO - .02) * SR); cala[i0:i1] = .0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; mu *= cala
    poe(fx, e("baque", 38), SUSTO, 1.5); poe(fx, e("estalo"), SUSTO + .01, 1.1); poe(fx, e("agudo", .4) * .5, SUSTO + .02, .4); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .03, 1.2)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .4, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = .6; q0 = par(tq); q0.update(grao=.02, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("ELA LIGOU", 1450, 130, "#fff8e6"), ("SOZINHA", 1600, 150, "#ff3a2e"), ("VOCÊ ABRIRIA?", 1765, 112, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
