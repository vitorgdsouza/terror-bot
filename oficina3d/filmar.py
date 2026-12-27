"""python3 filmar.py folha <cena> saida.jpg t1 t2 ... | python3 filmar.py video <cena> saida.mp4 [ss]
Dois navegadores em paralelo, cada um em seu trecho e seu arquivo."""
import base64, io, multiprocessing as mp, os, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
P = Path(__file__).resolve().parent; FPS = 30
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"]


def abrir(pw, cena, w, h, ss):
    b = pw.chromium.launch(args=ARGS); p = b.new_page(viewport={"width": 400, "height": 400}); er = []; p.on("pageerror", lambda e: er.append(str(e)))
    p.goto(f"file://{P}/index.html?cena={cena}&w={w}&h={h}&ss={ss}"); p.wait_for_timeout(400)
    if er: raise SystemExit("ERRO JS: " + er[0][:1500])
    p.evaluate("window.pronto"); return b, p


def q(p, t): return base64.b64decode(p.evaluate("t=>{quadro(t);return saida.toDataURL('image/jpeg',.94)}", t).split(",")[1])


def trecho(a):
    cena, i, j, arq, ss = a
    with sync_playwright() as pw:
        b, p = abrir(pw, cena, 1080, 1920, ss); ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), arq], stdin=subprocess.PIPE)
        for k in range(i, j): ff.stdin.write(q(p, k / FPS))
        ff.stdin.close(); ff.wait(); b.close()
    return arq


if __name__ == "__main__":
    modo, cena, sai = sys.argv[1:4]
    if modo == "folha":
        from PIL import Image
        ts = [float(x) for x in sys.argv[4:]]; c = min(6, len(ts)); w, h = (540, 960) if len(ts) < 4 else (324, 576); S = Image.new("RGB", (c * w, -(-len(ts) // c) * h))
        with sync_playwright() as pw:
            b, p = abrir(pw, cena, w, h, 2)
            for i, t in enumerate(ts): S.paste(Image.open(io.BytesIO(q(p, t))), (i % c * w, i // c * h))
        S.save(sai, quality=92)
    else:
        with sync_playwright() as pw: b, p = abrir(pw, cena, 90, 160, 1); D = p.evaluate("DUR"); b.close()
        n = int(D * FPS); k = os.cpu_count(); d = Path(tempfile.mkdtemp()); ps = [(cena, n * i // k, n * (i + 1) // k, str(d / f"{i}.mp4"), float(sys.argv[4]) if len(sys.argv) > 4 else 1.5) for i in range(k)]
        with mp.Pool(k) as po: arqs = po.map(trecho, ps, chunksize=1)
        (d / "l").write_text("".join(f"file '{a}'\n" for a in arqs)); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(d / "l"), "-c", "copy", "-movflags", "+faststart", sai], check=True); print(sai, n, "quadros")
