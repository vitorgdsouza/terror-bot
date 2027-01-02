"""O POSTO DE ESTRADA (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda, o monitor das câmeras e o som.
Regra escrita (3 tiras de fita crepe coladas por dentro no vidro do caixa): "1. a bomba 4 está desligada; se alguém usar, não saia do caixa;
2. não pegue nada pelo vão com o pátio apagado; 3. se o monitor mostrar mais clientes que o balcão, não olhe para o vidro".
Frentista da madrugada num posto sem bandeira. Abre no meio da ação: na câmera, o visor da bomba 4 acende e começa a contar.
As luzes do pátio apagam, a gaveta do vão entra com uma nota e você não pega (cumpre a 2); a gaveta volta sozinha para o escuro.
No mosaico, a CAM 4 mostra alguém debruçado no balcão de fora, com o rosto colado no vidro do caixa. No balcão não há ninguém.
Você olha para o vidro (quebra a 3): ninguém. Aí o vidro embaça por fora, na altura do seu rosto. A CAM 4 perde o sinal.
Susto: de perto, o bafo de alguém que você não vê estoura no vidro, na frente da sua cara."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.12, n2=.3, n3=.35, n4=.3, n5=.3, n6=.35, n7=.3, n8=.35, n9=.3, n10=.4); RIT = 1.07; FIM = 2.2
FONTES = [P / "cena.c", P / "texturas.py"]
EYE = (.05, 1.52, -.9); MC = (-.8, 1.2, -.32); FITA = (.6, 1.3, .05); B4 = (4.5, 1.4, 7.0)


def ler(arq, ini=0.):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={RIT}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); n = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > n * .08)[0]; v = v[v >= int(ini * SR)] if ini > 0 and (v >= int(ini * SR)).any() else v
    i, f = max(0, v[0] - 1300), min(len(a), v[-1] + 4000); a = a[i:f].copy()
    a[:500] *= np.linspace(0, 1, 500); a[-1500:] *= np.linspace(1, 0, 1500); m = len(a) // 1102; fr = np.sqrt((a[:m * 1102].reshape(m, 1102) ** 2).mean(1)); a *= .15 / np.percentile(fr[fr > fr.max() * .12], 75); return np.tanh(a * 1.1) / 1.1, i / SR


def aperta(a, ws, maxp=.34):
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
    p = TJ.get(id_, {}).get("palavras", [])
    if len(p) != len(ws) and TJ.get(id_, {}).get("texto") != txt: p = []
    if arq.exists(): a, corte = ler(arq, p[0]["i"] / RIT - .15 if len(p) == len(ws) else 0.); d = len(a) / SR
    else: a = None; corte = 0; d = len(ws) / 2.4 + .3
    w = [max(0, x["i"] / RIT - corte) for x in p] if len(p) == len(ws) else list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .95)
    if a is not None and len(p) == len(ws):
        fim = int((p[-1]["f"] / RIT - corte + .45) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += 2.9    # tempo de ler a fita
    if id_ == "n3": t += .5     # as luzes terminando de apagar
    if id_ == "n4": t += .35    # a gaveta chega
    if id_ == "n5": t += .75    # a gaveta volta sozinha para o escuro
    if id_ == "n6": t += .45    # a CAM 4 em tela cheia
    if id_ == "n8": t += .15    # o giro até o vidro
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w, n=0: S(k) + [x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w][n]
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
C_MON = pal("n1", "e") - .05                    # o monitor na cabine: o mosaico, a bomba acesa na CAM 2
C_JAN = pal("n1", "liga") - .1                   # pelo vidro: lá longe, o visor laranja da bomba 4 e ninguém
C_FITA = S("n2") - .1                            # o vidro com a fita crepe
LE = (E("n2") + .05, E("n2") + 2.9)              # tempo de ler a fita (sem legenda)
C_LER = LE[0] - .4
C_PATIO = S("n3") - .1                           # as luzes da cobertura apagam, uma por uma
APAGA = pal("n3", "apagam") - .25
C_VAO = S("n4") - .1                             # a gaveta do vão, de cima
GAV_IN = pal("n4", "empurra") - .1
C_NOTA = GAV_IN + 1.05                           # a nota dentro da gaveta, de perto
C_VAO2 = S("n5") - .1                            # a gaveta de lado, baixo: a nota parada ali
GAV_OUT = E("n5") + .05
C_MOS = S("n6") - .1                             # o mosaico em tela cheia: a CAM 4 tem alguém
C_CAM4 = pal("n6", "colado") - .15               # a CAM 4 em tela cheia
C_REGRA = S("n7") - .1                           # a regra 3, de perto
C_MONMAO = pal("n7", "não") - .1                 # o monitor de novo, nos seus olhos: a CAM 4 ainda tem alguém
C_OLHA = S("n8") - .1                            # você gira do monitor para o vidro
C_VAZIO = S("n9") - .1                           # o balcão de fora, vazio
C_EMB = S("n10") - .1                            # o vidro, na altura do rosto: embaça
EMB1 = pal("n10", "embaça") - .05
EMB1B = pal("n10", "rosto") - .1
C_EMB2 = pal("n10", "na") - .1                   # mais baixo e de lado: o segundo bafo
C_SEM = E("n10") + .3                            # o mosaico: CAM 4 SEM SINAL
SUSTO = C_SEM + 1.35                             # de perto: o bafo estoura no vidro
PRETO = SUSTO + 1.3
CARTA = [PRETO + .3 + k * .3 for k in range(4)]
D = PRETO + FIM


def mira(o, a): dx, dy, dz = a[0] - o[0], a[1] - o[1], a[2] - o[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def patio(t):   # as 6 luminárias: apagam da última para a primeira, cada uma dá uma piscada antes
    if t < APAGA: return 1.
    u = (t - APAGA) / 1.5; k = int(u * 6)
    if u >= 1: return 0.
    fl = .5 + .5 * math.sin(t * 90) if (u * 6 - k) < .35 else 1
    return (6 - k - 1 + fl) / 6


def puff(t, t0, sobe=.35, r0=.04, r1=.15, dura=1.6):   # um bafo no vidro: abre rápido e some devagar pelas bordas
    if t < t0: return 0., 0.
    s = t - t0; a = su(s / sobe) * (1 - su((s - sobe) / dura)); r = mix(r0, r1, su(s / (sobe * 1.6))) * (1 - .35 * su((s - sobe) / dura)); return a, r


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=EYE[0], cy=EYE[1], cz=EYE[2], yaw=0, pitch=0, roll=.01 * r(5, .9), fov=1.05, modo=0, cam=0, lamp=1 + .04 * math.sin(t * 7.3) - (.25 if (int(t * 24) % 97) in (3, 4) else 0),
             patio=patio(t), b4=1, litros=max(0, t - .0) * 1.37 + 3.2, gav=0, nota=0, fig=0, neb1=0, r1=.1, neb2=0, r2=.1, semsinal=0, estat=0, grao=.05, mon=1)
    if t < .3: q["b4"] = .3 + .7 * (int(t * 40) % 2)
    if t >= GAV_IN: q["gav"] = su((t - GAV_IN) / 1.1); q["nota"] = 1
    if t >= GAV_OUT: q["gav"] = 1 - su((t - GAV_OUT) / 1.15); q["nota"] = 1
    if t >= C_MOS and t < C_SEM: q["fig"] = 1
    a1, r1 = puff(t, EMB1, .45, .04, .15, 1.4); a2, r2 = puff(t, EMB1B, .4, .04, .13, 1.2); q.update(neb1=max(a1, a2), r1=r1 if a1 >= a2 else r2)
    if t >= SUSTO: a, rr = puff(t, SUSTO, .16, .05, .2, 2.2); q.update(neb2=a, r2=rr)
    if t >= C_SEM: q["semsinal"] = 1 if t > C_SEM + .3 else 0; q["estat"] = cl(1 - (t - C_SEM) / .3) if t < C_SEM + .3 else 0
    resp = lambda: .005 * math.sin(t * 2.4)
    def olha(o, a, fov, dy=.008, dx=.01):
        y, p = mira(o, a); q.update(cx=o[0], cy=o[1] + resp(), cz=o[2], yaw=y + dx * r(3, 1.1), pitch=p + dy * r(4, 1.3), fov=fov)
    c = shot(t)
    if c == "cam2":     # gancho: a câmera da bomba 4, tela cheia. O visor acende e conta sozinho
        q.update(modo=1, cam=1, fov=mix(1.0, .82, su(t / C_MON)), grao=0)
    elif c == "monitor":  # os seus olhos: o monitor na cabine, o mosaico
        u = su((t - C_MON) / (C_JAN - C_MON)); olha((mix(-.2, -.26, u), 1.47, mix(-.78, -.72, u)), MC, mix(.95, .86, u))
    elif c == "janela": # pelo vidro, lá no fundo: a bomba 4 acesa e ninguém
        u = su((t - C_JAN) / (C_FITA - C_JAN)); olha((.05, 1.52, mix(-.85, -.7, u)), (mix(3.6, 4.2, u), 1.6, 7), mix(.9, .72, u))
    elif c == "fita":   # o vidro com as tiras de fita crepe
        u = su((t - C_FITA) / (C_LER - C_FITA)); olha((mix(.15, .35, u), 1.48, mix(-.85, -.6, u)), (FITA[0], 1.3, FITA[2]), mix(1.05, .95, u))
    elif c == "ler":    # a fita de perto: tempo de ler
        u = su((t - C_LER) / (LE[1] - C_LER)); olha((mix(.56, .64, u), mix(1.38, 1.24, u), mix(-.47, -.41, u)), (mix(.58, .62, u), mix(1.4, 1.2, u), .05), mix(1.0, .93, u), .004, .005)   # os olhos descem da regra 1 para a 3
    elif c == "patio":  # as luzes do pátio apagando
        u = su((t - C_PATIO) / (C_VAO - C_PATIO)); olha((.05, 1.5, -.75), (mix(-.5, .3, u), mix(2.6, 2.3, u), 9), mix(1.2, 1.1, u))
    elif c == "vao":    # a gaveta do vão, de cima: entra com uma nota
        u = su((t - C_VAO) / (C_VAO2 - C_VAO)); olha((mix(.0, .02, u), mix(1.45, 1.4, u), mix(-.55, -.5, u)), (0, 1.02, .0), mix(.95, .88, u))
    elif c == "nota":   # a nota dobrada dentro da gaveta, de perto
        u = su((t - C_NOTA) / (C_VAO2 - C_NOTA)); olha((mix(.12, .1, u), 1.32, mix(-.52, -.48, u)), (.0, 1.02, -.18), mix(.78, .72, u), .004, .005)
    elif c == "vao2":   # de lado e baixo: a nota ali parada; a gaveta volta sozinha para o escuro
        u = su((t - C_VAO2) / (C_MOS - C_VAO2)); olha((mix(-.42, -.38, u), 1.18, -.42), (.02, 1.03, mix(.0, .15, u)), mix(.85, .8, u))
    elif c == "mos":    # o mosaico em tela cheia
        q.update(modo=2, fov=1, grao=0)
    elif c == "cam4":   # a CAM 4 em tela cheia: alguém debruçado no balcão de fora, o rosto colado no vidro
        u = su((t - C_CAM4) / (C_REGRA - C_CAM4)); q.update(modo=1, cam=3, fov=mix(1.0, .8, u), grao=0)
    elif c == "regra":  # a regra 3, de perto
        u = su((t - C_REGRA) / (C_OLHA - C_REGRA)); olha((.6, 1.22, mix(-.52, -.47, u)), (.6, 1.2, .05), mix(.72, .68, u), .004, .005)
    elif c == "monmao": # o monitor nos seus olhos: a CAM 4 com a figura
        u = su((t - C_MONMAO) / (C_OLHA - C_MONMAO)); olha((mix(-.25, -.3, u), 1.42, mix(-.72, -.68, u)), (MC[0] + .09, MC[1] - .06, MC[2] + .06), mix(.6, .52, u), .004, .005)
    elif c == "olha":   # do monitor para o vidro, num giro
        u = su((t - C_OLHA - .15) / .45); a0 = mira((.05, 1.52, -.85), MC); a1 = mira((.05, 1.52, -.85), (.05, 1.3, .35))
        q.update(cx=.05, cy=1.52 + resp(), cz=-.85, yaw=mix(a0[0], a1[0], u) + .01 * r(3, 1.1), pitch=mix(a0[1], a1[1], u) + .008 * r(4, 1.3), fov=1.1); q["roll"] += .03 * math.sin(math.pi * u)
    elif c == "vazio":  # o balcão de fora, vazio, e o pátio preto
        u = su((t - C_VAZIO) / (C_EMB - C_VAZIO)); olha((mix(.0, .04, u), 1.5, mix(-.7, -.6, u)), (.05, 1.35, .4), mix(1.0, .94, u))
    elif c == "emb":    # o vidro, na altura do seu rosto: embaça por fora
        u = su((t - C_EMB) / (C_SEM - C_EMB)); olha((.05, 1.52, mix(-.55, -.45, u)), (.06, 1.5, .05), mix(1.0, .92, u), .004, .005)
    elif c == "emb2":   # de lado, mais perto: o segundo bafo
        u = su((t - C_EMB2) / (C_SEM - C_EMB2)); olha((mix(-.25, -.22, u), 1.46, mix(-.4, -.36, u)), (.05, 1.5, .05), mix(.95, .9, u), .004, .005)
    elif c == "sem":    # o mosaico: CAM 4 SEM SINAL
        q.update(modo=2, fov=1, grao=0)
    elif c == "susto":  # de perto: o bafo estoura no vidro na frente da sua cara
        s = t - SUSTO; u = su(s / .25); olha((.05, 1.52, -.36 - .06 * u), (.05, 1.51, .05), mix(.9, 1.0, u), .003, .004)
        if .32 < s < .5: q["lamp"] = .12   # a fluorescente falha com a pancada
        q["roll"] += .04 * math.sin(s * 41) * math.exp(-s * 4); q["yaw"] += .02 * math.sin(s * 53) * math.exp(-s * 5); q["pitch"] += .015 * math.sin(s * 37) * math.exp(-s * 5)
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov modo cam lamp patio b4 litros gav nota fig neb1 r1 neb2 r2 semsinal estat grao mon".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"sozinha.", "apagam.", "vão.", "pega.", "vidro.", "olha.", "ninguém.", "embaça.", "rosto."}
ROT = {0: "CAM 1  PÁTIO", 1: "CAM 2  BOMBAS 3-4", 2: "CAM 3  PISTA", 3: "CAM 4  CAIXA"}


def relogio(t): s = 7 + int(t); return f"03:{11 + s // 60:02d}:{s % 60:02d}"


def cftv(im, t, q):   # o que o gravador escreve por cima (nome da câmera, hora, REC)
    d = ImageDraw.Draw(im, "RGBA"); f = fn(40, "Poppins-Bold.ttf"); c = (235, 240, 235, 225)
    if q["modo"] < 1.5:
        d.text((60, 80), ROT[int(q["cam"])], font=f, fill=c); d.text((1020, 80), relogio(t), font=f, fill=c, anchor="ra")
        if int(t * 2) % 2: d.ellipse([60, 150, 90, 180], fill=(230, 40, 30, 230)); d.text((102, 165), "REC", font=f, fill=c, anchor="lm")
        d.text((60, 1860), "05/01/2027", font=fn(34, "Poppins-Bold.ttf"), fill=c, anchor="lb")
    else:
        for k in range(4):
            x0, y0 = (k % 2) * 540, (k // 2) * 960
            d.text((x0 + 26, y0 + 22), ROT[k], font=fn(30, "Poppins-Bold.ttf"), fill=c)
            if k == 3 and q["semsinal"] > .5:
                d.text((x0 + 270, y0 + 480), "SEM SINAL", font=fn(62), fill=(245, 245, 245, 240), anchor="mm")
        d.text((540, 960), relogio(t), font=fn(34, "Poppins-Bold.ttf"), fill=c, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, 255))


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .3:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for k, (tx, y, z, c) in enumerate((("VOCÊ TERIA", 760, 140, "#f3efe2"), ("OLHADO PARA", 920, 112, "#e3352c"), ("O VIDRO?", 1060, 112, "#e3352c"), ("SIM OU NÃO?", 1240, 84, "#f3efe2"))):
            if t >= CARTA[k]: d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    if t >= SUSTO: return   # o susto fica limpo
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
        d.text((540, 1560), tx, font=fn(z), fill="#ff4a3d" if any(w.lower() in FORTE for w in ws) else "#f6f1e2", stroke_width=11, stroke_fill="#0a0a0c", anchor="mm"); return


CENAS = [("cam2", 0), ("monitor", C_MON), ("janela", C_JAN), ("fita", C_FITA), ("ler", C_LER), ("patio", C_PATIO), ("vao", C_VAO), ("nota", C_NOTA), ("vao2", C_VAO2), ("mos", C_MOS), ("cam4", C_CAM4),
         ("regra", C_REGRA), ("monmao", C_MONMAO), ("olha", C_OLHA), ("vazio", C_VAZIO), ("emb", C_EMB), ("emb2", C_EMB2), ("sem", C_SEM), ("susto", SUSTO), ("final", PRETO)]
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
        if not q["_preto"] and q["modo"] > .5: cftv(im, t, q)
        if not q["_preto"] and SUSTO <= t < SUSTO + .07: im = Image.blend(im, Image.new("RGB", im.size, "#dfe6e6"), .4 * (1 - (t - SUSTO) / .07))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(41); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); fora = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def grave(x, hi=1800):
        f = np.fft.rfft(x); q_ = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(f / (1 + (q_ / hi) ** 4), len(x))
    def zumbido(d, f0=120, v=1.):   # a fluorescente
        x = T_(d); return bordas(nor(np.sin(2 * np.pi * f0 * x) + .5 * np.sin(2 * np.pi * 2 * f0 * x) + .25 * np.sign(np.sin(2 * np.pi * f0 * x)) * .3 + .15 * nor(rui(d, 2000, 7000))), .2, .2) * v
    def grilos(d):
        x = T_(d); c = np.zeros(len(x))
        for f0, rt, fase in ((4300, 2.4, 0), (4800, 3.1, .4)):
            env = (np.sin(2 * np.pi * rt * x + fase) > .3) * (np.sin(2 * np.pi * 36 * x) > 0); c += np.sin(2 * np.pi * f0 * x) * env
        return bordas(c / 2, .3, .25)
    def bip(f=1850, d=.12): x = T_(d); return nor(np.sign(np.sin(2 * np.pi * f * x)) * .5 + np.sin(2 * np.pi * f * x)) * np.minimum(1, (d - x) * 60) * np.minimum(1, x * 400)
    def tique(): x = T_(.03); return nor(np.sin(2 * np.pi * 2600 * x) * np.exp(-x * 300) + .4 * rui(.03, 2000, 8000) * np.exp(-x * 200))
    def rele(): x = T_(.35); return nor(.8 * nor(rui(.35, 800, 6000)) * np.exp(-x * 60) + np.sin(2 * np.pi * 70 * x) * np.exp(-x * 18))
    def metal(d): x = T_(d); return bordas(nor(rui(d, 300, 5000) * (.6 + .4 * np.sin(2 * np.pi * 23 * x)) + .3 * np.sin(2 * np.pi * (520 + 80 * np.sin(x * 9)) * x) * (.5 + .5 * np.sin(2 * np.pi * 11 * x))), .03, .08)
    def bafo(d, forte=1.):   # uma expiração do outro lado do vidro: ar saindo, sem voz
        x = T_(d); env = np.minimum(1, x / (.05 + .1 * (1 - forte))) * np.exp(-x * (2.2 if forte > .8 else 3.5)); s = rui(d, 150, 2400 + 2000 * forte) * (1 + .3 * np.sin(2 * np.pi * 27 * x)); return nor(s * env)
    def chiado(d): x = T_(d); return bordas(nor(rui(d, 500, 9000) * (r.random(len(x) // 400 + 1).repeat(400)[:len(x)] > .3)), .01, .05)
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    # a noite: a fluorescente o tempo todo, grilos lá fora (calam quando o pátio apaga), um drone grave
    poe(mu, zumbido(D), 0, .045); poe(fora, grilos(APAGA + .6), 0, .04); poe(mu, e("drone", SUSTO, 41), 0, .05); poe(mu, e("drone", SUSTO - C_MOS, 36), C_MOS, .07)
    # gancho: o bipe da bomba ligando, o motor dela e o contador de litros
    poe(fx, bip(1400, .18), .02, .35); poe(fora, grave(e("cabine", APAGA + 1.2), 600), 0, .18)
    for x in np.arange(.25, C_MON + .4, .16): poe(fx, tique(), x, .12)
    # o pátio apaga: um relé por luminária e o zumbido delas caindo
    for k in range(6): poe(fx, rele(), APAGA + k * .25 + .05, .3); poe(fora, grave(e("baque", 48), 500), APAGA + k * .25 + .05, .15)
    # a gaveta entra (metal arrastando), a nota, e volta sozinha
    poe(fx, grave(metal(1.1), 3500), GAV_IN, .3); poe(fx, e("estalo") * .5, GAV_IN + 1.08, .25)
    poe(fx, grave(metal(1.15), 3000), GAV_OUT, .26); poe(fx, e("estalo") * .5, GAV_OUT + 1.12, .2)
    # o gravador trocando de tela
    for x in (C_MOS, C_CAM4, C_SEM): poe(fx, tique(), x, .3); poe(fx, grave(chiado(.12), 6000), x, .12)
    poe(mu, e("agudo", C_OLHA - C_CAM4), C_CAM4, .03)
    poe(fx, grave(rui(.35, 200, 1600), 1500) * np.hanning(int(.35 * SR))[: int(.35 * SR)], C_OLHA + .15, .25)   # o giro da cabeça
    # o vidro embaça: dois bafos abafados pelo vidro
    poe(fx, grave(bafo(1.2, .5), 900), EMB1 - .05, .35); poe(fx, grave(bafo(1.0, .5), 900), EMB1B - .05, .3)
    # SEM SINAL: chiado e o bipe do gravador
    poe(fx, chiado(.3), C_SEM, .4); poe(fx, bip(980, .25), C_SEM + .32, .3); poe(fx, bip(980, .25), C_SEM + .72, .25)
    # silêncio antes do susto
    cala = np.ones(N); i0, i1 = int((SUSTO - .42) * SR), int((SUSTO - .02) * SR); cala[i0:i1] = 0; cala = np.convolve(cala, np.ones(441) / 441, "same")
    fx = fx + grave(fora, 1500); fx *= cala; mu *= cala
    # o susto: o bafo forte colado no vidro, a pancada surda do vidro e um estridente por baixo
    poe(fx, grave(bafo(1.3, 1.), 2600), SUSTO - .01, 1.3); poe(fx, e("baque", 38), SUSTO, 1.2); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .03, .75)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .45, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .5) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = C_CAM4 + .6; q0 = par(tq); q0.update(grao=0, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("O MONITOR MOSTRAVA", 1400, 84, "#fff8e6"), ("1 CLIENTE A MAIS", 1545, 110, "#ff3a2e"), ("VOCÊ OLHARIA?", 1700, 96, "#fff8e6")):
        while fn(z).getlength(tx) > 940: z -= 2
        d.text((540, y), tx, font=fn(z), fill=c, stroke_width=16, stroke_fill="#0a0a0c", anchor="mm")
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
