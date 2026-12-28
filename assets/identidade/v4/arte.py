"""Arte única do canal: banner (2560x1440, faixa segura 1546x423 no centro) e foto (1024). python3 arte.py pasta_recortes_toon"""
import sys, base64
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent; D = Path(sys.argv[1])
JS = r"""
const LN='#1b1026';let g,W,H,I={};
const rnd=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const pt=(p,f,lw=0,st=LN)=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath();if(f){g.fillStyle=f;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.lineJoin='round';g.stroke()}};
const cv=(d,f,lw=0,st=LN)=>{const p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.lineJoin='round';g.lineCap='round';g.stroke(p)}};
const lg=(x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q},rg=(x,y,r,...c)=>{const q=g.createRadialGradient(x,y,0,x,y,r);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
const bola=(x,y,r,f)=>{g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=f;g.fill()};
const com=(o,f)=>{g.save();Object.assign(g,o);f();g.restore()};
// raios de velocidade: triângulos finos apontando para o centro
function raios(x,y,n,r0,r1,cor,s,lg0=.010){const R=rnd(s);g.fillStyle=cor;for(let i=0;i<n;i++){const a=(i+R())/n*6.283,w=lg0*(.4+R()*1.6),q=r0*(1+R()*.7);g.beginPath();g.moveTo(x+Math.cos(a)*q,y+Math.sin(a)*q);g.lineTo(x+Math.cos(a-w)*r1,y+Math.sin(a-w)*r1);g.lineTo(x+Math.cos(a+w)*r1,y+Math.sin(a+w)*r1);g.fill()}}
function nuvem(x,y,e,c1,c2){g.save();g.translate(x,y);g.scale(e,e);const f=(dy,c,s)=>{g.beginPath();for(const[a,b,r]of[[-150,0,60],[-80,-45,75],[10,-70,95],[105,-30,75],[165,5,55]]){g.moveTo(a+r*s,b+dy);g.arc(a,b+dy,r*s,0,7)}g.rect(-150,-10+dy,315,66*s);g.fillStyle=c;g.fill()};g.fillStyle=LN;f(0,LN,1.07);f(0,c1,1);g.save();g.beginPath();g.rect(-300,-5,600,80);g.clip();f(14,c2,.94);g.restore();g.restore()}
// personagem: x = centro, y = topo, h = altura, o={v vira, r gira, b brilho atrás, tom, fora}
function per(n,x,y,h,o={}){const i=I[n],w=i.width*h/i.height;g.save();g.translate(x,y+h/2);if(o.r)g.rotate(o.r);if(o.v)g.scale(-1,1);if(o.b){g.save();g.shadowColor=o.b;g.shadowBlur=o.bb||15;g.drawImage(i,-w/2,-h/2,w,h);g.restore()}g.drawImage(i,-w/2,-h/2,w,h);
 if(o.tom){const c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d');q.drawImage(i,0,0,w,h);q.globalCompositeOperation='source-atop';const l=q.createLinearGradient(0,h*(o.t0??.35),0,h);l.addColorStop(0,o.tom+'00');l.addColorStop(1,o.tom+(o.ta||'aa'));q.fillStyle=l;q.fillRect(0,0,w,h);if(o.fora){q.fillStyle=o.fora;q.fillRect(0,0,w,h)}g.drawImage(c,-w/2,-h/2)}g.restore()}
function raiozig(p,w=1){const d=p.map((q,i)=>(i?'L':'M')+q).join('');for(const[lw,c,b]of[[46,'rgba(255,255,255,.0)',0],[30,'rgba(255,240,170,.55)',50],[15,'#ffe98a',24],[8,'#ffffff',8]]){g.save();g.shadowColor='#fff3b0';g.shadowBlur=b;cv(d,null,lw*w,c);g.restore()}}
function zig(x0,y0,x1,y1,n,a,s){const R=rnd(s),o=[];for(let i=0;i<=n;i++){const k=i/n;o.push([x0+(x1-x0)*k+(i%2?1:-1)*a*(.5+R()*.7)*(i&&i<n?1:0),y0+(y1-y0)*k+(R()-.5)*a*.7])}return o}
function gelo(x,y,w,h,s=0){pt([[x-w*.5,y],[x-w*.38,y-h*.55],[x-w*.12,y-h],[x+w*.16,y-h*.78],[x+w*.36,y-h*.42],[x+w*.5,y]],'#e9fbff');pt([[x-w*.12,y-h],[x+w*.16,y-h*.78],[x+w*.36,y-h*.42],[x+w*.5,y],[x+w*.05,y],[x+w*.0,y-h*.5]],'#8fd3f2');pt([[x-w*.38,y-h*.55],[x-w*.12,y-h],[x-w*.18,y-h*.55],[x-w*.3,y-h*.3]],'#ffffff');pt([[x-w*.5,y],[x-w*.38,y-h*.55],[x-w*.12,y-h],[x+w*.16,y-h*.78],[x+w*.36,y-h*.42],[x+w*.5,y]],null,8)}
function pedra(x,y,r,s,c,c2){const R=rnd(s),p=[];for(let i=0;i<7;i++){const a=i/7*6.283+R()*.4;p.push([x+Math.cos(a)*r*(.75+R()*.4),y+Math.sin(a)*r*(.7+R()*.35)])}pt(p,c2,7);pt(p.map(q=>[x+(q[0]-x)*.72-r*.12,y+(q[1]-y)*.72-r*.16]),c)}
function gota(x,y,r,a,c){g.save();g.translate(x,y);g.rotate(a);cv(`M0 ${-r*1.9}C${r*.5} ${-r*.8} ${r} ${-r*.4} ${r} ${r*.2}A${r} ${r} 0 1 1 ${-r} ${r*.2}C${-r} ${-r*.4} ${-r*.5} ${-r*.8} 0 ${-r*1.9}Z`,c,6);g.beginPath();g.ellipse(-r*.35,0,r*.2,r*.38,.3,0,7);g.fillStyle='rgba(255,255,255,.85)';g.fill();g.restore()}
function folha(x,y,e,a){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);pt([[-40,-52],[34,-46],[42,50],[-34,54]],'#fffdf5',7);for(let i=0;i<4;i++)pt([[-24,-28+i*18],[24,-25+i*18],[24,-21+i*18],[-24,-24+i*18]],'#9aa7cf');g.restore()}
function meioTom(x,y,w,h,d,cor,f){g.fillStyle=cor;for(let j=0;j*d<h;j++)for(let i=0;i*d<w;i++){const X=x+i*d+(j%2)*d/2,Y=y+j*d,r=f(X,Y)*d*.62;if(r>.6){g.beginPath();g.arc(X,Y,r,0,7);g.fill()}}}
function onda(){ // onda de sorvete que carrega a heroína: nasce na esquerda, enrola atrás e escorre na frente
 cv('M560 1440C700 1290 860 1180 1010 1130C1190 1065 1420 1070 1560 1120C1740 1180 1880 1300 2010 1440Z','#ff7fb0',12);
 cv('M690 1440C840 1310 960 1230 1110 1190C1260 1155 1400 1170 1520 1220C1670 1285 1790 1370 1860 1440Z','#ffa6c9');cv('M900 1440C1010 1340 1120 1290 1240 1280C1390 1270 1500 1330 1620 1440Z','#ffd0e2');
 cv('M760 1262C860 1190 960 1150 1060 1128M1500 1118C1590 1140 1680 1190 1750 1250',null,12,'#fff2f8')}
function banner(){W=2560;H=1440;const cx=1280,cy=720;
 // fundo do meio: explosão quente
 g.fillStyle=rg(cx,cy,1150,'#fff6b8','#ffcf3f','#ff7a3a','#f0287a','#a3126e');g.fillRect(0,0,W,H);raios(cx,cy,46,300,1700,'rgba(255,240,170,.55)',4,.022);raios(cx,cy,60,430,1700,'rgba(190,12,90,.45)',9,.013);
 for(const[r,l,c]of[[520,30,'rgba(255,255,255,.35)'],[640,14,'rgba(255,255,255,.28)']]){g.beginPath();g.ellipse(cx,cy,r,r*.86,0,0,7);g.lineWidth=l;g.strokeStyle=c;g.stroke()}
 // racha da esquerda: mundo de gelo das batalhas
 const ze=zig(1130,-20,880,1460,11,62,21),zd=zig(1500,-20,1690,1460,11,62,33);
 g.save();g.beginPath();g.moveTo(0,0);ze.forEach(q=>g.lineTo(...q));g.lineTo(0,H);g.clip();
 g.fillStyle=lg(0,0,0,1100,'#0b4fc4','#1f9bef','#8fe3ff','#e6fbff');g.fillRect(0,0,W,H);raios(cx,cy,60,520,2200,'rgba(255,255,255,.30)',5,.010);
 meioTom(0,0,1200,520,20,'rgba(6,40,130,.35)',(x,y)=>Math.max(0,1-y/430)*.9);nuvem(250,215,1.15,'#ffffff','#b9e2fb');nuvem(760,130,.8,'#ffffff','#b9e2fb');nuvem(20,420,.8,'#ffffff','#b9e2fb');
 for(const[x,w,h]of[[60,420,380],[420,360,520],[770,480,420],[1010,300,300]])gelo(x,960,w,h);
 pt([[0,930],[260,905],[600,935],[980,900],[1200,940],[1200,1440],[0,1440]],'#dff6ff',10);pt([[0,1060],[300,1010],[700,1080],[1200,1020],[1200,1440],[0,1440]],'#a5dcf5');pt([[0,1240],[420,1160],[900,1250],[1200,1200],[1200,1440],[0,1440]],'#62b4e6');
 cv('M120 1120L260 1180L330 1150L470 1230M620 1130L730 1190L860 1165',null,9,'#2f7fc4');
 g.restore();
 // racha da direita: escola à noite
 g.save();g.beginPath();g.moveTo(W,0);zd.forEach(q=>g.lineTo(...q));g.lineTo(W,H);g.clip();
 g.fillStyle=lg(0,0,0,1050,'#1c0f52','#4a22a8','#9a45e0','#ff8ad0');g.fillRect(0,0,W,H);raios(cx,cy,60,520,2200,'rgba(255,190,255,.20)',15,.010);
 meioTom(1450,0,1110,560,20,'rgba(20,4,70,.42)',(x,y)=>Math.max(0,1-y/470)*.9);{const R=rnd(3);for(let i=0;i<70;i++)bola(1500+R()*1060,R()*520,1.5+R()*3.5,'#fff7d8')}com({shadowColor:'#fff3b0',shadowBlur:90},()=>bola(2330,235,118,'#fff1b8'));bola(2290,205,20,'#f0d88e');bola(2370,262,28,'#f0d88e');bola(2352,180,12,'#f0d88e');
 nuvem(1900,190,.85,'#7d4fd6','#5a30b0');nuvem(2480,400,.8,'#8d5be2','#6a3cc0');
 // prédio com relógio às 20h
 pt([[1600,1010],[1600,520],[1830,520],[1830,430],[1950,335],[2070,430],[2070,520],[2560,520],[2560,1010]],'#3a1c86',11);pt([[1600,1010],[1600,545],[2560,545],[2560,1010]],'#4a27a3');g.fillStyle='#2a1266';g.fillRect(1600,520,960,26);bola(1950,452,52,LN);bola(1950,452,42,'#fff6d0');cv('M1950 452L1950 422M1950 452L1928 466',null,8,LN);
 for(let j=0;j<3;j++)for(let i=0;i<9;i++){const on=(i*5+j*3)%7!==0;g.fillStyle=LN;g.fillRect(1650+i*104,580+j*135,72,96);g.fillStyle=on?'#ffd95e':'#2b1670';g.fillRect(1657+i*104,587+j*135,58,82);if(on){g.fillStyle='#fff3ad';g.fillRect(1657+i*104,587+j*135,24,82)}g.fillStyle=LN;g.fillRect(1683+i*104,587+j*135,6,82)}
 pt([[1500,985],[2560,960],[2560,1440],[1500,1440]],'#7a3fd0',10);for(let i=0;i<9;i++)if(i%2)pt([[1600+i*110,980-i*2],[1710+i*110,978-i*2],[1840+i*190,1440],[1650+i*190,1440]],'#8f55e6');
 g.restore();
 raiozig(ze,1.15);raiozig(zd,1.15);for(const[p,w]of[[zig(1010,560,760,470,4,34,5),.45],[zig(960,980,700,1060,4,34,6),.4],[zig(1590,560,1800,420,4,34,7),.45],[zig(1640,1010,1850,1090,4,30,8),.4]])raiozig(p,w);
 onda();
 // ---- elenco. Atrás primeiro
 const E='#0a3f9a',V='#2a0b70',az='#d8f6ff',ro='#f6c9ff';
 per('camela',150,486,880,{tom:E,b:az});per('trex',765,478,860,{tom:E,b:az});per('preguica',508,512,470,{tom:E,b:az});
 per('urso',45,705,540,{tom:E,b:az});per('leao',285,700,560,{tom:E,b:az});per('zeca',838,752,500,{tom:E,ta:'66',b:az,r:.05});per('jurema',618,655,600,{tom:E,ta:'66',b:az,r:-.06});
 per('teo',2462,506,800,{tom:V,b:ro});per('lua',2325,520,720,{tom:V,b:ro});per('zero',2072,508,860,{tom:V,b:ro});per('gi',2490,680,700,{tom:V,b:ro});per('re',2172,662,760,{tom:V,b:ro});
 per('binho',1905,575,860,{tom:V,ta:'77',b:ro,r:.03});per('pudim',2025,722,690,{tom:V,ta:'77',b:ro});per('tiao',1668,512,300,{b:'#fff',r:.16,v:1});
 per('heroina',1272,492,890,{tom:'#c2185b',t0:.6,ta:'66',b:'#fffbe0',bb:60});
 // respingos na frente e destroços
 for(const[x,y,r,a]of[[1030,1010,22,-.9],[1085,1090,30,-.6],[1500,1010,26,.8],[1560,1090,20,1],[1395,1180,18,.3],[1180,1200,16,-.2]])gota(x,y,r,a,'#ff8fbb');
 for(const[x,y,r,s]of[[330,440,24,1],[560,430,16,2],[700,1130,38,3],[120,1230,60,4],[480,1280,50,5],[250,1330,30,8]])pedra(x,y,r,s,'#f4fdff','#7cc4ea');
 for(const[x,y,e,a]of[[2200,440,.6,.4],[2400,460,.6,-.5],[1780,420,.5,-.3],[2450,1220,1,.3],[2140,1290,.9,-.4],[1700,1240,.8,.5]])folha(x,y,e,a);
 g.fillStyle=lg(0,1180,0,H,'rgba(25,8,60,0)','rgba(25,8,60,.55)');g.fillRect(0,1180,W,260);
}
function foto(){W=H=1024;const c=512;g.fillStyle=rg(c,540,760,'#fff6b8','#ffcf3f','#ff7a3a','#f0287a','#a3126e');g.fillRect(0,0,W,H);raios(c,540,30,250,1100,'rgba(255,240,170,.6)',4,.035);raios(c,540,40,360,1100,'rgba(190,12,90,.45)',9,.02);
 raiozig(zig(150,-20,60,700,6,40,12),1);raiozig(zig(890,-20,980,720,6,40,17),1);meioTom(0,640,1024,384,22,'rgba(120,8,80,.5)',(x,y)=>Math.max(0,(y-650)/420));
 per('heroina',478,62,1500,{b:'#fffbe0',bb:80});for(const[x,y,r,a]of[[175,250,24,-.8],[800,150,20,.7]])gota(x,y,r,a,'#ff8fbb')}
window.faz=async(q,im)=>{for(const k in im){const i=new Image;i.src=im[k];await i.decode();I[k]=i}const k=document.createElement('canvas');k.width=q==='foto'?1024:2560;k.height=q==='foto'?1024:1440;g=k.getContext('2d');g.imageSmoothingQuality='high';({foto,banner})[q]();return k.toDataURL('image/png')}
"""
im = {p.stem: "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode() for p in D.glob("*.png")}
import io
from PIL import Image
with sync_playwright() as pw:
    b = pw.chromium.launch(); g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e))); g.set_content(f"<script>{JS}</script>"); assert not er, er
    for q in ("banner", "foto"):
        i = Image.open(io.BytesIO(base64.b64decode(g.evaluate("([q,i])=>faz(q,i)", [q, im]).split(",")[1]))).convert("RGB")
        i.save(A / f"{q}_v4.png") if q == "foto" else i.save(A / f"{q}_v4.jpg", quality=93)
    b.close()
