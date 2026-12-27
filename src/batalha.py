"""Batalhas em blocos 3D do E Se Fosse Real? (formato "batalha3d", desde 22/12/2026).

O motor fica em batalha3d/ (WebGL2 puro, roda no Chrome sem placa de vídeo). O roteiro é um JSON em roteiros/esfr/ com
"formato": "batalha3d"; o guia de escrita está em docs/BATALHAS.md.
    python -m src.batalha previa roteiros/esfr/x.json [saida.jpg]   -> folha com 3 quadros por cena, com tempos estimados
    python -m src.batalha thumb  roteiros/esfr/x.json               -> assets/batalha/thumbs/<x>.jpg (vai no commit)
O render de verdade é o refazer-video.yml de sempre (voz do Gemini -> montar()).
"""
import base64
import json
import re
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from .util import RAIZ, log

PASTA = RAIZ / "batalha3d"
THUMBS = RAIZ / "assets" / "batalha" / "thumbs"
FPS, SR = 30, 44100
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist",
        "--allow-file-access-from-files"]


# ------------------------------------------------------------------ tempos
def preparar(r: dict, vozes: list | None = None) -> dict:
    """Junta o roteiro com os tempos das palavras. Sem voz (prévia), estima 2,7 palavras por segundo."""
    x = json.loads(json.dumps({k: v for k, v in r.items() if not k.startswith("_")}))
    ini = 0.0
    for i, c in enumerate(x["cenas"]):
        for k in [k for k in c if k.startswith("_")]:
            c.pop(k)
        pals = c["narracao"].split()
        extra = float(c.get("pausa_extra") or 0)
        if vozes:
            v = vozes[i]
            c["palavras"] = [{"t": p["texto"], "i": round(p["inicio"], 3), "f": round(p["fim"], 3)} for p in v["palavras"]]
            dur = v["duracao"]
        else:
            t, c["palavras"] = 0.05, []
            for p in pals:
                d = 0.14 + 0.05 * len(p)
                c["palavras"].append({"t": p, "i": t, "f": t + d})
                t += d + (0.22 if re.search(r"[.!?…]$", p) else 0)
            dur = t
        c["inicio"], c["dur"], c["_voz"] = round(ini, 4), round((dur + extra) * FPS) / FPS, dur
        ini += c["dur"]
    x["total"] = ini
    x["fonte"] = "../assets/fontes/ArchivoBlack-Regular.ttf"
    return x


# ------------------------------------------------------------------ navegador
class Palco:
    def __init__(self, r: dict, tam: tuple = (1080, 1920)):
        pasta, extra = PASTA, ""
        if r.get("formato") == "oficina":                    # "E Se Você Construísse?": motor 2D em corte (oficina/)
            pasta, extra = RAIZ / "oficina", "&cena=" + r["cena_js"]
        if r.get("formato") == "oficina3d":                  # construção em 3D no estilo Fazenda (oficina3d/, desde 27/12)
            pasta, extra = RAIZ / "oficina3d", f"&roteiro=1&ss={r.get('nitidez', 1.3) if tam[0] >= 700 else 2}&cena=" + r["cena_js"]
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start()
        try:
            self.nav = self.pw.chromium.launch(args=ARGS)
        except Exception:                                    # no GitHub usa o Chrome que já vem na máquina
            self.nav = self.pw.chromium.launch(args=ARGS, channel="chrome")
        self.pg = self.nav.new_page()
        erros = []
        self.pg.on("pageerror", lambda e: erros.append(str(e)))
        self.pg.goto((pasta / "index.html").as_uri() + f"?w={tam[0]}&h={tam[1]}{extra}")
        if erros:
            raise RuntimeError("motor 3D: " + "; ".join(erros))
        self.pg.evaluate("r => window.abrir(r)", r)

    def quadro(self, t: float) -> bytes:
        return base64.b64decode(self.pg.evaluate("t => window.quadro(t)", t).split(",", 1)[1])

    def fechar(self):
        self.nav.close()
        self.pw.stop()


