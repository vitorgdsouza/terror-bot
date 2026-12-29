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
function relogio(x,y,e,a,t,k){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);g.save();g.shadowColor=t==='10'?'#5dffb0':'#ff3b3b';g.shadowBlur=70;g.fillStyle=LN;g.beginPath();g.roundRect(-150,-112,300,224,58);g.fill();g.restore();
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
// ---- linguagem de thumb de história: piada em 1 segundo, palavra grande inclinada com contorno em 2 cores, seta, cenário rico
function grito(t,x,y,tam,cor,fora,rot=-.05,al='center'){g.save();g.translate(x,y);g.rotate(rot);g.transform(1,0,-.20,1,0,0);g.font=`${tam}px AB`;g.textAlign=al;g.lineJoin='round';g.save();g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=22;g.shadowOffsetY=12;g.lineWidth=tam*.42;g.strokeStyle=fora;g.strokeText(t,0,0);g.restore();g.lineWidth=tam*.19;g.strokeStyle=LN;g.strokeText(t,0,0);if(t.endsWith('O')){const w=g.measureText(t).width,o=g.measureText('O').width;g.fillStyle=LN;g.beginPath();g.ellipse((al==='center'?w/2:w)-o/2,-tam*.36,o*.17,tam*.2,0,0,7);g.fill()}const q=g.createLinearGradient(0,-tam*.75,0,0);cor.forEach((c,i)=>q.addColorStop(i/(cor.length-1),c));g.fillStyle=q;g.fillText(t,0,0);g.restore()}
function chave(x,y,e,a,lig){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);g.save();g.shadowColor=lig?'#3dff7a':'#ff2b3d';g.shadowBlur=55;g.beginPath();g.roundRect(-190,-78,380,156,78);g.fillStyle='#fff';g.fill();g.restore();g.beginPath();g.roundRect(-176,-64,352,128,64);g.fillStyle=lg(0,-64,0,64,lig?'#7dff9c':'#ff6a6f',lig?'#18b84f':'#d1122e');g.fill();g.lineWidth=13;g.strokeStyle=LN;g.stroke();const X=lig?108:-108;bola(X,0,58,LN);bola(X,0,47,'#fff');g.beginPath();g.ellipse(X-10,-14,24,15,-.4,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(X,0,47,.3,2.8);g.fillStyle='rgba(60,60,110,.18)';g.fill();g.font='92px AB';g.textAlign='center';g.textBaseline='middle';g.lineWidth=16;g.strokeStyle=LN;g.lineJoin='round';g.strokeText(lig?'ON':'OFF',lig?-48:52,7);g.fillStyle='#fff';g.fillText(lig?'ON':'OFF',lig?-48:52,7);g.restore()}
function seta(d,px,py,a,cor){const f=(e,c)=>{cv(d,null,30+e,c);g.save();g.translate(px,py);g.rotate(a);pt([[-14,-46],[72,0],[-14,46]],c,e,c);g.restore()};f(44,'#ffffff');f(26,LN);f(0,cor)}
function nuv(x,y,e,c1='#ffffff',c2='#a9d6ff',c3='#2c6fc9'){g.save();g.translate(x,y);g.scale(e,e);const b=[[-190,10,52],[-120,-26,72],[-30,-62,98],[72,-36,80],[150,0,60],[210,20,38]];for(const[a,c,r]of b)bola(a,c,r+7,c3);g.fillStyle=c3;g.fillRect(-235,6,480,62);for(const[a,c,r]of b)bola(a,c,r,c2);g.fillStyle=c2;g.fillRect(-228,6,466,55);g.save();g.beginPath();g.rect(-300,-200,600,262);g.clip();for(const[a,c,r]of b)bola(a-8,c-14,r*.9,c1);g.restore();g.restore()}
function arvore(x,y,e,s,c=['#1e8f45','#3cc05a','#a5f07a']){g.save();g.translate(x,y);g.scale(e,e);cv('M-20 0C-12 -70 -16 -120 -30 -170H34C16 -120 14 -70 24 0Z','#8a4b2c',10);massa([[-90,-210,72],[-20,-260,92],[72,-225,80],[110,-170,60],[-110,-160,58],[0,-170,86]],c[1],c[0],c[2],20);const R=rnd(s);for(let i=0;i<16;i++){const a=R()*6.28,r=R()*110;cv(`M${Math.cos(a)*r} ${-205+Math.sin(a)*r*.7}q8 -12 18 -4`,null,6,i%2?c[0]:c[2])}g.restore()}
function gente(x,y,e,i,R){ // plateia da rua: corpo, braço para cima ou celular, cara de "não acredito" olhando para o alto à esquerda
 const P=['#ffd3a8','#d99a6a','#a5683f','#f0bd90','#7c4a2e'],C=['#33211a','#1c1828','#b0592c','#e6ab3c','#5b3170'],V=['#3f7bff','#2fc46d','#ff5a96','#ffcf2e','#a062f0','#2ed0e6','#ff6b45'],p=P[i%5],c=C[(i*3)%5],v=V[(i*5)%7];g.save();g.translate(x,y);g.scale(e,e);
 cv('M-56 130C-60 60 -34 44 0 44C34 44 60 60 56 130Z',v,9);cv('M-50 128C-54 80 -40 60 -22 54',null,8,'rgba(255,255,255,.35)');const up=i%3;if(up<2)for(const s of up?[1]:[-1,1]){cv(`M${s*48} 80L${s*76} ${-4-up*14}`,null,34);cv(`M${s*48} 80L${s*76} ${-4-up*14}`,null,19,v);bola(s*77,-12-up*14,17,LN);bola(s*77,-12-up*14,10.5,p)}if(up===1){g.save();g.translate(80,-54);g.rotate(-.12);g.beginPath();g.roundRect(-19,-32,38,62,8);g.fillStyle='#2b2f52';g.fill();g.lineWidth=8;g.strokeStyle=LN;g.stroke();g.fillStyle='#8fe6ff';g.fillRect(-11,-23,22,42);g.restore()}
 bola(0,0,54,LN);bola(0,0,46,c);if(i%4===1){bola(-46,-22,26,LN);bola(46,-22,26,LN);bola(-46,-22,18,c);bola(46,-22,18,c)}g.save();g.beginPath();g.arc(0,0,46,0,7);g.clip();g.beginPath();g.ellipse(-6,10,40,38,0,0,7);g.fillStyle=p;g.fill();g.beginPath();g.ellipse(26,30,30,40,.3,0,7);g.fillStyle='rgba(80,20,70,.18)';g.fill();g.restore();
 for(const s of[-1,1]){bola(-9+s*15,-1,12.5,LN);bola(-9+s*15,-1,10.5,'#fff');bola(-12+s*15,-5,5.4,LN);cv(`M${-9+s*15-10} -19q10 -7 19 0`,null,5.5)}g.beginPath();g.ellipse(-9,22,8.5,10+i%3*2,0,0,7);g.fillStyle='#7a1f2c';g.fill();g.lineWidth=5;g.strokeStyle=LN;g.stroke();g.restore()}
