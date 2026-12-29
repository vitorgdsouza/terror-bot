"""Teste dos tratamentos de voz do "Rodo" em cima da narração do Vitor. python3 voz_teste.py video.mp4 inicio fim inicio_curto saida.mp4"""
import subprocess as sp, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
V, A, B, P0, SAI = sys.argv[1:6]; D = '/tmp/vz/'; AQ = Path(__file__).resolve().parent; F = str(AQ.parents[2] / 'fontes') + '/'
sh = lambda *a: sp.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
for n, i in (('longa', A), ('curta', P0)): sh('-i', V, '-vn', '-ss', i, '-to', B, '-ac', '1', '-ar', '48000', D + n + '.wav')
def ir(nome, dur, esc, pre, seed):  # sala sintética: a cauda some e perde o agudo
    n = int(48000 * dur); r = np.random.default_rng(seed).normal(0, 1, n); t = np.arange(n) / 48000; o = np.zeros(n); y = 0
    for k in range(n): y += (esc * np.exp(-t[k] * 3 / dur) + .02) * (r[k] - y); o[k] = y
    o *= np.exp(-t * 6.9 / dur); o = np.concatenate([np.zeros(int(48000 * pre)), o]); o /= np.sqrt((o ** 2).sum())
    w = wave.open(D + nome, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.clip(o * 2.2, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
ir('sala.wav', .55, .35, .012, 1); ir('piscina.wav', 2.4, .30, .03, 2); ir('escuro.wav', 1.7, .12, .02, 3)
def conv(ent, sai, pre, irn, wet):  # voz seca + sala, com a sala medida em relação à voz (dB)
    sh('-i', D + ent, '-af', pre + ',apad=pad_dur=1.6', '-ac', '1', '-ar', '48000', D + 's.wav'); ld = lambda p: np.frombuffer(wave.open(p, 'rb').readframes(10 ** 9), '<i2') / 32768
    x, h = ld(D + 's.wav'), ld(D + irn); n = len(x) + len(h); w = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(h, n), n)[:len(x)]; w *= np.sqrt((x ** 2).mean() / (w ** 2).mean()) * 10 ** (wet / 20); y = x + w; y *= .9 / np.abs(y).max()
    o = wave.open(D + 'm.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(48000); o.writeframes((y * 32767).astype('<i2').tobytes()); o.close(); sh('-i', D + 'm.wav', '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '48000', '-ac', '1', D + sai)
sh('-i', D + 'longa.wav', '-af', 'loudnorm=I=-16:TP=-1.5,apad=pad_dur=0.8', '-ar', '48000', '-ac', '1', D + '1.wav')
conv('longa.wav', '2.wav', 'highpass=f=60,rubberband=pitch=0.935:tempo=0.96,bass=g=4:f=130,equalizer=f=3200:t=q:w=1:g=2,treble=g=-2.5:f=8000,acompressor=threshold=-22dB:ratio=3:attack=8:release=160', 'sala.wav', -19)
conv('curta.wav', '3.wav', 'highpass=f=140,rubberband=pitch=0.86:tempo=0.92,equalizer=f=420:t=q:w=4:g=9,equalizer=f=1150:t=q:w=5:g=7,lowpass=f=4200,aecho=0.8:0.6:9|17:0.45|0.3,acompressor=threshold=-20dB:ratio=4', 'piscina.wav', -9)
conv('curta.wav', '4.wav', 'highpass=f=50,rubberband=pitch=0.80:tempo=0.88,bass=g=6:f=110,treble=g=-4:f=6000,acompressor=threshold=-24dB:ratio=4', 'escuro.wav', -13)
sh('-i', D + 'curta.wav', '-af', 'highpass=f=380,lowpass=f=3100,equalizer=f=1700:t=q:w=1:g=5,volume=9dB,asoftclip=type=tanh,loudnorm=I=-17:TP=-2,apad=pad_dur=0.8', '-ar', '48000', '-ac', '1', D + '5.wav')
T = [('SUA VOZ, SEM NADA', 'como ficou no vídeo da gravidade', 3, 'corredor'), ('NARRADOR DO RODO', 'um pouco mais grave, perto e quente', 1, 'cidade'), ('O BALDE', 'voz dentro do ferro, ecoando na Piscina', 2, 'piscina'), ('O GANCHO', 'bem mais grave e escura', 2, 'piscina'), ('O ÁUDIO DO TIO', 'mensagem de celular', 1, 'cidade')]; L = []; f = lambda n, t: ImageFont.truetype(F + n, t)
for k, (a, b, c, nm) in enumerate(T, 1):
    im = Image.open(AQ / 'cinema' / f'cena_{c}_{nm}.jpg').convert('RGB').resize((1280, 720)).point(lambda v: int(v * .42)); d = ImageDraw.Draw(im); d.text((640, 330), a, font=f('ArchivoBlack-Regular.ttf', 66), fill='#f0eadb', anchor='mm'); d.text((640, 405), b, font=f('Poppins-Bold.ttf', 32), fill='#c3ced0', anchor='mm'); d.text((640, 560), f'{k} de 5', font=f('Poppins-Bold.ttf', 24), fill='#8c999d', anchor='mm'); im.save(D + f'{k}.png')
    sh('-loop', '1', '-framerate', '24', '-i', D + f'{k}.png', '-i', D + f'{k}.wav', '-shortest', '-c:v', 'libx264', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', D + f'{k}.mp4'); L.append(f"file '{k}.mp4'")
open(D + 'l.txt', 'w').write('\n'.join(L)); sh('-f', 'concat', '-safe', '0', '-i', D + 'l.txt', '-c', 'copy', '-movflags', '+faststart', SAI)
for k in range(1, 6):
    x = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', D + f'{k}.wav', '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout, '<i2') / 32768; o = []
    for j in range(0, len(x) - 1600, 800):
        q = x[j:j + 1600]
        if np.sqrt((q ** 2).mean()) < .04: continue
        q = q - q.mean(); c = np.correlate(q, q, 'full')[1599:]; l = c[60:230].argmax() + 60
        if c[l] > .5 * c[0]: o.append(16000 / l)
    print(T[k - 1][0], '| %.1f s' % (len(x) / 16000), '| pico %.2f' % np.abs(x).max(), '| volume %.1f dB' % (20 * np.log10(np.sqrt((x ** 2).mean()))), '| tom %d Hz' % (np.median(o) if o else 0))
