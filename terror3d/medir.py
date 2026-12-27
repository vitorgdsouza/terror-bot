"""Mede, na mesma máquina, quantas cenas ao mesmo tempo rende mais. python3 medir.py elevador"""
import multiprocessing as mp, os, sys, time
from pathlib import Path
P = Path(__file__).resolve().parent; arq = P / sys.argv[1] / "filme.py"; g = {"__file__": str(arq), "__name__": "m"}
exec(compile(arq.read_text(), str(arq), "exec"), g); g["motor"](); os.environ["OMP_WAIT_POLICY"] = "passive"; n = os.cpu_count(); N = 96
ts = [g["D"] * (i + .5) / N for i in range(N)]
def faz(k): return sum(len(im.tobytes()) for im in g["quadros"](ts[k::8]))
print(next((l.split(":")[1].strip() for l in open("/proc/cpuinfo") if "model name" in l), "?"), n, "núcleos", flush=True)
for w, th in ((1, n), (2, n), (n, n), (n, 1), (1, n)):
    os.environ["OMP_NUM_THREADS"] = str(th); t = time.time()
    with mp.get_context("fork").Pool(w) as p: p.map(faz, range(8), chunksize=1)
    print(f"{w} cena(s) por vez, {th} linhas por motor: {(time.time() - t) / N:.3f} s por quadro", flush=True)