def _trecho(x: dict, a: int, b: int, destino: Path) -> Path:
    palco = Palco(x)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-r", str(FPS), str(destino)],
                          stdin=subprocess.PIPE)
    for n in range(a, b):
        ff.stdin.write(palco.quadro(n / FPS))
        if (n - a) % 150 == 0:
            log(f"  3D: quadro {n} (trecho {a}-{b})")
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError("ffmpeg falhou no trecho 3D")
    palco.fechar()
    return destino


# ------------------------------------------------------------------ som (tudo sintetizado aqui, sem direitos de ninguém)
def _env(n, a=0.004, d=6.0):
    t = np.arange(n) / SR
    return np.minimum(t / a, 1) * np.exp(-d * t)


def _nota(f, dur, tipo="pluck"):
    n = int(dur * SR)
    t = np.arange(n) / SR
    if tipo == "pluck":
        return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-9 * t) + .22 * np.sin(6 * np.pi * f * t) * np.exp(-16 * t)) * _env(n, .003, 7)
    if tipo == "baixo":
        return np.tanh(1.8 * np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * _env(n, .006, 4)
    return sum(np.sin(2 * np.pi * f * k * t + k) / k for k in range(1, 7)) * np.minimum(1, t / .05) * np.exp(-1.6 * t) * .4      # metal


def _ruido(dur, seed=0):
    return np.random.default_rng(seed).normal(0, 1, int(dur * SR))


def _batida(q):
    if q == "bumbo":
        t = np.arange(int(.32 * SR)) / SR
        return np.sin(2 * np.pi * (48 * t + 95 / 28 * (1 - np.exp(-28 * t)))) * np.exp(-9 * t)
    if q == "caixa":
        n = _ruido(.16, 1)
        t = np.arange(len(n)) / SR
        return (np.diff(n, prepend=0) * .5 + np.sin(2 * np.pi * 190 * t)) * np.exp(-24 * t) * .6
    n = _ruido(.05, 2)
    return np.diff(np.diff(n, prepend=0), prepend=0) * np.exp(-90 * np.arange(len(n)) / SR) * .3


def _poe(buf, s, t, g=1.0):
    i = int(t * SR)
    if i < 0 or i >= len(buf):
        return
    s = s[:len(buf) - i]
    buf[i:i + len(s)] += s * g


def trilha(total: float, virada: float) -> np.ndarray:
    """Marcha cômica em menor (contrabaixo saltado, pizzicato e metais); depois de `virada` entra a bateria cheia."""
    bpm = 126
    b = 60 / bpm
    out = np.zeros(int((total + 2) * SR))
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    acordes = [(45, (57, 60, 64)), (45, (57, 60, 64)), (41, (57, 60, 65)), (40, (56, 59, 64))]          # Am Am F E
    mel = [69, None, 72, 71, 69, None, 64, None, 69, 71, 72, 74, 76, None, 72, None, 77, None, 76, 74, 72, None, 69, None, 71, 68, 71, 74, 71, None, 68, None]
    n = int(total / b) + 1
    for i in range(n):
        t, (raiz, ac) = i * b, acordes[(i // 4) % 4]
        cheio = t >= virada
        _poe(out, _nota(hz(raiz if i % 2 == 0 else raiz + 7), b * .9, "baixo"), t, .34)
        for a in ac:
            _poe(out, _nota(hz(a), b * .5), t + b / 2, .09)
        for j in (0, 1):
            m = mel[(i * 2 + j) % 32]
            if m and (cheio or (i // 16) % 2):
                _poe(out, _nota(hz(m), .3), t + j * b / 2, .13)
        _poe(out, _batida("prato"), t + b / 2, .5 if cheio else .28)
        if i % 2 == 0 or cheio:
            _poe(out, _batida("bumbo"), t, .5 if cheio else .36)
        if i % 2 == 1:
            _poe(out, _batida("caixa"), t, .34 if cheio else .16)
        if cheio and i % 8 == 0:
            for a in (raiz + 12, raiz + 19):
                _poe(out, _nota(hz(a), 1.1, "metal"), t, .1)
    return out[:int(total * SR)]


def trilha_oficina(total: float) -> np.ndarray:
    """Trilha de obra feliz, em sol maior: banjo dedilhado, contrabaixo saltado, assobio e percussão de madeira."""
    b = 60 / 116
    out = np.zeros(int((total + 2) * SR))
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    ac = [(43, (59, 62, 67)), (43, (59, 62, 67)), (48, (60, 64, 67)), (50, (57, 62, 66)), (43, (59, 62, 67)), (40, (59, 64, 67)), (48, (60, 64, 67)), (50, (57, 62, 66))]
    mel = [74, None, 71, 74, 79, None, 78, 76, 76, None, 72, 76, 74, None, 69, None, 71, None, 74, 71, 76, None, 74, None, 72, 74, 76, 79, 78, None, 74, None]
    for i in range(int(total / b) + 1):
        t, (raiz, a) = i * b, ac[(i // 4) % 8]
        _poe(out, _nota(hz(raiz if i % 2 == 0 else raiz + 7), b * .8, "baixo"), t, .3)
        for j, q in enumerate((0, 2, 1, 2)):
            _poe(out, _nota(hz(a[q] + (12 if j == 3 else 0)), .28), t + j * b / 4, .085)
        if (i // 32) % 2 == 1:                               # assobio entra em blocos alternados
            for j in (0, 1):
                m = mel[(i * 2 + j) % 32]
                if m:
                    n = int(.26 * SR)
                    x = np.arange(n) / SR
                    _poe(out, np.sin(2 * np.pi * hz(m) * x + .5 * np.sin(2 * np.pi * 5.5 * x)) * np.sin(np.pi * np.linspace(0, 1, n)) ** .5, t + j * b / 2, .07)
        _poe(out, _batida("prato"), t + b / 2, .3)
        if i % 2 == 0:
            _poe(out, _batida("bumbo"), t, .36)
        else:
            x = np.arange(int(.09 * SR)) / SR
            _poe(out, np.sin(2 * np.pi * 820 * x) * np.exp(-55 * x), t, .28)
    return out[:int(total * SR)]


def trilha_natal(total: float) -> np.ndarray:
    """Melodia natalina NOSSA (não é nenhuma canção conhecida): sinos, guizos, contrabaixo de mansinho e pizzicato, em dó maior."""
    b = 60 / 120
    out = np.zeros(int((total + 2) * SR))
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    ac = [(48, (64, 67, 72)), (45, (64, 69, 72)), (41, (65, 69, 72)), (43, (62, 67, 71)), (48, (64, 67, 72)), (40, (64, 67, 71)), (41, (65, 69, 72)), (43, (65, 67, 71))]
    mel = [76, None, 79, 77, 72, None, 76, None, 74, 72, 77, None, 71, None, 74, None, 79, None, 84, 83, 79, None, 76, None, 77, 81, 79, 77, 74, None, 71, 67]
    guizo = _batida("prato")
    for i in range(int(total / b) + 1):
        t, (raiz, a) = i * b, ac[(i // 4) % 8]
        _poe(out, _nota(hz(raiz if i % 2 == 0 else raiz + 7), b * .8, "baixo"), t, .28)
        for q in a:
            _poe(out, _nota(hz(q), b * .4), t + b / 2, .06)
        for j in (0, 1):
            m = mel[(i * 2 + j) % 32]
            if m:
                _poe(out, _nota(hz(m + 12), .6), t + j * b / 2, .10)
                _poe(out, _nota(hz(m + 24), .4), t + j * b / 2, .03)
            _poe(out, guizo, t + j * b / 2, .42 if j == 0 else .26)
        if i % 4 == 0:
            _poe(out, _batida("bumbo"), t, .3)
    return out[:int(total * SR)]


def _sfx(nome):
    t = lambda d: np.arange(int(d * SR)) / SR
    if nome == "pop":
        x = t(.09)
        return np.sin(2 * np.pi * (420 * x + 3800 * x * x)) * np.exp(-26 * x) * .7
    if nome == "vento":
        n = np.convolve(_ruido(.45, 3), np.ones(14) / 14, "same")
        return n * np.sin(np.pi * np.linspace(0, 1, len(n))) ** 2 * 1.1
    if nome == "pancada":
        x = t(.7)
        return (np.sin(2 * np.pi * (38 * x + 4 * (1 - np.exp(-20 * x)))) + .25 * np.convolve(_ruido(.7, 4), np.ones(40) / 6, "same")) * np.exp(-6 * x)
    if nome == "tique":
        x = t(.05)
        return np.sin(2 * np.pi * 1900 * x) * np.exp(-80 * x) * .5
    if nome == "rugido":
        x = t(1.3)
        f = 62 + 26 * np.sin(np.pi * x / 1.3)
        s = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR + 2.5 * np.sin(2 * np.pi * 27 * x)))
        return (s * .5 + np.convolve(_ruido(1.3, 5), np.ones(22) / 7, "same") * .5) * np.sin(np.pi * np.clip(x / 1.3, 0, 1)) ** .6 * .8
    if nome == "cacarejo":
        o = np.zeros(int(.75 * SR))
        for i, (a, d, f) in enumerate([(0, .08, 620), (.13, .08, 640), (.26, .08, 640), (.4, .3, 880)]):
            x = t(d)
            s = sum(np.sin(2 * np.pi * k * (f * x + 60 * np.sin(np.pi * x / d) * x)) / k for k in range(1, 7))
            _poe(o, s * np.sin(np.pi * x / d) ** .5, a, .28)
        return o
    if nome == "sino":
        o = np.zeros(int(.7 * SR))
        _poe(o, _nota(1318.5, .6), 0, .6)
        _poe(o, _nota(1760, .6), .08, .5)
        return o
    if nome == "racha":
        o = np.zeros(int(.5 * SR))
        for i, a in enumerate((0, .06, .1, .19, .23)):
            _poe(o, _ruido(.03, 8 + i) * np.exp(-150 * t(.03)), a, .8)
        return o
    if nome == "risada":
        o = np.zeros(int(.9 * SR))
        for i in range(6):
            x = t(.09)
            f = 430 - i * 22
            _poe(o, sum(np.sin(2 * np.pi * k * f * x + k) / k for k in range(1, 6)) * np.sin(np.pi * x / .09), i * .13, .35)
        return o
    if nome == "tijolos":
        o = np.zeros(int(1.2 * SR))
        for i in range(9):
            x = t(.07)
            _poe(o, (np.sin(2 * np.pi * (320 + i * 28) * x) + .5 * _ruido(.07, 20 + i)[:len(x)]) * np.exp(-60 * x), i * .085, .5)
        return o
    if nome == "chuva":
        n = np.diff(_ruido(3.4, 31), prepend=0)
        return n * .25 * np.minimum(1, np.linspace(0, 8, len(n))) * np.minimum(1, np.linspace(5, 0, len(n)))
    if nome == "bolhas":
        o, r = np.zeros(int(1.1 * SR)), np.random.default_rng(6)
        for i in range(11):
            x = t(.07)
            _poe(o, np.sin(2 * np.pi * ((260 + r.random() * 380) * x + 2600 * x * x)) * np.exp(-34 * x), i * .09, .5)
        return o
    if nome == "uivo":
        x = t(1.7)
        f = 330 + 230 * np.sin(np.pi * np.clip(x / 1.2, 0, 1)) ** .7 - 60 * np.clip((x - 1.2) / .5, 0, 1)
        f = f * (1 + .012 * np.sin(2 * np.pi * 5.5 * x))
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph)
        return s * np.sin(np.pi * np.clip(x / 1.7, 0, 1)) ** .8 * .45
    if nome == "balido":
        x = t(.75)
        f = 470 + 40 * np.sin(np.pi * x / .75)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = sum(np.sin(k * ph) / k for k in range(1, 8)) * (.6 + .4 * np.sin(2 * np.pi * 23 * x))
        return s * np.sin(np.pi * np.clip(x / .75, 0, 1)) ** .5 * .35
    if nome == "zurro":                                     # pinguim-africano: "ii-óó" de jumento, 3 vezes
        o = np.zeros(int(1.7 * SR))
        for i in range(3):
            for j, (f0, d) in enumerate(((820, .2), (360, .3))):
                x = t(d)
                f = f0 * (1 + .08 * np.sin(np.pi * x / d)) * (1 + .015 * np.sin(2 * np.pi * 31 * x))
                ph = 2 * np.pi * np.cumsum(f) / SR
                sg = sum(np.sin(k * ph) / k ** .8 for k in range(1, 9)) * (.7 + .3 * np.sin(2 * np.pi * 47 * x))
                _poe(o, np.tanh(1.6 * sg) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** .5, i * .55 + j * .22, .3)
        return o
    if nome == "mugido":                                    # touro: "mmmuuuh" grave com bufada no fim (26/12)
        d = 1.4
        x = t(d)
        f = 105 + 30 * np.sin(np.pi * np.clip(x / d, 0, 1) ** .7) - 18 * np.clip(x / d - .6, 0, 1)
        ph = 2 * np.pi * np.cumsum(f) / SR
        sg = sum(np.sin(k * ph) / k ** .9 for k in range(1, 12)) * (.75 + .25 * np.sin(2 * np.pi * 19 * x))
        o = np.tanh(1.4 * sg) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** .6 * .5
        b = np.convolve(_ruido(.35, 52), np.ones(30) / 10, "same") * np.sin(np.pi * np.linspace(0, 1, int(.35 * SR))) ** 2
        _poe(o, b, d - .4, .5)
        return o
    if nome == "qua":                                       # pato: "quá-quá" anasalado, 2 vezes
        o = np.zeros(int(.6 * SR))
        for i in range(2):
            d = .16
            x = t(d)
            f = 560 * (1 - .25 * x / d)
            ph = 2 * np.pi * np.cumsum(f) / SR
            sg = sum(np.sin(k * ph) * (1.4 if 3 <= k <= 5 else 1) / k ** .6 for k in range(1, 14))
            _poe(o, np.tanh(2.2 * sg) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** .4, i * .24, .3)
        return o
    if nome == "explosao":
        x = t(2.0)
        n = np.convolve(_ruido(2.0, 41), np.ones(60) / 8, "same")
        return np.tanh(2.2 * (np.sin(2 * np.pi * (30 * x + 9 * (1 - np.exp(-9 * x)))) + n)) * np.exp(-2.3 * x) * .9
    if nome == "assobio":                                   # bomba caindo
        x = t(1.1)
        return np.sin(2 * np.pi * (1500 * x - 430 * x * x)) * .22 * np.minimum(1, x * 20)
    if nome == "festa":                                     # galinheiro comemorando
        o = np.zeros(int(1.9 * SR))
        for i in range(9):
            _poe(o, _sfx("cacarejo"), (i * .37) % 1.15, .3)
        return o
    if nome == "guizo":                                     # guizos do trenó
        o = np.zeros(int(1.8 * SR))
        for i in range(8):
            for f in (3100, 4150, 5230):
                _poe(o, _nota(f, .25), i * .21, .16 if i % 2 else .24)
        return o
    if nome == "latido":
        o = np.zeros(int(.6 * SR))
        for a in (0, .26):
            x = t(.15)
            _poe(o, np.tanh(2.5 * sum(np.sin(2 * np.pi * k * (430 * x - 700 * x * x)) / k for k in range(1, 6))) * np.sin(np.pi * x / .15), a, .5)
        return o
    if nome == "rosnado":
        x = t(1.0)
        return np.tanh(3 * np.sin(2 * np.pi * 88 * x + 3 * np.sin(2 * np.pi * 31 * x))) * np.sin(np.pi * x) * .5
    raise KeyError(nome)


def _achar(c, p, padrao=0.0):
    from .voz_gemini import _norm
    if isinstance(p, (int, float)):
        return float(p)
    return next((w["i"] for w in c["palavras"] if _norm(w["t"]) == _norm(str(p))), padrao)


def _efeitos(x: dict, total: float) -> np.ndarray:
    out = np.zeros(int(total * SR) + SR)
    if x.get("formato") in ("oficina", "oficina3d"):                        # sons presos aos eventos da animação
        for q in x.get("sons", []):
            n, onde, *mais = x["eventos"][q["ev"]]
            c = x["cenas"][n]
            _poe(out, _sfx(q["som"]), c["inicio"] + _achar(c, onde) + (mais[0] if mais else 0), q.get("vol", .5))
        return out[:int(total * SR)]
    for n, c in enumerate(x["cenas"]):
        t0 = c["inicio"]
        if n:
            _poe(out, _sfx("vento"), t0 - .2, .22)
        for q in c.get("titulo", []):
            _poe(out, _sfx("pancada"), t0 + _achar(c, q.get("quando", 0)), .55)
        for chave in ("ficha", "fato"):
            if c.get(chave):
                _poe(out, _sfx("sino"), t0 + _achar(c, c[chave].get("quando", 0)), .3)
        if c.get("relogio"):
            for k in range(int(c["dur"]) + 1):
                _poe(out, _sfx("tique"), t0 + k, .4)
        for q in c.get("regras", []):
            a = t0 + _achar(c, q["quando"])
            for k in range(min(q["n"], 12)):
                _poe(out, _sfx("pop"), a + k * .075, .5)
        for q in c.get("baloes", []):
            _poe(out, _sfx("pop"), t0 + _achar(c, q["quando"]), .6)
        for q in c.get("sons", []):
            _poe(out, _sfx(q["som"]), t0 + _achar(c, q.get("quando", 0)), q.get("vol", .5))
    return out[:int(total * SR)]


def _wav(arq: Path, a: np.ndarray) -> Path:
    with wave.open(str(arq), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
    return arq


def _ler(arq) -> np.ndarray:
    p = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(arq), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(p.stdout, "<i2").astype(np.float64) / 32768


def audio(x: dict, vozes: list | None, destino: Path) -> Path:
    total = x["total"]
    fala = np.zeros(int(total * SR))
    for c, v in zip(x["cenas"], vozes or []):
        _poe(fala, _ler(v["arquivo"]), c["inicio"])
    virada = next((c["inicio"] for c in x["cenas"] if c.get("regras")), total * .5)
    mus = {"oficina": trilha_oficina, "natal": trilha_natal}[x["trilha_estilo"]](total) if x.get("trilha_estilo") else trilha(total, virada)
    jan = int(.06 * SR)
    nivel = np.sqrt(np.convolve(fala ** 2, np.ones(jan) / jan, "same"))
    abaixa = 1 - .5 * np.clip(np.convolve(nivel, np.ones(jan * 3) / (jan * 3), "same") / .06, 0, 1)      # a música abaixa na fala
    mix = fala * 1.0 + mus * abaixa * float(x.get("trilha_volume", .42)) + _efeitos(x, total) * .55
    bruto = _wav(destino.with_name("mix_bruto.wav"), mix / max(1, np.abs(mix).max() / .97))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(bruto), "-af", "loudnorm=I=-14:TP=-1.2:LRA=9", "-ar", "48000", "-b:a", "192k", str(destino)], check=True)
    return destino


# ------------------------------------------------------------------ vídeo final (chamado por src/montagem.py)
def montar(roteiro: dict, vozes: list, cfg: dict, pasta: Path) -> Path:
    pasta.mkdir(parents=True, exist_ok=True)
    x = preparar(roteiro, vozes)
    n = round(x["total"] * FPS)
    log(f"Batalha 3D: {x['total']:.1f}s, {n} quadros")
    import os
    p = max(1, min(4, (os.cpu_count() or 2)))
    lim = [round(n * i / p) for i in range(p + 1)]
    with ThreadPoolExecutor(p) as ex:                       # o Playwright síncrono precisa de uma thread por navegador
        partes = list(ex.map(lambda i: _trecho(x, lim[i], lim[i + 1], pasta / f"parte_{i}.mp4"), range(p)))
    lista = pasta / "partes.txt"
    lista.write_text("".join(f"file '{q.resolve()}'\n" for q in partes))
    som = audio(x, vozes, pasta / "som.m4a")
    final = pasta / "video_final.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-i", str(som),
                    "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(final)], check=True)
    return final


# ------------------------------------------------------------------ thumb e prévia
def _render_thumb(r: dict) -> bytes:
    x = preparar(r)
    x["_thumb"] = True
    if r.get("formato") in ("oficina", "oficina3d"):
        x["_cam"] = r.get("thumb_cam")
        n, onde, *mais = r["eventos"][r["thumb_evento"]]
        c = x["cenas"][n]
        palco = Palco(x)
        img = palco.quadro(c["inicio"] + _achar(c, onde) + (mais[0] if mais else 0) + r.get("thumb_mais", 0))
        palco.fechar()
        return img
    c = x["cenas"][int(r.get("thumb_cena", 0))]
    c.update({"titulo": r.get("thumb_titulo") or x["cenas"][0].get("titulo"), "ficha": None, "relogio": None, "placar": None, "regras": None})
    c.update(r.get("thumb_plano") or {})
    palco = Palco(x)
    img = palco.quadro(c["inicio"] + c["dur"] * float(r.get("thumb_momento", .5)))
    palco.fechar()
    return img


def _nome(r: dict) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(r.get("thumb_arte") or r["titulo"]).lower()).strip("_")


def thumbs(r: dict, pasta: Path) -> tuple[Path, Path]:
    """Thumb vertical (a do Short) e horizontal. Usa a pronta do repositório; se não houver, desenha na hora."""
    from io import BytesIO

    from PIL import Image, ImageFilter
    pasta.mkdir(parents=True, exist_ok=True)
    pronta = THUMBS / f"{_nome(r)}.jpg"
    v = Image.open(BytesIO(pronta.read_bytes() if pronta.exists() else _render_thumb(r))).convert("RGB")
    vert, hor = pasta / "thumb_vertical.jpg", pasta / "thumb_horizontal.jpg"
    v.save(vert, quality=92)
    h = v.resize((1280, 2276)).crop((0, 700, 1280, 1420)).filter(ImageFilter.GaussianBlur(22)).point(lambda p: int(p * .6))
    m = v.resize((405, 720), Image.LANCZOS)
    h.paste(m, (437, 0))
    h.save(hor, quality=92)
    return vert, hor


def main():
    modo, arq = sys.argv[1], Path(sys.argv[2])
    r = json.loads(arq.read_text(encoding="utf-8"))
    if modo == "thumb":
        THUMBS.mkdir(parents=True, exist_ok=True)
        d = THUMBS / f"{_nome(r)}.jpg"
        d.write_bytes(_render_thumb(r))
        print(d)
    elif modo == "previa":
        from io import BytesIO

        from PIL import Image
        x = preparar(r)
        palco = Palco({**x, "_leve": True}, (324, 576) if r.get("formato") == "oficina3d" else (1080, 1920))
        q = [Image.open(BytesIO(palco.quadro(c["inicio"] + c["dur"] * k))).resize((270, 480)) for c in x["cenas"] for k in (.12, .55, .95)]
        palco.fechar()
        col = 9
        f = Image.new("RGB", (270 * col, 480 * -(-len(q) // col)))
        for i, im in enumerate(q):
            f.paste(im, (i % col * 270, i // col * 480))
        d = sys.argv[3] if len(sys.argv) > 3 else "previa.jpg"
        f.save(d, quality=88)
        print(d, f"{x['total']:.1f}s estimados,", sum(len(c["narracao"].split()) for c in x["cenas"]), "palavras")


if __name__ == "__main__":
    main()
