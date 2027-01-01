"""O ESPANTALHO (isca, Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640; aqui entram câmera, tempo, legenda e o som.
Regra escrita (tábua pintada à mão, pregada num mourão da cerca): "se o espantalho estiver virado pra estrada: não olhe pra ele. continue andando".
Estrada de terra de noite, voltando do sítio. Você passa por ele: está virado para o milho. Um pouco adiante, olha de lado: agora está virado
para a estrada. Você abaixa o olhar e apressa o passo. A cruz ficou vazia, só a camisa no chão; o milho atrás de você se mexe contra o vento.
Silêncio. Você olha para trás (quebra a regra): ele está parado no meio da estrada, a dois passos, inclinando a cabeça. Sem rosto: só a costura."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.2, n2=.2, n3=.15, n4=.3, n5=.4); RIT = 1.18; FIM = 1.3; LER = 2.2
FONTES = [P / "cena.c", P / "texturas.py"]


def ler(arq):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={RIT}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); n = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > n * .08)[0]; i, f = max(0, v[0] - 1300), min(len(a), v[-1] + 4000); a = a[i:f].copy()
    a[:500] *= np.linspace(0, 1, 500); a[-1500:] *= np.linspace(1, 0, 1500); m = len(a) // 1102; fr = np.sqrt((a[:m * 1102].reshape(m, 1102) ** 2).mean(1)); a *= .15 / np.percentile(fr[fr > fr.max() * .12], 75); return np.tanh(a * 1.1) / 1.1, i / SR


def aperta(a, ws, maxp=.28):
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
        fim = int((p[-1]["f"] / RIT - corte + .3) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
    if a is not None and len(p) == len(ws) and w[0] > .15:   # silêncio/ruído antes da 1ª palavra: corta
        c0 = w[0] - .08; a = a[int(c0 * SR):].copy(); a[:500] *= np.linspace(0, 1, 500); w = [x - c0 for x in w]
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += LER   # tempo de ler a tábua
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w: S(k) + next(x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w)
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
SX, SZ, TZ = 3.2, 7.0, 5.0
C_EST = pal("n1", "voltando") - .05               # a estrada: a cerca, o milho, o espantalho lá na frente
C_TAB0 = pal("n2", "uma") - .1                    # chegando no mourão da tábua
LE = (E("n2") + .05, E("n2") + LER)               # tempo de ler a tábua (sem legenda)
C_TAB = LE[0] - .2
C_PASSA = LE[1]                                   # passando por ele: de costas, virado para o milho
C_PES = pal("n3", "para") - .05                  # já passou: olhar nos pés, a lanterna na terra
C_OLHA = S("n4") - .15                            # adiante, de lado: agora virado para a estrada
C_ANDA = E("n4") + .05                            # olhar no chão, passo apressado
C_CRUZ = S("n5") + .05                            # a cruz vazia, a camisa no chão
C_CAMISA = pal("n5", "vazia") - .05                 # a camisa dele, caída no pé da cruz
C_MILHO = E("n5") + .12                           # o milho atrás de você mexendo contra o vento
SUSTO = C_MILHO + 1.25                            # você olha para trás
C_SUSTO = SUSTO - .2                              # o giro (ainda no silêncio)
PRETO = SUSTO + 1.1
CARTA = [PRETO + .3 + k * .3 for k in range(3)]
D = PRETO + FIM
BICHO = (.05, 0, 11.25)


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def olha(c, alvo):
    dx, dy, dz = alvo[0] - c[0], alvo[1] - c[1], alvo[2] - c[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    lua = .62 + .12 * math.sin(t * .7) + .1 * math.sin(t * 1.9 + 1)
    q = dict(t=t, cx=0, cy=1.6, cz=0, yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.0, lua=lua, lant=1.0, ang=0, solto=0, ex=-3.5, ez=10, eang=1.5708, incl=.12, mexe=0, mz=9, grao=.05, vento=1, hy=0)
    if t >= .5: q["hy"] = -.6 * su((t - .5) / .08); q["incl"] = .12 + .33 * su((t - .5) / .08)   # o tranco: a cabeça já começa a virar
    if t >= C_OLHA: q.update(ang=math.pi, incl=.3, hy=0)
    if t >= C_ANDA + .3: q["solto"] = 1
    c = shot(t); Pq = lambda cam, alvo, fov: q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=olha(cam, alvo)[0] + .01 * r(3, 1.1), pitch=olha(cam, alvo)[1] + .01 * r(4, 1.3), fov=fov)
    anda = lambda amp=.02, f=6: amp * abs(math.sin(t * f))
    if c == "gancho":   # ele de perto, contra o céu, a camisa no vento
        u = su(t / C_EST); Pq((1.32, 1.4 - .05 * u, mix(8.15, 7.95, u)), (3.2, 1.98, 7.0), mix(.8, .72, u))
    elif c == "estrada":
        u = (t - C_EST) / (C_TAB0 - C_EST); Pq((.15, 1.6 + anda(), mix(.8, 2.0, u)), (2.2, 1.5, 7.5), .95)
    elif c == "tab0":
        u = su((t - C_TAB0) / (C_TAB - C_TAB0)); Pq((mix(.45, .52, u), 1.55 - .04 * u + anda(.012), mix(3.25, 3.85, u)), (1.64, 1.05, TZ), mix(.95, .88, u))
    elif c == "tab":    # a tábua, de frente: tempo de ler
        u = su((t - C_TAB) / (C_PASSA - C_TAB)); Pq((mix(.3, .36, u), 1.12, TZ + .02), (1.64, 1.05, TZ), mix(.84, .8, u))
    elif c == "passa":  # passando por ele: de costas para a estrada
        u = (t - C_PASSA) / (C_OLHA - C_PASSA); Pq((.35, 1.6 + anda(), mix(5.6, 6.6, u)), (3.2, 1.75, 7.0), .92)
    elif c == "pes":    # já passou dele: olhar nos pés, a lanterna na terra
        u = (t - C_PES) / (C_OLHA - C_PES); z = mix(7.6, 8.5, u); Pq((.1 + .02 * math.sin(t * 6), 1.58 + anda(.03, 7), z), (.2, 0, z + .9), 1.0); q["roll"] += .02 * math.sin(t * 7)
    elif c == "olha2":  # de lado, lá atrás, fechado na cabeça: a costura olhando a estrada
        u = su((t - C_OLHA) / (C_ANDA - C_OLHA)); Pq((.1, 1.6, mix(10.2, 10.35, u)), (3.2, 2.17, 7.0), mix(.24, .17, u)); q["lant"] = 2.6
    elif c == "anda":   # olhar no chão, passo apressado
        u = (t - C_ANDA) / (C_CRUZ - C_ANDA); z = mix(10.4, 11.3, u); Pq((.05 + .03 * math.sin(t * 9), 1.55 + anda(.035, 9), z), (.15, 0, z + 1.5), 1.05); q["roll"] += .03 * math.sin(t * 9)
    elif c == "cruz":   # de relance: a cruz vazia
        u = su((t - C_CRUZ) / (C_MILHO - C_CRUZ)); Pq((.3, mix(.8, .74, u), mix(10.35, 10.45, u)), (3.2, 1.6, 7.0), mix(.7, .64, u)); q["lant"] = 1.6   # baixo, contra o céu: a trave vazia recortada pelo luar
    elif c == "camisa": # fechado: a camisa caída no chão, amarfanhada, a manga torcida
        u = su((t - C_CAMISA) / (C_MILHO - C_CAMISA)); Pq((.6, 1.9, mix(11.2, 11.1, u)), (2.75, .06, 7.1), mix(.3, .26, u)); q["lant"] = 3.5
    elif c == "milho":  # o milho atrás de você, do lado da estrada, mexendo contra o vento
        u = su((t - C_MILHO) / (SUSTO - .35 - C_MILHO)); Pq((.3, 1.6, 12.6), (-1.9, 1.5, mix(10.6, 11.0, u)), 1.1); q.update(lant=2.6, lua=.95); q.update(mexe=1, mz=mix(10.0, 11.5, u), ex=-3.4, ez=mix(10.0, 11.5, u))
    elif c in ("susto", "final"):   # você vira: ele, parado no meio da estrada, a dois passos
        cam = (0, 1.58, 12.5); q.update(ex=BICHO[0], ez=BICHO[2], eang=math.pi / 2, solto=1); s = t - C_SUSTO
        y0, p0 = olha(cam, (-1.9, 1.5, 11.0)); y1, p1 = olha(cam, (BICHO[0], 1.92, BICHO[2])); y1 -= 2 * math.pi if y1 - y0 > math.pi else 0
        u = su(s / .2); q.update(cx=cam[0], cy=cam[1], cz=cam[2], yaw=mix(y0, y1, u), pitch=mix(p0, p1, u), fov=.92); q["incl"] = .05 + .5 * su((t - SUSTO - .15) / .8)
        if t >= SUSTO: k = t - SUSTO; q["roll"] += .06 * math.sin(k * 41) * math.exp(-k * 3); q["yaw"] += .04 * math.sin(k * 37) * math.exp(-k * 3); q["cz"] += .1 * su(k / .12); q["lant"] = .5 if int(t * 20) % 7 else .25; q["lua"] = .8
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov lua lant ang solto ex ez eang incl mexe mz grao vento hy".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"estrada.", "vazia."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .3:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for tx, y, z, c in (("ELE SAIU", 860, 140, "#f3efe2"), ("DA CRUZ", 1020, 150, "#e3352c")): d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        if t >= PRETO + .9:
            for tx, y in (("VOCÊ OLHARIA", 1250), ("PRA TRÁS?", 1345)): d.text((540, y), tx, font=fn(76), fill="#f3efe2", anchor="mm")
        return
    if t >= C_SUSTO: return   # o susto limpo
    if LE[0] <= t < LE[1]: return   # quem fala aqui é a tábua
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


CENAS = [("gancho", 0), ("estrada", C_EST), ("tab0", C_TAB0), ("tab", C_TAB), ("passa", C_PASSA), ("pes", C_PES), ("olha2", C_OLHA), ("anda", C_ANDA), ("cruz", C_CRUZ), ("camisa", C_CAMISA), ("milho", C_MILHO), ("susto", C_SUSTO), ("final", PRETO)]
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
        if not q["_preto"] and SUSTO <= t < SUSTO + .07: im = Image.blend(im, Image.new("RGB", im.size, "#eef2ff"), .45 * (1 - (t - SUSTO) / .07))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(37); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); amb = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def grilos(d):   # insetos da roça
        x = T_(d); s = np.zeros(len(x))
        for f, a, b in ((4300, 11, .3), (5100, 14, .5), (3800, 9, .2), (4700, 17, .8)): s += np.sin(2 * np.pi * f * x) * (np.sin(2 * np.pi * a * x) > .2) * (np.sin(2 * np.pi * .23 * x + b * 6) > -.3) * .3
        return nor(s)
    def folhas(d, f=.35):   # o milho no vento: chiado alto em rajadas
        x = T_(d); return bordas(nor(rui(d, 1800, 8000) * (.35 + .65 * (.5 + .5 * np.sin(2 * np.pi * f * x + np.sin(2 * np.pi * .13 * x) * 2)) ** 2)), .4, .4)
    def mexendo(d):   # alguém passando por dentro do milho: folhas quebrando em trancos, cada vez mais perto
        x = T_(d); tr = sum(np.exp(-np.maximum(0, x - a) * 14) * (x > a) for a in np.arange(0, d, .17) + r.uniform(0, .05, len(np.arange(0, d, .17))))
        return nor(nor(rui(d, 900, 6500)) * tr * (.3 + .7 * x / d) + .4 * nor(rui(d, 150, 700)) * tr * (x / d))
    def terra(): x = T_(.22); return nor(.9 * nor(rui(.22, 400, 4000)) * np.exp(-x * 26) + np.sin(2 * np.pi * 75 * x) * np.exp(-x * 30) * .5 + .35 * nor(rui(.22, 2500, 8000)) * np.exp(-np.maximum(0, x - .04) * 40) * (x > .04))
    def palha(d): x = T_(d); return nor(sum(np.where(x > a, nor(rui(d, 1200, 7000)) * np.exp(-np.maximum(0, x - a) * 60), 0) for a in r.uniform(0, d * .8, 14)))
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    poe(amb, grilos(D), 0, .05); poe(amb, e("sopro", D), 0, .06); poe(amb, folhas(D), 0, .07)
    poe(mu, e("drone", D - C_OLHA, 38), C_OLHA - .2, .07)
    for x in np.arange(C_EST, C_OLHA - .1, .55): poe(fx, terra(), x, .22)
    for x in np.arange(C_OLHA + .1, C_ANDA, .6): poe(fx, terra(), x, .16)
    poe(fx, e("ranger", .7) * .5, C_OLHA + .1, .07)   # a madeira da cruz rangendo
    poe(fx, e("ranger", .25) * .6, .5, .12); poe(fx, e("estalo") * .5, .5, .1)   # o tranco da cabeça no gancho
    for x in np.arange(C_ANDA, C_MILHO + .15, .36): poe(fx, terra(), x, .3)
    poe(fx, folhas(SUSTO - C_MILHO, .9), C_MILHO, .12); poe(fx, mexendo(SUSTO - .4 - C_MILHO), C_MILHO + .05, .45)
    cala = np.ones(N); i0, i1 = int((SUSTO - .4) * SR), int((SUSTO - .03) * SR); cala[i0:i1] = 0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; mu *= cala; amb *= cala
    poe(fx, e("baque", 44), SUSTO, 1.3); poe(fx, palha(.5), SUSTO, .9); poe(fx, e("agudo", .4) * .5, SUSTO + .02, .4); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .02, 1.2)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .4, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + (fx + amb) * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = SUSTO + .7; q0 = par(tq); q0.update(grao=.02, _preto=False, lant=1.4, roll=0)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("ELE SAIU", 1450, 140, "#fff8e6"), ("DA CRUZ", 1600, 150, "#ff3a2e"), ("VOCÊ OLHARIA?", 1765, 108, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
