"""Teste de luta NO MUNDO ESCURO. python3 luta_noir.py pasta [ini fim passo]. Coreografia de luta.py, com a luz de noir.py e a Piscina de cenas_noir.py."""
import base64, io, os, sys, textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
V4 = Path(__file__).resolve().parents[1]; R = V4.parents[2]; D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True); sys.path.insert(0, str(V4 / "rodo"))
from noir import luz, nevoa
FPS, W, H = 24, 1280, 720; BAR = 92; ini, fim, passo = (list(map(int, sys.argv[2:5])) + [0, 9999, 1][len(sys.argv[2:5]):])
src = (V4 / "recortes_toon.py").read_text(); ARGS = eval(src[src.index("ARGS = ") + 7:src.index("\nN = 1800")])
i = src.index("        def troca(rota):"); TROCA = textwrap.dedent(src[i:src.index("\n        for f in (", i)]); i = src.index('TOON_OF = "float kk'); TOON = eval(src[i + 10:src.index("\n", i)])
L = (V4 / "rodo" / "luta.py").read_text(); C = L[L.index('CENA = r"""') + 11:]; C = C[:C.index('"""')]
CN = (V4 / "rodo" / "cenas_noir.py").read_text(); J = CN[CN.index('JS = r"""') + 9:]; J = J[:J.index('"""')]
def t(a, b):
    global C
    assert a in C, a[:70]; C = C.replace(a, b)
