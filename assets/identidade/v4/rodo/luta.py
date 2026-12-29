"""Teste de LUTA do longo "Rodo": python3 luta.py pasta [ini fim passo]. Pose a 12 q/s (jeito de anime), câmera e efeitos a 24 q/s."""
import base64, io, sys, textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
V4 = Path(__file__).resolve().parents[1]; R = V4.parents[2]; D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True)
FPS, W, H, DUR = 24, 1280, 720, 7.0; ini, fim, passo = (list(map(int, sys.argv[2:5])) + [0, int(DUR * FPS), 1][len(sys.argv[2:5]):])
src = (V4 / "recortes_toon.py").read_text(); ARGS = eval(src[src.index("ARGS = ") + 7:src.index("\nN = 1800")])
i = src.index("        def troca(rota):"); j = src.index("\n        for f in (", i); TROCA = textwrap.dedent(src[i:j])
i = src.index('TOON_OF = "float kk'); TOON_OF = eval(src[i + 10:src.index("\n", i)]); LN = np.array([27, 16, 38], np.float32)
i = src.index('    TOON_OF = "'); TOON_OF = eval(src[i:].split("\n")[0].strip()[10:])
CENA = r"""
const lp=(a,b,k)=>typeof a==='number'&&typeof b==='number'?a+(b-a)*k:Array.isArray(a)&&Array.isArray(b)?a.map((x,i)=>lp(x,b[i],k)):k<.5?a:b;
const mistura=(A,B,k)=>{const o={};for(const q of new Set([...Object.keys(A),...Object.keys(B)]))o[q]=A[q]===undefined?B[q]:B[q]===undefined?A[q]:lp(A[q],B[q],k);return o};
const sv=k=>k<=0?0:k>=1?1:k*k*(3-2*k),so=k=>k<=0?0:k>=1?1:1-Math.pow(1-k,3),si=k=>k<=0?0:k>=1?1:k*k*k;
// sequência de poses: [[tempo, pose, curva]...]
const seq=(t,S)=>{let i=0;while(i<S.length-1&&t>=S[i+1][0])i++;if(i>=S.length-1)return S[S.length-1][1];const k=(t-S[i][0])/(S[i+1][0]-S[i][0]);return mistura(S[i][1],S[i+1][1],(S[i+1][2]||sv)(k))};
const VG={quad:.92,tor:.10,gira:.10,lado:0,me:[-.15,.62,.44],md:[.17,.56,.32],he:[-.8,-1,.1],hd:[.7,-1,0],pe:[-.16,.09,.30],pd:[.20,.11,-.32],cab:[.06,-.05,0],sob:'brava',boca:'serio',olho:.84,ox:0,oy:.1};
const RG={quad:1.04,tor:.02,gira:-.10,lado:0,me:[-.20,.50,.40],md:[.22,.42,.30],he:[-.8,-1,.1],hd:[.7,-1,0],pe:[-.18,.09,.26],pd:[.20,.11,-.28],cab:[-.06,0,0],sob:'calma',boca:'torto',olho:.56,ox:0,oy:-.1,semToalha:0};
const mk=(b,o)=>({...b,...o});
const V_ESQ=mk(VG,{quad:.62,tor:.38,lado:.34,gira:.25,cab:[-.30,0,-.20],oy:.8,me:[-.18,.60,.36],md:[.20,.56,.28],pe:[-.22,.09,.36],pd:[.26,.11,-.36]});
const V_ARMA=mk(VG,{quad:.62,tor:.30,lado:-.22,gira:-.75,cab:[-.25,.65,0],oy:.7,boca:'dentes',olho:1,me:[-.14,.62,.40],md:[.42,.02,-.02],hd:[.4,-.4,-1],pe:[-.22,.09,.36],pd:[.26,.15,-.36]});
const V_UP=mk(VG,{quad:1.10,tor:-.12,lado:.06,gira:.22,cab:[-.26,-.10,0],oy:.8,boca:'grito',olho:1,me:[-.26,.44,.16],md:[.06,.98,.52],hd:[.6,-1,0],pe:[-.18,.09,.30],pd:[.18,.24,-.26],cd:.08});
const V_FIM=mk(VG,{quad:.98,tor:.0,gira:.35,me:[-.42,.06,.20],md:[.42,.06,.20],cab:[-.04,.10,0],boca:'serio',olho:.84});
const R_JAB0=mk(RG,{gira:.35,me:[-.30,.52,.12],olho:.7}),R_JAB=mk(RG,{gira:-.60,tor:.18,me:[.10,.98,1.05],md:[.26,.52,.26],cab:[.02,.45,0],olho:.9,sob:'brava',boca:'dentes'});
const R_SUSTO=mk(R_JAB,{olho:1.12,sob:'alta',boca:'grito',oy:-1,ox:0});
const R_HIT=mk(RG,{quad:1.06,tor:-.42,gira:.2,cab:[-.62,.18,.20],me:[-.66,.60,.30],md:[.70,.72,.20],olho:.35,sob:'triste',boca:'grito',pe:[-.18,.09,.30],pd:[.20,.09,-.22]});
const R_VOA=mk(R_HIT,{tor:-.10,cab:[-.40,.1,.2],me:[-.72,.92,.34],md:[.74,.98,.28],pe:[-.22,.62,.52],pd:[.24,.34,.44]});
const lutador=(n,x,z,ry,p,ex=[])=>no([TR(x,0,z),RY(ry),...ex],()=>P_R(n,p));
const N1=x=>{const s=Math.sin(x*127.1)*43758.5453;return s-Math.floor(s)};
// ---------- CENÁRIO em 2D: piscina vazia, desenho do tio na parede, alunos com lanterna na borda
let B;const fdo=document.createElement('canvas');fdo.width=2600;fdo.height=1200;{const c=fdo.getContext('2d');let q=c.createLinearGradient(0,0,0,300);q.addColorStop(0,'#0c0a26');q.addColorStop(1,'#2a2260');c.fillStyle=q;c.fillRect(0,0,2600,330);
 for(let f=0;f<2;f++)for(let i=0;i<46;i++){const x=i*58+(f?28:0)+N1(i+f*50)*16,y=212+f*58+N1(i*3+f)*22,r=27+f*4;c.fillStyle=f?'#1a1440':'#251c58';c.beginPath();c.arc(x,y,r,0,7);c.fill();c.beginPath();c.ellipse(x,y+78,r*1.55,64,0,0,7);c.fill();if(N1(i*7+f)>.45){const s=N1(i)>.5?1:-1;c.lineWidth=17;c.lineCap='round';c.strokeStyle=c.fillStyle;c.beginPath();c.moveTo(x+s*30,y+48);c.lineTo(x+s*40,y-38);c.stroke();if(N1(i*5+f)>.35){const g2=c.createRadialGradient(x+s*40,y-52,2,x+s*40,y-52,56);g2.addColorStop(0,'rgba(255,248,205,.95)');g2.addColorStop(.18,'rgba(255,238,170,.5)');g2.addColorStop(1,'rgba(255,230,150,0)');c.fillStyle=g2;c.fillRect(x+s*40-60,y-112,120,120)}}}
 c.fillStyle='#e9e4ff';c.fillRect(0,330,2600,26);c.fillStyle='#8d84c9';c.fillRect(0,356,2600,12);q=c.createLinearGradient(0,368,0,840);q.addColorStop(0,'#2f8fb0');q.addColorStop(1,'#1c5f8c');c.fillStyle=q;c.fillRect(0,368,2600,472);
 // desenho do tio: fênix de tinta abstrata + assinatura
 c.save();c.translate(1300,600);c.lineCap='round';c.lineJoin='round';for(const[w,cor]of[[62,'#20124a'],[40,null]]){const L=[['#ff3d7f','M-520 120C-420 -160 -240 -190 -90 -40C40 90 210 80 330 -90'],['#ffcf2e','M-470 165C-360 -40 -220 -90 -80 50C60 170 260 150 420 -60'],['#ff7a2e','M-60 -130C20 -190 120 -170 150 -90']];for(const[k,d]of L){c.lineWidth=w;c.strokeStyle=cor||k;c.stroke(new Path2D(d))}}c.font='178px AB';c.textAlign='center';c.transform(1,0,-.2,1,0,0);c.lineWidth=44;c.strokeStyle='#20124a';c.strokeText('RISCO',10,120);c.fillStyle='#fff6e4';c.fillText('RISCO',10,120);c.fillStyle='#fff6e4';for(const[x,h]of[[-240,60],[-60,92],[150,52],[232,74]]){c.beginPath();c.roundRect(x,110,13,h,7);c.fill()}c.restore();
 c.strokeStyle='rgba(8,30,70,.26)';c.lineWidth=4;for(let x=0;x<2600;x+=66){c.beginPath();c.moveTo(x,368);c.lineTo(x,840);c.stroke()}for(let y=368;y<840;y+=66){c.beginPath();c.moveTo(0,y);c.lineTo(2600,y);c.stroke()}
 c.fillStyle='#e9e4ff';for(const x of[330,2190]){c.fillRect(x,300,13,400);c.fillRect(x+92,300,13,400);for(let y=400;y<690;y+=66)c.fillRect(x,y,105,11)}
 q=c.createLinearGradient(0,840,0,1200);q.addColorStop(0,'#2f86a8');q.addColorStop(1,'#7fd0dc');c.fillStyle=q;c.fillRect(0,840,2600,360);c.strokeStyle='rgba(8,40,80,.26)';for(let i=-34;i<=34;i++){c.beginPath();c.moveTo(1300+i*66,840);c.lineTo(1300+i*190,1200);c.stroke()}for(const y of[868,906,958,1030,1130]){c.beginPath();c.moveTo(0,y);c.lineTo(2600,y);c.stroke()}
 for(const[x,y,rx]of[[900,985,250],[1620,1060,330],[1330,900,170]]){c.fillStyle='rgba(225,255,255,.30)';c.beginPath();c.ellipse(x,y,rx,rx*.12,0,0,7);c.fill()}
 q=c.createRadialGradient(1300,760,160,1300,760,1250);q.addColorStop(0,'rgba(255,240,190,.30)');q.addColorStop(.5,'rgba(40,20,90,.05)');q.addColorStop(1,'rgba(12,6,50,.62)');c.fillStyle=q;c.fillRect(0,0,2600,1200)}
const fundo=(cx,cy,z,blur=0,rot=0)=>{B.save();B.translate(640,360);B.rotate(rot);B.scale(z,z);if(blur)B.filter=`blur(${blur}px)`;B.drawImage(fdo,-cx,-cy);B.restore()};
const riscos=(ang,v,t,c=['#12235e','#1c4f8f','#2b86b3','#7fd6e6','#ffffff'],n=90)=>{B.save();B.fillStyle=c[0];B.fillRect(0,0,1280,720);B.translate(640,360);B.rotate(ang);for(let i=0;i<n;i++){const y=(N1(i)-.5)*1560,w=6+N1(i+9)*46,l=300+N1(i+3)*1200,x=(((N1(i+5)*3400+t*v*(.6+N1(i)))%3400)+3400)%3400-1700;B.globalAlpha=.35+.5*N1(i+7);B.fillStyle=c[1+Math.floor(N1(i+2)*(c.length-1))];B.beginPath();B.ellipse(x,y,l/2,w/2,0,0,7);B.fill()}B.restore()};
const raiosF=(x,y,s,cor,r0=300,n=60)=>{B.save();B.translate(x,y);B.fillStyle=cor;for(let i=0;i<n;i++){const a=i/n*6.283+N1(i+s*31)*.09,w=.006+N1(i*2+s*17)*.022,r=r0*(.8+N1(i*3+s*7)*.6);B.beginPath();B.moveTo(Math.cos(a)*r,Math.sin(a)*r);B.lineTo(Math.cos(a-w)*1700,Math.sin(a-w)*1700);B.lineTo(Math.cos(a+w)*1700,Math.sin(a+w)*1700);B.fill()}B.restore()};
const estrela=(x,y,r,s)=>{for(const[k,c]of[[1.22,'#ff3a3a'],[1,'#ffd43a'],[.62,'#ffffff']]){B.beginPath();for(let i=0;i<26;i++){const a=i/26*6.283+s,q=(i%2?.46:.8+N1(i+s*9)*.5)*r*k;B.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}B.closePath();B.fillStyle=c;B.fill()}};
const aguas=(x,y,t,n,v,s=0,g=1500)=>{for(let i=0;i<n;i++){const a=-Math.PI*(.08+.84*N1(i+s)),q=v*(.35+N1(i*3+s)*.9),px=x+Math.cos(a)*q*t,py=y+Math.sin(a)*q*t+g*t*t*.5,r=(4+N1(i*5+s)*11)*(1-t*.5);if(r<1)continue;B.beginPath();B.ellipse(px,py,r*.75,r*1.25,Math.atan2(Math.sin(a)*q+g*t,Math.cos(a)*q)+1.57,0,7);B.fillStyle='#1b3f7a';B.fill();B.beginPath();B.ellipse(px,py,r*.5,r*.95,Math.atan2(Math.sin(a)*q+g*t,Math.cos(a)*q)+1.57,0,7);B.fillStyle=i%3?'#bdf3ff':'#ffffff';B.fill()}};
const sombraP=(x,y,rx)=>{B.fillStyle='rgba(10,14,60,.36)';B.beginPath();B.ellipse(x,y,rx,rx*.16,0,0,7);B.fill()};
const anel=(x,y,r,w,a,k=1)=>{B.beginPath();B.ellipse(x,y,r,r*k,0,0,7);B.lineWidth=w;B.strokeStyle=`rgba(255,255,255,${a})`;B.stroke()};
// ---------- PLANOS: {ate, bg(t,tp), 3d(tp) , cam(t), fx(t)}
const tt=t=>Math.floor(t*12)/12;
const PL=[
 {d:1.05,cam:t=>({e:[-.28+.12*t,1.66,2.35-.32*t],c:[0,1.72,0],fov:.62}),bg:t=>{fundo(1000+t*36,560,1.7,9);B.fillStyle='rgba(14,8,60,.28)';B.fillRect(0,0,1280,720)},g:t=>{const r=Math.sin(t*9)*.012;lutador('voce',0,0,-.10,mk(VG,{quad:.92+r,me:[-.17,.52+r,.46],md:[.19,.47-r,.36],cab:[.10,0,.03],olho:t>.62&&t<.72?.15:.80,oy:.2}))},fx:t=>{const y=250+t*250;B.fillStyle='#bdf3ff';B.beginPath();B.ellipse(515,y,7,12,0,0,7);B.fill()}},
 {d:.85,cam:t=>({e:[.35-.1*t,1.55,2.3-.35*t],c:[.02,1.80,0],fov:.60}),bg:t=>{fundo(1600-t*30,520,1.7,9);B.fillStyle='rgba(60,8,60,.24)';B.fillRect(0,0,1280,720)},g:t=>lutador('rei',0,0,.12,seq(t,[[0,mk(RG,{oy:-.4,cab:[-.12,.05,.05]})],[.45,mk(RG,{oy:-.4,cab:[-.12,.05,.05]})],[.62,mk(RG,{oy:-.2,cab:[.06,0,0],olho:.42,sob:'brava'})]])),fx:()=>{}},
 {d:1.0,cam:t=>({e:[.1+.5*t,1.25,5.0-.5*t],c:[.02,1.08,0],fov:.60}),bg:t=>{fundo(1300+t*90,625,.88,1.5);sombraP(430,655,150);sombraP(830,655,165)},g:t=>{lutador('voce',-.78,0,1.25,seq(t,[[0,VG],[.24,VG],[.42,V_ESQ,so],[.80,V_ESQ],[1.0,V_ARMA]]));lutador('rei',.80-.22*sv((t-.25)/.17),0,-1.25,seq(t,[[0,RG],[.12,RG],[.27,R_JAB0,so],[.42,R_JAB,si],[.72,R_JAB],[1.0,RG]]))},fx:t=>{if(t>.34&&t<.56){const k=(t-.34)/.22;B.strokeStyle=`rgba(255,255,255,${.9*(1-k)})`;B.lineCap='round';for(let i=0;i<5;i++){B.lineWidth=12-i*2;B.beginPath();B.moveTo(300+k*20,215+i*20);B.lineTo(720-i*30,225+i*15);B.stroke()}}}},
 {d:.50,cam:t=>({e:[.30,.50,2.2-.3*t],c:[0,.42+.12*t,0],fov:.80}),bg:t=>{fundo(1100,930,1.6,3,-.05);sombraP(640,600,330)},g:t=>lutador('voce',0,.1,.55,seq(t,[[0,mk(V_ARMA,{gira:-.9})],[.18,mk(V_ARMA,{gira:-1.0,quad:.58})],[.5,mk(V_ARMA,{gira:.1,quad:.74,md:[.36,.10,.20]}),si]])),fx:t=>{if(t>.12){aguas(760,600,t-.12,30,900,4);aguas(420,610,t-.12,20,700,9)}}},
 {d:.62,cam:t=>({e:[.10,1.98,1.36-.10*t],c:[.02,1.66,0],fov:1.16}),bg:t=>{riscos(-1.15,-5200,t);raiosF(700,300,tt(t)*12,'rgba(255,255,255,.55)',430,46)},g:t=>{const k=si(t/.5);lutador('voce',0,-.35,-.05,mk(V_UP,{tor:.10,quad:lp(.74,.98,k),gira:lp(-.6,.55,k),lado:0,cab:[-.05,lp(.4,-.4,k),0],me:[-.30,.42,.10],md:lp([.42,.30,.10],[.22,.80,1.10],k),grande:1,escL:lp(1.1,2.0,k),oy:.6}))},fx:()=>{}},
 {d:.92,cam:t=>({e:[.55-.10*t,1.05,3.25+(t>.30?so((t-.30)/.5)*.55:0)],c:[.12,1.60,0],fov:.74}),bg:t=>{if(t<.30){B.fillStyle=t<.06?'#ffffff':'#ffcf2e';B.fillRect(0,0,1280,720);raiosF(660,235,tt(t)*12,t<.06?'#1b1026':'#ff5a2e',210,70)}else{fundo(1300,620,1.35,5,-.03)}},g:t=>{const q=Math.max(0,t-.30),k=so(q/.6);lutador('voce',-.52,0,1.15,mk(V_UP,{md:[.06,.98+.16*k,.52-.10*k]}));lutador('rei',.42+k*.5,0,-1.2,mistura(R_HIT,R_VOA,k),[TR(0,k*.42,0),RX(-.35*k)])},fx:t=>{const X=655,Y=218;if(t<.30)estrela(X,Y,150+Math.min(1,t/.10)*60,tt(t)*7);else{const q=t-.30;anel(X,Y,140+q*1500,34*(1-q/.62)+1,Math.max(0,.9-q*1.7));anel(X,Y,60+q*1000,16*(1-q/.62)+1,Math.max(0,.8-q*1.6));aguas(X,Y,q*.8,46,1100,2,1300)}}},
 {d:.76,cam:t=>({e:[0,1.3,4.6],c:[0,1.55,0],fov:.66}),bg:t=>riscos(.10,-7000,t,['#1a1148','#3a2a86','#7a4bd0','#ff7ab0','#ffe9a8']),g:t=>lutador('rei',.35-.5*t,0,-1.25,mk(R_VOA,{me:[-.72,.92,.34+.1*Math.sin(t*14)],cab:[-.45,.1,.2+.06*Math.sin(t*12)]}),[TR(0,.62,0),RX(-.95-.25*t)]),fx:()=>{}},
 {d:1.30,cam:t=>({e:[-.7+.18*t,.80,4.1-.14*t],c:[.18,1.36,0],fov:.76}),bg:t=>{fundo(1330-t*26,610,.92,2.5);sombraP(395,668,170);sombraP(880,612,150)},g:t=>{const k=so((t-.0)/.30);lutador('voce',-.62,.5,.35,mistura(V_UP,V_FIM,so(t/.55)));const y=t<.22?lp(.75,0,si(t/.22)):.10*Math.abs(Math.sin((t-.22)*9))*Math.max(0,1-(t-.22)*3);lutador('rei',1.10,-.55,-.85,mk(R_HIT,{quad:.28,tor:-.55,lado:.08,cab:[.42,.1,.25],me:[-.70,.10,-.10],md:[.72,.12,-.05],pe:[-.34,.10,1.02],pd:[.36,.12,1.0],olho:.25,boca:'choro',je:[0,1,.1],jd:[0,1,.1]}),[TR(0,y,0)])},fx:t=>{if(t>.20){aguas(880,585,(t-.20)*.8,44,860,6);const q=t-.20;anel(880,612,60+q*620,12*(1-q)+1,Math.max(0,.8-q*1.2),.22)}}},
];
let _a=0;for(const p of PL){p.i=_a;_a+=p.d}globalThis.TOTAL=_a;
const acha=T=>{let p=PL[0];for(const q of PL)if(T>=q.i-1e-6)p=q;return[p,T-p.i,PL.indexOf(p)]};
globalThis.modelo=T=>{const[p,t]=acha(T),a=(PL.indexOf(p)===5&&t<.30)?Math.min(t,.05):t;g.clearRect(0,0,W,H);p.g(tt(a+1e-6));pintar({cam:p.cam(a),noite:0,T:1});return saida.toDataURL('image/png')};
const camada=f=>{const k=document.createElement('canvas');k.width=1280;k.height=720;B=k.getContext('2d');f();return k.toDataURL('image/png')};
globalThis.fundo2d=T=>{const[p,t]=acha(T);return camada(()=>p.bg(t))};globalThis.frente2d=T=>{const[p,t]=acha(T);return camada(()=>p.fx(t))};globalThis.info=T=>{const[p,t,i]=acha(T);return[i,t]};
"""
ler = lambda u, m="RGB": np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert(m)).astype(np.float32)
with sync_playwright() as pw:
    b = pw.chromium.launch(args=ARGS); G = {}
    for modo in "pb":
        bg = 1 if modo == "b" else 0; esc = {"modo": modo, "bg": bg, "TOON_OF": TOON_OF, "MODO": {"p": None, "b": None}, "Path": Path, "os": __import__("os")}; exec(TROCA, esc)
        g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)))
        for f in ("motor", "direcao", "_tiao"): g.route(f"**/{f}.js*", esc["troca"])
        g.goto(f"file://{R}/oficina3d/index.html?cena=_tiao&w={W}&h={H}&ss=1.6"); g.wait_for_timeout(500)
        for x in ("garoto.js", "elenco_longo.js", "rodo/elenco_rodo.js", "rodo/elenco_rodo_dia.js"): g.add_script_tag(path=str(V4 / x))
        g.evaluate("()=>document.fonts.load('100px AB','RISCO')"); g.add_script_tag(content=CENA); assert not er, er; G[modo] = g
    tot = g.evaluate("TOTAL"); print("total", tot, "quadros", round(tot * FPS))
    for n in range(ini, min(fim, round(tot * FPS)), passo):
        T = n / FPS; P, Q = (ler(G[m].evaluate("T=>modelo(T)", T)) for m in "pb"); a = np.clip(1 - (Q - P).max(2) / 255, 0, 1)
        rgb = np.where(a[..., None] > .003, P / np.maximum(a[..., None], .003), 0); pl, t = G["p"].evaluate("T=>info(T)", T)
        A = Image.fromarray((a * 255).astype(np.uint8)); M = np.asarray(A.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32) / 255; M = np.maximum(np.clip((M - .35) * 2.4, 0, 1), a)[..., None]; a = a[..., None]
        luz = np.asarray(A.filter(ImageFilter.GaussianBlur(16))).astype(np.float32)[..., None] / 255
        B = ler(G["p"].evaluate("T=>fundo2d(T)", T)); B = B + (255 - B) * luz * .30
        if pl == 5 and t < .06: rgb = rgb * 0 + 20  # quadro de impacto: silhueta
        I = B * (1 - M) + LN * (M - a) + rgb * a
        F = ler(G["p"].evaluate("T=>frente2d(T)", T), "RGBA"); f = F[..., 3:] / 255; I = I * (1 - f) + F[..., :3] * f
        im = Image.fromarray(np.clip(I, 0, 255).astype(np.uint8)); tr = 0  # tremida da câmera
        if pl == 5: tr = 22 * max(0, 1 - t / .55)
        if pl == 7 and t > .2: tr = 13 * max(0, 1 - (t - .2) / .35)
        r = np.random.default_rng(n); z = 1.0 + tr / 500; dx, dy = r.uniform(-1, 1, 2) * tr; w2, h2 = W / z, H / z
        if tr: im = im.transform((W, H), Image.AFFINE, (1 / z, 0, (W - w2) / 2 + np.clip(dx, -(W - w2) / 2, (W - w2) / 2), 0, 1 / z, (H - h2) / 2 + np.clip(dy, -(H - h2) / 2, (H - h2) / 2)), Image.BICUBIC)
        im.save(D / f"{n:04d}.png")
    b.close()