CENA.briga=()=>{
 // céu
 g.fillStyle=lg(0,0,0,760,'#0a5fe6','#2aa0ff','#8fdcff','#e9fbff');g.fillRect(0,0,W,H);
 g.save();g.globalCompositeOperation='screen';for(let i=0;i<18;i++){const a=i/18*6.283+.1,w=.05+.035*(i%3);const q=g.createRadialGradient(120,70,60,120,70,1500);q.addColorStop(0,'rgba(255,240,150,.75)');q.addColorStop(1,'rgba(255,240,150,0)');g.fillStyle=q;g.beginPath();g.moveTo(120,70);g.lineTo(120+Math.cos(a-w)*1700,70+Math.sin(a-w)*1700);g.lineTo(120+Math.cos(a+w)*1700,70+Math.sin(a+w)*1700);g.fill()}g.restore();g.fillStyle=rg(120,70,330,'#ffffff','#fff3a0','rgba(255,225,90,0)');g.fillRect(0,0,600,500);
 nuv(1000,250,.75);nuv(1820,360,.95);nuv(250,470,.8);
 // escola
 pt([[700,770],[700,430],[1010,430],[1010,380],[1120,300],[1230,380],[1230,430],[2000,430],[2000,770]],lg(0,300,0,770,'#ffb35e','#f0803a'),10);pt([[680,430],[1010,430],[1010,462],[680,462]],'#c2452c',9);pt([[1230,430],[2000,430],[2000,462],[1230,462]],'#c2452c',9);pt([[985,392],[1120,280],[1255,392],[1232,412],[1120,318],[1008,412]],'#c2452c',10);bola(1120,392,40,LN);bola(1120,392,31,'#fffbe6');cv('M1120 392V368M1120 392L1136 402',null,6);
 for(let j=0;j<2;j++)for(let i=0;i<11;i++){const x=735+i*112,y=492+j*130;if(x>985&&x<1200&&j)continue;g.fillStyle=LN;g.fillRect(x-7,y-7,82,96);g.fillStyle=lg(x,y,x+68,y+82,'#d8f6ff','#5cc3f2');g.fillRect(x,y,68,82);pt([[x+8,y+82],[x+42,y],[x+58,y],[x+24,y+82]],'rgba(255,255,255,.6)');g.fillStyle=LN;g.fillRect(x+31,y,6,82);g.fillRect(x-12,y+86,92,9)}
 arvore(560,800,1.45,3);arvore(80,810,1.7,5);arvore(1890,800,1.5,8);arvore(320,800,1.1,9,['#2a8f7a','#46c9a0','#b6ffd0']);
 // grade
 g.save();g.globalAlpha=.8;for(let i=0;i<60;i++){cv(`M${i*46-300} 800L${i*46-160} 660M${i*46-160} 800L${i*46-300} 660`,null,4,'#e8f4ff')}g.restore();cv('M-20 660H1940',null,18);cv('M-20 660H1940',null,8,'#dfeaf7');
 // quadra
 g.fillStyle=lg(0,780,0,H,'#ff9d4a','#f27a2c','#c9501f');g.fillRect(0,780,W,300);cv('M-20 780H1940',null,11);cv('M-40 905C400 850 1500 850 1960 905',null,16,'#fff4e0');cv('M760 790L520 1090M1180 790L1440 1090',null,16,'#fff4e0');{const R=rnd(2);g.globalAlpha=.25;for(let i=0;i<60;i++)cv(`M${R()*W} ${800+R()*280}h${30+R()*90}`,null,5,i%2?'#ffd09a':'#9c3a14');g.globalAlpha=1}
 // cesta: ele está ACIMA dela
 cv('M330 1080V520',null,46);cv('M330 1080V520',null,27,'#8c9bc0');cv('M324 1070V530',null,7,'#dfe8ff');pt([[372,500],[610,470],[610,668],[372,690]],lg(372,470,610,690,'#ffffff','#cfe3f5'),12);pt([[440,566],[546,554],[546,640],[440,650]],null,11,'#ef3b3b');for(const[l,c]of[[34,LN],[17,'#ff5a26']]){g.beginPath();g.ellipse(520,688,92,26,-.05,0,7);g.lineWidth=l;g.strokeStyle=c;g.stroke()}for(let i=0;i<8;i++){const a=i/7*Math.PI;cv(`M${520+Math.cos(a)*88} ${694+Math.sin(a)*22}L${520+Math.cos(a)*48} ${800+Math.sin(a)*10}`,null,7,'#fff')}cv('M446 740Q520 772 594 738M462 778Q520 802 578 776',null,6,'#fff');
 // plateia
 {const R=rnd(4),L=[];for(let i=0;i<12;i++)L.push([640+i*118+R()*20,770+R()*18,.80,i]);for(let i=0;i<11;i++)L.push([590+i*136+R()*24,850+R()*20,1.0,i+13]);L.forEach(q=>gente(...q,R))}
 g.fillStyle=lg(0,840,0,H,'rgba(120,30,20,0)','rgba(120,30,20,.55)');g.fillRect(0,840,W,240);
 // sombra dele no chão e vento do soco
 g.beginPath();g.ellipse(560,985,240,30,0,0,7);g.fillStyle='rgba(90,20,30,.5)';g.fill();
 for(const[d,l]of[['M1330 790C1210 760 1110 690 1070 590',30],['M1270 830C1130 790 1040 720 1000 640',18],['M1370 745C1290 720 1220 680 1180 620',14]]){cv(d,null,l+14,'#1f7fd8');cv(d,null,l,'#ffffff')}
 // quem reage
 per('valentao_soco',1465,232,985,{b:'#ffffff',bb:26});
 for(const[x,y,r,a]of[[1300,470,17,-.7],[1690,420,20,.8],[1735,500,14,1.1],[1270,560,13,-1]])gota(x,y,r,a,'#8fe4ff');
 g.save();g.translate(1745,330);g.scale(1.1,1.1);for(const[l,c]of[[34,LN],[17,'#ff2f3f']])cv('M-12 -44Q-10 -12 -44 -12M12 -44Q10 -12 44 -12M-12 44Q-10 12 -44 12M12 44Q10 12 44 12',null,l,c);g.restore();
 nuv(1300,1085,.62,'#fff0d6','#ffcf96','#7a2f1c');nuv(1660,1092,.72,'#fff0d6','#ffcf96','#7a2f1c');
 per('cacula_festa',205,705,440,{b:'#ffffff',bb:22,r:-.06});for(const[x,y,x2,y2]of[[52,742,14,708],[342,736,378,700]]){cv(`M${x} ${y}L${x2} ${y2}`,null,30);cv(`M${x} ${y}L${x2} ${y2}`,null,14,'#ffe13a')}
 // ele, folgado
 g.save();g.globalCompositeOperation='screen';g.fillStyle=rg(520,330,560,'rgba(120,235,255,.85)','rgba(90,200,255,.35)','rgba(90,200,255,0)');g.fillRect(0,0,1200,900);g.restore();
 for(const[rx,ry,al]of[[500,70,.95],[400,48,.7]]){g.beginPath();g.ellipse(520,590+(al<.8?26:0),rx*.8,ry*.6,0,0,7);g.lineWidth=11;g.strokeStyle=`rgba(255,255,255,${al})`;g.setLineDash([70,34]);g.stroke();g.setLineDash([])}
 per('garoto_deita',505,52,555,{b:'#ffffff',bb:34});
 relogio(652,268,.40,-.42,'10');
 maca(1000,640,.85);
};
CENA.briga_fim=()=>{grito('GRAVIDADE',1425,146,134,['#ffffff','#fff27a','#ffc21a'],'#1553e8',-.035);grito('ZERO',1128,318,158,['#ffffff','#ffffff','#ffd0d0'],'#e8152e',-.035);seta('M880 262C872 198 838 172 798 192',790,197,2.62,'#ffe13a')};
// foco: 2 personagens e 1 relógio. Ele não percebeu que acabou o tempo; quem olha a thumb percebeu
CENA.foco=()=>{
 // fundo desfocado: só cor, luz e a cesta como pista de altura
 const k=document.createElement('canvas');k.width=W;k.height=H;const G=g;g=k.getContext('2d');
 g.fillStyle=lg(0,0,0,H,'#0b3fd0','#1b86ff','#6fd0ff');g.fillRect(0,0,W,H);nuv(220,820,1.5);nuv(1120,250,1.0);nuv(1700,560,1.5);pt([[-20,930],[W+20,880],[W+20,H+20],[-20,H+20]],'#ff8a2e');
 g=G;g.save();g.filter='blur(16px)';g.drawImage(k,-30,-30,W+60,H+60);g.restore();
 raios(620,380,40,420,2000,'rgba(255,255,255,.16)',4,.024);
 g.fillStyle=rg(600,380,760,'rgba(190,245,255,.95)','rgba(120,215,255,.45)','rgba(120,215,255,0)');g.fillRect(0,0,W,H);g.fillStyle=rg(900,470,1300,'rgba(5,15,80,0)','rgba(5,15,80,0)','rgba(5,12,70,.72)');g.fillRect(0,0,W,H);
 per('valentao_espera',1475,368,1130,{b:'#ffffff',bb:30});
 for(const[y,rx,al]of[[720,430,.9],[764,330,.6],[802,230,.35]]){g.beginPath();g.ellipse(560,y,rx,24,0,0,7);g.lineWidth=13;g.strokeStyle=`rgba(255,255,255,${al})`;g.stroke()}
 per('garoto_deita',585,34,670,{b:'#ffffff',bb:40});
};
CENA.foco_fim=()=>{const x=812,y=292;for(const[r,a]of[[178,.9],[222,.5],[266,.25]]){g.beginPath();g.arc(x,y,r,-1.25,.35);g.lineWidth=17;g.strokeStyle=`rgba(255,40,60,${a})`;g.lineCap='round';g.stroke()}relogio(x,y,.80,-.16,'01');
 grito('GRAVIDADE',1470,150,122,['#ffffff','#fff27a','#ffc21a'],'#1238b8',-.03);grito('ZERO',1480,322,180,['#ffffff','#ffffff','#ffd0d0'],'#e8152e',-.03)};
