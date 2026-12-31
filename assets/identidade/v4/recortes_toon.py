"""Personagens dos 3 estilos com o MESMO acabamento de desenho: sombra em 2 tons, brilho duro e traço grosso.
python3 recortes_toon.py pasta [nomes...]"""
import base64, io, os, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[3]; D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True); SO = sys.argv[2:]
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"]
N = 1800; LN = np.array([27, 16, 38], np.float32)
TI = "for(const o of _tiaoL(1,%s))L_.push({geo:GE[o.tipo],m:o.m,c:hx(o.c),id:idc(o.id||o.c),modo:o.tipo==='cil'?1:o.tipo==='cx'?2:0,par:o.par||[1,0,1,0],mat:o.luz?5:0,br:o.br,corte:1e3,ss:o.ss})"
OF = {
 "heroina": ("no([RY(.10),RZ(-.10),RX(.10)],()=>exploradora(1,{ex:'feliz',tor:.16,quad:.95,me:[-.58,.72,.10],md:[.46,.34,.62],pe:[-.34,.52,.42],pd:[.42,.42,-.5],mao:()=>no([TR(.03,.10,.06),RX(.18),RZ(-.10)],()=>casquinha(1.15,.0)),boca:1,cab:[-.10,.10,.10]}))", [.25, .95, 2.75], [.06, 1.42, 0], 1.02),
 "heroina_senta": ("no([RY(.62)],()=>exploradora(1,{ex:'feliz',tor:-.14,lado:.04,quad:.30,me:[-.50,-.06,-.36],md:[.40,.42,.52],pe:[-.24,.16,.74],pd:[.16,.34,.60],mao:()=>no([TR(.02,.10,.05),RX(.12),RZ(-.22)],()=>casquinha(1.2,.0)),boca:1,cab:[.02,-.42,-.16],ox:.5}))", [.1, 1.0, 3.6], [.12, .82, 0], .76),
 "heroina_susto": ("no([RY(.10),RZ(.06)],()=>exploradora(1,{ex:'assustado',tor:.05,quad:.75,me:[-.50,.98,.22],md:[.40,.36,.62],mao:()=>no([TR(.03,.09,.06),RX(.15),RZ(-.12)],()=>casquinha(1.35,1)),boca:1,cab:[-.06,.12,.07],ox:.9,oy:-.5}))", [.22, 1.35, 2.75], [.10, 1.40, 0], .92),
 "camela_gula": ("no([RY(-.62)],()=>camela(1.3,{mastiga:.6,cabY:-.05}))", [-.6, 2.7, 6.2], [-.75, 2.35, 0], .50),
 "heroina_frio": ("no([RY(.16),RZ(.03)],()=>{EXPR.frio=['aberto','triste',EXPR.esforco[2]];exploradora(1,{ex:'frio',tor:.04,quad:.80,me:[.20,.50,.36],md:[-.18,.40,.40],boca:1,cab:[.0,.10,.06],ox:.8,oy:-.2})})", [.1, 1.5, 3.0], [.05, 1.42, 0], .82),
 "pinguim_pedra": ("no([RY(-.95)],()=>pinguim(1,{asa:0,cabY:.30,cabX:-.06,olha:[1,.4],bico:()=>esf(0,-.03,.05,.10,.085,.10,'#8b8f9a',{id:'pdr'})}))", [0, .62, 2.6], [0, .56, 0], .62),
 "garoto_deita": ("no([TR(0,1.0,0),RZ(1.22),TR(0,-1.0,0)],()=>garoto(1,{ex:'folgado',meio:1,quad:.62,voa:.25,me:[-.40,.98,.24],md:[.36,.16,.30],pulso:0,pe:[-.02,.06,.10],pd:[.20,.20,.34],cab:[.02,.10,-.92],ox:.9,oy:-.7}))", [.1, 1.0, 3.7], [.0, 1.0, 0], .84),
 "valentao_soco": ("no([RY(-.42),RZ(.05)],()=>valentao(1,{ex:'berro',verm:1,quad:1.02,tor:.02,lado:.10,gira:.12,me:[-.78,1.40,.50],grande:-1,md:[.98,.42,-.05],pe:[-.34,.22,.46],pd:[.36,.30,-.40],cab:[-.22,-.10,.08],ox:-.8,oy:.7}))", [-.1, 1.05, 4.3], [-.05, 1.50, 0], 1.06),
 "valentao_espera": ("no([RY(-.30)],()=>valentao(1,{ex:'maldoso',quad:.95,tor:-.04,lado:.04,me:[-.40,.60,.84],grande:-1,md:[.22,.50,.80],cab:[-.20,-.12,.12],ox:-.9,oy:.9}))", [-.05, 1.75, 3.6], [-.05, 1.78, 0], .80),
 "cacula_festa": ("no([RY(.30)],()=>cacula(1,{quad:.52,me:[-.56,.66,.30],md:[.56,.68,.30],pe:[-.20,.20,.16],pd:[.20,.30,-.02],cab:[-.18,.12,.10],lado:.05}))", [0, .9, 3.4], [0, .98, 0], .66),
 "cacula_voa": ("no([TR(0,.9,0),RZ(.42),RX(.18),TR(0,-.9,0),RY(-.38)],()=>cacula(1,{susto:1,quad:.52,me:[-.52,.02,.44],md:[.60,.72,.16],pe:[-.34,.16,.26],pd:[.30,.34,-.10],cab:[.10,-.06,.06],lado:.05,ox:-.75,oy:-.75}))", [-.1, .75, 3.1], [0, .96, 0], .78),
 "garoto_alcanca": ("no([RY(.40),RZ(-.16),RX(-.12)],()=>garoto(1,{ex:'pavor',quad:.62,me:[-.62,.40,-.10],md:[.74,1.20,.22],pe:[-.34,.10,-.05],pd:[.34,.30,-.30],cab:[-.26,.10,.06],ox:.7,oy:1,voa:.4,lado:-.06}))", [.05, 1.75, 3.0], [.05, 1.18, 0], .98),
 "garoto_ficha": ("no([RY(.0)],()=>garoto(1,{ex:'feliz',voa:0,me:[-.40,.02,.10],md:[.40,.02,.10]}))", [0, 1.2, 4.4], [0, 1.0, 0], .60),
 "garoto_ponta": ("no([RY(.12),RZ(.06)],()=>garoto(1,{ex:'pavor',quad:.62,me:[-.44,.70,.60],md:[.72,.92,.05],pe:[-.42,.30,.30],pd:[.46,.36,-.20],cab:[.02,-.06,.10],ox:.2,oy:.9,lado:.05}))", [.05, 1.13, 2.85], [.02, 1.10, 0], 1.10),
 "garoto_topo": ("no([RY(.05),RX(-.10)],()=>garoto(1,{ex:'pavor',quad:.62,me:[-.60,.95,.42],md:[.60,.62,.62],pe:[-.40,.10,.10],pd:[.36,.26,.30],cab:[-.30,.05,-.06],oy:-.1,voa:.8,pulso:1}))", [.10, 3.05, 1.75], [0, 1.18, .10], 1.22),
 "expl_puxa": ("no([RY(.42),RZ(-.10)],()=>{EXPR.berro=['aberto','triste','grito'];exploradoraLongo(1,{ex:'berro',tor:.04,quad:.80,me:[.10,.70,.62],md:[.74,.86,.30],pe:[-.26,.10,.30],pd:[.26,.38,-.36],boca:1,cab:[-.14,.20,.02],ox:.8,oy:.7})})", [0, 1.25, 4.4], [.1, 1.18, 0], .62),
 "tiao_prefeito": (TI % "{ex:'sorriso',faixa:1,sob:.5,umaSob:1,aponta:1,me:[-.62,1.12,.18],md:[.42,.42,.80],pe:[-.24,.07,.1],pd:[.24,.07,.1],quad:.58,lado:-.05,cab:[-.06,.10,.10]}", [.15, 1.05, 3.1], [0, 1.12, 0], .74),
 "tiao_galho": (TI % "{ex:'malicia',faixa:1,sob:.3,umaSob:1,me:[-.40,1.02,-.12],md:[.50,.42,.42],pe:[-.36,.34,.56],pd:[.34,.06,.56],quad:.5,tor:-.22,lado:.22,cab:[.10,.15,-.22]}", [0, .8, 4.6], [0, .72, 0], .56),
 "camela": ("no([RY(.75)],()=>camela(1.3,{mastiga:1,cabY:-.35}))", [0, 1.7, 7.5], [.1, 1.85, 0], .62),
}
exec((Path(__file__).with_name("rodo") / "poses.py").read_text())  # elenco do longo "Rodo"
PI = 3.14159
# bicho: (nome, visual, giro, câmera e, c, fov, rot, des, esc, giro do corpo inteiro [rx,rz,y do centro], peças extras)
LID = lambda k: {11: [1, k, 1]}
BA = {
 "jurema_canta": ("galinha", dict(chapeu="panela"), .95, [0, .9, 4.9], [0, 1.25, 0], 44, {5: [-.32, -.1, .06], 6: [.70, 0, 0], 8: [0, 0, -1.45], 9: [0, 0, 1.35], 1: [.9, 0, -.35], 2: [-.6, 0, .35], 12: [0, 0, 0]}, {}, {}, [0, .20, 1], ""),
 "zeca_joga": ("pinguim", dict(), .42, [0, 1.0, 5.0], [0, 1.35, 0], 44, {5: [-.06, .05, .10], 6: [.5, 0, 0], 8: [0, 0, -2.45], 9: [0, 0, 2.3], 1: [0, 0, -.25], 2: [-.7, 0, .25]}, {}, {}, [-.08, .08, 1], ""),
 "pato_heroi": ("pato", dict(chapeu="capa"), .30, [0, 1.75, 4.4], [0, 1.20, 0], 44, {5: [.02, -.22, .05], 6: [.30, 0, 0], 8: [0, 0, -1.15], 9: [0, 0, 1.15], 1: [0, 0, -.18], 2: [0, 0, .18], 12: [0, 0, 0]}, {}, {11: [1, 1.5, 1]}, [0, 0, 1], ""),
 "touro_e": ("touro", {}, .42, [0, 1.0, 6.2], [.2, 1.35, .3], 40, {5: [.18, 0, .05], 6: [.25, 0, 0], 1: [-.5, 0, 0], 4: [-.4, 0, 0]}, {}, {11: [1, 2.6, 1]}, [0, 0, 1], ""),
 "touro_f": ("touro", {}, .0, [0, 1.1, 6.2], [0, 1.45, .3], 40, {5: [.10, 0, -.06], 6: [.35, 0, 0], 2: [-.5, 0, 0], 3: [-.4, 0, 0]}, {}, {11: [1, 2.6, 1]}, [0, 0, 1], ""),
 "boia": ("ovo", {}, .3, [0, 2.2, 3.6], [0, .4, 0], 34, {}, {}, {}, [.5, .35, 0], "ANEL"),
 "leao_deita": ("leao", {}, .62, [0, 1.6, 6.2], [.2, .75, .2], 38, {1: [-1.45, .35, 0], 2: [-1.45, -.35, 0], 3: [-1.35, .5, 0], 4: [-1.35, -.5, 0], 5: [-.05, -.35, .16], 6: [.12, 0, 0]}, {0: [0, -.82, 0], 1: [0, -.80, .1], 2: [0, -.80, .1], 3: [-.2, -.80, 0], 4: [.2, -.80, 0]}, {}, [0, 0, 0], "OCULOS"),
 "preguica_pendura": ("preguica", {}, .25, [0, 1.6, 6.2], [0, 1.3, 0], 42, {8: [2.9, 0, -.25], 9: [2.7, 0, .35], 5: [-.1, .1, .12], 1: [-1.2, 0, 0], 2: [-1.2, 0, 0]}, {}, {}, [0, PI, 1.35], ""),
 "trex_deita": ("trex", {}, .95, [0, 2.6, 14], [.0, 2.0, .6], 44, {5: [.10, -.25, .06], 6: [.10, 0, 0], 1: [-1.35, .3, 0], 2: [-1.35, -.3, 0], 7: [.1, .3, 0], 12: [0, 0, 0]}, {0: [0, -2.15, 0], 1: [-.35, -1.9, .2], 2: [.35, -1.9, .2], 12: [0, .16, 0]}, {}, [0, 0, 0], ""),
}
N2 = {
 "zero_senta": "boneco('zero',{x:0,y:0,chao:0,vx:.28,inc:-.10,pe:[1.62,.10,2.0,.30],br:[.35,1.45,.55,1.75],ml:'punho',mr:'punho',obj:{r:caderno},F:{hum:'serio',ox:.7,oy:.5},cab:.10},1)",
 "binho_balanco": "boneco('binho',{x:0,y:0,chao:0,vx:.25,inc:-.12,pe:[1.25,.75,1.42,1.05],br:[-2.45,-3.05,2.30,2.95],ml:'punho',mr:'punho',F:{hum:'rindo'},cab:-.10,frente:cracha},1)",
 "pudim_senta": "boneco('pudim',{x:0,y:0,chao:0,vx:-.1,pe:[-1.45,-1.35,1.45,1.35],br:[-.55,1.3,.8,2.5],ml:'punho',mr:'punho',obj:{r:coxinha},F:{hum:'rindo'}},1)",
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
if os.environ.get("BRILHO"):  # acabamento das thumbs do longo: degradê, reflexo e luz de contorno (mais "pintado")
    TOON_OF = "float kk=smoothstep(.02,.30,d)*smoothstep(.35,.5,l);vec3 c=b*mix(vec3(.66,.50,.74),vec3(1.10,1.07,1.0),kk)*mix(.90,1.10,smoothstep(-.6,.9,N.y));c+=b*.0*lamp.w;"
MODO = {"p": None, "b": None, "n": "o=vec4(N*.5+.5,1.);", "d": "float q=length(wp-olho)*8.;o=vec4(fract(q),floor(q)/255.,0.,1.);", "a": "o=vec4(pow(clamp(vc.rgb,0.,1.),vec3(1./2.2)),1.);"}
with sync_playwright() as pw:
    b = pw.chromium.launch(args=ARGS); par = {}
    for modo in MODO:
        bg = 1 if modo == "b" else 0; g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)))
        def troca(rota):
            n = Path(rota.request.url.split("?")[0].replace("file://", "")).read_text()
            i = n.find("float df=smoothstep(-.7,.8,d);")
            if i > 0: j = n.index("float rim=", i); n = n[:i] + TOON_OF + n[j:]
            n = n.replace("if(mat==0)c+=mix(vec3(.16,.13,.10),vec3(.10,.14,.26),noite)*rim;", "" + ("c+=(b*.5+vec3(.16,.13,.08))*smoothstep(.34,.46,rim)*kk+vec3(.10,.16,.34)*smoothstep(.36,.5,rim)*(1.-kk);" if os.environ.get("BRILHO") else "c+=b*.35*smoothstep(.30,.36,rim)*kk;")).replace("b*=.93+.14*pin;", "").replace("1.25*RW/1080", "2.3*RW/1080")
            n = n.replace("brilho*pow(max(dot(N,normalize(sol+V)),0.),40.)*vec3(1.)*mix(.4,1.,l)", "1.4*brilho*smoothstep(.55,.65,pow(max(dot(N,normalize(sol+V)),0.),40.))*vec3(1.)")
            n = n.replace("if(dz>=1.){float k=", f"if(dz>=1.)c=vec3({bg}.);else if(dz>2.){{float k=").replace("vec3 c=mix(b,a,k);float s=max(dot(d,sol),0.);", f"o=vec4({bg}.,{bg}.,{bg}.,1.);return;vec3 c=mix(b,a,k);float s=max(dot(d,sol),0.);").replace("lote(P1,CEN.m,[[0,0,0,0,1,0,0,0]],IDM,0)", "0")
            n = n.replace("mixv([-.45,.80,.62],", "mixv([-.42,.42,1.0],")
            fim = MODO[modo] or "vec3 bb=pow(clamp(vc.rgb,0.,1.),vec3(1./2.2));float kk=smoothstep(.10,.13,d)*smoothstep(.4,.6,l);float topo=smoothstep(.8,.9,N.y);c=bb*mix(vec3(.62,.54,.80),vec3(1.06,1.04,1.0)+.14*topo,kk)+.02;o=vec4(clamp(c,0.,1.),1.);"
            n = n.replace("c=c*(1.+c*.12)/(1.+c*.35)*1.22;o=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}`;\nconst VC", fim + "}`;\nconst VC")
            n = n.replace("function quadroTiao(", "globalThis._tiaoL=(t,o)=>{L=[];P=[TR(0,0,0)];tiao(t,o);return L};function quadroTiao(")
            rota.fulfill(body=n, content_type="text/javascript")
        for f in ("motor", "direcao", "_tiao"): g.route(f"**/{f}.js*", troca)
        if modo in "pb" and any(not SO or k in SO for k in OF):
            g.goto(f"file://{R}/oficina3d/index.html?cena=_tiao&w={N}&h={N}&ss=2"); g.wait_for_timeout(500); [g.add_script_tag(path=str(Path(__file__).parent / x)) for x in ("garoto.js", "elenco_longo.js", "rodo/elenco_rodo.js", "rodo/elenco_rodo_dia.js")]; assert not er, er
            for k, (cod, e, c, f) in OF.items():
                if SO and k not in SO: continue
                par.setdefault(k, {})[modo] = arr(img(g.evaluate("([cod,e,c,f])=>{g.clearRect(0,0,W,H);(0,eval)(cod);pintar({cam:{e,c,fov:f},noite:0,T:1});return saida.toDataURL('image/png')}", [cod, e, c, f])))
        if any(not SO or k in SO for k in BA):
            g.goto(f"file://{R}/batalha3d/index.html?w={N}&h={N}"); g.wait_for_timeout(500); assert not er, er
            g.evaluate("()=>{R={heroi:{bicho:'x'}};CEN=montarCenario('fazenda')}")
            for k, (n, v, ry, e, c, f, rot, des, esc, G, extra) in BA.items():
                if SO and k not in SO: continue
                par.setdefault(k, {})[modo] = arr(img(g.evaluate("""([n,v,ry,e,c,f,rot,des,esc,G,ex])=>{const fim=Malha.prototype.fim;Malha.prototype.fim=function(){
 if(ex==='ANEL'){this.v=[];for(let i=0;i<16;i++){const a=i/16*6.283;this.cx(Math.sin(a)*.8,.4,Math.cos(a)*.8,.33,(i>>1)%2?.30:.34,(i>>1)%2?.32:.36,(i>>1)%2?'#ffffff':'#f0304a',0,[0,a])}}
 if(ex==='OCULOS'){const y=this.piv[11][1]-.16,z=this.piv[11][2]+.26;for(const s of[-1,1])this.cx(s*.27,y-.04,z,.46,.32,.08,'#17131f',5,null,0).cx(s*.27-.08,y+.03,z+.05,.12,.10,.02,'#8fe3ff',5,null,0).cx(s*.52,y+.04,z-.25,.06,.08,.5,'#ff3f7f',5,null,0);this.cx(0,y+.10,z,1.06,.10,.1,'#ff3f7f',5,null,0)}
 return fim.call(this)};for(const q in _mc)delete _mc[q];const m=malha(n,v);Malha.prototype.fim=fim;HER=m;const pm=matrizes(m,rot,des,esc),g0=M.mul(M.tr(0,G[2],0),M.mul(M.rx(G[0]),M.mul(M.rz(G[1]),M.tr(0,-G[2],0))));for(let i=0;i<16;i++)pm.set(M.mul(g0,Array.from(pm.slice(i*16,i*16+16))),i*16);
 mundo(1.02,{e,c,fov:f,nev:[900,1900],raio:9,sol:[-.55,.75,.75]},[{m,lista:[[0,0,0,ry,1,0,0,0]],pm,vel:0}]);const k=document.createElement('canvas');k.width=W;k.height=H;k.getContext('2d').drawImage(tela,0,0);return k.toDataURL('image/png')}""", [n, v, ry, e, c, f] + [{str(a): b for a, b in q.items()} for q in (rot, des, esc)] + [G, extra])))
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
