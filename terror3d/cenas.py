"""Render por cena, para qualquer filme do terror3d. No filme.py: CENAS = [("nome", início em s), ...] e
    from cenas import render; render(globals(), saida_mp4, pasta_das_cenas)
Cada cena vira um arquivo próprio (com o som dela); o vídeo final é a junção, sem recomprimir a imagem.
Uma cena por vez, com TODOS os núcleos nela: medido em 27/12 (medir.py), rodar várias juntas não ganha nada e em 2 núcleos perde.
Cena que não mudou não é refeita (a marca fica no .chave ao lado)."""
import hashlib, inspect, os, subprocess, sys, tempfile, time
from pathlib import Path

VIDEO = "-c:v libx264 -preset veryfast -crf 24 -maxrate 9M -bufsize 18M -pix_fmt yuv420p".split()
_G = {}


def _ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, a)], check=True)


def _chave(g, a, b):
    fps = g["FPS"]; h = hashlib.sha256()
    for q in (g["par"](i / fps) for i in range(a, b)): h.update((" ".join(f"{q[k]:.5f}" for k in g["K"]) + str(q["_preto"])).encode())
    falas = [(k, x) for k, x in g["X"].items() if x["t"] < b / fps + .1 and x["t"] + x["d"] + .3 > a / fps]
    for s in (repr(falas), inspect.getsource(g["legenda"]), inspect.getsource(g["quadros"]), repr((a, b, g["W"], g["H"], g.get("FORTE") and sorted(g["FORTE"]), VIDEO)), *[Path(x).read_text() for x in g.get("FONTES", [g["R"] / "cena.c", g["R"] / "aviso.py"])]): h.update(s.encode())
    return h.hexdigest()


def _cena(c):
    n, nome, a, b, mudo = c; g = _G; t0 = time.time(); tmp = mudo.with_name("fazendo_" + mudo.name)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(g["FPS"]), "-i", "-", *VIDEO, str(tmp)], stdin=subprocess.PIPE)
    for im in g["quadros"]([i / g["FPS"] for i in range(a, b)]): ff.stdin.write(im.tobytes())
    ff.stdin.close()
    if ff.wait(): raise RuntimeError(f"ffmpeg falhou na cena {nome}")
    tmp.replace(mudo); return n, nome, b - a, time.time() - t0


def render(g, saida, pasta):
    _G.update(g); fps = g["FPS"]; total = int(g["D"] * fps); pasta = Path(pasta); mudos = pasta / "sem_som"; mudos.mkdir(parents=True, exist_ok=True); nuc = len(os.sched_getaffinity(0)); t0 = time.time()
    ini = [round(t * fps) for _, t in g["CENAS"]] + [total]
    if ini[0] != 0 or any(x >= y for x, y in zip(ini, ini[1:])): raise SystemExit(f"CENAS fora de ordem: {ini}")
    todas = [(i + 1, nome, ini[i], ini[i + 1], mudos / f"cena_{i + 1:02d}_{nome}.mp4") for i, (nome, _) in enumerate(g["CENAS"])]
    ch = {c[0]: _chave(g, c[2], c[3]) for c in todas}; marca = lambda c: c[4].with_suffix(".chave")
    fazer = [c for c in todas if not (c[4].exists() and marca(c).exists() and marca(c).read_text() == ch[c[0]])]
    print(f"{len(todas)} cenas, {total} quadros, {nuc} núcleos; a fazer: {len(fazer)}", flush=True)
    if fazer:
        os.environ.update(OMP_NUM_THREADS=str(nuc)); g["motor"]()   # compila uma vez só, antes de dividir
        for c in fazer:
            n, nome, q, s = _cena(c); marca(c).write_text(ch[n]); print(f"  cena {n:02d} {nome}: {q} quadros em {s:.0f}s", flush=True)
    with tempfile.TemporaryDirectory() as d:
        wav = Path(d) / "a.wav"; g["som"](wav); lista = Path(d) / "l.txt"; lista.write_text("".join(f"file '{c[4].resolve()}'\n" for c in todas))
        for c in todas: _ff("-i", c[4], "-ss", c[2] / fps, "-t", (c[3] - c[2]) / fps, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", pasta / c[4].name)
        _ff("-f", "concat", "-safe", "0", "-i", lista, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", total / fps, "-movflags", "+faststart", saida)
    print(f"pronto em {time.time() - t0:.0f}s: {saida}", flush=True)
