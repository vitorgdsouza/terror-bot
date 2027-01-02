"""O CAIXA 24 H (isca, Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640; aqui entram câmera, tempo, legenda e o som.
Regra escrita (adesivo ao lado da câmera do caixa): "se a tela pedir para você olhar para a câmera, cancele". 3h da manhã,
cabine de autoatendimento sem nome de banco. A tela pede; você olha e não cancela. A câmera tira a foto no flash e o caixa imprime
o comprovante sozinho: PESSOAS NA CABINE: 2, e na foto, atrás de você, alguém em pé. Sem rosto."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.3, n2=.15, n3=.35, n4=.2, n5=.3); RIT = 1.06; FIM = 1.9
FONTES = [P / "cena.c", P / "texturas.py"]


def ler(arq):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={RIT}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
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
    if id_ == "n2": t += 2.0   # tempo de ler o adesivo
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
AX = -.40; LX = AX - .03; LEN = (LX, 1.70, 2.52); ADES = (AX + .15, 1.70, 2.519); TELA = (LX, 1.30, 2.53); TECLA = (AX + .08, 1.03, 2.315)
SL = (AX + .27, 1.12, 2.494); RK = 1.1; RL = .24
C_ENTRA = pal("n1", "caixa") - .05                # a cabine vista da calçada; você entra pela porta aberta
C_CHEGA = S("n2") - .1                            # no caixa: a tela, e a câmera com o adesivo do lado
LE = (E("n2") + .05, E("n2") + 2.0)              # tempo de ler o adesivo (sem legenda)
C_AVISO = LE[0] - .3
C_TELA = LE[1]                                    # AGUARDE... e a tela pede
OLHE = pal("n3", "pediu") - .05
C_OLHA = S("n4") - .1                             # você olha para a câmera
C_CANC = pal("n4", "não") - .3                    # a tecla vermelha acesa, e você não aperta
C_FOTO = S("n5") - .12                            # de volta na câmera: o flash
FLASH = pal("n5", "foto") + .05
IMP = FLASH + .45; DUR = 2.7                      # imprimindo (de baixo para cima: o rodapé, a foto, o cabeçalho)
C_IMPR = FLASH + .32
C_PERTO = IMP + 1.05                              # de perto, a foto saindo do caixa
SUSTO = IMP + DUR + .4                           # a foto inteira: tem alguém atrás de você
C_SUSTO = SUSTO - .02
PRETO = SUSTO + 1.2
CARTA = [PRETO + .3 + k * .3 for k in range(3)]
D = PRETO + FIM
# onde a outra pessoa saiu na foto (coordenadas do comprovante, 160x480): a cabeça e o peito
SOMBRA_U, SOMBRA_W = .33, .39


def rec(t): return 0. if t < IMP else RL * min(1, (t - IMP) / DUR)


def ponto(u, w, L=RL):   # um ponto do comprovante (u: 0-1 na largura; w: 0-1 de cima para baixo) e a normal do papel
    s = w * RL - RL + L; y = SL[1] - RK * s * s; n = np.array([0, 1, -2 * RK * s]); n /= np.linalg.norm(n)
    return np.array([SL[0] - .038 + u * .076, y, SL[2] - s]), n


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def tela_de(t):
    if t < C_ENTRA: return 3
    if t < C_TELA + .1: return 1
    if t < OLHE: return 2
    if t < IMP - .15: return 3
    return 4


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    fl = 1 - .45 * (math.sin(t * 7.3) * math.sin(t * 2.9) > .82) - .3 * (math.sin(t * 31) > .97)   # a fluorescente falhando
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.0, tela=tela_de(t), fase=t - (OLHE if t >= OLHE else 0), rec=rec(t), flash=0., luz=fl, grao=.05, modo=0, tecla=0.)
    if FLASH <= t < FLASH + .35: q["flash"] = 1.0 * math.exp(-(t - FLASH) * 9)
    if C_CANC <= t < C_FOTO: q["tecla"] = .55 + .45 * math.sin((t - C_CANC) * 9)
    if t >= OLHE and t < IMP: q["tecla"] = max(q["tecla"], .25)
    c = shot(t); Pq = lambda cam, alvo, fov: q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=olha(cam, alvo)[0] + .01 * r(3, 1.1), pitch=olha(cam, alvo)[1] + .01 * r(4, 1.3), fov=fov)
    bob = lambda: .02 * abs(math.sin(t * 5.6))
    if c == "gancho":   # a tela pedindo, de perto; a câmera e o adesivo em cima
        u = su(t / C_ENTRA); Pq((mix(LX + .05, LX + .04, u), 1.42, mix(1.84, 1.9, u)), (LX + .04, 1.40, 2.52), 1.1)
    elif c == "entra":  # da calçada para dentro da cabine, pela porta aberta
        u = su((t - C_ENTRA) / (C_CHEGA - C_ENTRA)); Pq((mix(.15, -.22, u), 1.63 + bob(), mix(-1.7, 1.15, u)), (mix(0, AX, u), 1.3, 2.5), mix(1.05, .98, u))
    elif c == "chega":  # na frente do caixa: a tela, e sobe para a câmera e o adesivo
        u = su((t - C_CHEGA) / (C_AVISO - C_CHEGA)); Pq((mix(-.34, -.33, u), 1.62, mix(1.62, 1.78, u)), (mix(LX, AX + .03, u), mix(1.3, 1.42, u), 2.52), mix(1.0, .96, u))
    elif c == "aviso":  # o adesivo: tempo de ler (a lente com a luz vermelha no canto)
        u = su((t - C_AVISO) / (C_TELA - C_AVISO)); Pq((AX + .12, 1.69, mix(2.06, 2.09, u)), (AX + .12, 1.695, 2.519), .8)
    elif c == "tela":   # AGUARDE... e a tela pede
        u = su((t - C_TELA) / (C_OLHA - C_TELA)); Pq((mix(LX + .06, LX + .04, u), 1.52, mix(1.86, 1.94, u)), (LX, 1.33, 2.52), mix(.92, .86, u))
    elif c == "olha":   # você olha para a câmera; ela chega perto
        u = su((t - C_OLHA) / (C_CANC - C_OLHA)); Pq((LX + .005, mix(1.64, 1.68, u), mix(2.02, 2.24, u)), LEN, mix(.9, .72, u))
    elif c == "cancela":# a tecla vermelha acesa, logo ali; você não aperta
        u = su((t - C_CANC) / (C_FOTO - C_CANC)); Pq((mix(AX - .02, AX + .01, u), mix(1.42, 1.38, u), mix(1.98, 2.02, u)), (TECLA[0] - .02, TECLA[1], TECLA[2] + .02), mix(.75, .68, u))
    elif c == "foto":   # de volta na câmera: o flash
        u = su((t - C_FOTO) / (C_IMPR - C_FOTO)); Pq((LX + .005, 1.68, mix(2.2, 2.27, u)), LEN, .7)
        if t >= FLASH: s = t - FLASH; q["roll"] += .05 * math.sin(s * 40) * math.exp(-s * 6)
    elif c == "imprime":# a boca do comprovante: o papel saindo; a tela: IMPRIMINDO
        u = su((t - C_IMPR) / (C_PERTO - C_IMPR)); Pq((mix(AX - .06, AX - .04, u), mix(1.5, 1.47, u), mix(1.7, 1.78, u)), (mix(AX + .02, AX + .025, u), mix(1.23, 1.2, u), 2.48), 1.02)
    elif c == "perto":  # de perto: a foto saindo, de baixo para cima
        L = rec(t); s = max(.03, L * .55); pc, n = ponto(.5, (s + RL - L) / RL, L); u = su((t - C_PERTO) / (C_SUSTO - C_PERTO))
        cam = pc + n * mix(.2, .16, u) + np.array([0, .02, -.06]); Pq(tuple(cam), tuple(pc), mix(.62, .58, u))
    elif c in ("susto", "final"):   # a foto inteira: tem alguém atrás de você
        pc, n = ponto(SOMBRA_U, SOMBRA_W); s = t - SUSTO; u = su(s / .16)
        a0, _ = ponto(.5, .5); alvo = a0 + (pc - a0) * u; cam = pc + n * mix(.19, .14, su(s / 1.2)) + np.array([0, .0, -.035])
        Pq(tuple(cam), tuple(alvo), mix(.55, .5, u))
        q["roll"] += .06 * math.sin(s * 47) * math.exp(-s * 3); q["yaw"] += .03 * math.sin(s * 39) * math.exp(-s * 3)
        q["luz"] = .6 if int(t * 17) % 4 == 0 else 1.0
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov tela fase rec flash luz grao modo tecla".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"pediu.", "cancela.", "imprimiu."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .3:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("TINHA ALGUÉM", 840, 118, "#f3efe2"), ("ATRÁS DE VOCÊ", 1000, 112, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        if t >= PRETO + .7:
            for tx, y in (("VOCÊ TERIA", 1230), ("CANCELADO?", 1320)): d.text((540, y), tx, font=fn(80), fill="#f3efe2", anchor="mm")
        return
    if t >= IMP + .3 and t < PRETO: return   # o comprovante saindo e o susto: nada por cima
    if LE[0] <= t < LE[1]: return   # quem fala aqui é o adesivo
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


CENAS = [("gancho", 0), ("entra", C_ENTRA), ("chega", C_CHEGA), ("aviso", C_AVISO), ("tela", C_TELA), ("olha", C_OLHA), ("cancela", C_CANC), ("foto", C_FOTO), ("imprime", C_IMPR), ("perto", C_PERTO), ("susto", C_SUSTO), ("final", PRETO)]
_M = []
FW, FH = 222, 372   # a foto (vai reduzida para 148x248 no comprovante)


def foto_par():   # a câmera do caixa, no flash, olhando para você e para a porta
    cam = (LX, 1.70, 2.487); y, p = olha(cam, (AX + .02, 1.47, 0))
    return dict(t=FLASH, cx=cam[0], cy=cam[1], cz=cam[2], yaw=y, pitch=p, roll=0, fov=1.45, tela=3, fase=0, rec=0, flash=.6, luz=1.0, grao=.0, modo=1, tecla=0)


def motor():  # compila uma vez por execução; tira a foto com a própria cena e imprime no comprovante
    if not _M:
        m = Path(tempfile.mkdtemp()); subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-Wno-unused-result", str(P / "cena.c"), "-lm", "-o", str(m / "cena")], check=True)
        subprocess.run([sys.executable, str(P / "texturas.py"), str(m / "tx")], check=True)
        q = foto_par(); fo = subprocess.run([str(m / "cena"), str(FW), str(FH), str(m / "tx")], input=(" ".join(f"{q[k]:.5f}" for k in K) + "\n").encode(), capture_output=True, check=True).stdout
        (m / "foto.rgb").write_bytes(fo); subprocess.run([sys.executable, str(P / "texturas.py"), str(m / "tx"), str(m / "foto.rgb"), str(FW), str(FH)], check=True); _M.append(m)
    return _M[0]


def quadros(ts):
    m = motor(); tmp = Path(tempfile.mkdtemp())
    ps = [par(t) for t in ts]; ent = tmp / "in"; ent.write_text("\n".join(" ".join(f"{q[k]:.5f}" for k in K) for q in ps if not q["_preto"]) + "\n")
    pr = subprocess.Popen([str(m / "cena"), str(W), str(H), str(m / "tx")], stdin=open(ent), stdout=subprocess.PIPE)
    for t, q in zip(ts, ps):
        im = Image.new("RGB", (1080, 1920), "#050506") if q["_preto"] else Image.frombytes("RGB", (W, H), pr.stdout.read(W * H * 3)).resize((1080, 1920), Image.NEAREST)
        if not q["_preto"] and FLASH <= t < FLASH + .12: im = Image.blend(im, Image.new("RGB", im.size, "#ffffff"), .85 * (1 - (t - FLASH) / .12))
        if not q["_preto"] and SUSTO <= t < SUSTO + .07: im = Image.blend(im, Image.new("RGB", im.size, "#eef6ff"), .4 * (1 - (t - SUSTO) / .07))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(43); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def bipe(f=1850, d=.14): x = T_(d); return bordas(nor(np.sign(np.sin(2 * np.pi * f * x)) * .4 + np.sin(2 * np.pi * f * x)), .004, .02)
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def carga(d):   # o flash carregando: um apito fino subindo
        x = T_(d); f = 2600 + 5200 * (x / d) ** 1.6; return bordas(nor(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (x / d) ** 1.5, .05, .005)
    def impressora(d):   # cabeça térmica: um chiado áspero que anda em passos, e o motor do papel
        x = T_(d); pas = (np.sin(2 * np.pi * 38 * x) > 0).astype(float) * .6 + .4; return bordas(nor(nor(rui(d, 1400, 5200)) * pas * (1 + .3 * np.sin(2 * np.pi * 7 * x)) + .6 * nor(np.sign(np.sin(2 * np.pi * 95 * x)) * .3 + rui(d, 80, 400))), .02, .04)
    def zumbido(d): x = T_(d); return nor(np.sin(2 * np.pi * 120 * x) + .5 * np.sin(2 * np.pi * 240 * x) + .25 * np.sign(np.sin(2 * np.pi * 120 * x)))
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(mu, e("drone", D, 41), 0, .05); poe(mu, e("sopro", D), 0, .05)
    z = zumbido(D)
    for k in range(0, len(z), 2205):   # o zumbido da fluorescente acompanha a falha da luz
        tt = k / SR; z[k:k + 2205] *= .4 + .6 * par(tt)["luz"] if tt < PRETO else 0
    poe(mu, z, 0, .022)
    for c in np.arange(.7, C_ENTRA, .9): poe(fx, bipe(1850, .1), c, .08)      # a tela pedindo, no gancho
    for x0 in np.arange(C_ENTRA + .15, C_CHEGA + .3, .5): poe(fx, e("pisada"), x0, .22)   # passos da calçada para dentro
    poe(fx, bipe(1500, .12), C_TELA + .12, .2); poe(fx, bipe(1500, .12), OLHE, .28); poe(fx, bipe(2100, .12), OLHE + .16, .28)
    for c in np.arange(OLHE + .7, FLASH - .4, .55): poe(fx, bipe(2100, .05), c, .06)   # bipe baixo enquanto pede
    poe(fx, carga(.9), FLASH - .9, .12); poe(fx, clique(3000), FLASH, .7); poe(fx, e("estalo"), FLASH, .35)
    poe(fx, impressora(DUR), IMP, .32); poe(fx, clique(900), IMP + DUR, .5)   # imprime e corta o papel
    cala = np.ones(N); i0, i1 = int((SUSTO - .38) * SR), int((SUSTO - .02) * SR); cala[i0:i1] = .0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; mu *= .12 + .88 * cala
    poe(fx, e("baque", 38), SUSTO, 1.2); poe(fx, e("estalo"), SUSTO + .01, .9); poe(fx, e("agudo", .4) * .5, SUSTO + .02, .35)
    st = PRETO - SUSTO; poe(fx, nor(rui(st, 300, 4000)) * np.linspace(.9, .2, int(st * SR)), SUSTO, .35); poe(fx, e("respira", st), SUSTO + .05, .35)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .4, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .45 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = SUSTO + .6; q0 = par(tq); pc, n = ponto(SOMBRA_U, SOMBRA_W); a0, _ = ponto(.5, .42); cam = a0 + n * .2 + np.array([0, .0, -.05])
    q0.update(grao=.02, _preto=False, cx=cam[0], cy=cam[1], cz=cam[2], fov=.62, roll=0, luz=1.0); q0["yaw"], q0["pitch"] = olha(tuple(cam), tuple(a0))
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("A TELA PEDIU", 1440, 120, "#fff8e6"), ("PRA OLHAR", 1590, 136, "#ff3a2e"), ("PRA CÂMERA", 1745, 124, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
    im.save(arq, quality=92)


if __name__ == "__main__":
    print("duração", round(D, 2), {n: round(a, 2) for n, a in CENAS})
    if sys.argv[1] == "meio": print(" ".join(f"{(a + ([b for _, b in CENAS[i + 1:]] or [D])[0]) / 2:.2f}" for i, (_, a) in enumerate(CENAS)))
    elif sys.argv[1] == "thumb": thumb(sys.argv[2])
    elif sys.argv[1] == "foto":
        m = motor(); Image.frombytes("RGB", (FW, FH), (m / "foto.rgb").read_bytes()).save(sys.argv[2]); subprocess.run([sys.executable, str(P / "texturas.py"), str(m / "tx2"), str(m / "foto.rgb"), str(FW), str(FH), sys.argv[2] + "_tx"], check=True)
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
