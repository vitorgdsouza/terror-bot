"""Opções de thumb 16:9 (1920x1080) do vídeo longo "desligar a gravidade". python3 thumb_longo.py pasta_recortes saida"""
import sys, base64, io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent; R = A.parents[2]; D = Path(sys.argv[1]); S = Path(sys.argv[2]); S.mkdir(parents=True, exist_ok=True)
JS = (A / "arte.py").read_text().split('JS = r"""')[1].split('"""\nim = ')[0]
JS += r"""
const CENA={};
function letra(t,x,y,tam,cor,al='left',rot=0,b=.22){g.save();g.translate(x,y);g.rotate(rot);g.font=`${tam}px AB`;g.textAlign=al;g.lineJoin='round';g.lineWidth=tam*b;g.strokeStyle=LN;g.strokeText(t,0,tam*.06);g.strokeText(t,0,0);g.fillStyle=cor;g.fillText(t,0,0);g.restore()}
// relógio de pulso gigante com contagem
function relogio(x,y,e,a,t,k){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);g.save();g.shadowColor='#ff3b3b';g.shadowBlur=70;g.fillStyle=LN;g.beginPath();g.roundRect(-150,-112,300,224,58);g.fill();g.restore();
 for(const s of[-1,1]){g.beginPath();g.roundRect(-74,s>0?96:-176,148,80,18);g.fillStyle='#3a3560';g.fill();g.lineWidth=13;g.strokeStyle=LN;g.stroke()}
 g.beginPath();g.roundRect(-144,-106,288,212,54);g.fillStyle='#ffc62e';g.fill();g.lineWidth=13;g.strokeStyle=LN;g.stroke();g.beginPath();g.roundRect(-116,-78,232,156,34);g.fillStyle='#2b0713';g.fill();g.lineWidth=10;g.stroke();g.save();g.clip();g.fillStyle='rgba(255,255,255,.12)';g.beginPath();g.moveTo(-116,-78);g.lineTo(20,-78);g.lineTo(-60,78);g.lineTo(-116,78);g.fill();g.restore();
 g.font='118px AB';g.textAlign='center';g.textBaseline='middle';g.save();g.shadowColor='#ff2a2a';g.shadowBlur=26;g.fillStyle='#ff5a4a';g.fillText(t,0,8);g.restore();g.beginPath();g.roundRect(142,-30,26,60,10);g.fillStyle='#ff4d3d';g.fill();g.lineWidth=11;g.strokeStyle=LN;g.stroke();g.restore()}
function mochila(x,y,e,a){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);cv('M-34 -78C-34 -118 34 -118 34 -78',null,30);cv('M-34 -78C-34 -118 34 -118 34 -78',null,12,'#e0355a');cv('M-78 -40C-78 -84 78 -84 78 -40V74C78 98 -78 98 -78 74Z','#ff4d73',11);cv('M-52 14H52V76H-52Z','#d92f57',10);cv('M-52 34H52M0 34V50',null,9);cv('M-58 -44C-40 -60 0 -62 20 -60',null,9,'#ff9db2');g.restore()}
function livro(x,y,e,a,c,c2){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);cv('M0 -44C-40 -70 -90 -64 -104 -52V52C-90 40 -40 36 0 60C40 36 90 40 104 52V-52C90 -64 40 -70 0 -44Z',c,11);cv('M0 -40C-36 -60 -76 -58 -90 -50V36C-70 28 -34 28 0 48C34 28 70 28 90 36V-50C76 -58 36 -60 0 -40Z','#fffdf5',7);cv('M0 -40V48M-70 -30C-50 -34 -34 -30 -20 -24M-70 -6C-50 -10 -34 -6 -20 0M70 -30C50 -34 34 -30 20 -24M70 -6C50 -10 34 -6 20 0',null,7,c2);g.restore()}
function lapis(x,y,e,a,c){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);pt([[-70,-14],[50,-14],[50,14],[-70,14]],c,9);pt([[50,-14],[84,0],[50,14]],'#ffe3b8',9);pt([[72,-5],[84,0],[72,5]],LN);pt([[-94,-14],[-70,-14],[-70,14],[-94,14]],'#ff9db2',9);g.restore()}
function maca(x,y,e){g.save();g.translate(x,y);g.scale(e,e);cv('M0 -26C-50 -52 -66 10 -38 40C-24 56 -10 46 0 46C10 46 24 56 38 40C66 10 50 -52 0 -26Z','#ff4438',10);cv('M0 -26C2 -44 10 -54 20 -58',null,10);cv('M-32 -4C-30 -18 -22 -22 -16 -22',null,8,'#ffb0a6');g.restore()}
CENA.corredor=()=>{const vx=1110,vy=470; // ponto de fuga
 const q=(x,y,k)=>[vx+(x-vx)*k,vy+(y-vy)*k],kf=.20;
 pt([[0,0],[W,0],q(W,0,kf),q(0,0,kf)],lg(0,0,0,vy,'#3a2fa8','#7f6bff'));pt([[0,H],[W,H],q(W,H,kf),q(0,H,kf)],lg(0,vy,0,H,'#ffcf8a','#f29a4a'));pt([[0,0],q(0,0,kf),q(0,H,kf),[0,H]],'#ffe3a6');pt([[W,0],q(W,0,kf),q(W,H,kf),[W,H]],'#ffd58a');
 const ks=[1,.80,.645,.52,.42,.34,.275,.225,.20];
 // piso xadrez
 for(let i=0;i<ks.length-1;i++)for(let j=0;j<8;j++)if((i+j)%2){const a=j/8*W,b=(j+1)/8*W;pt([q(a,H,ks[i]),q(b,H,ks[i]),q(b,H,ks[i+1]),q(a,H,ks[i+1])],'rgba(200,90,40,.28)')}
 // armários dos dois lados
 for(const[X,c1,c2]of[[0,'#4fc29f','#38a585'],[W,'#45b492','#2f9676']])for(let i=0;i<ks.length-1;i++){const a=ks[i],b=ks[i+1],y0=H*.14,y1=H*.90;for(let h=0;h<2;h++){const ya=y0+(y1-y0)*h/2,yb=y0+(y1-y0)*(h+1)/2;pt([q(X,ya,a),q(X,ya,b),q(X,yb,b),q(X,yb,a)],(i+h)%2?c1:c2,Math.max(3,10*a));for(let s=0;s<3;s++){const m=a+(b-a)*.28,n=a+(b-a)*.72,y=ya+(yb-ya)*(.16+s*.07);pt([q(X,y,m),q(X,y,n)],null,Math.max(2,8*a))}const m=a+(b-a)*.82,p=q(X,ya+(yb-ya)*.55,m);bola(p[0],p[1],11*a,LN);bola(p[0],p[1],7*a,'#ffc93c')}}
 // lâmpadas
 for(let i=0;i<ks.length-1;i+=2){pt([q(W*.38,0,ks[i]*.97),q(W*.62,0,ks[i]*.97),q(W*.62,0,ks[i+1]),q(W*.38,0,ks[i+1])],'#fffbe0',Math.max(3,9*ks[i]))}
 // porta clara ao fundo
 pt([q(0,0,kf),q(W,0,kf),q(W,H,kf),q(0,H,kf)],'#ffe9b0',7);com({shadowColor:'#fff6cf',shadowBlur:80},()=>pt([[vx-70,vy-46],[vx+70,vy-46],[vx+70,q(0,H,kf)[1]],[vx-70,q(0,H,kf)[1]]],'#fffef2',7));
 raios(vx,vy,56,330,1700,'rgba(255,255,255,.30)',5,.011);g.fillStyle=rg(vx,vy,1200,'rgba(255,250,210,.35)','rgba(255,240,200,0)','rgba(40,10,90,.42)');g.fillRect(0,0,W,H);
 // coisas dele voando
 mochila(1640,300,1.55,.5);livro(1560,700,1.25,-.5,'#4a7bff','#9bb4ff');livro(500,170,1.0,.35,'#38c172','#9bdcb5');lapis(1790,560,1.1,-.7,'#ffd21f');lapis(700,150,.9,.6,'#ff7ab0');maca(1330,120,1.05);folha(1800,860,1.5,.5);folha(110,560,1.2,-.4);folha(660,360,.9,.7);folha(1480,960,1.1,-.6);
 per('garoto_ponta',1085,-215,1240,{b:'#fffbe0',bb:60,r:2.94});
 per('expl_puxa',492,408,1120,{b:'#fffbe0',bb:34});
};
CENA.quadra=()=>{ // vista de cima: ele lá no alto, a escola inteira olhando
 const cx=960,cy=600;g.fillStyle=rg(cx,cy,1150,'#ffe9a8','#ffd27a','#e8a04a','#8a4a4a');g.fillRect(0,0,W,H);for(let i=-3;i<16;i++)pt([[i*150,0],[i*150+6,0],[cx+(i*150-cx)*.72+4,H],[cx+(i*150-cx)*.72,H]],'rgba(120,50,20,.35)');
 g.lineWidth=16;g.strokeStyle='#fffdf5';g.beginPath();g.ellipse(cx,cy,600,360,0,0,7);g.fillStyle='#2a86e8';g.fill();g.stroke();g.beginPath();g.moveTo(0,cy);g.lineTo(W,cy);g.stroke();g.beginPath();g.ellipse(cx,cy,190,112,0,0,7);g.fillStyle='#1f62c4';g.fill();g.stroke();
 // plateia em volta, todo mundo olhando para cima
 const R=rnd(5),peles=['#ffd9b0','#e0a070','#a8683f','#f2c39a','#7d4a2f'],cab=['#3a2418','#1f1a2b','#a8552a','#e0a63a','#5a2f6b'],rou=['#4a7bff','#38c172','#ff5f97','#ffd21f','#9b5de5','#35d0e6','#ff6b4a'];
 const L=[];for(const[rx,ry,n,o]of[[760,440,30,0],[960,560,36,.1],[1160,690,42,.05]])for(let i=0;i<n;i++){const a=(i+o)/n*6.283;L.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry,.78+ry/900])}L.sort((a,b)=>a[1]-b[1]);
 for(const[x,y,e]of L){const i=Math.floor(R()*97),d=Math.atan2(cy-y,cx-x),lx=Math.cos(d)*9,ly=Math.sin(d)*8;g.save();g.translate(x,y);g.scale(e*1.12,e*1.12);cv('M-46 66C-46 22 46 22 46 66V96H-46Z',rou[i%7],8);if(i%3===0){cv('M-40 50L-62 -4M40 50L62 -4',null,26);cv('M-40 50L-62 -4M40 50L62 -4',null,13,rou[i%7]);bola(-62,-8,12,peles[i%5]);bola(62,-8,12,peles[i%5])}bola(0,0,46,LN);bola(0,0,39,cab[i%5]);g.save();g.beginPath();g.arc(0,0,39,0,7);g.clip();g.beginPath();g.ellipse(lx*1.0,ly*1.0+7,33,31,0,0,7);g.fillStyle=peles[i%5];g.fill();g.restore();for(const s of[-1,1]){bola(lx*1.5+s*13,ly*1.4+1,9.5,'#fff');bola(lx*1.8+s*13,ly*1.8+1,5,LN)}g.beginPath();g.ellipse(lx*1.5,ly*1.4+19,6,8+i%3,0,0,7);g.fillStyle='#7a2226';g.fill();g.restore()}
 // cesta lá embaixo, à direita
 g.save();g.translate(1500,640);pt([[60,-150],[200,-110],[200,60],[60,20]],'#fffdf5',11);pt([[90,-98],[160,-78],[160,2],[90,-18]],null,9,'#ff4d3d');for(const[l,c]of[[34,LN],[16,'#ff5a2e']]){g.beginPath();g.ellipse(0,0,92,48,.1,0,7);g.lineWidth=l;g.strokeStyle=c;g.stroke()}for(let i=0;i<7;i++){const a=i/6*3.1;cv(`M${Math.cos(a)*84} ${Math.sin(a)*42+8}L${Math.cos(a)*42} ${118+Math.sin(a)*14}`,null,7,'#fff')}g.restore();
 // sombra dele no chão e vento
 g.beginPath();g.ellipse(cx,cy+10,120,58,0,0,7);g.fillStyle='rgba(60,15,40,.55)';g.fill();g.fillStyle=rg(cx,cy-60,1200,'rgba(255,240,190,.30)','rgba(255,220,160,0)','rgba(50,8,60,.62)');g.fillRect(0,0,W,H);raios(cx,cy,64,470,1700,'rgba(255,255,255,.42)',7,.010);
 g.save();g.translate(520,820);bola(0,0,78,LN);bola(0,0,68,'#ff8a2e');cv('M-68 0H68M0 -68V68M-48 -48C-16 -18 -16 18 -48 48M48 -48C16 -18 16 18 48 48',null,8);g.restore();
 per('garoto_topo',990,20,1180,{b:'#fffbe0',bb:70});
};
window.thumb=async(nome,im)=>{await document.fonts.load('40px AB');for(const k in im)if(!I[k]){const i=new Image;i.src=im[k];await i.decode();I[k]=i}const k=document.createElement('canvas');W=k.width=1920;H=k.height=1080;g=k.getContext('2d');g.imageSmoothingQuality='high';CENA[nome]();FIM[nome]();return k.toDataURL('image/png')};
const FIM={corredor(){relogio(196,186,1.02,-.14,'03');},quadra(){relogio(345,300,1.35,-.12,'03')}};
"""
im = {p.stem: "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode() for p in D.glob("*.png")}
f = base64.b64encode((R / "assets/fontes/ArchivoBlack-Regular.ttf").read_bytes()).decode()
with sync_playwright() as pw:
    b = pw.chromium.launch(); g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e))); g.set_content(f"<style>@font-face{{font-family:AB;src:url(data:font/ttf;base64,{f})}}</style><script>{JS}</script>"); assert not er, er
    for n in ("corredor", "quadra"): Image.open(io.BytesIO(base64.b64decode(g.evaluate("([n,i])=>thumb(n,i)", [n, im]).split(",")[1]))).convert("RGB").save(S / f"longo_gravidade_{n}.jpg", quality=93)
    b.close()
