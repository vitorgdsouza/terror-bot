"""MUNDO ESCURO do "Rodo" (Vitor, 29/12 20h13: "tudo é escuro, nebuloso"). Luz de um lado só, contorno de luz fria, neblina e chuva.
python3 noir.py pasta poses...   -> pasta/<pose>_noir.png (transparente)"""
import base64, io, sys, textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
V4 = Path(__file__).resolve().parents[1]; R = V4.parents[2]; N = 1800
def blur(a, r): return np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
def nevoa(h, w, s, e=(220, 90, 36), seed=1):  # fumaça de verdade: várias escalas de ruído esticado
    r = np.random.default_rng(seed + s); o = np.zeros((h, w), np.float32)
    for i, k in enumerate(e):
        g = r.random((max(3, h * 2 // k + 2), max(3, w // k + 2))).astype(np.float32)
        o += np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255 * .55 ** i
    return np.clip((o - o.min()) / (o.max() - o.min()), 0, 1)
def luz(rgb, a, n, lado=-1, quente=(1.0, .62, .30), fria=(.45, .78, 1.0), forca=1.0):
    """rgb 0..1, a alfa, n normal -1..1. Quase tudo cai na sombra; sobra o rosto cortado pela luz e a borda."""
    L = rgb.mean(2, keepdims=True); sat = (rgb.max(2) - rgb.min(2))[..., None]
    cor = L + (rgb - L) * (.62 + .55 * np.clip(sat * 1.6 - .5, 0, 1))
    nx, ny, nz = n[..., 0:1], n[..., 1:2], n[..., 2:3]
    k = np.clip((nx * lado * .80 + ny * .42 + nz * .34 - .30) / .10, 0, 1)  # luz dura
    s = cor * np.array([.20, .25, .36]) * 1.05; c = cor * np.array([1.02, .93, .80])
    o = s * (1 - k) + c * k * .92 * forca + s * k * .2
    bd = np.clip((1 - nz - .52) / .16, 0, 1) * np.clip((-nx * lado + .05) / .25, 0, 1); o = o + np.array(fria) * bd * .62
    bq = np.clip((1 - nz - .62) / .14, 0, 1) * np.clip((nx * lado) / .3, 0, 1); o = o + np.array(quente) * bq * .28
    viva = np.clip((sat - .55) / .25, 0, 1) * np.clip((L - .18) / .2, 0, 1); o = o + cor * viva * .16
    return np.clip(o, 0, 1)
if __name__ == "__main__":
    D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True)
    src = (V4 / "recortes_toon.py").read_text(); ARGS = eval(src[src.index("ARGS = ") + 7:src.index("\nN = 1800")]); OF = {}
    exec((V4 / "rodo" / "poses.py").read_text())
    i = src.index("        def troca(rota):"); TROCA = textwrap.dedent(src[i:src.index("\n        for f in (", i)]); i = src.index('TOON_OF = "float kk'); T = eval(src[i + 10:src.index("\n", i)])
    MODO = {"p": None, "b": None, "n": "o=vec4(N*.5+.5,1.);"}; G = {}
    ler = lambda u: np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGB")).astype(np.float32) / 255
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=ARGS)
        for modo in MODO:
            esc = {"modo": modo, "bg": 1 if modo == "b" else 0, "TOON_OF": T, "MODO": {}.fromkeys(MODO), "Path": Path, "os": __import__("os")}; exec(TROCA.replace("rota.fulfill(", "n = n if modo != 'n' else n.replace('e*.88);\\n o=vec4(c,1.);}', 'e*.88);\\n o=vec4(g0.xyz,1.);}')\n    rota.fulfill("), esc); g = b.new_page()
            for f in ("motor", "direcao", "_tiao"): g.route(f"**/{f}.js*", esc["troca"])
            g.goto(f"file://{R}/oficina3d/index.html?cena=_tiao&w={N}&h={N}&ss=2"); g.wait_for_timeout(500)
            for x in ("garoto.js", "elenco_longo.js", "rodo/elenco_rodo.js", "rodo/elenco_rodo_dia.js"): g.add_script_tag(path=str(V4 / x))
            G[modo] = g
        for nome in sys.argv[2:]:
            q = {m: ler(G[m].evaluate("([cod,e,c,f])=>{g.clearRect(0,0,W,H);(0,eval)(cod);pintar({cam:{e,c,fov:f},noite:0,T:1});return saida.toDataURL('image/png')}", list(OF[nome]))) for m in MODO}
            a = np.clip(1 - (q["b"] - q["p"]).max(2), 0, 1); rgb = np.where(a[..., None] > .01, q["p"] / np.maximum(a[..., None], .01), 0)
            n = blur_n = q["n"] * 2 - 1; n = n / np.maximum(np.linalg.norm(n, axis=2, keepdims=True), .01)
            o = luz(np.clip(rgb, 0, 1), a, n); A = Image.fromarray((a * 255).astype(np.uint8))
            M = np.asarray(A.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.4))).astype(np.float32) / 255; M = np.maximum(np.clip((M - .35) * 2.6, 0, 1), a)
            c = (o * a[..., None] + np.array([.02, .025, .045]) * (M - a)[..., None]) / np.maximum(M, .003)[..., None]
            im = Image.fromarray((np.clip(np.dstack([c, M]), 0, 1) * 255).astype(np.uint8), "RGBA"); im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()); im.save(D / f"{nome}_noir.png"); print(nome, im.size)
        b.close()
