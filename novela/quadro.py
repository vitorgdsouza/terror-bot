"""python3 quadro.py filme.html t saida.jpg  (um quadro em 1080x1920; t<0 = thumb)"""
import base64,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto((Path(__file__).resolve().parent/sys.argv[1]).as_uri());g.evaluate("document.fonts.ready");g.wait_for_timeout(400)
    Path(sys.argv[3]).write_bytes(base64.b64decode(g.evaluate("t=>foto(t,.93)",float(sys.argv[2]))))
