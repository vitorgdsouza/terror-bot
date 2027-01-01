"""A BARRACA (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4 | python3 filme.py thumb saida.jpg
Animação própria: cena.c desenha em 360x640 (jeito de videogame antigo); aqui entram câmera, tempo, legenda e o som.
Regra escrita (o cartão plastificado do guarda-parque, preso na lona da porta): "1. se chamarem seu nome lá fora, não responda;
2. não abra o zíper antes de o sol nascer; 3. se o zíper abrir sozinho, feche os olhos e conte até 10".
Acampando no mato, seu amigo foi buscar lenha e não voltou. Lá fora alguém chama o seu nome com a voz dele e você responde (quebra a 1).
Os passos dão a volta na barraca, uma mão afunda a lona, as estacas estalam. O zíper começa a abrir sozinho, de baixo para cima.
Você não fecha os olhos (quebra a 3). Susto: pela fresta, dedos compridos e cinza contornam a borda da lona; no escuro, um brilho úmido."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.25, n2=.35, n3=.5, n4=1.1, n5=.35, n6=1.0, n7=.45, n8=.5, n9=.55, n10=.45, n11=.35); RIT = 1.03; FIM = 2.3
FONTES = [P / "cena.c", P / "texturas.py"]
TL, TW, TH = 1.05, .85, 1.15


def ler(arq, ini=0.):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={RIT}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); n = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > n * .08)[0]; v = v[v >= int(ini * SR)] if ini > 0 and (v >= int(ini * SR)).any() else v
    i, f = max(0, v[0] - 1300), min(len(a), v[-1] + 4000); a = a[i:f].copy()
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
    p = TJ.get(id_, {}).get("palavras", [])
    if arq.exists(): a, corte = ler(arq, p[0]["i"] / RIT - .15 if len(p) == len(ws) else 0.); d = len(a) / SR
    else: a = None; corte = 0; d = len(ws) / 2.4 + .3
    w = [max(0, x["i"] / RIT - corte) for x in p] if len(p) == len(ws) else list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .95)
    if a is not None and len(p) == len(ws):
        fim = int((p[-1]["f"] / RIT - corte + .45) * SR)
        if fim < len(a): a = a[:fim].copy(); a[-1500:] *= np.linspace(1, 0, 1500)
    if a is not None: a, w = aperta(a, w); d = len(a) / SR
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
    if id_ == "n2": t += 3.0   # tempo de ler o cartão
    if id_ == "n3": t += .9    # o chamado lá fora
    if id_ == "n5": t += .5    # silêncio depois de responder
    if id_ == "n9": t += .7    # o zíper subindo
S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
pal = lambda k, w, n=0: S(k) + [x for z, x in X[k]["w"] if z.lower().strip(".,:?!") == w][n]
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos
C_SACO = pal("n1", "faz") - .12                  # o saco de dormir do amigo, vazio
C_PORTA = S("n2") - .1                           # a porta da barraca, com o cartão
LE = (E("n2") + .05, E("n2") + 3.0)             # tempo de ler o cartão (sem legenda)
C_CARTAO = LE[0] - .35
C_PAREDE = S("n3") - .1                          # a lona da esquerda: "lá fora"
CHAMA = E("n3") + .1                             # o chamado abafado, do lado de fora
C_CHAMA = CHAMA - .05
C_SOMBRA = S("n3") + (CHAMA - S("n3")) * .45   # a lanterna acha o ponto: uma silhueta passa por fora da lona
C_SACO2 = S("n4") - .1                           # a cabeceira do saco dele
C_RESP = S("n5") - .1                            # você se inclina para a porta e responde
PASSOS0 = E("n5") + .35
C_VOLTA = S("n6") - .2                           # os passos dão a volta: o ombro raspando a lona
C_MAO = S("n7") - .1                             # a mão afunda a lona da direita
AFUNDA = pal("n7", "afunda") - .1
C_ESTACA = S("n8") - .1                          # o canto da frente: a barra levanta
ESTALOS = [pal("n8", "estalam") + .1, pal("n8", "uma", 0) + .05, pal("n8", "uma", 1) + .05]
C_ZIPER = S("n9") - .1                           # o zíper começa a abrir
ABRE = pal("n9", "zíper") + .15
C_ZIPER2 = pal("n9", "sozinho") - .1             # de lado, mais perto: a fresta
C_REGRA = S("n10") - .1                          # o cartão de novo: a regra 3
C_NAO = S("n11") - .1                            # você não fecha: a fresta crescendo
SUSTO = E("n11") + .7
PRETO = SUSTO + 1.35
CARTA = [PRETO + .35 + k * .32 for k in range(3)]
D = PRETO + FIM
OLHO = (-.28, .66, -.5)


def mira(o, a): dx, dy, dz = a[0] - o[0], a[1] - o[1], a[2] - o[2]; return math.atan2(dx, dz), math.atan2(dy, math.hypot(dx, dz))


def zip_(t):   # altura do zíper aberto e meia largura da fresta
    if t < ABRE: return 0., 0.
    u = (t - ABRE); z = min(.72, .05 + .11 * u + .012 * u * u); g = min(.16, .22 * z)
    return z, g


def bate(t, bs):
    return sum(math.exp(-max(0, t - b) * 22) * math.sin((t - b) * 90) for b in bs if t >= b)


def shot(t):
    cs = [n for n, a in CENAS if a <= t]; return cs[-1] if cs else CENAS[0][0]


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=OLHO[0], cy=OLHO[1], cz=OLHO[2], yaw=0, pitch=0, roll=.012 * r(5, .9), fov=1.1, lamp=1 + .05 * math.sin(t * 7.3), lua=1, tre=0, zip=0, gap=0, rz=0, ra=0, mao=0, lift=0, dedos=0, olho=0, sac=0, bojo=0, sil=-9, grao=.05)
    z, g = zip_(t); q.update(zip=z, gap=g)
    resp = lambda: .006 * math.sin(t * 2.6)   # a respiração de quem está sentado
    def olha(o, a, fov, dy=.008, dx=.01):
        y, p = mira(o, a); q.update(cx=o[0], cy=o[1] + resp(), cz=o[2], yaw=y + dx * r(3, 1.1), pitch=p + dy * r(4, 1.3), fov=fov)
    if t >= PASSOS0 and t < SUSTO:   # os passos dão a volta: o ombro raspa a lona da esquerda
        u = (t - C_VOLTA) / (C_MAO - C_VOLTA + .3); q.update(rz=mix(.95, -.9, u), ra=math.sin(math.pi * cl(u)) if 0 < u < 1 else 0)
    if t >= AFUNDA: q["mao"] = su((t - AFUNDA) / .55) * (1 - su((t - C_ESTACA - .2) / .6))
    for k, e in enumerate(ESTALOS):
        if t >= e: q["lift"] = (k + 1) / 3 * su((t - e) / .08); q["sac"] = max(q["sac"], math.exp(-(t - e) * 5))
    c = shot(t)
    if c == "ziper0":   # gancho: o puxador do zíper tremendo, de perto (alguém segura o de fora)
        u = su(t / C_SACO); olha((-.1, .3, TL - .4 + .06 * u), (.02, .1, TL), mix(.85, .75, u)); q["tre"] = 1; q["bojo"] = .55 + .45 * math.sin(t * 2.4)
    elif c == "saco":   # o saco de dormir do amigo, aberto e vazio
        u = su((t - C_SACO) / (C_PORTA - C_SACO)); olha(OLHO, (.36, .05, mix(-.35, -.2, u)), mix(1.0, .9, u))
    elif c == "porta":  # a porta da barraca, o zíper fechado, o cartão na lona
        u = su((t - C_PORTA) / (C_CARTAO - C_PORTA)); olha((mix(-.28, -.24, u), .6, mix(-.45, -.15, u)), (-.12, .42, TL), mix(1.05, .95, u))
    elif c == "cartao":  # o cartão, de perto: tempo de ler
        u = su((t - C_CARTAO) / (LE[1] - C_CARTAO)); olha((-.3, .365, TL - mix(.33, .3, u)), (-.3, .36, TL), 1.0, .003, .004)
    elif c == "parede": # procurando o som: a lanterna corre a lona da esquerda até a porta
        u = su((t - C_PAREDE) / (C_CHAMA - C_PAREDE)); a = mix(-2.5, -1.2, u); olha(OLHO, (OLHO[0] + math.sin(a), .25, OLHO[2] + math.cos(a)), 1.25); q["lamp"] = 1.5
    elif c == "sombra": # a lona da esquerda, com a lanterna: do lado de fora, uma silhueta passa devagar tapando o luar
        u = su((t - C_SOMBRA) / (C_CHAMA - C_SOMBRA)); olha((-.15, .5, -.5), (-.6, .62, mix(-.1, .05, u)), mix(1.25, 1.15, u)); q.update(lua=4.5, lamp=.4, sil=mix(-.55, .45, (t - C_SOMBRA) / (C_CHAMA - C_SOMBRA + .2)))
    elif c == "chama":  # o chamado vem de trás da porta: a lona da porta estufa para dentro, bem devagar
        u = su((t - C_CHAMA) / (C_SACO2 - C_CHAMA)); olha((-.42, .45, mix(.45, .55, u)), (.07, .42, TL), mix(.85, .78, u)); q["bojo"] = su((t - C_CHAMA) / .8) * .8
    elif c == "saco2":  # a cabeceira do saco dele: a voz é a dele
        u = su((t - C_SACO2) / (C_RESP - C_SACO2)); olha((-.15, .55, -.45), (.36, .08, -.78), mix(.85, .75, u))
    elif c == "resp":   # você se inclina para a porta e responde
        u = su((t - C_RESP) / (C_VOLTA - C_RESP)); olha((-.22, mix(.62, .56, u), mix(-.45, -.1, u)), (0, .35, TL), mix(1.05, .95, u))
    elif c == "volta":  # os passos dão a volta: a lona da esquerda, o ombro passando por fora
        u = su((t - C_VOLTA) / (C_MAO - C_VOLTA)); olha((.2, .55, -.15), (-.7, .4, mix(.25, -.3, u)), 1.15, .01, .012)
    elif c == "mao":    # a lona da direita afunda com uma mão
        u = su((t - C_MAO) / (C_ESTACA - C_MAO)); olha((mix(-.12, -.05, u), .58, mix(-.2, -.12, u)), (.46, .5, .14), mix(.95, .78, u)); q["lamp"] *= .6
    elif c == "estaca": # o canto da frente: as estacas estalam e a barra da lona sobe
        u = su((t - C_ESTACA) / (C_ZIPER - C_ESTACA)); olha((.2, .45, .45), (TW - .15, .05, TL - .1), mix(.95, .85, u), .012, .015)
    elif c == "ziper":  # o zíper começa a abrir, de baixo para cima
        u = su((t - C_ZIPER) / (C_REGRA - C_ZIPER)); olha((.02, .32, TL - mix(.46, .38, u)), (0, mix(.12, .25, u), TL), mix(.85, .78, u))
    elif c == "ziper2": # de lado e mais perto: a fresta preta subindo
        u = su((t - C_ZIPER2) / (C_REGRA - C_ZIPER2)); olha((-.2, .22, TL - mix(.34, .3, u)), (.01, mix(.2, .26, u), TL), mix(.8, .74, u))
    elif c == "regra":  # o cartão: a regra 3
        u = su((t - C_REGRA) / (C_NAO - C_REGRA)); olha((-.3, .345, TL - .36), (-.3, .355, TL), mix(.92, .87, u), .008, .01)
    elif c == "nao":    # você não fecha os olhos: a fresta abrindo
        u = su((t - C_NAO) / (SUSTO - C_NAO)); olha((mix(-.08, .0, u), mix(.5, .44, u), mix(.1, .42, u)), (.02, .33, TL), mix(1.0, .9, u))
    elif c == "susto":  # de perto: os dedos contornam a borda da lona; lá no escuro, o brilho
        s = t - SUSTO; u = su(s / .2); o = (-.03, .46, TL - .32 - .03 * u); olha(o, (.035, .42, TL), mix(1.1, 1.04, u), .004, .005)
        q.update(dedos=su(s / .3), olho=0 if .62 < s < .7 else 1, lamp=1.15); q["roll"] += .04 * math.sin(s * 41) * math.exp(-s * 4); q["yaw"] += .015 * math.sin(s * 53) * math.exp(-s * 5)
    q["_preto"] = t >= PRETO
    return q


K = "t cx cy cz yaw pitch roll fov lamp lua tre zip gap rz ra mao lift dedos olho sac bojo sil grao".split()
fn = lambda z, n="ArchivoBlack-Regular.ttf": ImageFont.truetype(str(R.parent / "assets/fontes" / n), z)
FORTE = {"hora.", "nome.", "dele.", "aqui.", "lona.", "estalam.", "sozinho.", "olhos.", "fecha."}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        b = bate(t, CARTA); dx, dy = int(12 * b), int(8 * bate(t + .013, CARTA))
        for k, (tx, y, z, c) in enumerate((("ELE SABE", 800, 150, "#f3efe2"), ("O SEU NOME", 970, 130, "#e3352c"), ("VOCÊ RESPONDERIA?", 1180, 76, "#f3efe2"))):
            if t >= CARTA[k]: d.text((540 + dx, y + dy), tx, font=fn(z), fill=c, anchor="mm")
        return
    if t >= SUSTO: return   # o susto fica limpo
    if LE[0] <= t < LE[1]: return   # quem fala aqui é o cartão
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


CENAS = [("ziper0", 0), ("saco", C_SACO), ("porta", C_PORTA), ("cartao", C_CARTAO), ("parede", C_PAREDE), ("sombra", C_SOMBRA), ("chama", C_CHAMA), ("saco2", C_SACO2), ("resp", C_RESP),
         ("volta", C_VOLTA), ("mao", C_MAO), ("estaca", C_ESTACA), ("ziper", C_ZIPER), ("ziper2", C_ZIPER2), ("regra", C_REGRA), ("nao", C_NAO), ("susto", SUSTO), ("final", PRETO)]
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
        if not q["_preto"] and SUSTO <= t < SUSTO + .08: im = Image.blend(im, Image.new("RGB", im.size, "#e8e4dc"), .45 * (1 - (t - SUSTO) / .08))
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(31); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); fora = np.zeros(N)
    g = dict(np=np, SR=SR, N=N, r=r); exec((R / "som.py").read_text(), g); poe = g["poe"]; e = lambda n, *a: g[n](*a); T_, nor, rui, bordas = g["T_"], g["nor"], g["rui"], g["bordas"]
    def grave(x, hi=1800):
        f = np.fft.rfft(x); q_ = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(f / (1 + (q_ / hi) ** 4), len(x))
    def dente(): x = T_(.03); return nor(rui(.03, 1800, 9000)) * np.exp(-x * 260) + np.sin(2 * np.pi * 3100 * x) * np.exp(-x * 400) * .4
    def folha(): x = T_(.22); return nor(rui(.22, 500, 6000) * (r.random(len(x)) > .55)) * np.exp(-x * 14) * .8 + nor(np.sin(2 * np.pi * 70 * x) * np.exp(-x * 30)) * .5
    def lona_(d): x = T_(d); return bordas(nor(rui(d, 300, 3500) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 3.1 * x)))), .05, .2)
    def grilos(d):
        x = T_(d); c = np.zeros(len(x))
        for f0, rt, fase in ((4400, 2.6, 0), (4900, 3.3, .4), (3900, 2.1, .9)):
            env = (np.sin(2 * np.pi * rt * x + fase) > .3) * (np.sin(2 * np.pi * 38 * x) > 0); c += np.sin(2 * np.pi * f0 * x) * env
        return bordas(c / 3, .3, .25)
    def chamado():   # um nome chamado de longe, abafado pela lona: dois sopros com formantes de voz, sem palavra nenhuma
        d = .95; x = T_(d); s = np.zeros(len(x))
        for a, b, f1, f2, amp in ((0, .34, 520, 950, 1), (.42, .9, 700, 1200, .85)):
            k = (x >= a) & (x < b); u = (x[k] - a) / (b - a); env = np.sin(np.pi * u) ** .7
            src = rui(d, 80, 4000)[:k.sum()] * .6 + np.sign(np.sin(2 * np.pi * np.cumsum(np.full(k.sum(), 150 - 20 * u.mean())) / SR)) * .25
            y = np.zeros(k.sum()); ff = np.fft.rfft(src); fq = np.fft.rfftfreq(k.sum(), 1 / SR)
            for fo, bw in ((f1, 120), (f2, 160), (2500, 300)): y += np.fft.irfft(ff * np.exp(-((fq - fo) / bw) ** 2), k.sum())
            s[k] += nor(y) * env * amp
        return nor(grave(s, 1400))
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    # a noite: grilos até o chamado (aí o mato inteiro se cala), vento na lona, um drone grave por baixo
    poe(fora, grilos(CHAMA + .2), 0, .05); poe(mu, e("sopro", D), 0, .06); poe(mu, e("drone", SUSTO, 43), 0, .06); poe(mu, e("drone", SUSTO - C_VOLTA, 38), C_VOLTA, .07)
    # gancho: os dentes do zíper batendo (alguém mexe no puxador de fora)
    for x in np.arange(.02, C_SACO + .3, .045) + r.random(len(np.arange(.02, C_SACO + .3, .045))) * .02: poe(fx, dente(), x, .22 + .1 * r.random())
    for x in (.4, 1.1, 1.75): poe(fora, grave(folha(), 1500), x, .25)
    poe(fx, e("estalo") * .3, C_SACO - .05, .12)
    poe(fora, chamado(), CHAMA, .5)
    poe(fx, e("respira", PASSOS0 - S("n5")), S("n5") + .1, .06)
    # os passos nas folhas dando a volta (mais alto quando passam perto de você)
    xs = np.arange(PASSOS0, C_ESTACA, .52)
    for i, x in enumerate(xs): u = (x - PASSOS0) / (C_ESTACA - PASSOS0); poe(fora, grave(folha(), 1100 + 1600 * math.sin(math.pi * u)), x, .35 + .45 * math.sin(math.pi * u))
    poe(fx, grave(lona_(1.5), 2200), C_VOLTA + .3, .25)   # o ombro raspando a lona
    poe(fx, grave(lona_(.9), 1500), AFUNDA, .35); poe(fx, grave(e("ranger", .7), 900), AFUNDA + .1, .12)   # a lona esticando com a mão
    for x in ESTALOS: poe(fx, e("estalo"), x, .55); poe(fx, grave(e("baque", 55), 600), x, .35); poe(fx, grave(lona_(.3), 2000), x + .02, .3)
    # o zíper abrindo devagar: dente por dente, cada vez mais rápido
    tz = ABRE; k = 0
    while tz < SUSTO - .4: poe(fx, dente(), tz, .28 + .12 * min(1, (tz - ABRE) / 3)); tz += max(.035, .12 - .012 * k); k += 1
    mu += 0; poe(mu, e("agudo", SUSTO - C_NAO), C_NAO, .04)
    fx = fx + grave(fora, 1600) * 1.0
    cala = np.ones(N); i0, i1 = int((SUSTO - .38) * SR), int((SUSTO - .03) * SR); cala[i0:i1] = 0; cala = np.convolve(cala, np.ones(441) / 441, "same"); fx *= cala; mu *= cala
    poe(fx, e("corredica", .25), SUSTO - .02, .9); poe(fx, e("baque", 40), SUSTO, 1.4); poe(fx, e("grito", PRETO - SUSTO + .1), SUSTO + .02, 1.1)
    poe(mu, e("drone", FIM + .2, 33), PRETO, .05); poe(fx, e("pulso"), PRETO + .5, .5); [poe(fx, nor(rui(.12, 1500, 8000)), c, .55) for c in CARTA]
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .35 * env) * .8 + mu * (1 - .4 * env)) * 1.25) * .92; m = np.nan_to_num(m[:int(D * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H, par, legenda
    W, H = 1080, 1920; tq = SUSTO + .5; q0 = par(tq); q0.update(olho=1); q0.update(grao=.02, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([tq])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("ELE CHAMOU", 1440, 120, "#fff8e6"), ("O SEU NOME.", 1590, 130, "#ff3a2e"), ("VOCÊ RESPONDERIA?", 1750, 80, "#fff8e6")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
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
