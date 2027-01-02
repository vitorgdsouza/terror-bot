"""A RODOVIÁRIA DE MADRUGADA (isca, Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640; aqui entram câmera, tempo, legenda e o som.
Regra escrita (papel colado no vidro do guichê fechado): "O ônibus das 3h10 não para aqui. Se ele parar, não suba."
Três da manhã, plataforma vazia, a sua mochila vermelha no banco. Às 3h10 ele chega e para: vazio, aceso, sem motorista, de porta aberta.
Você não sobe. A porta fecha, ele sai... e na última janela, sentado, está alguém de capuz mostarda com a mochila vermelha no colo.
Ele vira o capuz para você. Cartela: SE NÃO FOI VOCÊ QUE SUBIU... QUEM FICOU?"""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.15, n2=.15, n3=.2, n4=.2, n5=.2); RIT = 1.1; FIM = 1.85
QUEBRA = dict(n3=("ele", .45))   # silêncio a mais antes de "ele parou": o ônibus entrando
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
    if id_ in QUEBRA:   # abre um silêncio no meio da fala (antes da palavra pedida)
        pw, ins = QUEBRA[id_]; j = next(k for k, z in enumerate(ws) if z.lower().strip(".,") == pw); cut = w[j] - .12
        if a is not None: i0 = int(cut * SR); a = np.concatenate([a[:i0], np.zeros(int(ins * SR), np.float32), a[i0:]]); d = len(a) / SR
        else: d += ins
        w = [x + (ins if k >= j else 0) for k, x in enumerate(w)]
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += 1.15   # tempo de ler o papel
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
GX, GZ, XB = -5.5, -2.2, 1.6
C_PLAT = pal("n1", "rodoviária") - .08           # a plataforma vazia, a sua mochila no banco
C_GUICHE = S("n2") - .1                          # indo até o guichê (o seu reflexo no vidro)
LE = (E("n2") + .05, E("n2") + 1.15)              # tempo de ler o papel (sem legenda)
C_AVISO = LE[0] - .35
C_RELOGIO = LE[1]                                # o relógio vira 3h10; lá no fundo, faróis
MIN10 = pal("n3", "dez") - .25
C_CHEGA = pal("n3", "ele") - .75                 # ele entra na plataforma
PARA = pal("n3", "parou") + .15                  # e para
C_JANELAS = S("n4") - .1                         # vazio, aceso
C_PORTA = pal("n4", "de") - .2; ABRE = C_PORTA + .08   # de porta aberta
C_ESPERA = S("n5") - .12                         # você não sobe: dá um passo para trás
FECHA = E("n5") - .05; T_SAI = FECHA + .55       # a porta fecha, ele sai
C_SAI = FECHA + .5
C_SUSTO = C_SAI + .95                            # a última janela passa: alguém de capuz mostarda, a mochila vermelha no colo
VIRA = C_SUSTO + .5                              # o capuz vira para você
PRETO = VIRA + 1.25
CARTA = [PRETO + .3 + k * .35 for k in range(3)]
D = PRETO + FIM
BZ0 = 4.55                                       # o ônibus parado: a porta em z=-.5, a última fileira em z=9.7
ZS = 6.2                                         # onde você está no plano do susto


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def onibus(t):   # posição (z do centro) do ônibus
    if t < PARA: s = PARA - t; return BZ0 + 2.6 * s * s + 1.4 * s ** 3
    if t < T_SAI: return BZ0
    if shot(t) in ("susto", "final"): return ZS - 5.15 + 1.0 * (VIRA + .3 - t)   # corte: já é a última janela passando
    s = t - T_SAI; return BZ0 - .9 * s * s


