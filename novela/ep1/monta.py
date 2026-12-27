"""Linha do tempo + trilha do episódio 1. python3 monta.py trilha.wav  -> ep1/dados.js + wav. Sem as vozes, estima a duração (para testar o desenho)."""
import json, subprocess, sys
import numpy as np
from pathlib import Path
P = Path(__file__).resolve().parent; SR = 44100
F = json.loads((P / "falas.json").read_text()); V = P / "voz"
TJ = json.loads((V / "tempos.json").read_text()) if (V / "tempos.json").exists() else {}
# respiro antes de cada fala (s): é aqui que mora o ritmo da comédia e do susto
PAUSA = dict(a1=.35, a2=.25, a3=.2, b1=2.95, b2=1.55, b3=.25, b4=.35, c1=1.0, c2=.15, c3=.15, c4=.25, c5=.1, c6=.45, c7=.35, d1=.35, d2=.75, d3=1.9, d4=.15, d5=.08, d6=.35, d7=.3, e1=1.15, e2=.55, f1=.75, f2=.45, f3=2.3, g1=1.35, g2=.4, g3=.85)
FIM = 1.15
rit = lambda i: 1.13 if i in ("c1", "c2", "c3", "c4", "d1", "d4", "d7") else 1.05   # conversa mais ágil, suspense no tempo dele


ENXUGA = {"c2", "c3", "c4", "c7", "d1", "d7"}   # conversa rápida: pausa longa vira pausa de respiração (as falas de suspense ficam como estão)


def enxuga(a, maximo=.42, fica=.24):
    q = np.convolve(np.abs(a), np.ones(882) / 882, "same") < .012; ped = []; cortes = []; k = u = 0
    while k < len(a):
        if q[k]:
            j = k
            while j < len(a) and q[j]: j += 1
            if j - k > maximo * SR:
                c0 = k + int(fica / 2 * SR); c1 = j - int(fica / 2 * SR); ped.append(a[u:c0]); cortes.append((c0 / SR, (c1 - c0) / SR)); u = c1
            k = j
        else: k += 1
    return np.concatenate(ped + [a[u:]]), cortes


def ler(arq):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-af", f"atempo={rit(Path(arq).stem)}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    q = np.convolve(np.abs(a), np.ones(441) / 441, "same"); niv = np.percentile(q[q > q.max() * .06], 80); v = np.nonzero(q > niv * .09)[0]
    i, f = max(0, v[0] - int(.03 * SR)), min(len(a), v[-1] + int(.09 * SR))
    a = a[i:f].copy()
    a, cortes = enxuga(a) if Path(arq).stem in ENXUGA else (a, [])
    n = int(.012 * SR); a[:n] *= np.linspace(0, 1, n); a[-n * 3:] *= np.linspace(1, 0, n * 3)
    m = len(a) // 1102; fr = np.sqrt((a[:m * 1102].reshape(m, 1102) ** 2).mean(1)); alvo = .115 if Path(arq).stem in ("e1", "e2") else .15
    a = a * min(14, alvo / (np.percentile(fr[fr > fr.max() * .12], 75) + 1e-6)); a = np.tanh(a * 1.1) / 1.1
    return a, i / SR, cortes


t = 0; L = []; voz = []
for id_, quem, txt, _ in F:
    t += PAUSA[id_]
    arq = V / f"{id_}.mp3"
    if arq.exists():
        a, corte, cts = ler(arq); d = len(a) / SR
        ac = {}.get(id_, 1)
        e = [round(float(min(1, np.sqrt((a[int(k / 24 * SR):int((k + 1) / 24 * SR)] ** 2).mean()) / .17)) ** .75, 2) for k in range(int(d * 24))]
    else:
        a = None; corte = 0; cts = []; d = len(txt.split()) / 2.7 + .25; e = [round(abs(np.sin(k * .9)) * .9, 2) for k in range(int(d * 24))]
    ws = txt.split(); pal = [p for p in TJ.get(id_, {}).get("palavras", [])]
    if len(pal) == len(ws):
        W = [[w, round(max(0, min(d - .1, (lambda z: z - sum(min(g, max(0, z - q)) for q, g in cts))(p["i"] / rit(id_) - corte))), 2)] for w, p in zip(ws, pal)]
    else:
        n = np.cumsum([0] + [len(w) + 2 for w in ws]); W = [[w, round(d * n[i] / n[-1] * .95, 2)] for i, w in enumerate(ws)]
    L.append(dict(id=id_, mudo=a is None, q=quem, t=round(t, 3), d=round(d, 3), e=e, w=W)); voz.append((t, a)); t += d
