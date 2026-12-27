"""Trilha da prévia 3D da novela: vozes aprovadas + pizzicato de comédia + efeitos. python3 som_novela.py saida.wav"""
import subprocess, sys, wave, numpy as np
from pathlib import Path
V = Path(__file__).resolve().parent.parent / "novela/ep1/voz"; SR = 44100; D = 15.4; N = int(D * SR); m = np.zeros(N, np.float32); vz = np.zeros(N, np.float32); R = np.random.default_rng(3)
def poe(b, t, a, g=1.):
    i = int(t * SR); a = a[:max(0, N - i)]; b[i:i + len(a)] += (a * g).astype(np.float32)
for k, t in dict(c4=1.0, c5=6.80, c6=7.95, c7=9.70).items():
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(V / f"{k}.mp3"), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    f = np.sqrt((a[:len(a) // 1102 * 1102].reshape(-1, 1102) ** 2).mean(1)); a = np.tanh(a * min(14, .16 / (np.percentile(f[f > f.max() * .12], 75) + 1e-6))); poe(vz, t, a)
T = lambda d: np.arange(int(d * SR)) / SR
piz = lambda f, d=.4: sum(np.sin(2 * np.pi * f * n * T(d)) / n ** 1.4 for n in (1, 2, 3, 4)) * np.exp(-T(d) * 11) * np.minimum(1, T(d) * 400)
def vento(d, corte):
    x = R.standard_normal(int(d * SR)); n = max(2, int(SR / corte)); return np.convolve(x, np.ones(n) / n, "same") * np.sqrt(n) * np.sin(np.pi * T(d) / d) ** 2
nota = lambda n: 440 * 2 ** ((n - 69) / 12); B = 60 / 116
baixo = [45, 52, 45, 52, 41, 48, 40, 47]; mel = [None, 69, 72, None, 71, 69, None, 68]
i = 0
while i * B < 12.3:
    poe(m, i * B, piz(nota(baixo[i % 8]), .5), .13)
    if mel[i % 8]: poe(m, (i + .5) * B, piz(nota(mel[i % 8])), .075); poe(m, (i + .75) * B, piz(nota(mel[i % 8] - 4)), .045)
    i += 1
for q in range(6): poe(m, q * .185, vento(.07, 1500), .10)                      # passos correndo
chi = np.sin(2 * np.pi * (1500 * T(.28) - 1300 * T(.28) ** 2)) * np.exp(-T(.28) * 9); poe(m, .92, chi, .07)      # freada
poe(m, 6.62, np.sin(2 * np.pi * (260 * T(.25) + 1100 * T(.25) ** 2)) * np.exp(-T(.25) * 8), .16)                  # Téo sobe
poe(m, 9.60, vento(.5, 900), .10); poe(m, 10.10, np.sin(2 * np.pi * (520 * T(.12) - 1500 * T(.12) ** 2)) * np.exp(-T(.12) * 22), .30)  # coxinha voa e chega
for q in range(6): poe(m, 12.6 + q * .11, piz(nota(72 + q * 2), .25), .13)        # conta das carteiras
poe(m, 13.26, sum(piz(nota(n), .9) for n in (50, 56, 62)), .16)
for t, d in ((13.55, .06), (13.70, .05), (13.88, .06)): poe(m, t, np.sign(np.sin(2 * np.pi * 120 * T(d))) * np.exp(-T(d) * 30), .10)   # luz falhando
d = 1.9; poe(m, 13.5, np.sin(2 * np.pi * 55 * T(d)) * np.sin(np.pi * T(d) / d), .22); poe(m, 14.35, sum(np.sin(2 * np.pi * f * T(1.0)) for f in (110, 116.5, 164.8)) * np.exp(-T(1.0) * 3), .10)
e = np.convolve(np.abs(vz), np.ones(4410) / 4410, "same"); m *= 1 - .45 * np.clip(e / .05, 0, 1); x = np.tanh((vz + m) * 1.15); x[-3000:] *= np.linspace(1, 0, 3000); x *= .93 / np.abs(x).max()
with wave.open(sys.argv[1], "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
