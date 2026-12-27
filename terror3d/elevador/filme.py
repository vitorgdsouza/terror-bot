"""O ELEVADOR (Você Escaparia?). python3 filme.py folha saida.jpg [n] | python3 filme.py video saida.mp4
Tudo é animação própria: cena.c desenha em 360x640 (jeito de videogame antigo) e aqui entram câmera, tempo, legenda e som."""
import json, math, subprocess, sys, tempfile
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parent; R = P.parent; SR = 44100; FPS = 24; W, H = 360, 640
F = json.loads((P / "falas.json").read_text()); V = P / "voz"; TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
PAUSA = dict(n1=.25, n2=2.3, n3=3.0, n4=2.9, n5=2.5, n6=1.9, n7=1.0, n8=1.75, n9=2.2, n10=1.55); RIT = 1.04; FIM = 3.3


def ler(arq):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={RIT}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); n = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > n * .08)[0]; i, f = max(0, v[0] - 1300), min(len(a), v[-1] + 4000); a = a[i:f].copy()
    a[:500] *= np.linspace(0, 1, 500); a[-1500:] *= np.linspace(1, 0, 1500); m = len(a) // 1102; fr = np.sqrt((a[:m * 1102].reshape(m, 1102) ** 2).mean(1)); a *= .15 / np.percentile(fr[fr > fr.max() * .12], 75); return np.tanh(a * 1.1) / 1.1, i / SR


t = 0; X = {}; voz = []
for id_, _, txt, _ in F:
    t += PAUSA[id_]; arq = V / f"{id_}.mp3"; ws = txt.split()
    if arq.exists(): a, corte = ler(arq); d = len(a) / SR
    else: a = None; corte = 0; d = len(ws) / 2.4 + .3
    p = TJ.get(id_, {}).get("palavras", [])
    w = [max(0, x["i"] / RIT - corte) for x in p] if len(p) == len(ws) else list(np.cumsum([0] + [len(z) + 2 for z in ws])[:-1] / sum(len(z) + 2 for z in ws) * d * .95)
    X[id_] = dict(t=t, d=d, w=list(zip(ws, w)), mudo=a is None); voz.append((t, a)); t += d
D = t + FIM; S = lambda k: X[k]["t"]; E = lambda k: X[k]["t"] + X[k]["d"]
cl = lambda x: max(0., min(1., x)); su = lambda x: (lambda u: u * u * (3 - 2 * u))(cl(x)); mix = lambda a, b, u: a + (b - a) * u
# marcos: abre/fecha de cada andar
A3, F3 = E("n1") + 1.75, S("n3") - 1.35; A5, F5 = S("n3") - .55, S("n4") - 1.3; A6, F6 = S("n4") - .45, S("n5") - 1.55
A7, F7 = S("n5") + X["n5"]["d"] * .42, E("n7") + .75; A9 = S("n9") - .75; COR = E("n9") - .35; OLHA = S("n10") + .1; VIRA = E("n10") + .25; APAG = VIRA + 1.05; CARA = APAG + .5; PRETO = CARA + .55


def porta(t):
    for a, f, va, vf in ((A3, F3, .8, .8), (A5, F5, .8, .8), (A6, F6, .8, 1.15), (A7, F7, 1.5, .28), (A9, 1e9, .7, 1)):
        if a <= t < f + vf: return su((t - a) / va) * (1 - su((t - f) / vf))
    return 0.


def num(t):
    for n, q in ((9, A9 - .45), (8, F7 + 1.3), (7, S("n5") - .3), (6, A6 - .45), (5, A5 - .3), (4, F3 + .85), (3, A3 - .45), (2, A3 - 1.15)):
        if t >= q: return n
    return 1


