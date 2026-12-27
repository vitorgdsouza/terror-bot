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
FIN = S("g4")
poe(fx, sino(1.2), .02, .30); poe(fx, grave(2, 38), 0, .5); [poe(fx, passo(), .25 + i * .42, .5) for i in range(3)]; poe(fx, vush(.35), 1.3, .4)
for k in range(int((E("b1") - 1.5) * 2)): poe(fx, giz(.03), 1.55 + k * .5, .22)      # tique do relógio
[poe(fx, vush(.24), S(q) - .17, .24) for q in ("a2", "a3", "b2", "b3", "b4", "b5", "b6", "b7", "c1", "c2", "c3", "c4", "e1", "e2", "e3", "f4", "g3", "g4")]
poe(fx, batida(.9, 70), S("b1") + .75, .6)
baixo(S("b2") - .1, S("c1") - .3, [50, 0, 57, 0, 53, 0, 57, 58, 50, 0, 57, 0, 49, 0, 57, 55], .21, .13); poe(fx, pop(420), E("b3") + .05, .22)
cama(S("c1") - .2, S("d1") - .8, [38, 45, 50, 51], .06); [poe(fx, coracao(), S("c1") + i * .85, .4) for i in range(int((S("d1") - .8 - S("c1")) / .85))]
AL = S("d1") - .85; AG = E("d1") + .15; SECO = E("f2") if False else S("f2") - .75
poe(fx, sirene(AG + 1.6 - AL), AL, .10); poe(fx, batida(), AL, .6); baixo(AG, E("e3") + .2, [50, 57, 53, 57, 50, 57, 56, 57], .15, .17)
poe(fx, chuva(S("f1") - AG - .3), AG, .30); poe(fx, chuva(SECO - S("f1") + .5, 300, 2200), S("f1") - .4, .22); poe(fx, pop(300), E("f1") + .08, .3)
poe(fx, sino(1.0), S("f2") - .7, .33)
for i, (w, q) in enumerate(X["f3"]["w"]): poe(mu, caixinha(H(TEMA[i % 8])), S("f3") + q, .10); poe(fx, batida(.4, 90 - i * 6), S("f3") + q, .3)
CAR = E("f4") + .25; poe(fx, grave(2.6, 38), CAR, .6); poe(fx, zumbido(.6), CAR + .1, .05); [poe(fx, giz(.02), CAR + .5 + i * .45, .25) for i in range(3)]
COR = S("g1") - 1.05; [poe(fx, passo(-20), COR + .1 + i * .36, .6) for i in range(3)]; cama(COR, D, [38, 44, 45, 50, 51], .07)
tema(S("g3") + .3, D, .36, .08); poe(fx, grave(2.6, 36), S("g4") - .1, .6); poe(fx, vush(.5), S("g4") + .3, .2); poe(fx, batida(1.2, 50), E("g4") + .1, .75); poe(fx, sino(1.0), E("g4") + .45, .28)
exec(compile(mist, "ep1", "exec"))
