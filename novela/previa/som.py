"""Prévia 2D v2: trilha + dados.js (tempo das palavras e abertura da boca). python3 som.py saida.wav"""
import json, sys
from pathlib import Path
A = Path(__file__).resolve().parent; src = (A.parent.parent / "oficina3d/som_novela.py").read_text()
a, b = src.split("for q in range(6): poe(m, q * .185"); src = a.replace('Path(__file__).resolve().parent.parent / "novela/ep1/voz"', 'Path(r"%s") / "ep1/voz"' % A.parent) + '''
VOZ = {}
''' + "for q in range(6): poe(m, q * .185" + b.split("poe(m, 9.60")[0] + '''
estalo = lambda: np.sin(2 * np.pi * (520 * T(.12) - 1500 * T(.12) ** 2)) * np.exp(-T(.12) * 22)
poe(m, 2.10, vento(.28, 1200), .12); poe(m, 2.34, estalo(), .34)
for q in range(5): poe(m, 2.75 + q * .33, vento(.06, 3000), .05)
poe(m, 6.02, sum(np.sin(2 * np.pi * nota(n) * T(1.1)) for n in (74, 78, 81, 86)) * np.exp(-T(1.1) * 3) * np.minimum(1, T(1.1) * 12), .05)
poe(m, 6.60, vento(.3, 1600), .16); poe(m, 7.24, sum(piz(nota(n), .5) for n in (69, 73, 76)), .10)
poe(m, 9.62, vento(.42, 900), .13); poe(m, 10.04, estalo(), .36); poe(m, 10.12, np.sin(2 * np.pi * 70 * T(.25)) * np.exp(-T(.25) * 16), .35)
poe(m, 10.40, np.sin(2 * np.pi * (180 * T(.16) + 500 * T(.16) ** 2)) * np.exp(-T(.16) * 16), .22)
for q in range(6): poe(m, 12.28 + q * .075, piz(nota(72 + q * 2), .25), .14)
poe(m, 12.74, sum(piz(nota(n), .9) for n in (50, 56, 62)), .20)
''' + "for t, d in ((13.55" + b.split("for t, d in ((13.55")[1]
exec(compile(src, "som", "exec"))
F = json.loads((A.parent / "ep1/voz/tempos.json").read_text()); L = []
for k, t in dict(c4=1.0, c5=6.80, c6=7.95, c7=9.70).items():
    q = F[k]; w = [[x, p["i"], p["f"]] for x, p in zip(q["texto"].split(), q["palavras"])]; i0 = t + w[0][1]; f = t + w[-1][2]; d = f - i0 + .1
    e = [round(float(min(1, np.sqrt((vz[int((i0 + j / 24) * SR):int((i0 + (j + 1) / 24) * SR)] ** 2).mean()) / .17)) ** .75, 2) for j in range(int(d * 24))]
    L.append(dict(id=k, mudo=False, q=q["personagem"], t=round(i0, 3), d=round(d, 3), e=e, w=[[x, round(i - w[0][1], 2)] for x, i, _ in w]))
(A / "dados.js").write_text("const EP=" + json.dumps(L, ensure_ascii=False) + f",DUR2={D};\n"); print([(x["id"], x["t"], x["d"]) for x in L])
