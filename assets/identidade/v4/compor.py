"""Monta a foto (1024) e o banner (2560x1440) do ESFR com os recortes. python3 compor.py pasta_recortes"""
import sys, base64
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent; R = A.parents[2]; D = Path(sys.argv[1])
u = lambda p: "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()
F = R / "assets/fontes/ArchivoBlack-Regular.ttf"
css = f"""@font-face{{font-family:T;src:url(data:font/ttf;base64,{base64.b64encode(F.read_bytes()).decode()})}}*{{margin:0;box-sizing:border-box}}
body{{position:relative;overflow:hidden;font-family:T}}img{{position:absolute}}
.ad{{filter:drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 10px 10px #1a083a88)}}
.t{{position:absolute;text-align:center;color:#fff;-webkit-text-stroke:20px #24104a;paint-order:stroke fill;filter:drop-shadow(0 9px 0 #24104a)}}"""
sol = lambda x, y, a, b: f"background:radial-gradient(circle at {x} {y},#fff6 0,#fff0 45%),repeating-conic-gradient(from 4deg at {x} {y},{a} 0 9deg,{b} 9deg 18deg)"
foto = f"""<body style="width:1024px;height:1024px;{sol('50%','52%','#8a4dff','#7434f0')}"><div class=t style="left:690px;top:70px;font-size:290px;line-height:1.1;color:#ffd21f;transform:rotate(12deg)">?</div>
<img class=ad src="{u(D/'expl_rosto.png')}" style="height:960px;left:64px;top:110px"></body>"""
# (recorte, centro x, topo y, altura, vira). Atrás primeiro.
P = [("re", 2150, 556, 740, 1), ("zero", 2415, 570, 740, 0), ("expl_corpo", 215, 535, 660, 1), ("zeca", 850, 640, 470, 0),
     ("jurema", 583, 600, 490, 1), ("binho", 1945, 556, 800, 0), ("pudim", 1765, 645, 700, 0)]
ban = f"""<body style="width:2560px;height:1440px;{sol('50%','50%','#8a4dff','#7434f0')}"><div style="position:absolute;left:-100px;right:-100px;top:1040px;height:600px;background:#ffc928;border-top:14px solid #24104a;border-radius:50%/18% 18% 0 0"></div>
""" + "".join(f'<img class=ad src="{u(D/(n+".png"))}" style="height:{h}px;left:{x}px;top:{y}px;transform:translateX(-50%) scaleX({-1 if v else 1})">' for n, x, y, h, v in P) + f"""
<div class=t style="left:0;right:0;top:532px;font-size:96px;line-height:1.15">E SE FOSSE<br><span style="font-size:172px;color:#ffd21f;line-height:1.02">REAL?</span></div>
<div style="position:absolute;left:50%;top:846px;transform:translateX(-50%);background:#ff4d3d;color:#fff;font-size:28px;letter-spacing:0;padding:4px 24px;border:5px solid #24104a;border-radius:16px;white-space:nowrap">BATALHAS · CONSTRUÇÕES · NOVELA</div></body>"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for n, h, w, a, t in (("foto", foto, 1024, 1024, "png"), ("banner", ban, 2560, 1440, "jpeg")):
        g = b.new_page(viewport=dict(width=w, height=a)); g.set_content(f"<meta charset=utf-8><style>{css}</style>{h}"); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300)
        g.screenshot(path=str(A / f"{n}_v4.{'png' if t=='png' else 'jpg'}"), type=t, **({} if t == "png" else dict(quality=93)))
    b.close()