D = t + FIM; X = {x["id"]: x for x in L}
S = lambda i: X[i]["t"]; E = lambda i: X[i]["t"] + X[i]["d"]
(P / "dados.js").write_text("const EP=" + json.dumps(L, ensure_ascii=False, separators=(",", ":")) + f",DUR2={D:.3f};\n")
print("duração", round(D, 2)); [print(x["id"], x["t"], x["d"], " ".join(w for w, _ in x["w"])) for x in L]
if len(sys.argv) < 2: sys.exit()
# ---------------------------------------------------------------- som (tudo sintetizado aqui)
N = int(D * SR) + SR; r = np.random.default_rng(7); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
T_ = lambda d: np.arange(int(d * SR)) / SR


def poe(b, s, t, v=1.):
    i = int(t * SR)
    if i < 0: s = s[-i:]; i = 0
    n = min(len(s), len(b) - i)
    if n > 0: b[i:i + n] += s[:n] * v


def filt(x, lo, hi):
    f = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); m = 1 / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4); return np.fft.irfft(f * m, len(x))


rui = lambda d, lo, hi: filt(r.standard_normal(int(d * SR)), lo, hi)


def nor(x): return x / (np.abs(x).max() + 1e-9)


def sino(d=1.7):  # campainha de escola: martelo batendo em metal
    x = T_(d); s = sum(np.sin(2 * np.pi * f * x + i) * a for i, (f, a) in enumerate([(1180, 1), (1790, .7), (2620, .5), (3510, .35), (590, .4)])); am = .55 + .45 * np.abs(np.sin(2 * np.pi * 11 * x)); return nor(s * am * np.minimum(1, x * 60) * np.minimum(1, (d - x) * 3))


def batida(d=1.4, f=62):
    x = T_(d); return nor(np.sin(2 * np.pi * f * x * (1 - .25 * np.minimum(1, x * 3))) * np.exp(-x * 5) + .7 * rui(d, 150, 2600) / 1 * np.exp(-x * 16) * .5)


def metal(d=1.3):
    x = T_(d); return nor(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, k in [(213, 4), (347, 5), (521, 6), (893, 7), (1410, 9), (2230, 12)]) + rui(d, 400, 6000) * np.exp(-x * 25) * 2)


def passo(v=0): x = T_(.12); return nor(rui(.12, 90, 900) * np.exp(-x * 45) + np.sin(2 * np.pi * (95 + v) * x) * np.exp(-x * 40))
def vush(d=.35): x = T_(d); return nor(rui(d, 500, 5000)) * np.sin(np.pi * x / d) ** 2
def pop(f=520): x = T_(.12); return np.sin(2 * np.pi * (f + 1400 * x) * x) * np.exp(-x * 30)
def grave(d=2.2, f=41): x = T_(d); return nor((np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 1.5 * x + .3)) * np.minimum(1, x * 3) * np.exp(-x * 1.1))
def coracao(): x = T_(.5); return nor(np.sin(2 * np.pi * 52 * x) * np.exp(-x * 14) + np.where(x > .2, np.sin(2 * np.pi * 47 * (x - .2)) * np.exp(-(x - .2) * 14), 0) * .8)
def giz(d=.13): x = T_(d); return nor(rui(d, 1800, 7000)) * np.sin(np.pi * x / d) ** .5


def borracha(d):  # esfrega-esfrega no papel
    x = T_(d); v = np.abs(np.sin(2 * np.pi * 3.1 * x)) ** .7; return nor(rui(d, 500, 3200) * v + .25 * np.sin(2 * np.pi * (420 + 160 * np.sin(2 * np.pi * 3.1 * x)) * x) * v * rui(d, 2, 30) * 3) * np.minimum(1, x * 9) * np.minimum(1, (d - x) * 9)


