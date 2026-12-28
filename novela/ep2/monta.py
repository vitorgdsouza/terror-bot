"""Episódio 2: linha do tempo + trilha. python3 ep2/monta.py trilha.wav -> ep2/dados.js + wav. Sem as vozes, estima a duração.
Reaproveita as ferramentas de som do ep1/monta.py (mesma caixinha de música, mesma mistura)."""
import re, sys
from pathlib import Path
A = Path(__file__).resolve().parent; s = (A.parent / "ep1/monta.py").read_text()
PAUSA2 = dict(a1=1.75, a2=.12, a3=.3, b1=.45, b2=.3, b3=.25, b4=.25, b5=.45, b6=.15, b7=.4, c1=.55, c2=.3, c3=.1, c4=.55, d1=.95, e1=.85, e2=.12, e3=.12, f1=.75, f2=.85, f3=.25, f4=.35, g1=2.3, g2=.5, g3=.6, g4=.7)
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
def salto(t, f=300, v=.16): x = T_(.22); poe(fx, np.sin(2 * np.pi * (f * x + 1500 * x ** 2)) * np.exp(-x * 9), t, v)
def queda(t, d=.5, v=.12): x = T_(d); poe(fx, np.sin(2 * np.pi * (900 * x - 620 * x ** 2 / d * .8)) * np.minimum(1, x * 30) * (1 - x / d), t, v)
poe(fx, sino(1.2), .02, .30); poe(fx, grave(2, 38), 0, .5); [poe(fx, passo(), .25 + i * .42, .5) for i in range(3)]; poe(fx, vush(.35), 1.3, .4)
for i in range(4): salto(1.62 + i * .42, 260 + i * 40); poe(fx, batida(.3, 85), 1.62 + (i + 1) * .42 - .02, .45)
RE1 = S("a3") - .2; salto(RE1, 200, .2); poe(fx, batida(.6, 60), RE1 + .1, .6); poe(fx, vush(.3), S("a2") - .2, .25)
baixo(1.6, RE1, [45, 52, 45, 53, 44, 52, 44, 53], .21, .15)
salto(S("b1") - .12, 320); poe(fx, batida(1.0, 55), S("b1") + .70, .95); [poe(fx, vush(.18), W("b1", 4) + i * .36 - .1, .34) for i in range(3)]; poe(fx, grave(1.5, 40), W("b1", 7) - .05, .7)
baixo(S("b2") - .2, S("b5") - .3, [50, 57, 53, 57, 50, 57, 49, 57, 50, 57, 53, 58, 45, 57, 49, 55], .21, .14)
salto(S("b2") - .25, 420); queda(W("b2", 5) + .1, .35); poe(fx, batida(.5, 75), W("b2", 5) + .32, .6); poe(fx, vush(.5), E("b2"), .3)
[salto(S("b3") - .08 + i * (W("b3", 4) - .1 - S("b3") + .08) / 4, 380 + 50 * (i % 2), .10) for i in range(4)]; poe(fx, pop(420), W("b3", 11) - .1, .3); poe(fx, pop(520), W("b3", 11) + .05, .2)
CA = W("b4", 5) + .1; salto(S("b4") - .16, 300); [poe(fx, vush(.14), S("b4") + i * .24, .12) for i in range(int((CA - S("b4")) / .24))]; queda(CA, .32, .16); poe(fx, batida(.7, 58), CA + .28, .85); poe(fx, vush(.6), CA + .3, .35)
poe(fx, vush(.22), S("b6") - .2, .4); salto(S("b7") + .1, 240, .14); poe(fx, vush(.3), S("b7") + .15, .25)
PG = S("c1") - .02; [poe(mu, pizz(H(57 + (i % 2) * 5)), PG - 1.3 + i * .22, .14) for i in range(6)]; poe(fx, batida(.8, 62), PG, .8)
cama(S("c1") - .1, S("d1") - .8, [38, 45, 50, 51], .05); baixo(S("c2") - .1, S("c3") - .25, [53, 57, 54, 58, 55, 59, 56, 60], .2, .12)
mt = (W("c2", 5) - W("c2", 0) - .35) / 4; [salto(W("c2", 0) + .35 + i * mt, 340 + 60 * (i % 2), .11) for i in range(4)]
salto(S("c3") - .22, 420); poe(fx, batida(.6, 70), S("c3") + .02, .7); [poe(fx, passo(), S("c4") - .1 + i * .22, .55) for i in range(6)]
AL = S("d1") - .85; AG = E("d1") + .15; SECO = S("f2") - .75; FOG = E("d1") - .42
poe(fx, batida(1.0, 50), AL - .03, .95); poe(fx, sirene(AG + 1.6 - AL), AL, .09); baixo(AL, FOG, [50, 57, 53, 57, 50, 57, 56, 57], .16, .14)
x = T_(.62); poe(fx, vush(.62), FOG, .7); poe(fx, np.sin(2 * np.pi * (300 * x + 900 * x ** 2)) * np.minimum(1, x * 20) * (1 - x / .7), FOG, .14); poe(fx, batida(1.0, 48), AG, .9)
baixo(AG, E("e3") + .1, [50, 57, 53, 57, 51, 58, 56, 57], .14, .17); poe(fx, chuva(S("f1") - AG - .3), AG, .27); poe(fx, chuva(SECO - S("f1") + .5, 300, 2200), S("f1") - .4, .20)
queda(S("e2") - .2, .5, .08); [poe(fx, passo(), S("e3") + i * .13, .4) for i in range(9)]; poe(fx, vush(.5), E("e3") - .3, .5); [poe(fx, batida(.25, 95), S("f1") - .42 + i * .07, .35) for i in range(5)]
queda(S("f1") - .36, .3, .12); poe(fx, pop(300), S("f1") - .05, .35)
poe(fx, sino(1.0), S("f2") - .7, .33)
for i, (w, q) in enumerate(X["f3"]["w"]): poe(mu, caixinha(H(TEMA[i % 8])), S("f3") + q, .14); poe(fx, batida(.4, 90 - i * 6), S("f3") + q, .4)
CAR = E("f4") + .25; poe(fx, grave(2.6, 38), CAR, .6); poe(fx, zumbido(.6), CAR + .1, .05); [poe(fx, giz(.02), CAR + .5 + i * .45, .25) for i in range(3)]
COR = S("g1") - 1.05; [poe(fx, passo(-20), COR + .1 + i * .36, .6) for i in range(3)]; cama(COR, D, [38, 44, 45, 50, 51], .07); salto(S("g1") - .3, 240, .12); poe(fx, vush(.22), S("g3") - .2, .3)
poe(fx, pop(900), S("g3") + X["g3"]["d"] * .5, .2); poe(fx, vush(1.6), S("g4") - .2, .35); tema(S("g3") + .3, D, .36, .08); poe(fx, grave(2.6, 36), S("g4") - .1, .6); poe(fx, batida(1.2, 50), E("g4") + .1, .75); poe(fx, sino(1.0), E("g4") + .45, .28)
exec(compile(mist, "ep1", "exec"))
