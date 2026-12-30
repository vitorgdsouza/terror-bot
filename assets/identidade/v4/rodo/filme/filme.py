"""Filme do Rodo. python3 filme.py peças falas.json env.json saida (T1,T2,... | ini-fim [mp4])"""
import base64, json, re, subprocess as sp, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent; R = A.parents[4]; S = Path(sys.argv[1]); falas = json.load(open(sys.argv[2])); env = json.load(open(sys.argv[3])); saida, faixa = sys.argv[4:6]
CN = (A.parent / "cenas_noir.py").read_text(); J = CN[CN.index('JS = r"""') + 9:]; J = J[:J.index('"""')]; J = re.sub(r"\b(N1|LG|RG|camada|BAR)\b", r"\1_", J)
META = {f.stem: json.loads(f.read_text()) for f in S.glob("*.json")}; F = R / "assets/fontes"
HTML = "<style>@font-face{font-family:AB;src:url(/f/ArchivoBlack-Regular.ttf)}@font-face{font-family:PB;src:url(/f/Poppins-Bold.ttf)}</style><canvas id=tela width=1920 height=1080></canvas><p style='font-family:AB'>R<b style='font-family:PB'>R</b></p>"
def rota(r):
    p = r.request.url.split("filme.local", 1)[1]
    if p == "/": return r.fulfill(body=HTML, content_type="text/html")
    f = S / p[3:] if p.startswith("/s/") else F / p[3:]; r.fulfill(body=f.read_bytes(), content_type="image/png" if f.suffix == ".png" else "font/ttf") if f.exists() else r.fulfill(status=404)
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--disable-gpu", "--js-flags=--max-old-space-size=3000"]); g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e))); g.route("**/*", rota); g.goto("http://filme.local/"); g.evaluate("()=>Promise.all([document.fonts.load('100px AB'),document.fonts.load('100px PB')])")
    ok = lambda: er and sys.exit("\n".join(er))
    g.add_script_tag(content=f"const FALAS={json.dumps(falas)},ENV={json.dumps(env)},META={json.dumps(META)};"); g.add_script_tag(content=J)
    for f in ("cenarios.js", "motor_filme.js", "planos1.js", "planos2.js"): g.add_script_tag(content=(A / f).read_text() if (A / f).exists() else ""); ok()
    fim = json.load(open(sys.argv[3] + ".fim")) if Path(sys.argv[3] + ".fim").exists() else falas[-1]["t1"] + 4; g.evaluate("f=>fecha(f)", fim)
    if faixa == "planos": P = g.evaluate("()=>PLN.map((p,i)=>[i,p.t0,p.d,p.cen,p.sp.filter(e=>Array.isArray(e)).map(e=>e[0]),(p.o.tre||[]).map(x=>[x[0],x[1]])])"); print(len(P), "planos"); falta = {x for p in P for x in p[4]} - set(META); print("faltam peças:", falta); json.dump(P, open(saida, "w")); sys.exit()
    if faixa == "thumb": g.add_script_tag(content="globalThis.OPC=" + (sys.argv[6] if len(sys.argv) > 6 else "{}")); g.add_script_tag(content=(A / (sys.argv[7] if len(sys.argv) > 7 else "thumb_cena.js")).read_text()); ok(); Path(saida).write_bytes(base64.b64decode(g.evaluate("()=>thumbCena()"))); ok(); sys.exit()
    q = lambda T, k=.93: base64.b64decode(g.evaluate("([T,k])=>quadro(T,k)", [T, k]))
    if len(sys.argv) > 6:
        a, z = map(int, faixa.split("-")); f = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "24", "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", sys.argv[6], "-preset", "medium", "-pix_fmt", "yuv420p", "-g", "48", saida], stdin=sp.PIPE); t0 = time.time()
        for n in range(a, z):
            f.stdin.write(q(n / 24)); ok()
            if (n - a) % 96 == 0: print(n, "%.3fs/q" % ((time.time() - t0) / max(1, n - a)), flush=True)
        f.stdin.close(); f.wait(); print("FIM", a, z, flush=True)
    else:
        Path(saida).mkdir(exist_ok=True)
        for T in map(float, faixa.split(",")): t0 = time.time(); (Path(saida) / f"{T:07.2f}.jpg").write_bytes(q(T)); ok(); print(T, "%.2f" % (time.time() - t0), flush=True)
    b.close()