def giro(t):     # a cabeça: olhando o celular; vira para você e acompanha enquanto passa
    if t < VIRA: return 0.
    zj = onibus(t) + 5.15; return su((t - VIRA) / .32) * (1. + math.atan2(ZS - zj, 2.2) / 1.45)


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    fl = 1. if (math.sin(t * 7.1) + math.sin(t * 17.3)) < 1.35 else .15      # a lâmpada do guichê falhando
    c = shot(t); bz = onibus(t)
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.0, bz=bz, bon=1. if t >= C_RELOGIO else 0., farol=1., porta=0., pz=0., cab=0., cel=0., neon=fl, rel=9 + (t - C_RELOGIO + 48) / 60, eu=0., freio=0., grao=.05)
    if t >= MIN10: q["rel"] = 10 + (t - MIN10) / 60
    if C_CHEGA - .6 < t < PARA + .4 or T_SAI - .1 < t: q["freio"] = 1.
    if t >= ABRE: q["porta"] = su((t - ABRE) / .55)
    if t >= FECHA: q["porta"] = 1 - su((t - FECHA) / .45)
    Pq = lambda cam, alvo, fov: q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=olha(cam, alvo)[0] + .01 * r(3, 1.1), pitch=olha(cam, alvo)[1] + .01 * r(4, 1.3), fov=fov)
    bob = lambda: .02 * abs(math.sin(t * 5.6))
    if c == "gancho":     # o papel de perto, de lado, a lâmpada piscando em cima
        u = su(t / C_PLAT); Pq((mix(GX + .36, GX + .5, u), mix(1.66, 1.55, u), mix(GZ + .42, GZ + .26, u)), (GX + .045, mix(1.56, 1.47, u), GZ + mix(.02, -.01, u)), mix(.66, .70, u)); q['roll'] += mix(-.09, -.03, u)
    elif c == "plataforma":   # sentado no banco: a sua mochila do lado, a plataforma vazia, o relógio
        u = su((t - C_PLAT - .3) / (C_GUICHE - C_PLAT - .5)); Pq((-2.72, 1.2, .55), (mix(-2.95, .2, u), mix(.62, 1.5, u), mix(1.35, 5.2, u)), mix(1.0, 1.08, u))
    elif c == "guiche":   # andando até o guichê; no vidro escuro, o seu reflexo
        u = su((t - C_GUICHE) / (C_AVISO - C_GUICHE)); Pq((mix(-3.15, -4.35, u), 1.62 + bob(), mix(GZ + .75, GZ + .12, u)), (GX, mix(1.6, 1.57, u), GZ + mix(.2, 0, u)), mix(1.0, .92, u))
    elif c == "aviso":    # o papel: tempo de ler
        u = su((t - C_AVISO) / (LE[1] - C_AVISO)); Pq((GX + .045 + mix(.82, .76, u), 1.57, GZ + .01), (GX, 1.57, GZ), .62)
    elif c == "relogio":  # o relógio vira 3h10; lá no fundo, os faróis vindo
        u = su((t - C_RELOGIO) / (C_CHEGA - C_RELOGIO)); Pq((-2.3, 1.6, -1.6), (mix(-1.6, -.9, u), mix(2.75, 1.9, u), mix(2.0, 6, u)), mix(.82, .95, u))
    elif c == "chega":    # ele entra e para na sua frente
        u = su((t - C_CHEGA) / (C_JANELAS - C_CHEGA)); zf = bz - 6.0; Pq((mix(-.3, -.42, u), 1.58, -4.7), (mix(1.5, 1.3, u), mix(1.25, 1.5, u), zf + 1.2), mix(1.0, .92, u))
    elif c == "janelas":  # vazio, aceso: as poltronas pela janela
        u = su((t - C_JANELAS) / (C_PORTA - C_JANELAS)); Pq((-1.3, 1.7, mix(1.6, 2.2, u)), (.6, 1.85, mix(3.6, 4.2, u)), .85)
    elif c == "porta":    # a porta abre sozinha; ninguém ao volante
        u = su((t - C_PORTA) / (C_ESPERA - C_PORTA)); Pq((-1.75, 1.6, mix(.25, .15, u)), (.9, mix(1.55, 1.6, u), -.75), mix(.95, .9, u))
    elif c == "espera":   # você não sobe: um passo para trás
        u = su((t - C_ESPERA) / (C_SAI - C_ESPERA)); Pq((mix(-1.9, -2.55, u), 1.6 - .05 * u, mix(.2, .45, u)), (.6, 1.5, -.6), mix(.92, 1.0, u))
    elif c == "sai":      # ele vai embora; você olha o banco: a sua mochila não está mais lá
        u = su((t - C_SAI) / (C_SUSTO - C_SAI)); Pq((mix(-2.62, -2.68, u), mix(1.5, 1.42, u), mix(.42, .5, u)), (-2.94, .6, 1.38), mix(1.0, .9, u))   # o mesmo enquadramento do começo, agora sem ela
    elif c in ("susto", "final"):   # a última janela passa devagar: ele está sentado ali e vira o capuz para você
        zj = bz + 5.15; Pq((-1.45, 1.72, ZS), (.8, 2.0, zj - .02), .57)
        if t >= VIRA:
            s = t - VIRA; q["roll"] += .03 * math.sin(s * 41) * math.exp(-s * 4); q["pitch"] += .02 * math.sin(s * 33) * math.exp(-s * 4)
    if c in ("susto", "final"): q.update(pz=1., cab=giro(t), cel=1.)
    if t >= C_SAI: q["eu"] = 2.   # o banco vazio
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov bz bon farol porta pz cab cel neon rel eu freio grao".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"parou.", "aberta.", "sobe."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .3:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("SE NÃO FOI VOCÊ", 760, 92, "#f3efe2"), ("QUE SUBIU...", 880, 92, "#f3efe2")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        if t >= CARTA[1]: d.text((540 + dx, 1040 + dy), "QUEM FICOU?", font=fn(122), fill="#e3352c", anchor="mm")
        if t >= CARTA[2]:
            for tx, y in (("VOCÊ TERIA", 1250), ("SUBIDO?", 1340)): d.text((540, y), tx, font=fn(74), fill="#f3efe2", anchor="mm")
        return
    if t >= C_SAI + .2 and t < PRETO: return   # silêncio e o susto: nada por cima
    if LE[0] <= t < LE[1]: return   # quem fala aqui é o papel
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


