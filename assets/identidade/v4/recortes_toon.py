"""Personagens dos 3 estilos com o MESMO acabamento de desenho: sombra em 2 tons, brilho duro e traço grosso.
python3 recortes_toon.py pasta [nomes...]"""
import base64, io, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[3]; D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True); SO = sys.argv[2:]
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"]
N = 1800; LN = np.array([27, 16, 38], np.float32)
OF = {
 "heroina": ("no([RY(.10),RZ(-.10),RX(.10)],()=>exploradora(1,{ex:'feliz',tor:.16,quad:.95,me:[-.58,.72,.10],md:[.46,.34,.62],pe:[-.34,.52,.42],pd:[.42,.42,-.5],mao:()=>no([TR(.03,.10,.06),RX(.18),RZ(-.10)],()=>casquinha(1.15,.0)),boca:1,cab:[-.10,.10,.10]}))", [.25, .95, 2.75], [.06, 1.42, 0], 1.02),
 "tiao": ("for(const o of _tiaoL(1,{ex:'sorriso',faixa:1,sob:.6,me:[-.62,.95,.2],md:[.62,.75,.35],pe:[-.42,.30,.35],pd:[.42,.30,.35],quad:.5,cab:[-.08,.12,.08]}))L_.push({geo:GE[o.tipo],m:o.m,c:hx(o.c),id:idc(o.id||o.c),modo:o.tipo==='cil'?1:o.tipo==='cx'?2:0,par:o.par||[1,0,1,0],mat:o.luz?5:0,br:o.br,corte:1e3,ss:o.ss})", [0, .9, 4.4], [0, .9, 0], .56),
 "camela": ("no([RY(.62)],()=>camela(1.3,{anda:1,mastiga:1}))", [0, 1.3, 7.5], [.1, 1.85, 0], .62),
}
BA = {
 "zeca": ("pinguim", dict(chapeu="boia"), "bate_asa", .30, [.3, .7, 4.6], [0, 1.25, 0], 40, dict(boca=.5)),
 "jurema": ("galinha", dict(chapeu="panela"), "grita", .55, [0, .8, 4.6], [.1, 1.25, 0], 38, {}),
 "preguica": ("preguica", {}, "parado", .35, [0, 1.0, 5.6], [0, 1.3, 0], 38, {}),
 "leao": ("leao", {}, "grita", .55, [0, 1.0, 6.2], [.2, 1.45, .3], 40, {}),
 "urso": ("urso", {}, "grita", .55, [0, 1.0, 6.6], [.2, 1.5, .3], 40, {}),
 "touro": ("touro", {}, "brava", .6, [0, 1.0, 6.6], [.2, 1.5, .3], 40, {}),
 "trex": ("trex", {}, "grita", .55, [0, 1.6, 13], [.3, 3.9, 1.0], 42, {}),
}
corre = "{pe:[%s],br:[%s]}"
N2 = {
 "binho": "boneco('binho',{x:0,y:0,chao:0,vx:-.45,inc:-.16,pe:[-1.15,-.35,.75,1.75],br:[-2.2,-2.75,1.9,2.6],ml:'aberta',mr:'aberta',F:{hum:'grito',ox:-.3},cab:-.06,frente:cracha},1)",
 "pudim": "boneco('pudim',{x:0,y:0,chao:0,vx:-.35,inc:-.08,pe:[-.7,-.1,.55,1.2],br:[-.9,-2.5,.8,2.3],ml:'punho',mr:'punho',obj:{l:coxinha,r:coxinha},F:{hum:'rindo'}},1)",
 "zero": "boneco('zero',{x:0,y:0,chao:0,vx:-.4,ml:'bolso',mr:'bolso',F:{hum:'serio',ox:-.7}},1)",
 "re": "boneco('re',{x:0,y:0,chao:0,vx:-.5,inc:-.08,br:[-1.5,-1.62,.75,-1.2],ml:'aponta',mr:'punho',F:{hum:'bravo',ox:-.8}},1)",
 "gi": "boneco('gi',{x:0,y:0,chao:0,vx:-.3,br:[-.5,.6,.95,2.5],ml:'punho',mr:'punho',obj:{r:celular},F:{hum:'feliz',ox:.3},cab:.08},1)",
 "teo": "boneco('teo',{x:0,y:0,chao:0,vx:-.3,br:[-2.3,-2.8,.6,-1.0],ml:'aberta',mr:'punho',F:{hum:'rindo'},cab:-.1},1)",
 "lua": "boneco('lua',{x:0,y:0,chao:0,vx:-.35,br:[-.3,.5,.45,-1.3],ml:'punho',mr:'punho',obj:{r:caderno},F:{hum:'medo',ox:-.5}},1)",
}
img = lambda u: Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGB")
arr = lambda i: np.asarray(i).astype(np.float32)
def viz(a, r=1):  # maior diferença com os vizinhos a r pixels
    m = np.zeros(a.shape[:2], np.float32)
    for dx, dy in ((r, 0), (0, r)):
        d = np.abs(np.roll(a, (dy, dx), (0, 1)) - np.roll(a, (-dy, -dx), (0, 1))); m = np.maximum(m, d.max(2) if d.ndim == 3 else d)
    return m
