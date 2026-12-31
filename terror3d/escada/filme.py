"""A ESCADA DE INCÊNDIO (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda, luzes e o som.
Regra escrita (folha colada na porta do térreo): "a luz dura 30 segundos; ouviu passos no seu ritmo? não pare; nunca olhe pelo vão".
Você volta da virada e sobe a pé até o 9º. No 4º começam passos lá embaixo, no mesmo ritmo dos seus. No 8º você para (quebra a 2),
os passos dão mais dois e param, a luz apaga e você olha pelo vão (quebra a 3). Lá no térreo a luz do sensor acende... e vem subindo,
andar por andar, cada vez mais rápido, até a luz do SEU andar acender. Ninguém aparece. Clímax de luz, sem rosto."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.3, n2=.3, n3=1.8, n4=.3, n5=1.75, n6=1.35, n7=.6, n8=.75, n9=.7); RIT = 1.03; FIM = 2.1
FONTES = [P / "cena.c", P / "texturas.py"]
FH, ZL, ZW = 2.8, 1.25, 2.3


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
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += 3.0   # tempo de ler o aviso
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
C_JANELA = pal("n1", "você") - .12               # o 1º lance do térreo: a janela do patamar, os fogos lá fora
C_PORTA = S("n2") - .1                            # a porta corta-fogo do térreo
LE = (E("n2") + .05, E("n2") + 3.0)              # tempo de ler o aviso (sem legenda)
C_AVISO = LE[0] - .35
C_SOBE1 = LE[1]                                   # subindo (2º andar)
C_NUM4 = S("n3") - .1                             # o 4 pintado na parede
C_PASSOS = pal("n3", "lá") - .15                  # por cima do corrimão: o escuro lá embaixo
C_SOBE2 = S("n4") - .1                            # subindo de novo, os passos junto
C_PES = pal("n4", "os") - .1                      # os degraus passando
C_NUM8 = E("n4") + .45                            # o 8
PARA = S("n5") - .1                               # você para
C_PARA = PARA
C_ESCUTA = S("n6") - .15                          # escutando lá embaixo
C_SILENCIO = pal("n6", "e") - .1                  # a luz do sensor, de perto
APAGA = pal("n7", "apaga") + .1                   # a luz do 8º apaga
C_APAGA = S("n7") - .05
C_OLHA = S("n8") - .05                            # você vai até o corrimão
C_VAO = pal("n8", "vão") + .05                    # olhando pelo vão
C_FUNDO = S("n9") - .05
ACENDE0 = pal("n9", "acende") + .05               # a luz do térreo acende
SOBE = E("n9") + .15                              # e vem subindo, andar por andar
LUZ = [ACENDE0] + [SOBE + sum(.55 * .82 ** j for j in range(k)) for k in range(1, 8)]   # andares 0..7, cada vez mais rápido
C_LADO = LUZ[4] + .02                             # de lado, por cima do corrimão: os andares de baixo acendendo
SUSTO = LUZ[-1] + .45                              # a luz do SEU andar acende
PRETO = SUSTO + 1.4
CARTA = [PRETO + .35 + k * .3 for k in range(3)]
D = PRETO + FIM
# passos: os seus (de 0,5 em 0,5 s enquanto sobe) e os de lá de baixo (a partir do 4º andar, no mesmo ritmo)
MEUS = [x for x in np.arange(C_JANELA, PARA, .5) if not (C_PORTA - .2 < x < C_SOBE1)]
ECO0 = pal("n3", "passos") - .2
ECO = [x + .04 for x in MEUS if x >= ECO0] + [MEUS[-1] + .54, MEUS[-1] + 1.08]
FOGOS = [.25, 1.3, 2.05, 3.4, 4.2, 5.6, 6.5, 7.9]
HUE = [.1, .5, .85, .3, .7, .15, .9, .55]


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def eye(n, lado, u):   # olhos de quem sobe: lado A (sobe para +z, lado +x) ou B (sobe para -z, lado -x)
    if lado == "A": return .9, n * FH + 1.4 * u + 1.6, -ZL + 2.5 * u
    return -.9, n * FH + 1.4 + 1.4 * u + 1.6, ZL - 2.5 * u


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.1, fogo=0, fh=0, grao=.05, mao=0)
    for k in range(10): q[f"l{k}"] = 0
    for a, h in zip(FOGOS, HUE):   # fogos lá fora (só pela janela)
        if a <= t < a + .9: q["fogo"] = max(q["fogo"], math.exp(-(t - a) * 4)); q["fh"] = h
    passo = lambda: .022 * abs(math.sin(math.pi * (t - C_JANELA) / .5))   # o balanço de quem sobe
    c = shot(t); L = {}
    if c == "vao0":     # gancho: o vão visto do 8º, escuro; lá no fundo, uma luz acesa
        u = su(t / C_JANELA); q.update(cx=.0 + .01 * r(1, 1.1), cy=8 * FH + 1.45, cz=-1.05, yaw=.02, pitch=-1.5 + .01 * r(4, 1.3), fov=mix(1.05, .92, u)); L = {0: (1 if t > .35 else (.5 if t > .25 else 0)), 8: .25}
    elif c == "janela": # o 1º lance: a janela do patamar com os fogos
        u = (t - C_JANELA) / (C_PORTA - C_JANELA); x, y, z = eye(0, "A", mix(.08, .4, u)); q.update(cx=x, cy=y + passo(), cz=z, yaw=-.24 + .01 * r(3, 1.1), pitch=.2 + .01 * r(4, 1.2), fov=1.15); L = {0: 1, 1: .5}
    elif c == "porta":  # a porta corta-fogo do térreo, com a folha colada
        u = su((t - C_PORTA) / (C_AVISO - C_PORTA)); q.update(cx=.66 + .006 * r(1, 1.2), cy=1.6, cz=mix(-.7, -1.05, u), yaw=math.pi + .01 * r(3, 1.1), pitch=-.12 + .008 * r(4, 1.3), fov=mix(1.15, 1.0, u)); L = {0: 1}
    elif c == "aviso":  # a folha, de perto: tempo de ler
        u = su((t - C_AVISO) / (C_SOBE1 - C_AVISO)); q.update(cx=.67 + .004 * r(1, 1.2), cy=1.36 + .003 * r(2, 1.4), cz=mix(-1.52, -1.6, u), yaw=math.pi + .005 * r(3, 1.1), pitch=.004 * r(4, 1.3), fov=mix(1.0, .96, u)); L = {0: 1}
    elif c == "sobe1":
        u = (t - C_SOBE1) / (C_NUM4 - C_SOBE1); x, y, z = eye(1, "B", mix(.15, .6, u)); q.update(cx=x, cy=y + passo(), cz=z, yaw=math.pi + .02 * r(3, 1.1), pitch=.22 + .015 * r(4, 1.2), fov=1.15); L = {1: .3, 2: 1}
    elif c == "num4":   # chegando no 4º: o número na parede
        u = (t - C_NUM4) / (C_PASSOS - C_NUM4); x, y, z = eye(3, "B", mix(.72, .95, u)); q.update(cx=x, cy=y + passo(), cz=z, yaw=math.pi + .03 + .01 * r(3, 1.1), pitch=.12 + .01 * r(4, 1.2), fov=1.05); L = {4: 1, 3: .4}
    elif c == "passos": # por cima do corrimão: o escuro lá embaixo
        u = su((t - C_PASSOS) / (C_SOBE2 - C_PASSOS)); q.update(cx=-.05, cy=4 * FH + 1.58 - .08 * u, cz=mix(-1.5, -1.25, u), yaw=.1, pitch=mix(-.7, -1.15, u) + .01 * r(4, 1.3), fov=1.0); L = {4: 1}
    elif c == "sobe2":
        u = (t - C_SOBE2) / (C_PES - C_SOBE2); x, y, z = eye(5, "A", mix(.15, .55, u)); q.update(cx=x, cy=y + passo(), cz=z, yaw=.02 * r(3, 1.1), pitch=.2 + .015 * r(4, 1.2), fov=1.15); L = {5: 1, 6: .5}
    elif c == "pes":    # os degraus passando embaixo de você
        u = (t - C_PES) / (C_NUM8 - C_PES); x, y, z = eye(6, "B", mix(.25, .65, u)); q.update(cx=x, cy=y + passo(), cz=z, yaw=math.pi + .02 * r(3, 1.1), pitch=-.55 + .02 * r(4, 1.2), fov=1.05); L = {6: 1, 7: .6}
    elif c == "num8":   # o 8
        u = (t - C_NUM8) / (C_PARA - C_NUM8); x, y, z = eye(7, "B", mix(.74, .97, u)); q.update(cx=x, cy=y + passo(), cz=z, yaw=math.pi + .03 + .01 * r(3, 1.1), pitch=.12 + .01 * r(4, 1.2), fov=1.0); L = {8: 1, 7: .5}
    elif c == "para":   # você para no patamar e olha a escada que desce para o escuro
        u = su((t - C_PARA) / (C_ESCUTA - C_PARA)); q.update(cx=-.75, cy=8 * FH + 1.6 + .01 * math.sin(t * 1.9), cz=-1.75, yaw=.03 + .01 * r(3, .8), pitch=mix(-.5, -.62, u), fov=mix(1.05, .95, u)); L = {8: 1, 7: .3}
    elif c == "escuta": # escutando: o corrimão que desce, de perto, sumindo no escuro
        u = su((t - C_ESCUTA) / (C_SILENCIO - C_ESCUTA)); q.update(cx=-.55, cy=8 * FH + 1.5 + .01 * math.sin(t * 1.9), cz=-1.45, yaw=.22 + .008 * r(3, .8), pitch=-.72, fov=mix(.62, .52, u)); L = {8: 1, 7: .3 * (t < pal("n6", "param"))}
    elif c == "silencio":   # a luz do sensor, de perto: o tempo acabando
        u = su((t - C_SILENCIO) / (C_APAGA - C_SILENCIO)); q.update(cx=-.4, cy=8 * FH + 1.75, cz=-1.4, yaw=math.pi + .34 + .006 * r(3, .8), pitch=.62, fov=mix(.62, .55, u)); L = {8: 1 - .25 * (int(t * 9) % 3 == 0) * (t > C_APAGA - .6)}
    elif c == "apaga":  # a luz do 8º apaga: só a placa verde
        u = su((t - C_APAGA) / (C_OLHA - C_APAGA)); q.update(cx=-.1, cy=8 * FH + 1.6, cz=-1.0, yaw=math.pi + .32 + .008 * r(3, .8), pitch=.12, fov=mix(1.0, .92, u)); L = {8: 1 if t < APAGA else (0 if t > APAGA + .25 else .6 * (int(t * 40) % 2))}
    elif c == "olha":   # você vai até o corrimão e se inclina
        u = su((t - C_OLHA) / (C_VAO - C_OLHA)); q.update(cx=0, cy=8 * FH + mix(1.6, 1.46, u), cz=mix(-1.75, -1.05, u), yaw=.02, pitch=mix(-.25, -1.5, u) + .01 * r(4, 1.3), fov=1.05)
    elif c in ("vao", "fundo", "sobe", "lado"):   # o vão até o térreo
        u = su((t - C_VAO) / (SOBE - C_VAO)); q.update(cx=.01 * r(1, 1.1), cy=8 * FH + 1.45, cz=-1.05, yaw=.02, pitch=-1.5 + .008 * r(4, 1.3), fov=mix(1.0, .62, u))
        if c == "vao": q["fov"] = mix(1.0, .85, su((t - C_VAO) / (C_FUNDO - C_VAO)))
        if c == "fundo": q.update(fov=mix(.7, .6, su((t - C_FUNDO) / (SOBE - C_FUNDO))), yaw=.35, roll=q["roll"] + .04)
        if c == "sobe": q["fov"] = mix(.6, .48, su((t - SOBE) / (C_LADO - SOBE))); q["cy"] += .015 * math.sin(t * 13)
        if c == "lado": u = su((t - C_LADO) / (SUSTO - C_LADO)); q.update(pitch=-.95 + .01 * r(4, 1.3), yaw=-.12, fov=mix(.95, .85, u)); q["cy"] += .015 * math.sin(t * 13)
        for k, a in enumerate(LUZ):
            if t >= a: L[k] = 1 if t > a + .06 else .5
        if t >= SUSTO:   # a luz do SEU andar acende: você pula para trás
            s = t - SUSTO; L[8] = .75; u = su(s / .18); q.update(mao=1 + su((s - .35) / .7), pitch=mix(q["pitch"], -.13, u), yaw=mix(q["yaw"], .69, u), fov=mix(.75, .55, u)); q["roll"] += .05 * math.sin(s * 41) * math.exp(-s * 3); q["yaw"] += .02 * math.sin(s * 53) * math.exp(-s * 4)
    for k, v in L.items(): q[f"l{k}"] = v
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov l0 l1 l2 l3 l4 l5 l6 l7 l8 l9 fogo fh grao mao".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"passos.", "embaixo.", "seus.", "para.", "param.", "apaga.", "vão.", "acende."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("ELE SABE", 860, 150, "#f3efe2"), ("O SEU ANDAR", 1030, 120, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    if t >= SUSTO and t < PRETO:   # o clarão da luz acendendo na sua cara
        return
    if t < C_JANELA:   # gancho: a regra que o final quebra, já no 1º quadro
        for tx, y, z, c in (("NUNCA OLHE", 300, 118, "#f6f1e2"), ("PELO VÃO", 440, 140, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=12, stroke_fill="#0a0a0c", anchor="mm")
    if LE[0] <= t < LE[1]: return   # quem fala aqui é a folha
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


CENAS = [("vao0", 0), ("janela", C_JANELA), ("porta", C_PORTA), ("aviso", C_AVISO), ("sobe1", C_SOBE1), ("num4", C_NUM4), ("passos", C_PASSOS), ("sobe2", C_SOBE2), ("pes", C_PES), ("num8", C_NUM8),
         ("para", C_PARA), ("escuta", C_ESCUTA), ("silencio", C_SILENCIO), ("apaga", C_APAGA), ("olha", C_OLHA), ("vao", C_VAO), ("fundo", C_FUNDO), ("sobe", SOBE), ("lado", C_LADO), ("final", PRETO)]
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
        if not q["_preto"] and SUSTO <= t < SUSTO + .12: im = Image.blend(im, Image.new("RGB", im.size, "#fff4dc"), .7 * (1 - (t - SUSTO) / .12))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(23); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); eco = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def passo(): x = T_(.3); return nor(np.sin(2 * np.pi * 75 * x) * np.exp(-x * 30) + .8 * nor(rui(.3, 300, 4200)) * np.exp(-x * 40) + .3 * nor(rui(.3, 2000, 7000)) * np.exp(-x * 90))
    def fogo(): x = T_(1.8); return nor(np.sin(2 * np.pi * 42 * x) * np.exp(-x * 5) + .7 * nor(rui(1.8, 40, 400)) * np.exp(-x * 3.5)) * .9 + .25 * nor(rui(1.8, 1500, 6000)) * np.exp(-np.maximum(0, x - .3) * 4) * (x > .3)
    def reverb(x, sec=1.6, dec=4.):   # a caixa da escada: concreto, eco comprido
        ir = r.standard_normal(int(sec * SR)) * np.exp(-np.arange(int(sec * SR)) / SR * dec); ir[:int(.02 * SR)] = 0; ir /= np.abs(ir).sum() ** .5 * 6
        y = np.fft.irfft(np.fft.rfft(x, len(x) + len(ir)) * np.fft.rfft(ir, len(x) + len(ir)), len(x) + len(ir))[:len(x)]; return y
    def grave(x, hi=1800):
        f = np.fft.rfft(x); q_ = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(f / (1 + (q_ / hi) ** 4), len(x))
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(mu, e("drone", SOBE, 41), 0, .07); poe(mu, e("drone", PRETO - C_VAO + .3, 37), C_VAO - .2, .1); poe(mu, e("sopro", PRETO), 0, .05)
    for a in FOGOS: poe(fx, grave(fogo(), 700), a - .05, .35 * (1 if a < C_SOBE1 else .5))
    poe(fx, e("estalo") * .4, C_PORTA - .05, .25)
    for x in MEUS: poe(fx, passo(), x, .32 + .04 * r.random())
    for x in ECO: poe(eco, grave(passo(), 1200), x, .55 * cl((x - ECO0 + .3) / 2) + .1)
    for a in (C_SOBE1, C_NUM4, C_NUM8): poe(fx, clique(1400), a + .05, .25)   # o sensor acendendo a luz do andar
    poe(fx, e("respira", APAGA - PARA + 1), PARA + .2, .12)
    poe(fx, clique(900), APAGA, .55); poe(fx, nor(rui(.25, 80, 300)) * np.linspace(1, 0, int(.25 * SR)), APAGA, .25)
    poe(fx, clique(1300), ACENDE0, .25)
    for k, a in enumerate(LUZ[1:], 1): poe(fx, clique(1300 + 80 * k), a, .22 + .05 * k)   # cada luz que acende, mais perto
    # os passos subindo correndo, cada vez mais perto e mais altos
    xs = np.arange(SOBE - .3, SUSTO - .05, .19)
    for i, x in enumerate(xs): u = max(0., (x - SOBE + .3) / (SUSTO - SOBE + .3)); poe(eco, grave(passo(), 900 + 2500 * u), x, .25 + 1.0 * u ** 1.5)
    eco = reverb(eco) * 2.2 + eco * .5
    fx = fx + reverb(fx) * .8
    pa_ = np.ones(N); i0, i1 = int((C_VAO) * SR), int(SOBE * SR); pa_[i0:i1] = .25; pa_ = np.convolve(pa_, np.ones(1323) / 1323, "same"); mu *= pa_
    cala = np.ones(N); i0, i1 = int((SUSTO - .38) * SR), int((SUSTO - .03) * SR); cala[i0:i1] = 0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; eco *= cala; mu *= cala
    poe(fx, clique(700), SUSTO - .02, 1.0); poe(fx, e("baque", 40), SUSTO, 1.4); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .02, 1.3); poe(fx, e("neon", PRETO - SUSTO), SUSTO, .5)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .5, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + (fx + eco) * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = m[:int(D * SR)]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = LUZ[5] + .1; q0 = par(tq); q0.update(grao=.02, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("A LUZ ESTÁ", 1450, 126, "#fff8e6"), ("SUBINDO", 1600, 150, "#ff3a2e"), ("SOZINHA?", 1765, 130, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
