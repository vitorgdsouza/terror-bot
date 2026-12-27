"""Ensaio de um roteiro oficina3d sem a voz (tempos estimados). python3 ensaio.py roteiro.json folha.jpg [n]"""
import json, sys, io, base64
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from filmar import ARGS, P
r = json.loads(Path(sys.argv[1]).read_text()); t = 0
for c in r["cenas"]:
    x = .05; c["inicio"] = round(t, 2); c["palavras"] = []
    for w in c["narracao"].split():
        d = .11 + .052 * len(w); c["palavras"].append(dict(t=w, i=round(x, 2), f=round(x + d, 2))); x += d + (.28 if w[-1] in ".!?:" else .12 if w[-1] == "," else 0)
    c["dur"] = round(x + .12 + c.get("pausa_extra", 0), 2); t += c["dur"]
r["total"] = round(t, 2); r["_leve"] = True; n = int(sys.argv[3]) if len(sys.argv) > 3 else 30; print("total", r["total"])
with sync_playwright() as p:
    b = p.chromium.launch(args=ARGS); g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)))
    g.goto(f"file://{P}/index.html?roteiro=1&ss=2&w=324&h=576&cena={r['cena_js']}"); g.wait_for_timeout(500); assert not er, er
    g.evaluate("r=>abrir(r)", r); S = Image.new("RGB", (324 * 6, 576 * -(-n // 6)))
    for i in range(n): S.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate("t=>quadro(t,.9)", (i + .5) * t / n).split(",")[1]))), (i % 6 * 324, i // 6 * 576))
    S.save(sys.argv[2], quality=86); print(er)