// ---- versões com foco das duas primeiras: o cenário vai para trás, desfocado, e sobra o que importa
function fundoDe(cena,ate,blur){const t=CENA[cena].toString(),c=t.slice(t.indexOf('{')+1,t.indexOf(ate)),k=document.createElement('canvas');k.width=W;k.height=H;const G=g;g=k.getContext('2d');eval('(()=>{'+c+'\n})()');g=G;g.save();g.filter=`blur(${blur}px)`;g.drawImage(k,-24,-14,W+48,H+28);g.restore()}
function alarme(x,y,e,a,t,ini,fim){for(const[r,al]of[[205,.95],[256,.55],[307,.28]]){g.beginPath();g.arc(x,y,r*e,ini,fim);g.lineWidth=20*e;g.strokeStyle=`rgba(255,40,60,${al})`;g.lineCap='round';g.stroke()}relogio(x,y,e,a,t)}
CENA.corredor2=()=>{fundoDe('corredor','// coisas dele voando',7);g.save();g.globalCompositeOperation='saturation';g.fillStyle='rgba(0,200,120,.45)';g.fillRect(0,0,W,H);g.restore();
 g.fillStyle=rg(985,650,1250,'rgba(255,248,200,.62)','rgba(255,225,150,.04)','rgba(20,6,80,.72)');g.fillRect(0,0,W,H);raios(985,690,34,420,1900,'rgba(255,255,255,.20)',6,.018);
 mochila(1800,150,1.0,.5);
 per('garoto_ponta',1330,-262,1370,{b:'#ffffff',bb:44,r:2.94});per('expl_puxa',560,352,1230,{b:'#ffffff',bb:36})};