CENAS = [("gancho", 0), ("plataforma", C_PLAT), ("guiche", C_GUICHE), ("aviso", C_AVISO), ("relogio", C_RELOGIO), ("chega", C_CHEGA), ("janelas", C_JANELAS), ("porta", C_PORTA), ("espera", C_ESPERA), ("sai", C_SAI), ("susto", C_SUSTO), ("final", PRETO)]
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
    N = int(D * SR) + SR; r = np.random.default_rng(43); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def motor_(d, f0, f1):   # o diesel: ronco grave que muda de giro
        x = T_(d); f = np.linspace(f0, f1, len(x)); ph = 2 * np.pi * np.cumsum(f) / SR
        return bordas(nor(np.sign(np.sin(ph)) * .35 + np.sin(ph * .5) * .6 + np.sin(ph * 2.02) * .25 + nor(rui(d, 40, 260)) * .8) * (.8 + .2 * np.sin(ph / 7)), .3, .3)
    def ar(d, a=.01, b=.25):  # ar comprimido: freio e porta
        x = T_(d); return bordas(nor(rui(d, 1800, 9000)) * np.exp(-x * 1.8 / d), a, b)
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(mu, e("drone", D, 41), 0, .05); poe(mu, e("neon", D), 0, .022)   # o zumbido das lâmpadas
    x = T_(D); poe(mu, nor(rui(D, 60, 300)) * .4, 0, .03)
    for c in np.arange(C_RELOGIO + .25, C_CHEGA, 1.0): poe(fx, clique(3200) * .25, c, .25)   # o ponteiro dos segundos
    poe(fx, clique(1800), MIN10, .55)                                                       # 3h10
    for x0 in np.arange(C_GUICHE + .1, C_AVISO, .5): poe(fx, e("pisada"), x0, .22)
    # o ônibus: vem de longe, freia, fica ligado, a porta abre e fecha, sai
    ch = PARA - C_RELOGIO; m1 = motor_(ch, 26, 19) * np.linspace(.05, 1, int(ch * SR)) ** 1.6; poe(fx, m1, C_RELOGIO, .5)
    poe(fx, ar(.9, .01, .4), PARA - .05, .4); poe(fx, e("baque", 55) * .5, PARA - .05, .3)
    li = T_SAI - PARA; poe(fx, motor_(li, 17, 17), PARA, .32)
    poe(fx, ar(.55, .005, .2), ABRE, .3); poe(fx, e("baque", 90) * .4, ABRE + .5, .3)
    poe(fx, ar(.5, .005, .2), FECHA, .3); poe(fx, e("baque", 80) * .6, FECHA + .42, .4)
    sa = C_SUSTO - T_SAI + .6; poe(fx, motor_(sa, 17, 28) * np.linspace(1, .6, int(sa * SR)), T_SAI, .45)
    # silêncio antes do susto: tudo some, fica só um ronco abafado
    cala = np.ones(N); i0, i1 = int((C_SUSTO + .05) * SR), int((VIRA - .02) * SR); cala[i0:] = .12; cala = np.convolve(cala, np.ones(2205) / 2205, "same"); fx *= cala; mu *= np.maximum(cala, .5)
    poe(fx, motor_(PRETO - C_SUSTO, 22, 24) * .15, C_SUSTO, .25)
    st = PRETO - VIRA; poe(fx, e("baque", 38), VIRA, 1.2); poe(fx, e("estalo"), VIRA + .01, .7); poe(fx, e("agudo", st) * np.linspace(1, .4, int(st * SR)), VIRA + .02, .28)
    poe(fx, e("sopro", st) * np.linspace(.3, 1, int(st * SR)), VIRA, .35)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .06); poe(fx, e("pulso"), PRETO + .4, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .45 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = VIRA + .5; q0 = par(tq); q0.update(grao=.02, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("O ÔNIBUS DAS 3H10", 1440, 82, "#fff8e6"), ("PAROU.", 1590, 150, "#ff3a2e"), ("NÃO SUBA.", 1760, 118, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
