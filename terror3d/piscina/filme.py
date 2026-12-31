"""A PISCINA (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda, luz, ondas e o som.
Regra escrita (placa do portão, a parte de baixo escrita à mão): "piscina fechada das 22h às 6h; se ouvir alguém nadando: não acenda a luz; não chame ninguém".
Duas da manhã, você desce para buscar o celular esquecido na espreguiçadeira. Atrás de você alguém dá uma braçada; a água mexe e não tem
ninguém nela. Você acende a luz (quebra a regra): vazia. As ondas vão para a borda do seu lado, e pegadas molhadas saem da água e vêm até você.
Ninguém aparece. Clímax de rastro, sem rosto."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.3, n2=.3, n3=.35, n4=.55, n5=.5, n6=.6, n7=.65, n8=1.6, n9=.9); RIT = 1.03; FIM = 2.1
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
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += 3.0   # tempo de ler a placa
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
C_PORTAO = pal("n1", "você") - .1                 # o portão da piscina, de fora, a placa
C_GRADE = pal("n1", "celular") - .1               # pela grade: a piscina escura lá dentro
C_PLACA0 = S("n2") - .1                           # chegando na placa
LE = (E("n2") + .05, E("n2") + 3.0)              # tempo de ler a placa (sem legenda)
C_PLACA = LE[0] - .3
C_DECK = LE[1]                                    # andando no deck até as espreguiçadeiras
C_CEL = pal("n3", "na") - .1                      # o celular aceso na espreguiçadeira
C_VIRA = pal("n4", "atrás") - .1                  # você vira para a piscina
BRACADA = pal("n4", "braçada") + .05              # o barulho de alguém nadando
C_AGUA = S("n5") - .1                             # a água mexendo, de perto
C_VAZIA = pal("n5", "mas") - .1                   # a piscina escura, vazia
C_CAIXA = S("n6") - .1                            # a caixa do interruptor
LIGA = pal("n6", "luz") + .1                      # a luz da piscina acende
C_ACESA = E("n6") + .15                           # a piscina acesa: vazia
C_ONDAS = S("n8") - .1                            # as ondas vindo para a borda
ONDA2 = S("n8") - 1.6
C_BORDA = pal("n8", "vêm") - .1                   # a borda do seu lado: a água passa por cima
PE0 = E("n8") + .2                                # a 1ª pegada molhada
C_PEGADAS = S("n9") - .1                          # as pegadas vindo até você
PE1 = E("n9") + .05
PE = [PE0] + [PE1 + sum(.5 * .9 ** j for j in range(k)) for k in range(1, 12)]   # 12 pegadas, cada vez mais rápido
C_PES = PE[-1] - .9                               # a última, nos seus pés: você olha para baixo
SUSTO = PE[-1] + 1.0                              # a luz da piscina apaga e a água bate na sua cara
C_SUSTO = SUSTO
PRETO = SUSTO + 1.05
CARTA = [PRETO + .35 + k * .3 for k in range(3)]
D = PRETO + FIM
CEL = (-2.92, .36, -.35); CENTRO = (0, -.3, 5.5)


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):   # yaw e pitch de c para o alvo
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def pecount(t):
    n = 0.
    for k, a in enumerate(PE):
        if t >= a: n = k + min(1, (t - a) / .08)
    return n


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.1, luz=0, onda=0, ox=0, oz=5, ot=0, pe=pecount(t), cel=.9, grao=.05, sw=0)
    if t >= LIGA: q["luz"] = 1 if t > LIGA + .25 else .5 * (int(t * 30) % 2); q["sw"] = 1
    if t >= SUSTO + .3: q["luz"] = 0 if t > SUSTO + .62 else (.15 if int(t * 26) % 2 else .8)
    if t >= BRACADA: q.update(onda=1, ox=.7, oz=5.6, ot=BRACADA)
    if t >= ONDA2: q.update(onda=1.5, ox=-.3, oz=4.6, ot=ONDA2)
    c = shot(t); P_ = lambda cam, alvo, fov: q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=olha(cam, alvo)[0] + .01 * r(3, 1.1), pitch=olha(cam, alvo)[1] + .01 * r(4, 1.3), fov=fov)
    if c == "gancho":    # a piscina escura, a água mexendo sozinha
        u = su(t / C_PORTAO); q.update(onda=1, ox=.5, oz=5.2, ot=-1.2); P_((-1.5, 1.55 - .1 * u, -1.0 + .3 * u), (0, -.3, 5.0), mix(1.0, .9, u))
    elif c == "portao":  # de fora: a grade, o portão, a placa, a luz amarela em cima
        u = su((t - C_PORTAO) / (C_PLACA0 - C_PORTAO)); P_((mix(.5, .1, u), 1.62, mix(-6.8, -5.6, u)), (0, 1.0, -4), mix(1.1, .95, u))
    elif c == "grade":   # rente à grade, olhando a piscina escura entre as barras
        u = su((t - C_GRADE) / (C_PLACA0 - C_GRADE)); P_((mix(-1.9, -1.75, u), 1.35, -4.35), (-.6, -.2, 4.5), mix(.85, .78, u))
    elif c == "placa0":
        u = su((t - C_PLACA0) / (C_PLACA - C_PLACA0)); P_((.05, 1.5, mix(-5.5, -5.15, u)), (0, 1.17, -4.03), .9)
    elif c == "placa":   # a placa, de perto: tempo de ler
        u = su((t - C_PLACA) / (C_DECK - C_PLACA)); P_((.0, 1.18, mix(-4.95, -4.88, u)), (0, 1.17, -4.03), mix(1.02, .92, u))
    elif c == "deck":    # andando pelo deck até as espreguiçadeiras
        u = (t - C_DECK) / (C_CEL - C_DECK); cam = (mix(-.7, -1.7, u), 1.6 + .02 * abs(math.sin(t * 6)), mix(-3.4, -2.4, u)); P_(cam, CEL, 1.05)
    elif c == "cel":     # o celular aceso na espreguiçadeira
        u = su((t - C_CEL) / (C_VIRA - C_CEL)); P_((-2.72, mix(1.1, 1.0, u), -.95), CEL, mix(.62, .55, u))
    elif c == "vira":    # você vira para a piscina
        u = su((t - C_VIRA) / .55); cam = (-2.6, 1.55, -.9); y0, p0 = olha(cam, CEL); y1, p1 = olha(cam, (-.3, -.2, 4.2)); q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=mix(y0, y1, u) + .01 * r(3, 1.1), pitch=mix(p0, p1, u), fov=1.05)
    elif c == "agua":    # a água mexendo, de perto: ninguém
        u = su((t - C_AGUA) / (C_VAZIA - C_AGUA)); P_((-1.0, 1.45, mix(.7, .9, u)), (.3, -.12, 4.0), mix(.66, .6, u))
    elif c == "vazia":   # a piscina inteira, escura, vazia
        u = su((t - C_VAZIA) / (C_CAIXA - C_VAZIA)); P_((-2.3, 1.62, mix(-.7, -.5, u)), CENTRO, mix(1.1, 1.0, u))
    elif c == "caixa":   # a caixa do interruptor na grade: a alavanca sobe
        u = su((t - C_CAIXA) / (C_ACESA - C_CAIXA)); P_((1.12, 1.42, mix(-3.28, -3.36, u)), (1.2, 1.22, -3.95), mix(.75, .68, u))
    elif c == "acesa":   # a piscina acesa: vazia
        u = su((t - C_ACESA) / (C_ONDAS - C_ACESA)); P_((.7, 1.62, mix(-3.0, -2.75, u)), CENTRO, mix(1.12, 1.02, u))
    elif c == "ondas":   # as ondas vindo para a borda
        u = su((t - C_ONDAS) / (C_BORDA - C_ONDAS)); P_((-1.25, 1.5, mix(.35, .45, u)), (-.35, -.12, 2.6), mix(.8, .72, u))
    elif c == "borda":   # a borda do seu lado: a água passa por cima
        u = su((t - C_BORDA) / (C_PEGADAS - C_BORDA)); P_((-1.5, 1.55, mix(-.05, .05, u)), (-.55, 0, 1.45), mix(.72, .64, u))
    elif c == "pes":    # a última pegada, nos seus pés; silêncio
        u = su((t - C_PES) / (SUSTO - C_PES)); P_((-1.95, 1.6, -2.25), (-1.86, 0, mix(-1.5, -1.8, u)), mix(.95, .8, u))
    elif c in ("susto", "final"):   # contraplano: a água estoura na borda, na sua cara, e a luz da piscina morre
        s = t - SUSTO; P_((-1.7, 1.25 - .2 * su(s / .15), -1.6), (-.6, -.1, 2.2), 1.1); q["roll"] += .09 * math.sin(s * 47) * math.exp(-s * 2.5); q["yaw"] += .06 * math.sin(s * 39) * math.exp(-s * 2.5); q["pitch"] += .1 * su(s / .12)
        q.update(onda=2.5, ox=-.6, oz=1.7, ot=SUSTO - .25)
    elif c == "pegadas":   # as pegadas vindo até você
        u = su((pecount(t) - .3) / 8.7); alvo = (mix(-.65, -1.75, u), 0, mix(1.2, -1.6, u)); P_((mix(-1.35, -1.95, u), 1.6, mix(-.35, -2.25, u)), alvo, mix(.95, .95, u))   # você recua enquanto elas vêm
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov luz onda ox oz ot pe cel grao sw".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"braçada.", "ninguém", "nela.", "luz.", "vazia.", "borda.", "lado."}


def molha(im, t):   # a água que estoura na sua cara: clarão, gotas na lente (cada uma uma lentinha que inverte a imagem), escorrendo
    from PIL import ImageFilter
    s = t - SUSTO; k = cl(1 - s / 1.0); g = np.random.default_rng(5)
    if k <= 0: return im
    sm = im.resize((360, 640)); a = np.asarray(sm).astype(np.float32); yy, xx = np.mgrid[0:640, 0:360].astype(np.float32); sx, sy = xx.copy(), yy.copy(); esc = np.zeros((640, 360), np.float32)
    for _ in range(30):
        cx, cy, rr = g.uniform(-20, 380), g.uniform(-40, 640) + s * g.uniform(40, 170), g.uniform(14, 62) * (.6 + .4 * k)
        ex = g.uniform(1.0, 1.7); dx, dy = (xx - cx) / rr, (yy - cy) / (rr * ex); d2 = dx * dx + dy * dy; m = d2 < 1
        sx[m] = cx - dx[m] * rr * .55; sy[m] = cy - dy[m] * rr * ex * .55; esc[m] = np.maximum(esc[m], (1 - d2[m]) ** .5)
    for _ in range(8):   # filetes escorrendo
        x0 = g.uniform(0, 360); w = g.uniform(3, 8); y1 = g.uniform(100, 300) + s * 400; m = (np.abs(xx - x0 - 3 * np.sin(yy / 40)) < w) & (yy < y1)
        sx[m] += 4; esc[m] = np.maximum(esc[m], .5)
    b = a[np.clip(sy, 0, 639).astype(int), np.clip(sx, 0, 359).astype(int)]
    bl = np.asarray(sm.filter(ImageFilter.GaussianBlur(4 + 6 * k))).astype(np.float32)
    o = bl * (1 - esc[..., None] * k) + b * esc[..., None] * k; o = o * (1 - .25 * esc[..., None] * k) + np.array([20, 40, 50]) * esc[..., None] * k
    if s < .1: o = o + (255 - o) * .7 * (1 - s / .1)
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).resize((1080, 1920), Image.BILINEAR)


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("ELE ESPERAVA", 860, 106, "#f3efe2"), ("A LUZ", 1020, 165, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    if t >= SUSTO and t < PRETO:   # a água na sua cara
        return
    if t < C_PORTAO:   # gancho: a regra que o final quebra, já no 1º quadro
        for tx, y, z, c in (("NÃO ACENDA", 300, 118, "#f6f1e2"), ("A LUZ", 450, 160, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=12, stroke_fill="#0a0a0c", anchor="mm")
    if LE[0] <= t < LE[1]: return   # quem fala aqui é a placa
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


CENAS = [("gancho", 0), ("portao", C_PORTAO), ("placa0", C_PLACA0), ("placa", C_PLACA), ("deck", C_DECK), ("cel", C_CEL), ("vira", C_VIRA), ("agua", C_AGUA), ("vazia", C_VAZIA),
         ("caixa", C_CAIXA), ("acesa", C_ACESA), ("ondas", C_ONDAS), ("borda", C_BORDA), ("pegadas", C_PEGADAS), ("pes", C_PES), ("susto", C_SUSTO), ("final", PRETO)]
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
        if not q["_preto"] and SUSTO <= t < PRETO: im = molha(im, t)
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(29); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); amb = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def clique(f=2400): x = T_(.12); return nor(np.where(x < .006, rui(.12, 2000, 9000), 0) + np.sin(2 * np.pi * f * x) * np.exp(-x * 220) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 90) * .3)
    def grilos(d):   # insetos da noite, longe
        x = T_(d); s = np.zeros(len(x))
        for f, a, b in ((4300, 11, .3), (5100, 14, .5), (3800, 9, .2)): s += np.sin(2 * np.pi * f * x) * (np.sin(2 * np.pi * a * x) > .2) * (np.sin(2 * np.pi * .23 * x + b * 6) > -.3) * .3
        return nor(s)
    def marola(d):   # a água batendo de leve na borda
        x = T_(d); return bordas(nor(rui(d, 150, 1200) * (.5 + .5 * np.sin(2 * np.pi * .7 * x) ** 2)), .5, .5)
    def bracada():   # alguém nadando: um braço entrando na água e a água escorrendo
        x = T_(1.6); s = nor(rui(1.6, 200, 5000)) * np.exp(-x * 5) * np.minimum(1, x * 60) + .5 * nor(rui(1.6, 600, 3000)) * np.exp(-np.maximum(0, x - .35) * 3) * (x > .35)
        bol = sum(np.sin(2 * np.pi * (700 + 900 * r.random()) * (x - a) * (1 + 2 * (x - a))) * np.exp(-np.maximum(0, x - a) * 40) * (x > a) for a in r.uniform(.05, .9, 9)) * .3
        return nor(s + bol)
    def pingo(): x = T_(.25); return nor(np.sin(2 * np.pi * (1400 - 2600 * x) * x) * np.exp(-x * 30))
    def pe_molhado(): x = T_(.35); return nor(.8 * nor(rui(.35, 300, 3500)) * np.exp(-x * 18) + np.sin(2 * np.pi * 70 * x) * np.exp(-x * 25) * .6 + .4 * nor(rui(.35, 1500, 6000)) * np.exp(-np.maximum(0, x - .05) * 30) * (x > .05))
    def zumbido(d): x = T_(d); return bordas(nor(np.sin(2 * np.pi * 60 * x) + .5 * np.sin(2 * np.pi * 120 * x) + .2 * nor(rui(d, 100, 400))), .05, .2)
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(amb, grilos(D), 0, .05); poe(amb, e("sopro", D), 0, .03)
    poe(mu, e("drone", C_ACESA, 44), 0, .06); poe(mu, e("drone", PRETO - C_ACESA + .3, 39), C_ACESA - .2, .09)
    poe(fx, marola(C_PORTAO + .2), 0, .14); poe(fx, marola(D - BRACADA), BRACADA, .2)
    for x in np.arange(C_DECK, C_CEL, .5): poe(fx, e("pisada"), x, .18)
    poe(fx, e("ranger", .8) * .6, C_DECK - .1, .05)   # o portão
    poe(fx, bracada(), BRACADA, .75)
    poe(fx, clique(900), LIGA - .05, .7); poe(fx, e("baque", 90) * .5, LIGA, .25); poe(mu, zumbido(SUSTO + .45 - LIGA), LIGA, .05)   # a alavanca e a luz
    poe(fx, marola(3), ONDA2 + .8, .3)
    poe(fx, pingo(), PE0 - .3, .3); poe(fx, pingo(), PE0 - .05, .25)
    for k, a in enumerate(PE): poe(fx, pe_molhado(), a, .3 + .05 * k); poe(fx, pingo(), a + .12, .18)
    cala = np.ones(N); i0, i1 = int((SUSTO - .4) * SR), int((SUSTO - .03) * SR); cala[i0:i1] = 0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; mu *= cala; amb *= cala
    poe(fx, bracada() * .8, SUSTO, 1.2); poe(fx, e("baque", 42), SUSTO, 1.3); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .02, 1.3); poe(fx, clique(600), SUSTO + .45, .8)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .5, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + (fx + amb) * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = PE[3] + .1; q0 = par(tq); q0.update(grao=.02, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("QUEM SAIU", 1450, 130, "#fff8e6"), ("DA PISCINA", 1600, 130, "#fff8e6"), ("VAZIA?", 1765, 150, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
