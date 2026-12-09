"""Trilhas novas do E Se Fosse Real? (em teste, 28/11), sintetizadas em código: originais, sem direitos de terceiros.

Três estilos para o Vitor escolher:
  orbita      112 BPM. Pluck em grupos de 7 contra o compasso de 4 (a frase "gira" e nunca cai igual), modo lídio
              (o som de "maravilha"), bumbo e sub-grave com bombeamento. Moderna e com pressa: segura o Short.
  laboratorio 100 BPM. Marimba de FM em síncope, contra-melodia aguda, estalo seco no 2 e no 4. Curiosa e leve.
  gravidade   76 BPM, meio-tempo. Batida de coração no bumbo, sub-grave longo, sino de FM espaçado e subida de
              ruído a cada 8 compassos. Tensão para os temas de ameaça (asteroide, sol apagando, megatsunami).
  incursao    96 BPM, ré dórico. Pacote "Incursões" (12/2026), "épico mas curioso" (Vitor): pizzicato misterioso em
              3+3+2 por cima, ostinato grave em semicolcheias, tique-taque leve (as 8 horas), "braam" e tímpano a cada
              4 compassos, coro no fundo e subida antes de cada virada. Original (nenhum tema conhecido).
Cada uma tem 16 compassos (intro, corpo, respiro e subida) e emenda sem corte no loop.
    python -m src.trilha_esfr2 <estilo> saida.wav
"""
import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100


def _hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _t(dur):
    return np.arange(int(dur * SR)) / SR


def _fm(f, dur, razao, indice, decai, ataque=0.002):
    t = _t(dur)
    mod = indice * np.exp(-t * decai * 1.6) * np.sin(2 * np.pi * f * razao * t)
    return np.sin(2 * np.pi * f * t + mod) * np.exp(-t * decai) * np.minimum(1, t / ataque)


def _pad(f, dur, rnd, brilho=0.35):
    t = _t(dur)
    s = np.zeros_like(t)
    for det in (-0.1, 0.0, 0.11):
        ff = f * 2 ** (det / 12)
        fa = rnd.rand() * 6.28
        for h, a in ((1, 1.0), (2, brilho), (3, brilho * 0.3)):
            s += a * np.sin(2 * np.pi * ff * h * t + fa * h)
    return s * np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.5)


def _sub(f, dur):
    t = _t(dur)
    s = np.tanh(1.6 * np.sin(2 * np.pi * f * t))
    return s * np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.08)


def _bumbo(dur=0.4, grave=46, ataque=95):
    t = _t(dur)
    fase = np.cumsum(2 * np.pi * (grave + ataque * np.exp(-t * 32))) / SR
    return np.sin(fase) * np.exp(-t * 7.5)


def _chimbal(rnd, dur=0.06):
    n = rnd.randn(int(dur * SR))
    n = np.diff(n, prepend=0)                       # tira o grave: fica só o "tss"
    return n * np.exp(-_t(dur) * 70) * 0.5


def _estalo(rnd, dur=0.09):
    n = rnd.randn(int(dur * SR))
    n = np.convolve(np.diff(n, prepend=0), np.ones(6) / 6, "same")   # faixa média: estalo seco, não bipe
    return n * np.exp(-_t(dur) * 45)


def _subida(dur, rnd):
    t = _t(dur)
    n = np.diff(rnd.randn(len(t)), prepend=0)
    return n * (t / dur) ** 2.2 * 0.5


def _soma(buf, s, ini):
    a = int(ini * SR)
    fim = min(len(buf), a + len(s))
    if fim > a:
        buf[a:fim] += s[:fim - a]


def _reverb(x, seg, mistura, rnd):
    n = int(seg * SR)
    ir = rnd.randn(n) * np.exp(-np.arange(n) / SR * (6.0 / seg))
    ir /= np.sqrt((ir ** 2).sum())
    tam = 1 << int(np.ceil(np.log2(len(x) + n)))
    y = np.fft.irfft(np.fft.rfft(x, tam) * np.fft.rfft(ir, tam), tam)[:len(x) + n]
    y[:n] += y[len(x):len(x) + n]
    return x * (1 - mistura) + y[:len(x)] * mistura * 1.6


def _passa_baixa(x, corte):
    e = np.fft.rfft(x)
    e *= 1 / np.sqrt(1 + (np.fft.rfftfreq(len(x), 1 / SR) / corte) ** 4)
    return np.fft.irfft(e, len(x))