def acaba(rgb, a, nome, borda=9):
    A = Image.fromarray((a * 255).astype(np.uint8)); G = np.asarray(A.filter(ImageFilter.MaxFilter(borda * 2 + 1)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32) / 255
    G = np.clip((G - .35) * 2.6, 0, 1); G = np.maximum(G, a)[..., None]; a = a[..., None]
    c = (rgb * a + LN * (G - a)) / np.maximum(G, .003); im = Image.fromarray(np.dstack([np.clip(c, 0, 255), G * 255]).astype(np.uint8), "RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()); im.save(D / f"{nome}.png"); print(nome, im.size)
def alfa(p, b): a = np.clip(1 - (b - p).max(2) / 255, 0, 1); return np.clip(np.where(a[..., None] > .003, p / np.maximum(a[..., None], .003), 0), 0, 255), a
TOON_OF = "float kk=smoothstep(.10,.16,d)*smoothstep(.35,.5,l);vec3 c=b*mix(vec3(.72,.58,.74),vec3(1.12,1.08,1.02),kk);c+=b*.0*lamp.w;"
MODO = {"p": None, "b": None, "n": "o=vec4(N*.5+.5,1.);", "d": "float q=length(wp-olho)*8.;o=vec4(fract(q),floor(q)/255.,0.,1.);", "a": "o=vec4(pow(clamp(vc.rgb,0.,1.),vec3(1./2.2)),1.);"}
with sync_playwright() as pw:
    b = pw.chromium.launch(args=ARGS); par = {}
    for modo in MODO:
        bg = 1 if modo == "b" else 0; g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)))
        def troca(rota):
            n = Path(rota.request.url.split("?")[0].replace("file://", "")).read_text()
            i = n.find("float df=smoothstep(-.7,.8,d);")
            if i > 0: j = n.index("float rim=", i); n = n[:i] + TOON_OF + n[j:]
            n = n.replace("if(mat==0)c+=mix(vec3(.16,.13,.10),vec3(.10,.14,.26),noite)*rim;", "c+=b*.35*smoothstep(.30,.36,rim)*kk;").replace("b*=.93+.14*pin;", "").replace("1.25*RW/1080", "2.3*RW/1080")
            n = n.replace("brilho*pow(max(dot(N,normalize(sol+V)),0.),40.)*vec3(1.)*mix(.4,1.,l)", "1.4*brilho*smoothstep(.55,.65,pow(max(dot(N,normalize(sol+V)),0.),40.))*vec3(1.)")
            n = n.replace("if(dz>=1.){float k=", f"if(dz>=1.)c=vec3({bg}.);else if(dz>2.){{float k=").replace("vec3 c=mix(b,a,k);float s=max(dot(d,sol),0.);", f"o=vec4({bg}.,{bg}.,{bg}.,1.);return;vec3 c=mix(b,a,k);float s=max(dot(d,sol),0.);").replace("lote(P1,CEN.m,[[0,0,0,0,1,0,0,0]],IDM,0)", "0")
            n = n.replace("mixv([-.45,.80,.62],", "mixv([-.42,.42,1.0],")
            fim = MODO[modo] or "vec3 bb=pow(clamp(vc.rgb,0.,1.),vec3(1./2.2));float kk=smoothstep(.10,.13,d)*smoothstep(.4,.6,l);float topo=smoothstep(.8,.9,N.y);c=bb*mix(vec3(.62,.54,.80),vec3(1.06,1.04,1.0)+.14*topo,kk)+.02;o=vec4(clamp(c,0.,1.),1.);"
            n = n.replace("c=c*(1.+c*.12)/(1.+c*.35)*1.22;o=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}`;\nconst VC", fim + "}`;\nconst VC")
            n = n.replace("function quadroTiao(", "globalThis._tiaoL=(t,o)=>{L=[];P=[TR(0,0,0)];tiao(t,o);return L};function quadroTiao(")
            rota.fulfill(body=n, content_type="text/javascript")
        for f in ("motor", "direcao", "_tiao"): g.route(f"**/{f}.js*", troca)
        if modo in "pb" and any(not SO or k in SO for k in OF):
            g.goto(f"file://{R}/oficina3d/index.html?cena=_tiao&w={N}&h={N}&ss=2"); g.wait_for_timeout(500); assert not er, er
            for k, (cod, e, c, f) in OF.items():
                if SO and k not in SO: continue
                par.setdefault(k, {})[modo] = arr(img(g.evaluate("([cod,e,c,f])=>{g.clearRect(0,0,W,H);(0,eval)(cod);pintar({cam:{e,c,fov:f},noite:0,T:1});return saida.toDataURL('image/png')}", [cod, e, c, f])))
        if any(not SO or k in SO for k in BA):
            g.goto(f"file://{R}/batalha3d/index.html?w={N}&h={N}"); g.wait_for_timeout(500); assert not er, er
            g.evaluate("()=>{R={heroi:{bicho:'x'}};CEN=montarCenario('fazenda')}")
            for k, (n, v, a, ry, e, c, f, o) in BA.items():
                if SO and k not in SO: continue
                par.setdefault(k, {})[modo] = arr(img(g.evaluate("([n,v,a,ry,e,c,f,o])=>{const m=malha(n,v);HER=m;mundo(1.02,{e,c,fov:f,nev:[900,1900],raio:9,sol:[-.55,.75,.75]},[{m,lista:[[0,0,0,ry,1,0,0,0]],pm:pose(m,a,1.02,o),vel:0}]);const k=document.createElement('canvas');k.width=W;k.height=H;k.getContext('2d').drawImage(tela,0,0);return k.toDataURL('image/png')}", [n, v, a, ry, e, c, f, o])))
        g.close()
    for k, q in par.items():
        rgb, a = alfa(q["p"], q["b"])
        if "d" in q:
            z = np.floor(q["d"][..., 1] + .5) / 8 + q["d"][..., 0] / 255 / 8; lin = np.zeros_like(z)
            for r in (2, 3): lin = np.maximum(lin, np.clip((viz(z, r) - .30) * 8, 0, 1))
            lin = np.maximum(lin, np.clip((viz(q["a"], 2) - 38) / 14, 0, 1)); lin = np.maximum(lin, .55 * np.clip((viz(q["n"], 1) - 110) / 30, 0, 1))
            lin = np.asarray(Image.fromarray((lin * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)[..., None] / 255; rgb = rgb * (1 - lin) + LN * lin
        acaba(rgb, a, k)
    if any(not SO or k in SO for k in N2):
        g = b.new_page(); g.goto(f"file://{R}/novela/filme_ep2.html"); g.wait_for_timeout(500)
        for k, cod in N2.items():
            if SO and k not in SO: continue
            i = Image.open(io.BytesIO(base64.b64decode(g.evaluate("cod=>{const k=document.createElement('canvas');k.width=1800;k.height=2000;g=k.getContext('2d');g.translate(900,1700);g.scale(2.2,2.2);tempo(1,'r');for(let i=0;i<30;i++)eval(cod);g.save();g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1800,2000);g.restore();eval(cod);return k.toDataURL('image/png')}", cod).split(",")[1])))
            x = np.asarray(i).astype(np.float32); acaba(x[..., :3], x[..., 3] / 255, k, 5)
    b.close()