def par(t):
    r = lambda k, f: math.sin(t * f + k * 1.7) * .6 + math.sin(t * f * 2.3 + k) * .4
    q = dict(t=t, cx=.012 * r(1, 1.7), cy=1.55 + .01 * r(2, 1.9), cz=-1.22, yaw=.016 * r(3, 1.3), pitch=.03 + .012 * r(4, 1.5), roll=.012 * r(5, 1.1), fov=1.32, porta=porta(t), luzCab=1 + .04 * r(6, 9), luzCor=1, tom=0, fz=11, fgira=3.1416, fpose=0, fvis=0, espelho=0, trasAqui=0, num=num(t), bola=-9, apaga=0, face=0, grao=.045, placaN=num(t))
    sac = math.exp(-abs(t - (A3 - .45)) * 9) + math.exp(-abs(t - (A5 - .3)) * 9) + math.exp(-abs(t - (A6 - .45)) * 9) + math.exp(-abs(t - (S("n5") - .3)) * 6) * 2; q["cy"] += .02 * sac * math.sin(t * 60); q["pitch"] += .01 * sac * math.sin(t * 47)
    if t < A3 - .75:  # o aviso, bem de perto, e depois a câmera desliza até a porta
        u = su((t - E("n1") - .25) / .85); q.update(cx=mix(-.56, q["cx"], u), cz=mix(-.74 + .05 * t / 3, q["cz"], u), yaw=mix(-.40, q["yaw"], u), cy=mix(1.5, q["cy"], u), fov=mix(1.0, 1.32, u), pitch=mix(-.045, .1, u), luzCab=.35 if int(t * 13) in (9, 11, 12) else 1)
    elif t < A3 + .5: q["pitch"] += .07 * (1 - su((t - A3 + .3) / .7))
    elif t < F3 + .8: q["bola"] = -1.0 + 1.9 * su((t - A3 - .55) / 1.9); q["placaN"] = 3
    elif t < F5 + .8:
        u = su((t - A5 - .5) / (F5 - A5 - .6)); q.update(fvis=1, fz=10.8, tom=.16, fov=mix(1.32, .74, u), pitch=mix(q["pitch"], -.005, u), placaN=5)
        if t > F5: q["fov"] = mix(.74, 1.32, su((t - F5) / .5))
    elif t < F6 + 1.15:
        vi = su((t - F6 - .05) / .85); q.update(fvis=1, fz=5.2, luzCor=.85, tom=.07, fgira=mix(3.1416, .35, vi), placaN=6, fov=mix(1.3, .92, su((t - A6 - .5) / 2)), pitch=mix(q["pitch"], .03, .8))
    elif t < A7 - .1: q["luzCab"] = .75 if (int(t * 16) * 7) % 5 else .2
    elif t < F7 + .28:
        u = su((t - S("n6") + .3) / 1.7); pis = t > E("n6") + .28 and t < E("n6") + .62; at = t > E("n6") + .45
        q.update(espelho=2 if at else 1, luzCor=0, luzCab=.02 if pis else .72, fov=mix(1.32, .40 if at else .52, u), pitch=mix(q["pitch"], -.03, u), cx=.13 * math.sin((t - S("n6")) * 1.9) * su((t - S("n6")) * 2) * (0 if at else 1), placaN=7)
        q["yaw"] = -q["cx"] * .13 + .3 * q["yaw"]
    elif t < A9 - .1:
        u = su((t - F7 - .3) / 2.6); q.update(trasAqui=1 if t > S("n8") - .75 else 0, cz=mix(-1.2, -.92, u), pitch=mix(.02, .06, u), fov=1.12, luzCab=.12 if int(t * 15) % 11 in (0, 3) else .85)
        q["cx"] *= 1.5
    elif t < COR: q["placaN"] = 7
    elif t < CARA:
        u = su((t - COR) / 1.15); b = math.sin((t - COR) * 15) * (1 - u) * cl((t - COR) * 5)
        yw = mix(q["yaw"], -2.40, su((t - OLHA + .35) / .55)); yw = mix(yw, -3.08, su((t - VIRA) / .5))
        q.update(cz=mix(-1.22, 2.25, u), cx=mix(0, .12, u) + .03 * b, cy=1.55 + .035 * abs(b), yaw=yw, placaN=7, num=7, porta=1, fov=mix(1.32, 1.0, su((t - OLHA) / .5)), roll=.03 * b, trasAqui=2 if t > OLHA - .3 else 0, luzCab=.9)
        if t > VIRA: q.update(fov=mix(1.0, .74, su((t - VIRA - .3) / .8)), apaga=min(4, int((t - VIRA - .15) / .22)), luzCab=.9 if (int(t * 18) % 4) else .25)
        if t > APAG: q.update(luzCor=0, luzCab=0, apaga=4)
    elif t < PRETO:
        u = (t - CARA) / .55; q.update(porta=1, cz=3 + .16 * u, cx=.02 * r(1, 60), cy=1.86 + .015 * r(2, 55), fvis=1, fz=4.06, fpose=.45 + .1 * u, fgira=0, face=1.1, luzCor=0, luzCab=0, pitch=.35, yaw=.1 + .02 * r(3, 50), fov=mix(1.02, .72, u), roll=.06 * r(4, 40), espelho=0)
    q["_preto"] = t >= PRETO or APAG + .12 < t < CARA
    return q