def zumbido(d): x = T_(d); return nor(np.sin(2 * np.pi * 120 * x) + .5 * np.sin(2 * np.pi * 240 * x) + .3 * rui(d, 2000, 6000)) * (r.random(len(x) // 2200 + 1).repeat(2200)[:len(x)] > .35)
def grilo(d): x = T_(d); return np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 26 * x) > 0) * ((x % .62) < .26) * .5


def pizz(f, d=.5):
    x = T_(d); return (np.sin(2 * np.pi * f * x) + .5 * np.sin(4 * np.pi * f * x) * np.exp(-x * 8) + .25 * np.sin(6 * np.pi * f * x) * np.exp(-x * 14)) * np.exp(-x * 8.5) * np.minimum(1, x * 400)


def caixinha(f, d=1.6): x = T_(d); return (np.sin(2 * np.pi * f * x) + .35 * np.sin(2 * np.pi * f * 3.01 * x) * np.exp(-x * 6) + .15 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 12)) * np.exp(-x * 3) * np.minimum(1, x * 600)


H = lambda n: 440 * 2 ** ((n - 69) / 12)


def cama(a, b, notas, v=.05):  # tapete tenso
    d = b - a; x = T_(d); s = 0
    for n in notas:
        f = H(n); s = s + np.sin(2 * np.pi * f * x + .8 * np.sin(2 * np.pi * .21 * x + n)) + .6 * np.sin(2 * np.pi * f * 1.004 * x) + .2 * np.sin(4 * np.pi * f * x)
    poe(mu, nor(s) * np.minimum(1, x / .6) * np.minimum(1, (d - x) / .35) * (.8 + .2 * np.sin(2 * np.pi * .33 * x)), a, v)


# vozes
for tt, a in voz:
    if a is not None: poe(vz, a, tt)
def eco(id_, q, v):
    a = next(b for (x, b), y in zip(voz, L) if y["id"] == id_)
    if a is not None:
        for k in (1, 2, 3): poe(vz, a, S(id_) + q * k, v ** k)
eco("f3", .17, .4); eco("a1", .12, .3); eco("d2", .16, .28); eco("e2", .15, .25)
# música tema: caixinha de música em ré menor (a mesma no começo e no fim)
TEMA = [74, 77, 81, 80, 77, 74, 73, 69]
def tema(a, b, p=.34, v=.09, o=0):
    k = 0
    while a + k * p < b - .1: poe(mu, caixinha(H(TEMA[k % 8] + o)), a + k * p, v * (1 if k % 4 else 1.25)); k += 1
A3 = E("a3"); TIT = A3 + .95; B1 = S("b1")
cama(0, A3 + .3, [38, 45, 50, 51], .07); poe(fx, coracao(), .05, .5); poe(fx, coracao(), 1.15, .5); poe(fx, coracao(), 2.3, .55); poe(fx, coracao(), 3.4, .6)
poe(fx, sino(.95), A3 + .02, .33)
if X["a1"]["mudo"]: [(poe(fx, pop(420 + 90 * i), S("a1") + i * .42, .5), poe(mu, caixinha(H([69, 73, 74][i])), S("a1") + i * .42, .2)) for i in range(3)]
for i in range(6): poe(fx, giz(), TIT + .12 + i * .1, .28)
poe(fx, vush(.3), TIT + .82, .25); poe(fx, batida(), TIT + 1.05, .7); poe(fx, grave(), TIT + 1.05, .4)
# corrida e portão
BAT = E("b1") + .12
k = B1 - .75
while k < BAT - .05: poe(fx, passo(r.integers(0, 30)), k, .5); k += .19
def baixo(a, b, seq, p, v=.13):
    k = 0
    while a + k * p < b - .05:
        n = seq[k % len(seq)]
        if n: poe(mu, pizz(H(n)), a + k * p, v)
        k += 1
