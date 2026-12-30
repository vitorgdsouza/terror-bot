"""Recorta as peças do filme (pecas.js + golpes.js) na luz do mundo escuro. python3 pecas.py saida Q|L i/n [nomes...]   (Q = 900x900, L = 1440x810)"""
import base64, io, json, os, sys, textwrap, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
V4 = Path(__file__).resolve().parents[2]; R = V4.parents[2]; sys.path.insert(0, str(V4 / "rodo")); from noir import luz
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); L = sys.argv[2]; W, H = {"L": (1440, 810), "B": (1300, 900), "Q": (900, 900), "T": (1920, 1080)}[L]; pi, pn = map(int, sys.argv[3].split("/")); so = sys.argv[4:]
src = (V4 / "recortes_toon.py").read_text(); ARGS = eval(src[src.index("ARGS = ") + 7:src.index("\nN = 1800")])
i = src.index("        def troca(rota):"); TROCA = textwrap.dedent(src[i:src.index("\n        for f in (", i)]); i = src.index('TOON_OF = "float kk'); TOON = eval(src[i + 10:src.index("\n", i)])
LUZ = {"n": {}, "h": dict(lado=1), "v": dict(quente=(1, .25, .15), fria=(1.0, .22, .20)), "q": dict(quente=(1, .55, .2), fria=(1.0, .62, .30)), "c": dict(lado=1, fria=(.35, .60, .8)), "s": dict(fria=(.9, .75, .5)), "a": dict(lado=1, quente=(1, .6, .25), fria=(1.0, .74, .45), forca=1.12)}
def tom(o, a, k):  # cor de cada mundo: v ódio, q laje do tio, c luz do celular, s foto velha, a amanhecer
    l = o.mean(2, keepdims=True)
    if k == "v": return np.clip(l * np.array([1.25, .50, .42]) * .75 + o * np.array([.55, .22, .20]), 0, 1)
    if k == "q": return np.clip(o * np.array([1.22, 1.0, .74]) + a * np.array([.085, .045, .012]), 0, 1)
    if k == "c": return np.clip(o * np.array([.72, .92, 1.10]), 0, 1)
    if k == "s": return np.clip(l * np.array([1.16, .96, .68]) + .03, 0, 1)
    if k == "a": return np.clip(o * np.array([1.24, 1.04, .86]) + a * np.array([.10, .060, .035]), 0, 1)
    return np.clip((l + (o - l) * .82) * 1.06, 0, 1)
ler = lambda u: np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGB")).astype(np.float32) / 255
with sync_playwright() as pw:
    b = pw.chromium.launch(args=ARGS); G = {}
    for modo in "pbn":
        esc = {"modo": modo, "bg": 1 if modo == "b" else 0, "TOON_OF": TOON, "MODO": {}.fromkeys("pbn"), "Path": Path, "os": os}
        exec(TROCA.replace("rota.fulfill(", "n = n if modo != 'n' else n.replace('e*.88);\\n o=vec4(c,1.);}', 'e*.88);\\n o=vec4(g0.xyz,1.);}')\n    rota.fulfill("), esc); g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)))
        for f in ("motor", "direcao", "_tiao"): g.route(f"**/{f}.js*", esc["troca"])
        g.goto(f"file://{R}/oficina3d/index.html?cena=_tiao&w={W}&h={H}&ss=1.4"); g.wait_for_timeout(500)
        for x in ("garoto.js", "elenco_longo.js", "rodo/elenco_rodo.js", "rodo/elenco_rodo_dia.js", "rodo/filme/pecas.js", "rodo/filme/golpes.js", "rodo/filme/thumb.js"):
            if (V4 / x).exists(): g.add_script_tag(path=str(V4 / x))
        assert not er, er; g.evaluate("()=>{globalThis.quadro=(id,i)=>{const p=PC[id];g.clearRect(0,0,W,H);p.g(i);const[e,c,f]=typeof p.cam==='function'?p.cam(i/(p.n-1||1)):p.cam;pintar({cam:{e,c,fov:f},noite:0,T:1});return saida.toDataURL('image/png')}}"); G[modo] = g
    I = G["p"].evaluate("()=>Object.fromEntries(Object.entries(PC).map(([k,p])=>[k,{n:p.n,luz:p.luz||'n',tipo:p.tipo,L:p.T?'T':p.L?'L':((typeof p.cam==='function'?p.cam(0):p.cam)[2]===.42||(typeof p.cam==='function'?p.cam(0):p.cam)[2]===.27)?'B':'Q',cam:typeof p.cam==='function'?p.cam(0):p.cam}]))")
    nomes = [k for k in I if I[k]["L"] == L and (not so or k in so)][pi::pn]; print(len(nomes), "peças", sum(I[k]["n"] for k in nomes), "quadros", flush=True); t0 = time.time(); feito = 0
    for k in nomes:
        m = I[k]; js = O / f"{k}.json"
        if js.exists() and not so: continue
        q = []
        for i in range(m["n"]):
            z = {x: ler(G[x].evaluate("([k,i])=>quadro(k,i)", [k, i])) for x in "pbn"}; assert not er, (k, er)
            a = np.clip(1 - (z["b"] - z["p"]).max(2), 0, 1); rgb = np.clip(np.where(a[..., None] > .01, z["p"] / np.maximum(a[..., None], .01), 0), 0, 1); N = z["n"] * 2 - 1; N = N / np.maximum(np.linalg.norm(N, axis=2, keepdims=True), .01)
            o = tom(luz(rgb, a, N, **{"lado": -1, **LUZ[m["luz"]]}), a[..., None], m["luz"]); A = Image.fromarray((a * 255).astype(np.uint8)); M = np.asarray(A.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(.9))).astype(np.float32) / 255; M = np.maximum(np.clip((M - .35) * 2.4, 0, 1), a)
            c = (o * a[..., None] + np.array([.015, .02, .03]) * (M - a)[..., None]) / np.maximum(M, .004)[..., None]; q.append((np.clip(np.dstack([c, M]), 0, 1) * 255).astype(np.uint8)); feito += 1
        al = np.max([x[..., 3] for x in q], 0) > 10; ys, xs = np.where(al.any(1))[0], np.where(al.any(0))[0]; y0, y1, x0, x1 = max(0, ys[0] - 2), min(H, ys[-1] + 3), max(0, xs[0] - 2), min(W, xs[-1] + 3)
        for i, x in enumerate(q): Image.fromarray(x[y0:y1, x0:x1], "RGBA").save(O / f"{k}_{i:02d}.png", compress_level=2)
        e, c, f = m["cam"]; e, c = np.array(e, float), np.array(c, float); fw = c - e; fw /= np.linalg.norm(fw); r = np.cross(fw, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, fw); v = -e; d = v @ fw; esc = H / 2 / np.tan(f / 2) / d; pe = [W / 2 + (v @ r) * esc, H / 2 - (v @ u) * esc]
        js.write_text(json.dumps(dict(n=m["n"], tipo=m["tipo"], x=int(x0), y=int(y0), w=int(x1 - x0), h=int(y1 - y0), W=W, H=H, pe=[float(pe[0]), float(pe[1])], luz=m["luz"])))
        print(f"{k} {(time.time() - t0) / max(1, feito):.2f}s/q", flush=True)
    b.close()