K = "t cx cy cz yaw pitch roll fov porta luzCab luzCor tom fz fgira fpose fvis espelho trasAqui num bola apaga face grao placaN".split()
fn = lambda z: ImageFont.truetype(str(R.parent / "assets/fontes/ArchivoBlack-Regular.ttf"), z)
FORTE = {"sétimo", "sete.", "Tem", "alguém", "perto.", "você", "trás.", "atrás", "NÃO", "diz"}


def legenda(im, t):
    d = ImageDraw.Draw(im)
    if t >= PRETO + .35:
        for tx, y, z, c in (("VOCÊ OLHOU", 880, 108, "#f3efe2"), ("PRA TRÁS", 1010, 136, "#e3352c")): d.text((540, y), tx, font=fn(z), fill=c, anchor="mm")
        return
    for id_, _, _, _ in F:
        x = X[id_]
        if id_ == 'n7': continue   # aqui quem conta é a imagem; depois do aviso (n8) o narrador se cala de propósito
        if not (x["t"] - .02 <= t < x["t"] + x["d"] + .25): continue
        bl = []; b = []
        for k, (w, _) in enumerate(x["w"]):
            b.append(k)
            if len(b) >= 3 or sum(len(x["w"][j][0]) + 1 for j in b) >= 15 or w[-1] in ".,!?": bl.append(b); b = []
        if b: bl.append(b)
        k = max([i for i, q in enumerate(bl) if t - x["t"] >= x["w"][q[0]][1] - .04] or [0]); ws = [x["w"][j][0] for j in bl[k]]; tx = " ".join(ws).upper(); tx = tx if tx.endswith("...") else tx.rstrip(".,")
        z = 92
        while fn(z).getlength(tx) > 960: z -= 3
        d.text((540, 1660 if id_ == 'n1' else 1390), tx, font=fn(z), fill="#ff4a3d" if any(w in FORTE for w in ws) else "#f6f1e2", stroke_width=11, stroke_fill="#0a0a0c", anchor="mm"); return


CENAS = [("aviso", 0), ("terceiro_andar", A3 - .75), ("quinto_andar", F3 + .8), ("sexto_andar", F5 + .8), ("setimo_andar", F6 + 1.15), ("nono_andar", F7 + .28), ("corredor", COR), ("nao_olhe", VIRA), ("final", PRETO)]
_M = []


def motor():  # compila uma vez por execução
    if not _M:
        m = Path(tempfile.mkdtemp()); subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-Wno-unused-result", str(R / "cena.c"), "-lm", "-o", str(m / "cena")], check=True); subprocess.run([sys.executable, str(R / "aviso.py"), str(m / "av")], check=True); _M.append(m)
    return _M[0]


def quadros(ts):
    m = motor(); tmp = Path(tempfile.mkdtemp())
    ps = [par(t) for t in ts]; ent = tmp / "in"; ent.write_text("\n".join(" ".join(f"{q[k]:.5f}" for k in K) for q in ps if not q["_preto"]) + "\n")
    pr = subprocess.Popen([str(m / "cena"), str(W), str(H), str(m / "av")], stdin=open(ent), stdout=subprocess.PIPE)
    for t, q in zip(ts, ps):
        im = Image.new("RGB", (1080, 1920), "#050506") if q["_preto"] else Image.frombytes("RGB", (W, H), pr.stdout.read(W * H * 3)).resize((1080, 1920), Image.NEAREST)
        legenda(im, t); yield im