ESTILOS = {
    # acordes em MIDI (o 1º é o baixo), BPM
    "orbita": dict(bpm=112, acordes=[[41, 57, 60, 64, 67, 71], [43, 59, 62, 67, 69, 74],
                                     [40, 55, 59, 62, 64, 67], [45, 57, 60, 64, 67, 72]]),   # Fmaj7#11 G Em7 Am
    "laboratorio": dict(bpm=100, acordes=[[48, 60, 64, 67, 71, 74], [45, 57, 60, 64, 67, 71],
                                          [41, 57, 60, 65, 69, 72], [43, 59, 62, 65, 67, 71]]),  # Cmaj9 Am9 F G7
    "gravidade": dict(bpm=76, acordes=[[38, 50, 57, 62, 65, 69], [34, 50, 58, 62, 65, 70],
                                       [31, 50, 55, 58, 62, 67], [33, 49, 57, 61, 64, 69]]),   # Dm Bb Gm A
    "incursao": dict(bpm=96, acordes=[[38, 50, 53, 57, 62, 64], [43, 47, 55, 59, 62, 64],
                                      [34, 46, 53, 58, 62, 65], [33, 45, 49, 52, 57, 61]]),    # Dm(9) G Bb A: dórico, épico e curioso
}


def _corda(f, dur):
    """Nota curta de "cordas" sintéticas: dente de serra suave com filtro que fecha (ostinato tenso)."""
    t = _t(dur)
    s = np.zeros_like(t)
    for h in range(1, 9):
        s += np.sin(2 * np.pi * f * h * t) / h * np.exp(-t * (6 + h * 3))
    return s * np.minimum(1, t / 0.006)


def _braam(f, dur):
    """Pancada grave de metais (o "BRAAM" de trailer): várias oitavas, ataque lento, saturado."""
    t = _t(dur)
    s = np.zeros_like(t)
    for mult, a in ((0.5, 1.0), (1, 0.8), (1.5, 0.35), (2, 0.4)):
        for det in (-0.08, 0.0, 0.08):
            s += a * np.sin(2 * np.pi * f * mult * 2 ** (det / 12) * t)
    env = np.minimum(1, t / 0.09) * np.exp(-t * 0.9)
    return np.tanh(s * 0.6) * env


def _timpano(dur=1.2):
    t = _t(dur)
    fase = np.cumsum(2 * np.pi * (58 + 40 * np.exp(-t * 18))) / SR
    return (np.sin(fase) + 0.3 * np.sin(fase * 1.5)) * np.exp(-t * 3.2)


def _tique(rnd, agudo=True):
    t = _t(0.05)
    f = 2600 if agudo else 1900
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 160) * 0.6 + rnd.randn(len(t)) * np.exp(-t * 300) * 0.15


def _coro(f, dur, rnd):
    """Coro sintético: vogal "a" aproximada com formantes, vibrato lento."""
    t = _t(dur)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)
    s = np.zeros_like(t)
    for h in range(1, 12):
        fh = f * h
        peso = np.exp(-((fh - 750) / 260) ** 2) + 0.6 * np.exp(-((fh - 1150) / 300) ** 2) + 0.25 / h
        s += peso * np.sin(2 * np.pi * fh * np.cumsum(vib) / SR + rnd.rand() * 6.28)
    return s * np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 1.5)


