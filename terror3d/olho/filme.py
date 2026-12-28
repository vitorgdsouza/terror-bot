"""O OLHO MÁGICO (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda e som.
Regra escrita (o bilhete): "olhe pelo olho mágico, nunca abra, ele não vê você". O final quebra a última linha."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.95, n2=.9, n3=1.3, n4=.9, n5=1.5, n6=1.0, n7=1.3, n8=1.15); RIT = 1.03; FIM = 1.9
FONTES = [P / "cena.c", P / "bilhete.py"]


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
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
BAT1 = [0.05, .36, .67]                       # as três batidas do começo
NOTA = S("n2") - .35                           # a câmera vai até o bilhete
SOBE = S("n3") - .1                            # sobe até o olho mágico
LENTE = E("n3") + .55                          # corte para a lente
BAT2 = [S("n5") - .95 + k * .31 for k in range(3)]
AP = [S("n6") + .25 + k * X["n6"]["d"] * .3 for k in range(3)]  # o sensor apaga as luzes de longe para perto
PRETO_OLHO = S("n7") + X["n7"]["d"] * .78       # o último apaga: a lente fica preta (ele encostou)
DENTRO1 = (BAT2[0] - .15, BAT2[2] + .6)        # as batidas, vistas de dentro: a porta treme
DENTRO3 = (AP[2] - .25, S("n7") - .05)         # de dentro: a fresta de luz embaixo da porta, a última luz
DENTRO2 = (S("n8") - .15, E("n8") + .35)       # o bilhete de novo: ELE NÃO VÊ VOCÊ
ACENDE = DENTRO2[1]                            # de volta à lente: pele colada, olho fechado
ABRE = ACENDE + .75                            # a pálpebra abre: o susto
PRETO = ABRE + 1.25
CARTA = [PRETO + .35 + k * .3 for k in range(3)]  # três batidas na cartela
D = PRETO + FIM


def bate(t, bs):  # tremor da porta depois de cada batida
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=.014 * r(1, 1.3), cy=1.52 + .01 * r(2, 1.7), cz=-1.55, yaw=.02 * r(3, 1.1), pitch=-.02 + .012 * r(4, 1.4), roll=.012 * r(5, .9), fov=1.15,
             olho=0, iris=1, treme=0, luzCor=1, apaga=0, tom=.02, luzDentro=1.4, rosto=0, palp=0, luzRosto=0, grao=.05, fresta=1, pupila=1, olhoX=0, entre=0)
    if t < NOTA:  # a porta no escuro, a fresta de luz embaixo; a câmera chega mais perto
        u = su(t / NOTA); q.update(cz=mix(-1.9, -1.05, u), cy=mix(1.40, 1.48, u), pitch=mix(-.42, -.04, su((t - 1.6) / 2.6)) + .01 * r(4, 1.4), fov=mix(1.3, 1.15, u), treme=.006 * bate(t, BAT1), fresta=2 if t < 2.4 else 1)
        q["cy"] += .012 * bate(t, BAT1)
    elif t < SOBE:  # o bilhete, de perto
        u = su((t - NOTA) / 1.1); v_ = su((t - NOTA - .9) / (SOBE - NOTA - .9)); q.update(cz=mix(-1.05, -.40, u), cy=mix(1.48, 1.27, u) - .07 * v_, pitch=mix(-.04, .02, u) - .10 * v_ + .006 * r(4, 1.4), fov=mix(1.15, .74, u), cx=.006 * r(1, 1.3), yaw=.008 * r(3, 1.1))
    elif t < LENTE:  # sobe até a lente
        u = su((t - SOBE) / (LENTE - SOBE)); q.update(cz=mix(-.40, -.16, u), cy=mix(1.23, 1.55, u), cx=mix(0, 0, u) + .004 * r(1, 1.3) * (1 - u), yaw=.008 * r(3, 1.1) * (1 - u), pitch=mix(-.03, 0, u), fov=mix(.62, .55, u))
        if t > LENTE - .3: q["luzDentro"] = 1.4 * (1 - su((t - LENTE + .3) / .3))
    elif DENTRO1[0] <= t < DENTRO1[1] or DENTRO2[0] <= t < DENTRO2[1] or DENTRO3[0] <= t < DENTRO3[1]:  # cortes para dentro de casa
        if DENTRO3[0] <= t < DENTRO3[1]:
            u = su((t - DENTRO3[0]) / (DENTRO3[1] - DENTRO3[0])); q.update(cz=mix(-1.55, -1.30, u), cy=1.25, cx=.006 * r(1, 1.3), yaw=.01 * r(3, 1.1), pitch=-.33, fov=1.2, apaga=3, tom=.35, luzDentro=1.2, fresta=1)
        elif t < DENTRO1[1]:
            b = bate(t, BAT2); q.update(cz=-.62 + .004 * b, cy=1.40 + .01 * b, cx=.05 + .006 * r(1, 1.3), yaw=-.03 + .01 * r(3, 1.1), pitch=.06, fov=.95, roll=.015 * r(5, .9) + .01 * b, treme=.010 * b)
        else:
            u = su((t - DENTRO2[0]) / (DENTRO2[1] - DENTRO2[0])); q.update(cz=mix(-.36, -.27, u), cy=1.135 + .003 * r(2, 1.7), cx=.004 * r(1, 1.3), yaw=.006 * r(3, 1.1), pitch=-.01, fov=mix(.62, .50, u), luzCor=0, apaga=4, fresta=0, luzDentro=1.0)
        if t > S("n7"): q.update(luzCor=0, apaga=4)
        elif t > AP[0]: q["apaga"] = 3
    else:  # pela lente
        u = (t - LENTE); q.update(olho=1, cx=0, cy=1.55, cz=.066, yaw=.02 * r(3, 1.3), pitch=.015 * r(4, 1.1), roll=.02 * r(5, .7), iris=su(u / .45) * .98 + .02, fresta=0, luzDentro=0)
        # você mexe a cabeça na lente: esquerda, direita; depois das batidas, olha para baixo
        q["yaw"] += -.50 * su((u - .5) / .9) * (1 - su((u - 1.9) / .9)) + .42 * su((u - 1.9) / .9) * (1 - su((t - DENTRO1[0] + .6) / .5))
        q["yaw"] += -.45 * su((t - S("n6")) / .8) * (1 - su((t - S("n6") - 1.6) / .9)) + .40 * su((t - S("n6") - 1.6) / .9) * (1 - su((t - DENTRO3[1]) / .6))
        q["pitch"] += -.62 * su((t - DENTRO1[1] - .1) / .6) * (1 - su((t - S("n6") + .2) / .8))
        q["entre"] = su((t - S("n4")) / 3.0)     # a porta do fim do corredor se abre sozinha
        if t > S("n4") - .2: q["tom"] = .05
        for k, a in enumerate(AP):
            if t >= a: q["apaga"] = k + 1
            elif t > a - .35: q["apaga"] = k + .5   # pisca antes de apagar
        if t > S("n7"): q["tom"] = .25
        if t >= PRETO_OLHO: q.update(apaga=4, rosto=1, luzCor=0, tom=0, yaw=0, pitch=0, roll=0, luzRosto=.06)
        if t >= ACENDE:
            pis = 1 if (t > ABRE - .1 and (t - ABRE > .25 or int((t - ABRE) * 22) % 3)) else .45 * (.6 + .4 * math.sin((t - ACENDE) * 9))
            q.update(luzRosto=1.8 * pis, palp=su((t - ABRE) / .14), pupila=mix(1.3, .5, su((t - ABRE - .15) / .5)), olhoX=.05 * math.sin((t - ABRE) * 5) * cl((t - ABRE) * 2) * (1 - su((t - ABRE - .6) / .3)))
            if t > ABRE: s = 1 - su((t - ABRE) / .9); q["roll"] += .03 * math.sin(t * 61) * s; q["yaw"] += .02 * math.sin(t * 53) * s
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov olho iris treme luzCor apaga tom luzDentro rosto palp luzRosto grao fresta pupila olhoX entre".split()
fn = lambda z: ImageFont.truetype(str(R.parent / "assets/fontes/ArchivoBlack-Regular.ttf"), z)
FORTE = {"três", "três.", "Ninguém.", "vazio.", "preto.", "vê", "você."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(14 * b), int(9 * bate(t + .013, CARTA))
        for tx, y, z, c in (("ELE VIU", 880, 150, "#f3efe2"), ("VOCÊ", 1030, 170, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    for id_, _, _, _ in F:
        x = X[id_]
        if id_ == "n2" and t > S("n2") + .2: continue   # aqui quem fala é o bilhete
        if not (x["t"] - .02 <= t < x["t"] + x["d"] + .25): continue
        bl = []; b = []
        for k, (w, _) in enumerate(x["w"]):
            b.append(k)
            if len(b) >= 4 or sum(len(x["w"][j][0]) + 1 for j in b) >= 17 or w[-1] in ".,!?": bl.append(b); b = []
        if b: bl.append(b)
        k = max([i for i, q in enumerate(bl) if t - x["t"] >= x["w"][q[0]][1] - .04] or [0]); ws = [x["w"][j][0] for j in bl[k]]; tx = " ".join(ws).upper(); tx = tx if tx.endswith("...") else tx.rstrip(".,")
        z = 92
        while fn(z).getlength(tx) > 960: z -= 3
        d.text((540, 1600), tx, font=fn(z), fill="#ff4a3d" if any(w in FORTE for w in ws) else "#f6f1e2", stroke_width=11, stroke_fill="#0a0a0c", anchor="mm"); return


CENAS = [("porta", 0), ("bilhete", NOTA), ("sobe", SOBE), ("lente", LENTE), ("batidas", DENTRO1[0]), ("vazio", DENTRO1[1]), ("apagam", AP[0] - .6), ("fresta", DENTRO3[0]), ("ultima", DENTRO3[1]), ("preto", PRETO_OLHO), ("regra", DENTRO2[0]), ("olho", ACENDE), ("final", PRETO)]
_M = []


def motor():  # compila uma vez por execução
    if not _M:
        m = Path(tempfile.mkdtemp()); subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-Wno-unused-result", str(P / "cena.c"), "-lm", "-o", str(m / "cena")], check=True); subprocess.run([sys.executable, str(P / "bilhete.py"), str(m / "nt")], check=True); _M.append(m)
    return _M[0]


def quadros(ts):
    m = motor(); tmp = Path(tempfile.mkdtemp())
    ps = [par(t) for t in ts]; ent = tmp / "in"; ent.write_text("\n".join(" ".join(f"{q[k]:.5f}" for k in K) for q in ps if not q["_preto"]) + "\n")
    pr = subprocess.Popen([str(m / "cena"), str(W), str(H), str(m / "nt")], stdin=open(ent), stdout=subprocess.PIPE)
    for t, q in zip(ts, ps):
        im = Image.new("RGB", (1080, 1920), "#050506") if q["_preto"] else Image.frombytes("RGB", (W, H), pr.stdout.read(W * H * 3)).resize((1080, 1920), Image.NEAREST)
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(11); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui = g["T_"], g["nor"], g["rui"]
    def batida():  # nó do dedo na madeira
        x = T_(.45); return nor(np.sin(2 * np.pi * 105 * x) * np.exp(-x * 30) + .5 * np.sin(2 * np.pi * 230 * x) * np.exp(-x * 45) + .55 * nor(rui(.45, 250, 3200)) * np.exp(-x * 70))
    def zumbido(d, k):  # reator dos tubos fluorescentes
        x = T_(d); return g["bordas"](nor(np.sin(2 * np.pi * 120 * x) + .5 * np.sin(2 * np.pi * 240 * x) + .3 * np.sign(np.sin(2 * np.pi * 360 * x)) * .3 + .2 * nor(rui(d, 2000, 7000))) * k, .05, .08)
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(mu, e("drone", LENTE + .2, 38), 0, .10); poe(mu, e("sopro", LENTE), 0, .05)
    for b in BAT1: poe(fx, batida(), b, .95)
    poe(fx, e("estalo"), LENTE - .15, .25)   # o rosto encosta na porta
    # o corredor: zumbido que cai a cada tubo apagado
    marcos = [LENTE] + AP + [PRETO_OLHO]
    for i in range(len(marcos) - 1): poe(mu, zumbido(marcos[i + 1] - marcos[i], 1), marcos[i], .05 * (1 - .22 * i))
    poe(mu, e("drone", PRETO_OLHO - LENTE, 44), LENTE, .12)
    for b in BAT2: poe(fx, batida(), b, 1.0)
    poe(fx, e("ranger", 2.6), S("n4") + .2, .10)   # a porta do fim do corredor
    for a in AP: poe(fx, e("estalo"), a, .45); poe(fx, e("neon", .3), a - .33, .12)
    poe(fx, e("estalo"), PRETO_OLHO, .6); poe(fx, e("baque", 48), PRETO_OLHO, .35)
    poe(fx, e("respira", ABRE - PRETO_OLHO - .3), PRETO_OLHO + .3, .34)   # alguém respira colado na porta
    poe(mu, e("drone", ACENDE - PRETO_OLHO, 36), PRETO_OLHO, .18)
    poe(fx, e("neon", .6), ACENDE, .3); poe(fx, e("agudo", ABRE - ACENDE), ACENDE, .14)
    poe(fx, e("grito", PRETO - ABRE + .1), ABRE, .95); poe(fx, e("baque", 40), ABRE, 1.); poe(fx, e("pulso"), PRETO + .5, .5); [poe(fx, batida(), c, .7) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .35 * env) * .8 + mu * (1 - .35 * env)) * 1.25) * .92; m = m[:int(D * SR)]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; q0 = par(ABRE + .3); q0.update(cx=0, cy=1.55, yaw=0, pitch=0, roll=0, luzRosto=1.8, palp=.45, pupila=.9, olhoX=0, grao=.03, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([1.])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("ELE NÃO", 1520, 170, "#fff8e6"), ("VÊ VOCÊ?", 1700, 184, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
    im.save(arq, quality=92)


if __name__ == "__main__":
    print("duração", round(D, 2), {k: round(v, 2) for k, v in dict(NOTA=NOTA, SOBE=SOBE, LENTE=LENTE, PRETO_OLHO=PRETO_OLHO, ACENDE=ACENDE, ABRE=ABRE, PRETO=PRETO).items()})
    if sys.argv[1] == "thumb": thumb(sys.argv[2])
    elif sys.argv[1] == "folha":
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 48; ts = [float(x) for x in sys.argv[4:]] or [D * (i + .5) / n for i in range(n)]; c = min(12, len(ts)); S_ = Image.new("RGB", (c * 180, -(-len(ts) // c) * 320))
        for i, im in enumerate(quadros(ts)): S_.paste(im.resize((180, 320), Image.LANCZOS), (i % c * 180, i // c * 320))
        S_.save(sys.argv[2], quality=90)
    elif sys.argv[1] == "quadro":   # um quadro em tamanho cheio: quadro saida.jpg t
        next(quadros([float(sys.argv[3])])).save(sys.argv[2], quality=90)
    else:  # video saida.mp4 [pasta das cenas]
        sys.path.insert(0, str(R)); from cenas import render
        render(globals(), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else Path(sys.argv[2]).with_suffix("").as_posix() + "_cenas")