def som(arq):
    N = int(D * SR) + SR; r = np.random.default_rng(5); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N); X_ = globals()
    src = (R / "som.py").read_text(); g = dict(np=np, SR=SR, N=N, r=r); exec(src, g); poe = g["poe"]
    for tt, a in voz:
        if a is not None: poe(vz, a, tt)
    e = lambda n, *a: g[n](*a)
    poe(mu, e("cabine", F7 + 0.0), 0, .10); poe(mu, e("cabine", max(.1, A9 - F7)), F7 + .1, .16); poe(mu, e("drone", 5.2, 46), 0, .10)
    for a, f, v in ((A3, F3, 1), (A5, F5, 1), (A6, F6, 1.15)): poe(fx, e("ding"), a - .35, .30); poe(fx, e("corredica", .8), a, .28); poe(fx, e("corredica", .8 * v), f, .28); poe(fx, e("baque", 70), f + .8 * v - .04, .45)
    poe(mu, e("neon", F3 - A3), A3, .03); [poe(fx, e("quique"), A3 + .6 + k * .27, .32 * .86 ** k) for k in range(7)]
    poe(mu, e("neon", F5 - A5), A5, .06); poe(mu, e("drone", F5 - A5 + 1, 41), A5 + .3, .16); poe(mu, e("neon", F6 - A6), A6, .05); poe(mu, e("drone", F6 - A6 + 1.2, 49), A6, .22); [poe(fx, e("pulso"), A6 + .3 + k * .8, .5) for k in range(4)]
    poe(fx, e("osso"), F6 + .2, .4); poe(fx, e("osso"), F6 + .55, .5)
    poe(fx, e("ranger", 1.0), S("n5") - .55, .4); poe(fx, e("dingruim"), A7 - .5, .34); poe(fx, e("corredica", 1.5), A7, .3); poe(mu, e("drone", F7 - A7 + .3, 37), A7, .30); poe(mu, e("sopro", F7 - A7), A7, .07); [poe(fx, e("pulso"), S("n6") + k * .72, .6) for k in range(int((F7 - S("n6")) / .72))]
    poe(fx, e("neon", .4), E("n6") + .26, .22); poe(fx, e("agudo", 1.6), E("n6") + .5, .22); poe(fx, e("corredica", .28), F7, .4); poe(fx, e("baque", 55), F7 + .26, .9)
    poe(fx, e("respira", max(1., A9 - F7 - 1.0)), F7 + .9, .42); poe(mu, e("drone", A9 - F7, 40), F7 + .2, .24); poe(fx, e("neon", .5), S("n8") - .8, .15)
    poe(fx, e("ding"), A9 - .35, .32); poe(fx, e("corredica", .7), A9, .3); k = COR
    while k < COR + 1.0: poe(fx, e("pisada"), k, .5); k += .21
    poe(mu, e("neon", APAG - A9), A9, .06); poe(fx, e("ofega", max(.6, VIRA - COR - .6)), COR + .8, .20); poe(mu, e("drone", APAG - OLHA, 44), OLHA, .28); [poe(fx, e("estalo"), VIRA + .15 + k * .22, .55) for k in range(1, 5)]; poe(fx, e("agudo", APAG - VIRA), VIRA + .1, .22)
    poe(fx, e("grito", PRETO - CARA + .12), CARA, .95); poe(fx, e("baque", 42), CARA, 1.); poe(fx, e("pulso"), PRETO + .5, .5); poe(fx, e("ding"), PRETO + 1.75, .2)
    env = np.zeros(N)
    for tt, a in voz:
        if a is not None: env[int((tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
    env = np.convolve(env, np.ones(2205) / 2205, "same"); m = np.tanh((vz + fx * (1 - .35 * env) * .8 + mu * (1 - .35 * env)) * 1.25) * .92; m = m[:int(D * SR)]; m[int((APAG + .15) * SR):int(CARA * SR)] *= .05
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", str(arq)], input=m.astype(np.float32).tobytes(), check=True)


def thumb(arq):
    global W, H
    W, H = 1080, 1920; global par, legenda; q0 = par(1.); q0.update(porta=1, cz=2.0, cx=.16, cy=1.42, yaw=-3.02, pitch=.0, roll=-.03, fov=1.02, trasAqui=2, luzCab=1, luzCor=.35, num=7, placaN=7, grao=.03, _preto=False)
    par = lambda t: q0; legenda = lambda im, t: None; im = next(quadros([1.])); d = ImageDraw.Draw(im)
    for tx, y, z, c in (("NÃO OLHE", 1490, 176, "#fff8e6"), ("PRA TRÁS", 1665, 184, "#ff3a2e")): d.text((540, y), tx, font=fn(z), fill=c, stroke_width=18, stroke_fill="#0a0a0c", anchor="mm")
    im.save(arq, quality=92)


if __name__ == "__main__":
    print("duração", round(D, 2), {k: round(v, 2) for k, v in dict(A3=A3, F3=F3, A5=A5, F5=F5, A6=A6, F6=F6, A7=A7, F7=F7, A9=A9, COR=COR, OLHA=OLHA, VIRA=VIRA, APAG=APAG, CARA=CARA, PRETO=PRETO).items()})
    if sys.argv[1] == "thumb": thumb(sys.argv[2])
    elif sys.argv[1] == "folha":
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 48; ts = [float(x) for x in sys.argv[4:]] or [D * (i + .5) / n for i in range(n)]; c = 12; S_ = Image.new("RGB", (c * 180, -(-len(ts) // c) * 320))
        for i, im in enumerate(quadros(ts)): S_.paste(im.resize((180, 320), Image.LANCZOS), (i % c * 180, i // c * 320))
        S_.save(sys.argv[2], quality=90)
    else:  # video saida.mp4 [pasta das cenas]
        sys.path.insert(0, str(R)); from cenas import render
        render(globals(), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else Path(sys.argv[2]).with_suffix("").as_posix() + "_cenas")
