"""Voz + trilha + efeitos (tudo sintetizado). Rodar da raiz: python canal3/tools/som_tiao.py saida.wav"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.batalha import SR, _poe, _sfx, _wav, trilha_oficina
C = Path(__file__).resolve().parents[1]; d = json.loads((C / "src/gerado.json").read_text()); S = d["S"]; D = S[-1]; N = int(D * SR)
v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(C / "public/voz/narracao.mp3"), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
voz = np.zeros(N); n = min(N, len(v)); voz[:n] = v[:n] / max(.01, abs(v).max()) * .85
e = np.convolve((abs(voz) > .02).astype(float), np.ones(int(.25 * SR)) / int(.25 * SR), "same").clip(0, 1); m = np.zeros(N); tr = trilha_oficina(D)[:N]; m[:len(tr)] = tr; fx = np.zeros(N + SR * 3)
for som, t, vol in [("vento", 0, .4), ("pancada", S[1] + .25, .9), ("sino", S[1] + .5, .35), ("vento", S[2] - .35, .7), ("vento", S[3] - .2, .5), ("pancada", S[4] + .35, .6), ("assobio", S[5] + .95, .6), ("pancada", S[6] + .05, .9), ("risada", S[6] + .5, .4), ("racha", S[7] + .3, .6), ("festa", S[7] + .5, .3), ("vento", S[8] - .2, .6), ("vento", S[9] - .1, .4), ("vento", S[10] - .15, .7), ("pancada", S[10] + .6, .7), ("vento", S[11] - .1, .4), ("pop", S[12] + .15, .9), ("pancada", S[13] + (S[14] - S[13]) * .55, 1.0), ("festa", S[13] + (S[14] - S[13]) * .55, .7), ("sino", S[14] + .2, .5), ("festa", S[15] + .1, .6), ("pop", S[16] + .45, .8), ("vento", D - .5, .6)] + [("tique", S[13] + i * .07, .35) for i in range(int((S[14] - S[13]) * .55 / .07))]: _poe(fx, _sfx(som), t, vol)
x = voz + m * .5 * (1 - .55 * e) + fx[:N] * .55 * (1 - .35 * e); x = np.tanh(x * 1.1); _wav(Path("/tmp/tiao.wav"), x)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/tiao.wav", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "44100", sys.argv[1]], check=True)
