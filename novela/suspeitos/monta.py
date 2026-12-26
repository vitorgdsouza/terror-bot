"""Suspeitos: apresentação dos sete com as amostras aprovadas. python3 monta.py trilha.wav"""
import json, subprocess, sys
import numpy as np
from pathlib import Path
P = Path(__file__).resolve().parent; SR = 44100; V = P.parent / "vozes"; O = json.loads((V / "ouvido.json").read_text())
# (trechos do áudio original, respiro entre eles, palavras certas na ordem do Whisper dentro dos trechos)
C = [
 ("binho", [(0, 5.12)], .0, "Eu não tô com medo! Quer dizer... eu tô um pouco. Muito!"),
 ("re", [(2.8, 7.3)], .0, "Somos sete. A lista diz seis. Alguém nesta sala está mentindo."),
 ("pudim", [(12.2, 13.45), (15.05, 18.15)], .85, "Alguém vai querer a última? Tarde demais. Foi reflexo."),
 ("gi", [(8.1, 14.6)], .0, "O Zero tá... péssimo. Mas o meu cabelo? O meu cabelo tá liiindo!"),
 ("zero", [(2.1, 3.65), (4.95, 6.1), (7.38, 8.3)], .42, "Não adianta gritar. Eu já tentei. Ano passado."),
 ("teo", [(0, 3.45), (9.35, 12.0)], .35, "Se a gente morrer aqui, a prova ainda vale nota? Gente... por que ninguém riu?"),
 ("lua", [(7.0, 11.85)], .0, "E tem um aqui... que eu nunca desenhei."),
]
ABRE, ENTRA, SAI, FIM = 2.2, .34, .16, 2.5
t = ABRE; L = []; voz = []
for q, trs, gap, txt in C:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(V / f"{q}.mp3"), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    ws = txt.split(); tempos = []; ped = []; pos = 0
    for k, (i, f) in enumerate(trs):
        x = a[int(i * SR):int(f * SR)].copy(); n = int(.015 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
        if k: ped.append(np.zeros(int(gap * SR), np.float32)); pos += gap
        tempos += [w["i"] - i + pos for w in O[q] if w["i"] >= i - .75 and w["f"] <= f + .15 and w["f"] > i + .05]
        ped.append(x); pos += len(x) / SR
    x = np.concatenate(ped); w = x[np.abs(x) > .02]; x = x * (.13 / np.sqrt((w ** 2).mean()))
    if len(tempos) != len(ws): print("ATENÇÃO", q, len(tempos), len(ws), [w["t"] for w in O[q]])
    tempos = [max(0, z) for z in tempos]
    if len(tempos) != len(ws): tempos = list(np.linspace(0, len(x) / SR * .85, len(ws)))
    d = len(x) / SR; ini = t + ENTRA
    e = [round(float(min(1, np.sqrt((x[int(k / 24 * SR):int((k + 1) / 24 * SR)] ** 2).mean()) / .17)) ** .75, 2) for k in range(int(d * 24))]
    L.append(dict(id=q, q=q, a=round(t, 3), t=round(ini, 3), d=round(d, 3), e=e, w=[[w, round(z, 2)] for w, z in zip(ws, tempos)])); voz.append((ini, x)); t = ini + d + SAI
APAGA = t - SAI + .05; D = APAGA + FIM
(P / "dados.js").write_text("const EP=" + json.dumps(L, ensure_ascii=False, separators=(",", ":")) + f",APG={APAGA:.3f},DUR2={D:.3f};\n")
print("duração", round(D, 2)); [print(x["id"], x["t"], x["d"], x["w"]) for x in L]
if len(sys.argv) < 2: sys.exit()
N = int(D * SR) + SR; r = np.random.default_rng(3); vz = np.zeros(N); fx = np.zeros(N); mu = np.zeros(N)
src = (P.parent / "ep1" / "monta.py").read_text(); exec(src[src.index("T_ = lambda"):src.index("# vozes\n")])
for a, x in voz: poe(vz, x, a)


def foto():  # disparo de câmera antiga
    x = T_(.5); return nor(rui(.5, 900, 8000) * (np.exp(-x * 70) + .7 * np.exp(-np.abs(x - .09) * 90)) + .15 * np.sin(2 * np.pi * (5200 + 2500 * x) * x) * np.exp(-x * 5))


for i in range(7): poe(fx, batida(.4, 88 + i * 9), .12 + i * .13, .32 + i * .05)
poe(fx, batida(1.4, 52), 1.1, .8); poe(fx, grave(2.4, 40), 1.1, .45)
[poe(mu, caixinha(H(n)), 1.15 + k * .15, .09) for k, n in enumerate([74, 77, 81, 80, 77, 74, 73, 69])]
for x in L: poe(fx, vush(.26), x["a"] - .12, .3); poe(fx, foto(), x["a"] + .02, .42); poe(fx, batida(.35, 100), x["a"] + .2, .3)
k = 0; s = [50, 0, 57, 0, 53, 0, 57, 58, 50, 0, 57, 0, 49, 0, 57, 55]; z = L[6]["a"]
while ABRE + k * .2 < z - .2:
    if s[k % 16]: poe(mu, pizz(H(s[k % 16])), ABRE + k * .2, .13)
    if k % 8 == 4: poe(mu, pizz(H([74, 77, 81, 80][k // 8 % 4]), .35), ABRE + k * .2, .06)
    k += 1
x = L[2]; poe(fx, pop(300), x["t"] + 1.55, .35); poe(fx, pop(240), x["t"] + 1.75, .3)
x = L[5]; poe(fx, grilo(.7), x["t"] + 3.3, .07)
x = L[6]; cama(x["a"], APAGA, [38, 45, 50, 53], .06)
[poe(mu, caixinha(H(n)), x["a"] + .2 + k * .55, .075) for k, n in enumerate([74, 77, 81, 80, 77, 74, 73, 69]) if .2 + k * .55 < APAGA - x["a"]]
poe(fx, zumbido(.7), APAGA - .9, .05); poe(fx, batida(1.2, 50), APAGA, .85); poe(fx, borracha(.95), APAGA + .55, .38); poe(fx, sino(.8), APAGA + 1.55, .26); cama(APAGA + .1, D, [38, 44, 50], .06)
env = np.zeros(N)
for a, y in voz: env[int((a - .05) * SR):int((a + len(y) / SR + .08) * SR)] = 1
env = np.convolve(env, np.ones(2205) / 2205, "same")
m = np.tanh((vz + fx * .62 * (1 - .45 * env) + mu * (1 - .35 * env)) * 1.25) * .9; m = m[:int(D * SR)]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "44100", sys.argv[1]], input=m.astype(np.float32).tobytes(), check=True)
