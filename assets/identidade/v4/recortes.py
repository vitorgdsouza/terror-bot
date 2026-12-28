"""Recortes transparentes dos personagens (3D da oficina, blocos das batalhas e 2D da novela). python3 recortes.py pasta
Cada 3D é filmado duas vezes, com fundo preto e branco: a diferença dá a transparência exata."""
import base64, io, sys
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[3]; D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True); SO = sys.argv[2:]
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"]
OF = {  # exploradora
 "expl_rosto": ("no([RY(.20),RX(-.02)],()=>exploradora(1,{ex:'feliz',me:[-.55,.95,.45],md:[.62,.30,.35],boca:.9,cab:[-.06,.05,.05]}))", [0, 1.72, 4.6], [0, 1.66, 0], .40),
 "expl_corpo": ("no([RY(.35)],()=>exploradora(1,{ex:'feliz',me:[-.62,1.15,.15],md:[.55,.62,.45],mao:()=>no([TR(0,.12,0)],()=>casquinha(1.25,.0)),boca:.9,cab:[-.04,.1,-.06]}))", [0, 1.35, 7.0], [0, 1.22, 0], .42),
 "camela": ("no([RY(.75)],()=>camela(1.3,{mastiga:1}))", [0, 2.2, 13], [0, 1.75, 0], .36),
}
BA = {  # bicho: (nome, visual, ação, giro, câmera e, c, fov, opções)
 "zeca": ("pinguim", dict(chapeu="boia", capa=1), "bate_asa", .25, [0, 1.7, 7.5], [0, 1.25, 0], 24, {}),
 "jurema": ("galinha", dict(chapeu="panela"), "brava", -.3, [0, 1.5, 7.5], [0, 1.2, 0], 24, {}),
 "preguica": ("preguica", {}, "parado", -.25, [0, 1.6, 8.5], [0, 1.25, 0], 26, {}),
 "leao": ("leao", {}, "brava", .45, [0, 2.0, 10], [0, 1.35, .3], 24, {}),
 "trex": ("trex", {}, "grita", .55, [0, 4.6, 24], [0, 3.6, .8], 22, {}),
}
N2 = {  # novela
 "binho": "boneco('binho',{x:0,y:0,chao:0,vx:.35,br:[-1.2,-2.5,1.1,2.4],ml:'aberta',mr:'aberta',F:{hum:'susto',ox:.6},frente:typeof cracha!=='undefined'?cracha:undefined},1)",
 "pudim": "boneco('pudim',{x:0,y:0,chao:0,vx:-.1,br:[-.5,1.2,.8,2.45],ml:'punho',mr:'punho',obj:{r:coxinha},F:{hum:'feliz'}},1)",
 "zero": "boneco('zero',{x:0,y:0,chao:0,vx:-.45,ml:'bolso',mr:'bolso',F:{hum:'serio',ox:-.7}},1)",
 "re": "boneco('re',{x:0,y:0,chao:0,vx:.3,br:[-.45,1.1,1.0,2.0],ml:'punho',mr:'aponta',F:{hum:'serio',ox:.6}},1)",
}
def corta(im): b = im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox(); return im.crop(b)
def alfa(p, b):
    p, b = (np.asarray(x.convert("RGB")).astype(np.float32) for x in (p, b)); a = np.clip(1 - (b - p).max(2) / 255, 0, 1); c = np.where(a[..., None] > .003, p / np.maximum(a[..., None], .003), 0)
    return corta(Image.fromarray(np.dstack([np.clip(c, 0, 255), a * 255]).astype(np.uint8), "RGBA"))
img = lambda u: Image.open(io.BytesIO(base64.b64decode(u.split(",")[1])))
with sync_playwright() as pw:
    b = pw.chromium.launch(args=ARGS); par = {}
    for bg in (0, 1):
        g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)))
        def troca(rota):
            t = Path(rota.request.url.split("?")[0].replace("file://", "")).read_text(); n = t.replace("if(dz>=1.){float k=", f"if(dz>=1.)c=vec3({bg}.);else if(dz>2.){{float k=").replace("vec3 c=mix(b,a,k);float s=max(dot(d,sol),0.);", f"o=vec4({bg}.,{bg}.,{bg}.,1.);return;vec3 c=mix(b,a,k);float s=max(dot(d,sol),0.);").replace("lote(P1,CEN.m,[[0,0,0,0,1,0,0,0]],IDM,0)", "0"); rota.fulfill(body=n, content_type="text/javascript")
        g.route("**/motor.js*", troca); g.route("**/direcao.js*", troca)
        g.goto(f"file://{R}/oficina3d/index.html?cena=_ficha&w=1500&h=1500&ss=2"); g.wait_for_timeout(500); assert not er, er
        for k, (cod, e, c, f) in OF.items():
            if SO and k not in SO: continue
            par.setdefault(k, []).append(img(g.evaluate("([cod,e,c,f])=>{g.clearRect(0,0,W,H);(0,eval)(cod);pintar({cam:{e,c,fov:f},noite:0,T:1});return saida.toDataURL('image/png')}", [cod, e, c, f])))
        g.goto(f"file://{R}/batalha3d/index.html?w=1500&h=1500"); g.wait_for_timeout(500); assert not er, er
        g.evaluate("()=>{R={heroi:{bicho:'x'}};CEN=montarCenario('fazenda')}")
        for k, (n, v, a, ry, e, c, f, o) in BA.items():
            if SO and k not in SO: continue
            par.setdefault(k, []).append(img(g.evaluate("([n,v,a,ry,e,c,f,o])=>{const m=malha(n,v);HER=m;mundo(1,{e,c,fov:f,nev:[900,1900],raio:9},[{m,lista:[[0,0,0,ry,1,0,0,0]],pm:pose(m,a,1.02,o),vel:0}]);const k=document.createElement('canvas');k.width=W;k.height=H;const q=k.getContext('2d');q.drawImage(tela,0,0);return k.toDataURL('image/png')}", [n, v, a, ry, e, c, f, o])))
        g.close()
    for k, (p, q) in par.items(): i = alfa(p, q); i.save(D / f"{k}.png"); print(k, i.size)
    g = b.new_page(); g.goto(f"file://{R}/novela/filme_ep2.html"); g.wait_for_timeout(500)
    for k, cod in N2.items():
        if SO and k not in SO: continue
        i = corta(img(g.evaluate("cod=>{const k=document.createElement('canvas');k.width=1400;k.height=1900;g=k.getContext('2d');g.translate(700,1700);g.scale(2.2,2.2);tempo(1,'r');eval(cod);return k.toDataURL('image/png')}", cod))); i.save(D / f"{k}.png"); print(k, i.size)
    b.close()
