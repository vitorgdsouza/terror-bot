"""Folha com a mola certa (desenha os 8 quadros anteriores). python3 folha_seq.py filme.html saida.jpg n [t0 t1]"""
import base64, io, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
n = int(sys.argv[3])
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e))); g.goto((Path(__file__).resolve().parent / sys.argv[1]).as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(400); assert not er, er
    D = g.evaluate("DUR2"); a, z = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0, D); c = 8; S = Image.new("RGB", (243 * c, 432 * -(-n // c)))
    for i in range(n):
        t = a + (i + .5) * (z - a) / n
        for k in range(8, 0, -1):
            if t - k / 24 >= 0: g.evaluate("t=>{desenha(t)}", t - k / 24)
        S.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate("t=>foto(t,.9)", t)))).resize((243, 432)), (i % c * 243, i // c * 432))
    S.save(sys.argv[2], quality=86); print("dur", D, er)