baixo(B1 - .75, BAT, [50, 57, 53, 57, 50, 57, 56, 57], .15, .17)
poe(fx, vush(.5), BAT - .45, .35); poe(fx, metal(1.8), BAT, .8); poe(fx, batida(), BAT, .8)
for i in range(6): poe(fx, metal(.25), BAT + .35 + i * .09 + r.random() * .04, .12)
poe(fx, grilo(1.0), BAT + .75, .05); poe(fx, vush(.22), S("b3") - .1, .4); poe(fx, pop(700), S("b3"), .3); poe(fx, grilo(1.2), E("b4"), .06)
# sala: pizzicato malandro
C1 = S("c1"); D2 = S("d2")
baixo(C1 - .7, D2 - .5, [50, 0, 57, 0, 53, 0, 57, 58, 50, 0, 57, 0, 49, 0, 57, 55], .21, .13)
k = 0
while C1 + .14 + k * 1.68 < D2 - 2.2: [poe(mu, pizz(H(n), .35), C1 + .14 + k * 1.68 + q, .055) for n, q in ((74, 0), (77, .21), (81, .63), (80, 1.05))]; k += 1
for q in ("c3", "c5", "c6", "c7", "d1"): poe(fx, vush(.24), S(q) - .16, .22)
poe(fx, pop(420), E("c6") + .1, .25)
cama(S("d1"), D2 - .45, [50, 53], .02)
# "Somos sete": silêncio, batida, tiras dos olhos
poe(fx, grave(2.6, 38), D2 - .05, .55); P0 = E("d2") + .25
for i in range(7): poe(fx, batida(.4, 90 + i * 9), P0 + i * .17, .3 + i * .05); poe(mu, caixinha(H(TEMA[i])), P0 + i * .17, .08)
cama(E("d2"), S("d7") - .1, [38, 45, 51], .06); [poe(fx, coracao(), S("d3") + i * .95, .35) for i in range(int((S("d7") - S("d3")) / .95))]
poe(fx, pop(500), S("d5") - .05, .3); poe(fx, batida(.8, 48), S("d6") + X["d6"]["d"] * .62, .35)
baixo(S("d7"), E("d7"), [50, 0, 49, 0, 48, 0, 47, 0], .3, .12); poe(fx, pop(300), E("d7") + .12, .3); poe(fx, grilo(.7), E("d7") + .1, .07)
# Lua
poe(fx, vush(.5), E("d7") + .75, .25); tema(S("e1") - .35, E("e2"), .42, .075); cama(S("e1") - .4, E("e2") + .05, [38, 45, 50, 53], .055)
APAGA = E("e2") + .02
poe(fx, zumbido(.9), S("e2") + X["e2"]["d"] * .55, .05); poe(fx, batida(.9, 55), APAGA, .7); poe(fx, metal(.3), APAGA, .15)
# escuro: borracha + sinal
BOR = E("f2") + .35; poe(fx, borracha(1.25), BOR, .42); poe(fx, sino(.85), BOR + 1.2, .3)
[poe(fx, coracao(), APAGA + .3 + i * .8, .4) for i in range(int((BOR - APAGA) / .8))]
VOL = E("f3") + .3; poe(fx, zumbido(.5), VOL, .09); poe(fx, batida(1.2, 45), VOL + .28, .6); poe(fx, grave(3, 36), VOL + .28, .5)
CAD = VOL + .5; poe(fx, passo(), CAD + .25, .7); poe(fx, vush(.2), CAD, .2)
cama(VOL + .3, D, [38, 44, 45, 50, 51], .07); poe(fx, vush(.3), S("g2") - .25, .25)
poe(fx, borracha(.75), S("g2") + X["g2"]["d"] * .34, .28); tema(E("g2") + .1, D, .34, .08); poe(fx, grave(2.6, 38), S("g3") - .05, .6); poe(fx, batida(1.2, 50), E("g3") + .1, .75)
# mistura: música e efeitos abaixam quando alguém fala
env = np.zeros(N)
for tt, a in voz:
    if a is not None: env[int(max(0, tt - .06) * SR):int((tt + len(a) / SR + .1) * SR)] = 1
q = np.ones(2205) / 2205; env = np.convolve(env, q, "same")
sala = np.zeros(4410 * 4); sala[0] = 1
for i, (dl, g_) in enumerate([(.023, .16), (.041, .11), (.067, .08), (.11, .05), (.16, .035)]): sala[int(dl * SR)] += g_
vz2 = np.fft.irfft(np.fft.rfft(vz, 2 ** 23) * np.fft.rfft(sala, 2 ** 23))[:N]
m = vz2 * 1.0 + fx * .62 * (1 - .5 * env) + mu * 1.0 * (1 - .4 * env); m = np.tanh(m * 1.25) * .9; m = m[:int(D * SR)]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "44100", sys.argv[1]], input=m.astype(np.float32).tobytes(), check=True)