def gerar(destino: Path, estilo: str = "orbita", seed: int = 11) -> Path:
    cfg = ESTILOS[estilo]
    rnd = np.random.RandomState(seed)
    bpm, acordes = cfg["bpm"], cfg["acordes"]
    tempo = 60 / bpm
    compasso = 4 * tempo
    n_comp = 16
    total = n_comp * compasso
    extra = 6.0
    N = int((total + extra) * SR)
    pad, melo, baixo, perc, fx = (np.zeros(N) for _ in range(5))
    bumbos = []
    for c in range(n_comp):
        ac = acordes[(c // 2) % 4]                     # 2 compassos por acorde
        t0 = c * compasso
        intro, respiro, subida = c < 4, c in (12, 13), c in (14, 15)
        corpo = not intro and not respiro
        if c % 2 == 0:
            for m in ac[1:5]:
                _soma(pad, _pad(_hz(m), 2 * compasso + 1.2, rnd, 0.25 if estilo == "gravidade" else 0.35) * 0.09, t0)
        if estilo == "orbita":
            grupo = [ac[1], ac[3], ac[5], ac[4], ac[2], ac[5], ac[3]]          # 7 notas contra 8 colcheias
            for j in range(8):
                k = (c * 8 + j) % 7
                f = _hz(grupo[k] + 12)
                vel = 0.11 if k == 0 else 0.075            # o "1" do grupo de 7 vai caindo em lugares diferentes
                _soma(melo, _fm(f, 0.9, 2.0, 1.4, 5.5) * vel, t0 + j * tempo / 2)
            if corpo or subida:
                for b in (0, 1, 2, 3) if not subida or c == 14 else (0, 2):
                    _soma(perc, _bumbo() * 0.55, t0 + b * tempo)
                    bumbos.append(t0 + b * tempo)
                for b in range(4):
                    _soma(perc, _chimbal(rnd) * 0.35, t0 + b * tempo + tempo / 2)
                for b in range(8):
                    _soma(baixo, _sub(_hz(ac[0]), tempo / 2 * 0.9) * 0.22, t0 + b * tempo / 2)
        elif estilo == "laboratorio":
            ritmo = [1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0]          # síncope de 3+3+4+2+4
            notas = [ac[1], ac[3], ac[2], ac[4], ac[5]]
            q = 0
            for j, bate in enumerate(ritmo):
                if bate:
                    m = notas[(q + c) % len(notas)] + 12
                    _soma(melo, _fm(_hz(m), 0.7, 4.0, 2.2, 7.0) * 0.12, t0 + j * tempo / 4)
                    q += 1
            if not intro:
                for j in (2, 7, 11, 14):                                    # contra-melodia aguda, bem baixinha
                    if rnd.rand() < 0.7:
                        _soma(melo, _fm(_hz(ac[rnd.randint(2, 6)] + 24), 0.5, 3.0, 1.0, 9.0) * 0.045, t0 + j * tempo / 4)
            if corpo or subida:
                for b in (0, 2.5):
                    _soma(perc, _bumbo(0.3, 52, 80) * 0.4, t0 + b * tempo)
                    bumbos.append(t0 + b * tempo)
                for b in (1, 3):
                    _soma(perc, _estalo(rnd) * 0.3, t0 + b * tempo)
                _soma(baixo, _sub(_hz(ac[0]), tempo * 1.5) * 0.18, t0)
                _soma(baixo, _sub(_hz(ac[0] + 7), tempo * 0.9) * 0.14, t0 + 2.5 * tempo)
        elif estilo == "incursao":
            raiz = ac[0]
            if not intro or c >= 2:                                           # ostinato grave em semicolcheias
                padrao = [0, 0, 12, 0, 0, 7, 0, 12, 0, 0, 12, 0, 3, 0, 7, 12]
                for j in range(16):
                    vel = 0.11 if j % 4 == 0 else 0.07
                    _soma(baixo, _corda(_hz(raiz + 12 + padrao[j]), tempo / 4 * 0.95) * vel, t0 + j * tempo / 4)
            for b in range(8):                                                # tique-taque: as 8 horas correndo
                if not respiro:
                    _soma(perc, _tique(rnd, b % 2 == 0) * 0.08, t0 + b * tempo / 2)
            if corpo or subida:                                               # o lado CURIOSO: pizzicato misterioso em 3+3+2
                notas = [ac[2], ac[4], ac[5], ac[3], ac[5] + 2, ac[4]]
                for q, j in enumerate((0, 3, 6, 8, 11, 14)):
                    m = notas[(q + c) % len(notas)] + 12
                    _soma(melo, _fm(_hz(m), 0.55, 3.0, 2.0, 8.5) * (0.12 if q in (0, 3) else 0.085), t0 + j * tempo / 4)
            if c % 4 == 0 and (corpo or subida):                              # BRAAM + tímpano a cada 4 compassos (épico, sem cansar)
                _soma(melo, _braam(_hz(raiz + 12), 2 * compasso) * 0.13, t0)
                _soma(perc, _timpano() * 0.55, t0)
                bumbos.append(t0)
            if corpo or subida:
                for b in (1, 2, 3) if c % 2 == 0 else (0, 1.5, 2, 3):        # pulso de tímpano mais fraco
                    _soma(perc, _timpano(0.6) * 0.22, t0 + b * tempo)
            if c % 4 == 0:                                                    # coro no fundo, 4 compassos por nota
                for m in (ac[2], ac[4]):
                    _soma(pad, _coro(_hz(m), 4 * compasso + 1.0, rnd) * 0.045, t0)
            if c in (6, 14):                                                  # frase de 3 notas no agudo antes da virada
                for j, idx in enumerate((5, 4, 3)):
                    _soma(melo, _fm(_hz(ac[idx] + 12), 1.4, 2.0, 1.8, 2.2) * 0.06, t0 + 2 * tempo + j * tempo * 0.66)
        else:  # gravidade
            if not intro or c >= 2:
                _soma(baixo, _sub(_hz(ac[0]), compasso * 0.98) * 0.24, t0)
            if corpo or subida:
                for b in (0, 2):                                              # tum-tum do coração
                    _soma(perc, _bumbo(0.45, 42, 70) * 0.6, t0 + b * tempo)
                    _soma(perc, _bumbo(0.35, 40, 60) * 0.35, t0 + b * tempo + tempo * 0.28)
                    bumbos.append(t0 + b * tempo)
            if c % 2 == 1 and not respiro:                                    # sino espaçado, uma frase a cada 2 compassos
                for j, idx in enumerate((4, 3, 1)):
                    _soma(melo, _fm(_hz(ac[idx] + 12), 3.0, 3.5, 2.5, 1.4) * 0.07, t0 + j * tempo * 1.5)
        if c in (7, 15):                                                      # subida de ruído antes de cada virada
            _soma(fx, _subida(compasso, rnd) * (0.35 if estilo in ("gravidade", "incursao") else 0.22), t0)
    # bombeamento: pad e baixo abaixam a cada bumbo (o "respirar" das músicas modernas)
    bomba = np.ones(N)
    tt = _t(0.35)
    curva = 1 - 0.55 * np.exp(-tt / 0.09)
    for b in bumbos:
        a = int(b * SR)
        fim = min(N, a + len(curva))
        bomba[a:fim] = np.minimum(bomba[a:fim], curva[:fim - a])
    mix = (pad + baixo * 0.9) * bomba + melo + perc
    n = int(total * SR)
    mix[:N - n] += mix[n:]                                                    # o que passa do fim volta ao começo
    mix = mix[:n]
    mix = _reverb(mix, 3.5 if estilo in ("gravidade", "incursao") else 2.2, 0.3, rnd)
    mix += fx[:n]                                                             # a subida fica seca: não vaza para o começo do loop
    mix = _passa_baixa(mix, {"gravidade": 3800, "incursao": 4400}.get(estilo, 5200))          # nada agudo brigando com a voz
    mix /= np.abs(mix).max() + 1e-9
    mix *= 0.85
    est = np.stack([mix, np.roll(mix, int(0.011 * SR))], -1)
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(destino), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((est * 32767).astype("<i2").tobytes())
    return destino


if __name__ == "__main__":
    print(gerar(Path(sys.argv[2] if len(sys.argv) > 2 else "trilha.wav"), sys.argv[1] if len(sys.argv) > 1 else "orbita"))


# ---------------------------------------------------------------- qual trilha cada vídeo usa (Vitor aprovou as 3 em 28/11)
_AMEACA = ("asteroide", "explod", "apag", "tsunami", "onda", "buraco negro", "impacto", "extin", "supernova",
           "tempestade", "meteor", "cometa", "colis", "engol", "sugad", "acabasse", "fim do mundo", "raspando", "céu explod")


def escolher(roteiro: dict) -> str:
    """trilha_estilo no roteiro manda. Senão: tema de ameaça → gravidade; o resto alterna órbita e laboratório
    pelo título (sempre a mesma para o mesmo vídeo)."""
    est = str(roteiro.get("trilha_estilo") or roteiro.get("trilha") or "").strip().lower()
    if est in ESTILOS:
        return est
    texto = " ".join(str(roteiro.get(k, "")) for k in ("titulo", "titulo_youtube", "thumb_texto")).lower()
    if any(p in texto for p in _AMEACA):
        return "gravidade"
    import zlib
    return ("orbita", "laboratorio")[zlib.crc32(texto.encode()) % 2]


def gerar_para(roteiro: dict, destino: Path) -> tuple[Path, str]:
    est = escolher(roteiro)
    return gerar(destino, est), est