CENA.corredor2_fim=()=>{alarme(1122,505,.74,.35,'01',2.35,3.85);grito('GRAVIDADE',425,140,116,['#ffffff','#fff27a','#ffc21a'],'#1238b8',-.03);grito('ZERO',425,305,165,['#ffffff','#ffffff','#ffd0d0'],'#e8152e',-.03)};
CENA.briga2=()=>{fundoDe('briga','// sombra dele',7);
 g.fillStyle=rg(620,340,820,'rgba(200,245,255,.75)','rgba(150,220,255,.18)','rgba(150,220,255,0)');g.fillRect(0,0,W,H);g.fillStyle=rg(960,460,1300,'rgba(10,10,70,0)','rgba(10,10,70,.05)','rgba(10,8,60,.72)');g.fillRect(0,0,W,H);
 per('valentao_soco',1500,300,1200,{b:'#ffffff',bb:34});for(const[y,rx,al]of[[700,420,.9],[744,310,.55]]){g.beginPath();g.ellipse(540,y,rx,22,0,0,7);g.lineWidth=13;g.strokeStyle=`rgba(255,255,255,${al})`;g.stroke()}
 per('garoto_deita',560,40,650,{b:'#ffffff',bb:42})};
CENA.briga2_fim=()=>{alarme(778,290,.76,-.16,'01',-1.25,.30);grito('GRAVIDADE',1455,138,118,['#ffffff','#fff27a','#ffc21a'],'#1238b8',-.03);grito('ZERO',1250,300,160,['#ffffff','#ffffff','#ffd0d0'],'#e8152e',-.03)};
window.thumb=async(nome,im)=>{await document.fonts.load('40px AB');for(const k in im)if(!I[k]){const i=new Image;i.src=im[k];await i.decode();I[k]=i}const k=document.createElement('canvas');W=k.width=1920;H=k.height=1080;g=k.getContext('2d');g.imageSmoothingQuality='high';CENA[nome]();FIM[nome]();return k.toDataURL('image/png')};
const FIM={corredor2:()=>CENA.corredor2_fim(),briga2:()=>CENA.briga2_fim(),foco:()=>CENA.foco_fim(),briga:()=>CENA.briga_fim(),corredor(){relogio(196,186,1.02,-.14,'03');},quadra(){relogio(345,300,1.35,-.12,'03')}};
"""
im = {p.stem: "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode() for p in D.glob("*.png")}
f = base64.b64encode((R / "assets/fontes/ArchivoBlack-Regular.ttf").read_bytes()).decode()
with sync_playwright() as pw:
    b = pw.chromium.launch(); g = b.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e))); g.set_content(f"<style>@font-face{{font-family:AB;src:url(data:font/ttf;base64,{f})}}</style><script>{JS}</script>"); assert not er, er
    for n in (sys.argv[3:] or ("corredor", "quadra")): Image.open(io.BytesIO(base64.b64decode(g.evaluate("([n,i])=>thumb(n,i)", [n, im]).split(",")[1]))).convert("RGB").save(S / f"longo_gravidade_{n}.jpg", quality=93)
    b.close()
