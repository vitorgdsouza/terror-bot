"""O ORELHÃO (isca, Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640; aqui entram câmera, tempo, legenda e o som.
Regra escrita (papel colado no aparelho): "se ele tocar: não atenda. não fale nada perto dele". Quase 4h, rua vazia, ele toca;
você não atende e fica quieto. Ele para... e o fone sai do gancho sozinho, fica balançando pelo fio e respira. Ele vem na sua direção."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
for _k in TJ: TJ[_k]["palavras"] = [x for x in TJ[_k].get("palavras", []) if x["t"].lower() != "há"]   # o Whisper ouviu um "há" que não está no texto
PAUSA = dict(n1=.35, n2=.25, n3=.75, n4=.45, n5=.55); RIT = 1.03; FIM = 1.9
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
    if id_ == "n2": t += 2.5   # tempo de ler o aviso
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
C_RUA = pal("n1", "manhã") - .05                  # a rua: calçada de ondas, asfalto molhado, o poste; o orelhão lá na esquina
C_CHEGA = S("n2") - .1                            # chegando no orelhão
LE = (E("n2") + .05, E("n2") + 2.5)              # tempo de ler o aviso (sem legenda)
C_AVISO = LE[0] - .3
C_TOCA = LE[1]; TOCA = C_TOCA + .12               # ele toca: o teclado acende, o fone trepida
C_PARADO = S("n4") - .1                           # você fica parado, longe
PARA = S("n5") - .12; C_PAROU = PARA - .35        # parou. silêncio
SAI = pal("n5", "saiu") - .2; C_CAI = SAI - .3    # o fone sai do gancho sozinho e cai pelo fio
C_BAL = SAI + .95                                 # balançando: chiado e uma respiração
SUSTO = max(E("n5") + 1.45, C_BAL + 1.4)          # ele vem na sua direção: a grade do fone na lente
C_SUSTO = SUSTO - .55
PRETO = SUSTO + 1.15
CARTA = [PRETO + .3 + k * .3 for k in range(3)]
D = PRETO + FIM
SX, SZ = .5, 2.2; BZ = 2.45; A = np.array([SX - .085, 1.31, BZ - .02]); LR = .40; FMAX = .9


def toques():   # a campainha: 1 s tocando, .5 s quieta, até PARA (corta no meio do toque)
    bs = []; x = TOCA
    while x < PARA: bs.append((x, min(x + 1.0, PARA))); x += 1.5
    return bs
TOQ = toques()
tocando = lambda t: (t < C_RUA) or any(a <= t < b for a, b in TOQ)


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def rot(ax, a):
    c, s = math.cos(a), math.sin(a)
    if ax == "x": return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if ax == "y": return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def dire(f): return np.array([0, -math.cos(f), -math.sin(f)])


def fi(t):     # ângulo do fio (pêndulo), para a câmera (+) ou para trás (-)
    s = t - (SAI + .5); f = .5 * math.exp(-s / 2.4) * math.sin(2 * math.pi * s / 1.3) if s > 0 else 0.
    if t >= SUSTO - .02: u = su((t - SUSTO + .02) / .2); f = mix(f, FMAX - .02 * math.sin((t - SUSTO) * 9), u)
    return f


def fone(t):   # centro e eixos do fone (EY: do bocal para a orelha; a cara da concha aponta para -EZ)
    hc = np.array([SX - .155, 1.50, BZ - .03]); ey = np.array([0., 1, 0]); ez = np.array([-1., 0, 0])
    if t < SAI:
        if tocando(t): hc = hc + np.array([.0025 * math.sin(t * 190), .003 * abs(math.sin(t * 157)), .002 * math.sin(t * 233)])
        return hc, ey, ez
    s = t - SAI
    if s < .18: u = su(s / .18); return hc + np.array([-.01 * u, .035 * u, -.015 * u]), rot("z", .12 * u) @ ey, rot("z", .12 * u) @ ez   # sobe sozinho
    mh = hc + np.array([-.01, .035, -.015]) - ey * .115
    if s < .5:
        u = ((s - .18) / .32) ** 2; Rm = rot("y", -math.pi / 2 * u) @ rot("z", .12 + (math.pi - .12) * u)
        ey2, ez2 = Rm @ ey, Rm @ ez; mw = mh + (A + LR * dire(0) - mh) * u; return mw + ey2 * .115, ey2, ez2
    f = fi(t); Rm = rot("x", f) @ rot("y", -math.pi / 2) @ rot("z", math.pi); ey2, ez2 = Rm @ ey, Rm @ ez
    return A + LR * dire(f) + ey2 * .115 + np.array([-.045 * su((t - SAI - .5) / .6), 0, 0]), ey2, ez2


OFF = np.array([-.045, 0, 0]); EAR = A + OFF + (LR + .21) * dire(FMAX); NF = np.array([0, math.sin(FMAX), -math.cos(FMAX)]); CAM_S = EAR + NF * .115


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    fl = 1 - .25 * (math.sin(t * 11.3) > .95)
    hc, ey, ez = fone(t)
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.0, hx=hc[0], hy=hc[1], hz=hc[2], ayx=ey[0], ayy=ey[1], ayz=ey[2], azx=ez[0], azy=ez[1], azz=ez[2], ring=0, luz=1.0 * fl, grao=.05)
    if t < C_RUA or t >= TOCA: q["ring"] = (1 if tocando(t) else .55) if t < SAI + .4 else max(.15, .55 - (t - SAI - .4) * .5)
    if TOCA <= t < TOCA + .15: q["ring"] = .5 * (int(t * 30) % 2)
    if t >= SUSTO: q["ring"] = .9 if int(t * 20) % 3 else .2
    c = shot(t); Pq = lambda cam, alvo, fov: q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=olha(cam, alvo)[0] + .01 * r(3, 1.1), pitch=olha(cam, alvo)[1] + .01 * r(4, 1.3), fov=fov)
    bob = lambda: .02 * abs(math.sin(t * 5.6))
    if c == "gancho":   # gancho: o aparelho de perto, tocando, o fone trepidando no gancho
        u = su(t / C_RUA); Pq((mix(.27, .3, u), 1.55, mix(1.98, 2.06, u)), (.38, 1.52, 2.42), mix(.82, .76, u))
    elif c == "rua":    # andando pela calçada; o orelhão lá na esquina, embaixo do poste
        u = su((t - C_RUA) / (C_CHEGA - C_RUA)); Pq((mix(-.2, 0, u), 1.62 + bob(), mix(-3.4, -1.9, u)), (mix(.75, .55, u), 1.45, 2.3), mix(1.0, .95, u))
    elif c == "chega":
        u = su((t - C_CHEGA) / (C_AVISO - C_CHEGA)); Pq((mix(.1, .42, u), 1.6 + bob() * .6, mix(.55, 1.55, u)), (.5, 1.55, 2.4), mix(1.0, .95, u))
    elif c == "aviso":  # o papel colado no aparelho: tempo de ler
        u = su((t - C_AVISO) / (C_TOCA - C_AVISO)); Pq((.5, 1.625, mix(2.03, 2.06, u)), (.5, 1.605, 2.394), mix(.98, .94, u))
    elif c == "toca":   # ele toca
        u = su((t - C_TOCA) / (C_PARADO - C_TOCA)); Pq((mix(.2, .24, u), 1.5, mix(1.82, 1.9, u)), (.38, 1.48, 2.42), mix(.9, .82, u))
    elif c == "parado": # você fica parado, longe, sem respirar alto
        u = su((t - C_PARADO) / (C_PAROU - C_PARADO)); Pq((mix(-.35, -.3, u), 1.58, mix(.45, .6, u)), (.45, 1.4, 2.3), mix(.95, .88, u))
    elif c == "parou":  # parou: o fone no gancho, de perto
        u = su((t - C_PAROU) / (C_CAI - C_PAROU)); Pq((mix(.16, .19, u), 1.52, mix(2.0, 2.06, u)), (.345, 1.5, 2.42), mix(.78, .72, u))
    elif c == "cai":    # o fone sai do gancho e cai pelo fio
        Pq((.05, 1.28, 1.35), (.42, 1.15, 2.4), 1.0)
    elif c == "balanca":# balançando, respirando; você chega perto
        u = su((t - C_BAL) / (C_SUSTO - C_BAL)); Pq((mix(.9, .78, u), mix(1.22, 1.08, u), mix(1.45, 1.75, u)), tuple(hc), mix(.95, .85, u))
    elif c in ("susto", "final"):   # ele vem na sua direção: a grade enche a tela
        u = su((t - SUSTO + .05) / .18); e0 = A + OFF + (LR + .21) * dire(fi(min(t, SUSTO - .05))); alvo = tuple(e0 + (EAR - e0) * u)
        Pq(tuple(CAM_S + np.array([0, .03, -.06]) * (1 - u)), alvo, .92)
        if t >= SUSTO: s = t - SUSTO; q["roll"] += .07 * math.sin(s * 47) * math.exp(-s * 3); q["yaw"] += .04 * math.sin(s * 39) * math.exp(-s * 3)
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov hx hy hz ayx ayy ayz azx azy azz ring luz grao".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"tocou.", "atende.", "gancho."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("AGORA ELE", 840, 124, "#f3efe2"), ("ESCUTA VOCÊ", 1000, 122, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        if t >= PRETO + .75:
            for tx, y in (("VOCÊ FICARIA", 1230), ("EM SILÊNCIO?", 1320)): d.text((540, y), tx, font=fn(76), fill="#f3efe2", anchor="mm")
        return
    if t >= SUSTO - .4 and t < PRETO: return   # silêncio e o susto: nada por cima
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


CENAS = [("gancho", 0), ("rua", C_RUA), ("chega", C_CHEGA), ("aviso", C_AVISO), ("toca", C_TOCA), ("parado", C_PARADO), ("parou", C_PAROU), ("cai", C_CAI), ("balanca", C_BAL), ("susto", C_SUSTO), ("final", PRETO)]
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
        if not q["_preto"] and SUSTO <= t < SUSTO + .08: im = Image.blend(im, Image.new("RGB", im.size, "#eef6ff"), .45 * (1 - (t - SUSTO) / .08))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(41); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def campainha(d):   # campainha de telefone antigo: martelo batendo em duas sinetas, ~20 vezes por segundo
        x = T_(d); fs = ((1046, 1.), (1397, .75), (2610, .35), (3790, .2), (5230, .1)); ph = (x * 20) % 1; lado = (np.floor(x * 20) % 2)
        env = np.exp(-ph * 5.5); s = sum(a * np.sin(2 * np.pi * f * (1 + .012 * lado) * x) for f, a in fs) * env + .25 * nor(rui(d, 2500, 9000)) * np.exp(-ph * 40)
        return bordas(nor(s), .005, .03)
    def chiado(d): x = T_(d); return bordas(nor(rui(d, 350, 3400) * (.75 + .25 * np.sin(2 * np.pi * 3.1 * x)) + .2 * nor(rui(d, 3000, 7000))), .15, .02)
    def folego(d):   # respiração dentro do fone: puxa devagar, solta; passa pela banda de telefone
        x = T_(d); c = x / 1.55 % 1; env = np.where(c < .5, np.maximum(0, np.sin(np.pi * c / .5)) ** 1.5, .8 * np.maximum(0, np.sin(np.pi * (c - .5) / .5)) ** 1.2)
        return bordas(nor(nor(rui(d, 320, 2600)) * (1 + .5 * np.sin(2 * np.pi * 47 * x)) * env), .05, .02)
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(mu, e("drone", D, 37), 0, .05); poe(mu, e("sopro", D), 0, .07)
    x = T_(D); poe(mu, nor(np.sin(2 * np.pi * 120 * x) + .5 * np.sin(2 * np.pi * 240 * x)) * .5, 0, .012)   # o zumbido do poste
    for c in np.arange(4.3, D, 3.7): poe(fx, e("quique") * .3, c, .05)   # pingo caindo do poste
    poe(fx, campainha(C_RUA), 0, .45)
    for x0 in np.arange(C_RUA + .1, C_AVISO, .52): poe(fx, e("pisada") + .3 * nor(rui(.16, 2500, 8000)) * np.exp(-T_(.16) * 30), x0, .2)   # passos na calçada molhada
    poe(fx, clique(900) * .4, C_TOCA - .1, .0)
    for a, b in TOQ: poe(fx, campainha(b - a), a, .6)
    poe(fx, clique(1500), SAI + .02, .55)                   # o fone solta do gancho
    poe(fx, e("estalo") * .6, SAI + .5, .5); poe(fx, e("quique"), SAI + .52, .35)   # chega no fim do fio, bate no pé
    poe(fx, chiado(SUSTO - SAI - .55), SAI + .55, .22); poe(fx, folego(SUSTO - SAI - 1.0) * np.linspace(.6, 1.2, int((SUSTO - SAI - 1.0) * SR)), SAI + 1.0, .5)
    cala = np.ones(N); i0, i1 = int((SUSTO - .37) * SR), int((SUSTO - .02) * SR); cala[i0:i1] = .0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; mu *= cala
    st = PRETO - SUSTO + .05; poe(fx, chiado(st) * np.linspace(1, .6, int(st * SR)), SUSTO, 1.4); poe(fx, np.tanh(folego(st) * 4), SUSTO + .02, 1.0)   # o chiado estoura
    poe(fx, e("baque", 40), SUSTO, 1.2); poe(fx, e("estalo"), SUSTO + .01, .9); poe(fx, e("agudo", .35) * .5, SUSTO + .02, .35)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .4, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .45 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = SAI + 1.6; q0 = par(tq); q0.update(grao=.02, _preto=False, cx=.0, cy=1.3, cz=1.15, fov=1.0)
    q0["yaw"], q0["pitch"] = olha((.0, 1.3, 1.15), (.44, 1.02, 2.4)); q0["ring"] = .8
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("SE ELE TOCAR", 1450, 118, "#fff8e6"), ("NÃO ATENDA", 1600, 136, "#ff3a2e"), ("NÃO FALE NADA", 1765, 110, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
