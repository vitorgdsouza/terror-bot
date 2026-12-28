"""Episódio 2: linha do tempo + trilha. python3 ep2/monta.py trilha.wav -> ep2/dados.js + wav. Sem as vozes, estima a duração.
Reaproveita as ferramentas de som do ep1/monta.py (mesma caixinha de música, mesma mistura)."""
import re, sys
from pathlib import Path
A = Path(__file__).resolve().parent; s = (A.parent / "ep1/monta.py").read_text()
PAUSA2 = dict(a1=1.75, a2=.12, a3=.3, b1=.7, b2=.5, b3=.6, b4=.25, b5=1.15, b6=.15, b7=.4, c1=1.0, c2=.3, c3=.1, c4=.55, d1=1.2, e1=.85, e2=.12, e3=.12, f1=.75, f2=.85, f3=.25, f4=.35, g1=2.3, g2=.5, g3=.6, g4=.7)
s = s.replace("P = Path(__file__).resolve().parent", f"P = Path(r'{A}')")
s = re.sub(r"PAUSA = dict\(.*?\)\n", f"PAUSA = {PAUSA2!r}\n", s, flags=re.S); s = s.replace("FIM = 1.15", "FIM = 1.5")
s = re.sub(r"rit = lambda i:.*?\n", "rit = lambda i: 1.12 if i[0] in 'abc' else 1.06\n", s); s = re.sub(r"ENXUGA = \{.*?\}", "ENXUGA = {'b1','b2','b3','b4','c2','c3','d1','f1'}", s)
s = re.sub(r'eco\("f3".*?\n', "", s)
topo, resto = s.split('A3 = E("a3")'); mist = resto[resto.index("# mistura"):]
exec(compile(topo, "ep1", "exec"))
def baixo(a, b, seq, p, v=.13):
    k = 0
    while a + k * p < b - .05:
        n = seq[k % len(seq)]
        if n: poe(mu, pizz(H(n)), a + k * p, v)
        k += 1
chuva = lambda d, lo=900, hi=7000: nor(rui(d, lo, hi)) * np.minimum(1, T_(d) * 5) * np.minimum(1, (d - T_(d)) * 5)
def sirene(d): x = T_(d); f = 620 + 260 * (np.sin(2 * np.pi * 1.6 * x) > 0); return nor(np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(6 * np.pi * np.cumsum(f) / SR)) * np.minimum(1, x * 20) * np.minimum(1, (d - x) * 8)
W = lambda q, k: S(q) + X[q]["w"][min(k, len(X[q]["w"]) - 1)][1]
def salto(t, f=300, v=.10): x = T_(.22); poe(fx, np.sin(2 * np.pi * (f * x + 1500 * x ** 2)) * np.exp(-x * 9), t, v)
poe(fx, sino(1.2), .02, .30); poe(fx, grave(2, 38), 0, .5); [poe(fx, passo(), .25 + i * .42, .5) for i in range(3)]; poe(fx, vush(.35), 1.3, .3)
[poe(fx, passo(), 1.65 + i * .13, .35) for i in range(12)]; baixo(1.6, S("a2") - .1, [45, 52, 45, 53], .21, .09)
poe(fx, vush(.5), E("b2"), .22); [poe(fx, vush(.22), S(q) - .18, .16) for q in ("a3", "b2", "b3", "b4", "b5", "c2", "c3", "e1", "e2", "g3")]
poe(fx, batida(1.0, 58), S("b1") + .70, .75); poe(fx, grave(1.5, 40), W("b1", 7) - .1, .55)
baixo(S("b2") - .1, S("b5") - .5, [50, 0, 57, 0, 53, 0, 57, 58, 50, 0, 57, 0, 49, 0, 57, 55], .21, .085); salto(S("b2") - .25, 380); poe(fx, batida(.4, 80), W("b2", 5) + .28, .4); poe(fx, pop(420), W("b3", 11) - .1, .22)
CA = E("b4") - .08; poe(fx, batida(.7, 58), CA + .3, .8); poe(fx, vush(.4), CA, .3)
poe(fx, vush(.22), S("b6") - .2, .25); PG = S("c1") - .02; [poe(mu, pizz(H(57 + (i % 2) * 5)), PG - 1.2 + i * .22, .12) for i in range(5)]; poe(fx, batida(.6, 62), PG - .06, .5)
cama(S("c1") - .1, S("d1") - .8, [38, 45, 50, 51], .05); [poe(fx, coracao(), S("c4") - .3 + i * .7, .4) for i in range(3)]; salto(W("c2", 0) + .4, 340, .07)
AL = S("d1") - .85; AG = E("d1") + .15; SECO = S("f2") - .75
poe(fx, batida(1.0, 50), AL - .03, .85); poe(fx, sirene(S("d1") - AL + .1), AL, .09); poe(fx, sirene(1.2), AG - .05, .05); [poe(fx, passo(), AL + .05 + i * .12, .4) for i in range(5)]
poe(fx, batida(.8, 48), AG, .6); baixo(AG, E("e3") + .1, [50, 57, 53, 57, 50, 57, 56, 57], .15, .10); poe(fx, chuva(S("f1") - AG - .3), AG, .22); poe(fx, chuva(SECO - S("f1") + .5, 300, 2200), S("f1") - .4, .16)
[poe(fx, passo(), S("e3") + i * .14, .3) for i in range(8)]; poe(fx, vush(.4), E("e3") - .05, .35); [poe(fx, batida(.25, 95), S("f1") - .42 + i * .07, .28) for i in range(4)]
poe(fx, sino(1.0), S("f2") - .7, .33)
for i, (w, q) in enumerate(X["f3"]["w"]): poe(mu, caixinha(H(TEMA[i % 8])), S("f3") + q, .14); poe(fx, batida(.4, 90 - i * 6), S("f3") + q, .35)
CAR = E("f4") + .25; poe(fx, grave(2.6, 38), CAR, .6); poe(fx, zumbido(.6), CAR + .1, .05); [poe(fx, giz(.02), CAR + .5 + i * .45, .25) for i in range(3)]
COR = S("g1") - 1.05; [poe(fx, passo(-20), COR + .1 + i * .36, .5) for i in range(3)]; cama(COR, D, [38, 44, 45, 50, 51], .06)
tema(S("g3") + .3, D, .36, .07); poe(fx, grave(2.6, 36), S("g4") - .1, .5); poe(fx, vush(1.2), S("g4") - .3, .15); poe(fx, batida(1.2, 50), E("g4") + .1, .75); poe(fx, sino(1.0), E("g4") + .45, .28)
# a voz manda: efeitos caem 65% enquanto alguém fala
_n = np.zeros(len(fx))
for q, x in X.items():
    if not x["mudo"]: _n[int((x["t"] - .04) * SR):int((x["t"] + x["d"] + .02) * SR)] = 1
_k = int(.06 * SR); _n = np.convolve(_n, np.ones(_k) / _k, "same"); fx *= 1 - .65 * _n; mu *= 1 - .3 * _n
exec(compile(mist, "ep1", "exec"))