i, j = C.index("const fdo="), C.index("const fundo=")  # troca a piscina clara pela escura
C = C[:i] + "const fdo=document.createElement('canvas');fdo.width=2600;fdo.height=1200;{const c=fdo.getContext('2d');c.fillStyle='#070c11';c.fillRect(0,0,2600,1200);NOIR.piscina_fundo();c.drawImage(NOIR.k,148,-132,2304,1296);const q=c.createRadialGradient(1300,640,120,1300,640,1150);q.addColorStop(0,'rgba(255,214,150,.16)');q.addColorStop(.5,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.72)');c.fillStyle=q;c.fillRect(0,0,2600,1200);c.fillStyle='rgba(4,8,12,.42)';c.fillRect(0,0,2600,1200)}\n" + C[j:]
t("c=['#12235e','#1c4f8f','#2b86b3','#7fd6e6','#ffffff']", "c=['#05080b','#0f1c24','#1d3641','#4f7480','#c9d8da']"); t("['#1a1148','#3a2a86','#7a4bd0','#ff7ab0','#ffe9a8']", "['#05060a','#140f1a','#2c1019','#6d1327','#b9a27a']")
t("t<.06?'#ffffff':'#ffcf2e'", "t<.06?'#e9e4d6':'#07090d'"); t("t<.06?'#1b1026':'#ff5a2e'", "t<.06?'#07090d':'#c9c3b2'"); t("[[1.22,'#ff3a3a'],[1,'#ffd43a'],[.62,'#ffffff']]", "[[1.20,'#7d1426'],[1,'#d8c49c'],[.66,'#ffffff']]")
t("'#1b3f7a'", "'#0a161c'"); C = C.replace("'#bdf3ff'", "'#a9c6cc'"); t("rgba(10,14,60,.36)", "rgba(0,0,0,.55)"); t("rgba(14,8,60,.28)", "rgba(0,0,0,.30)"); t("rgba(60,8,60,.24)", "rgba(20,0,4,.35)"); t("'rgba(255,255,255,.55)',430", "'rgba(190,215,220,.34)',430")
# o Rei novo: maior, sem manto dentro do ringue, coroa que voa no golpe
i, j = C.index("const RG="), C.index("const mk="); C = C[:i] + "const RG={quad:1.18,tor:.04,gira:-.10,lado:0,me:[-.24,.66,.52],md:[.27,.56,.40],he:[-.8,-1,.1],hd:[.7,-1,0],pe:[-.24,.09,.34],pd:[.26,.11,-.36],cab:[.04,0,0],ox:0,semToalha:1};\n" + C[j:]
i, j = C.index("const R_JAB0="), C.index("const lutador="); C = C[:i] + """const R_JAB0=mk(RG,{gira:.40,me:[-.36,.66,.12]}),R_JAB=mk(RG,{gira:-.62,tor:.22,me:[.12,.98,1.25],md:[.30,.62,.30],cab:[.10,.45,0]});
const R_SUSTO=R_JAB,R_HIT=mk(RG,{quad:1.24,tor:-.42,gira:.2,cab:[-.62,.18,.20],me:[-.86,.80,.34],md:[.90,.90,.22],pe:[-.24,.09,.36],pd:[.26,.09,-.26]});
const R_VOA=mk(R_HIT,{tor:-.10,cab:[-.42,.1,.2],me:[-.92,1.14,.40],md:[.94,1.20,.32],pe:[-.30,.78,.66],pd:[.32,.44,.56]});
PFR.rei_sc={...PFR.rei,cabeca:PFR.rei_dia.cabeca};
const coroa=()=>{cobra([...Array(25)].map((_,i)=>{const a=i/24*6.283;return[Math.cos(a)*.275,0,Math.sin(a)*.250]}),.034,'#e0a21a',{br:.6,id:'cr'});for(let i=0;i<9;i++){const a=i/9*6.283+1.57,x=Math.cos(a)*.285,z=Math.sin(a)*.260,h=i===0?.25:.15;cap([x,.01,z],[x*1.16,.01+h,z*1.16],.034,.004,'#f7bd2f',{br:.6,id:'crp'})}esf(0,.035,.262,.034,.040,.022,'#c4122c',{br:.8,id:'rubi'})};
""" + C[j:]
t("e:[.35-.1*t,1.55,2.3-.35*t],c:[.02,1.80,0],fov:.60", "e:[.35-.1*t,1.95,2.7-.40*t],c:[.02,2.30,0],fov:.60"); t("[[0,mk(RG,{oy:-.4,cab:[-.12,.05,.05]})],[.45,mk(RG,{oy:-.4,cab:[-.12,.05,.05]})],[.62,mk(RG,{oy:-.2,cab:[.06,0,0],olho:.42,sob:'brava'})]]", "[[0,mk(RG,{cab:[-.10,.10,.08]})],[.42,mk(RG,{cab:[-.10,.10,.08]})],[.60,mk(RG,{cab:[.20,-.02,-.03]})]]")
t("e:[.1+.5*t,1.25,5.0-.5*t],c:[.02,1.08,0],fov:.60", "e:[.1+.5*t,1.10,6.9-.5*t],c:[.04,1.36,0],fov:.60"); t("sombraP(430,655,150);sombraP(830,655,165)","sombraP(505,592,115);sombraP(775,592,130)")
t("lutador('rei',.42+k*.5,0,-1.2,mistura(R_HIT,R_VOA,k),[TR(0,k*.42,0),RX(-.35*k)])", "lutador('rei_sc',.46+k*.5,0,-1.2,mistura(R_HIT,R_VOA,k),[TR(0,k*.36,0),RX(-.35*k)]);if(q>0)no([TR(.62+k*.55,2.55+k*.62-q*q*.5,.15),RZ(-k*2.4),RX(k*1.1)],coroa)")
t("e:[.55-.10*t,1.05,3.25+", "e:[.55-.10*t,1.05,4.75+"); t("c:[.12,1.60,0],fov:.74", "c:[.12,1.78,0],fov:.76")
t("lutador('rei',.35-.5*t,0,-1.25", "lutador('rei_sc',.35-.5*t,0,-1.25"); t("e:[0,1.3,4.6],c:[0,1.55,0],fov:.66", "e:[0,1.35,5.2],c:[0,1.62,0],fov:.66"); t("me:[-.72,.92,.34+.1*Math.sin(t*14)],cab:[-.45,.1,.2+.06*Math.sin(t*12)]", "me:[-.92,1.14,.40+.1*Math.sin(t*14)],cab:[-.45,.1,.2+.06*Math.sin(t*12)]")
t("lutador('rei',1.10,-.55,-.85,mk(R_HIT,{quad:.28,tor:-.55,lado:.08,cab:[.42,.1,.25],me:[-.70,.10,-.10],md:[.72,.12,-.05],pe:[-.34,.10,1.02],pd:[.36,.12,1.0],olho:.25,boca:'choro',je:[0,1,.1],jd:[0,1,.1]}),[TR(0,y,0)])", "lutador('rei_sc',1.20,-.60,-.80,mk(R_HIT,{quad:.30,tor:-.50,lado:.10,cab:[.62,.15,.25],me:[-.80,.02,-.10],md:[.82,.04,-.05],pe:[-.40,.10,1.16],pd:[.42,.12,1.12],je:[0,1,.1],jd:[0,1,.1]}),[TR(0,y,0)]);const ro=Math.max(0,t-.10),rr=so(ro/1.15);no([TR(1.35-1.42*rr,.285+Math.abs(Math.cos(ro*9))*.40*Math.max(0,1-ro*2.6),.95),RY(.5),RZ(rr*5.0),RX(1.57)],coroa)")
t("d:1.30,cam:t=>({e:[-.7+.18*t,.80,4.1-.14*t],c:[.18,1.36,0],fov:.76})", "d:2.10,cam:t=>({e:[-.5+.14*t,.72,5.7-.16*t],c:[.22,1.24,0],fov:.76})"); t("sombraP(395,668,170);sombraP(880,612,150)","sombraP(486,580,130);sombraP(790,544,140)"); t("aguas(880,585,","aguas(805,528,"); t("anel(880,612","anel(805,542"); t("const X=655,Y=218","const X=655,Y=290"); t("raiosF(660,235","raiosF(660,292"); t("fundo(1300,620,1.35,5,-.03)","fundo(1300,640,1.12,4,-.03)")
C = C.replace("(PL.indexOf(p)===5&&t<.30)", "(PL.indexOf(p)===5&&t<.30)")
ler = lambda u, m="RGB": np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert(m)).astype(np.float32) / 255
FOG = nevoa(H, W * 2, 77, (170, 70, 30)) ** 1.6; Y, X = np.mgrid[0:H, 0:W]; VIN = (1 - .58 * np.clip(((X - W / 2) / (W * .62)) ** 2 + ((Y - H / 2) / (H * .66)) ** 2, 0, 1) ** 1.2)[..., None]
bl = lambda im, r: np.asarray(Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
with sync_playwright() as pw:
    b = pw.chromium.launch(args=ARGS); G = {}
    for modo in "pbn":
        esc = {"modo": modo, "bg": 1 if modo == "b" else 0, "TOON_OF": TOON, "MODO": {}.fromkeys("pbn"), "Path": Path, "os": os}
        exec(TROCA.replace("rota.fulfill(", "n = n if modo != 'n' else n.replace('e*.88);\\n o=vec4(c,1.);}', 'e*.88);\\n o=vec4(g0.xyz,1.);}')\n    rota.fulfill("), esc)
        g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)))
        for f in ("motor", "direcao", "_tiao"): g.route(f"**/{f}.js*", esc["troca"])
        g.goto(f"file://{R}/oficina3d/index.html?cena=_tiao&w={W}&h={H}&ss=1.6"); g.wait_for_timeout(500)
        for x in ("garoto.js", "elenco_longo.js", "rodo/elenco_rodo.js", "rodo/elenco_rodo_dia.js"): g.add_script_tag(path=str(V4 / x))
        g.evaluate("()=>document.fonts.load('100px AB','RISCO')"); g.add_script_tag(content="globalThis.NOIR=(()=>{" + J + ";return Object.assign(EST,{k})})();"); g.add_script_tag(content=C); assert not er, er; G[modo] = g
    tot = g.evaluate("TOTAL"); NQ = round(tot * FPS); print("total", tot, "quadros", NQ, flush=True)
    for n in range(ini, min(fim, NQ), passo):
        T = n / FPS; q = {m: ler(G[m].evaluate("T=>modelo(T)", T)) for m in "pbn"}; pl, tl = G["p"].evaluate("T=>info(T)", T)
        a = np.clip(1 - (q["b"] - q["p"]).max(2), 0, 1); rgb = np.clip(np.where(a[..., None] > .01, q["p"] / np.maximum(a[..., None], .01), 0), 0, 1); N = q["n"] * 2 - 1; N = N / np.maximum(np.linalg.norm(N, axis=2, keepdims=True), .01)
        o = luz(rgb, a, N); l = o.mean(2, keepdims=True); o = (l + (o - l) * .80) * 1.04
        if pl == 5 and tl < .06: o = o * 0 + .03
        A = Image.fromarray((a * 255).astype(np.uint8)); M = np.asarray(A.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(.9))).astype(np.float32) / 255; M = np.maximum(np.clip((M - .35) * 2.4, 0, 1), a)[..., None]; a = a[..., None]
        B = ler(G["p"].evaluate("T=>fundo2d(T)", T)); liso = pl in (4, 6) or (pl == 5 and tl < .30); s = int(n * 2.2) % W
        if not liso: k = (FOG[:, s:s + W] * np.clip((Y - 190) / 330, 0, 1) * .62)[..., None]; B = B * (1 - k) + np.array([.22, .30, .34]) * k
        I = B * (1 - M) + np.array([.015, .02, .03]) * (M - a) + o * a
        if not liso:  # cone da lâmpada + neblina baixa na frente
            c = np.clip(1 - np.abs(X - 640) / (60 + (Y + 40) * .62), 0, 1) ** 1.4 * np.clip(1 - Y / 900, 0, 1) * (.24 if pl in (2, 7, 5) else .12); I = 1 - (1 - I) * (1 - c[..., None] * np.array([1, .84, .60]))
            s2 = int(n * 4.1 + 500) % W; k = (FOG[:, s2:s2 + W] * np.clip((Y - 470) / 200, 0, 1) * .50)[..., None]; I = I * (1 - k) + np.array([.27, .35, .39]) * k
        F = ler(G["p"].evaluate("T=>frente2d(T)", T), "RGBA"); f = F[..., 3:]; I = I * (1 - f) + F[..., :3] * f
        I = 1 - (1 - I) * (1 - np.clip(bl(I, 17) - .34, 0, 1) * .55); I = I * (VIN if not (pl == 5 and tl < .06) else 1); l = I.mean(2, keepdims=True); I = I + np.array([-.012, .004, .016]) * (1 - l) + np.array([.022, .008, -.016]) * l
        im = Image.fromarray((np.clip(I, 0, 1) * 255).astype(np.uint8)); tr = 0
        if pl == 5: tr = 22 * max(0, 1 - tl / .55)
        if pl == 7 and tl > .2: tr = 13 * max(0, 1 - (tl - .2) / .35)
        r = np.random.default_rng(n)
        if tr: z = 1 + tr / 500; dx, dy = r.uniform(-1, 1, 2) * tr; mx, my = (W - W / z) / 2, (H - H / z) / 2; im = im.transform((W, H), Image.AFFINE, (1 / z, 0, mx + np.clip(dx, -mx, mx), 0, 1 / z, my + np.clip(dy, -my, my)), Image.BICUBIC)
        I = np.asarray(im).astype(np.float32) / 255 + r.normal(0, .014, (H, W, 1)); I[:BAR] = 0; I[-BAR:] = 0; Image.fromarray((np.clip(I, 0, 1) * 255).astype(np.uint8)).save(D / f"{n:04d}.png")
    b.close()
