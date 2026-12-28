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
// massa com contorno: várias bolas viram uma forma só (copa, moita)
function massa(b,c,c2,c3,dy=26){for(const[x,y,r]of b)bola(x,y,r+9,LN);for(const[x,y,r]of b)bola(x,y,r,c2);g.save();g.beginPath();for(const[x,y,r]of b){g.moveTo(x+r,y);g.arc(x,y,r,0,7)}g.clip();for(const[x,y,r]of b)bola(x-r*.10,y-dy,r*.93,c);for(const[x,y,r]of b){g.beginPath();g.ellipse(x-r*.34,y-r*.5,r*.30,r*.17,-.5,0,7);g.fillStyle=c3;g.fill()}g.restore()}
function plutao(x,y,r){g.save();g.translate(x,y);g.shadowColor='#fff2cf';g.shadowBlur=60;bola(0,0,r+8,LN);g.shadowBlur=0;bola(0,0,r,'#c98d66');g.beginPath();g.arc(0,0,r,0,7);g.clip();bola(-r*.18,-r*.16,r*.98,'#f0c79c');
 for(const[a,b,q]of[[-.55,-.62,.16],[.62,-.45,.12],[.78,.10,.09],[-.80,.05,.10]]){bola(a*r,b*r,q*r,'#cf9670');bola(a*r+3,b*r+4,q*r*.78,'#b97f5c')}
 g.save();g.translate(r*.22,r*.66);g.rotate(-.2);g.scale(r/100,r/100);cv('M0 34C-60 0 -52 -44 -22 -42C-8 -41 0 -30 0 -22C2 -32 12 -42 26 -41C56 -40 58 2 0 34Z','#fff4e2',5,'#d9a57e');g.restore();g.restore();
 // olhos enormes olhando para baixo, para o sorvete
 g.save();g.translate(x,y);for(const s of[-1,1]){g.beginPath();g.ellipse(s*r*.30-r*.02,-r*.12,r*.25,r*.31,0,0,7);g.fillStyle='#fff';g.fill();g.lineWidth=7;g.strokeStyle=LN;g.stroke();bola(s*r*.30+r*.07,r*.02,r*.145,LN);bola(s*r*.30+r*.02,-r*.04,r*.05,'#fff');cv(`M${s*r*.30-r*.2} ${-r*.52-(s>0?6:0)}Q${s*r*.30} ${-r*.74} ${s*r*.30+r*.18} ${-r*(s>0?.50:.58)}`,null,9)}
 cv(`M${-r*.12} ${r*.30}Q${r*.06} ${r*.26} ${r*.22} ${r*.30}Q${r*.18} ${r*.52} ${r*.04} ${r*.52}Q${-r*.10} ${r*.50} ${-r*.12} ${r*.30}Z`,'#7a1f35',6);cv(`M${r*.10} ${r*.46}q${r*.02} ${r*.2} ${r*.10} ${r*.2}q${r*.08} 0 ${r*.04} ${-r*.24}`,'#ff8aa5',5);g.restore()}
function nota(x,y,e,a,c,dupla){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);const d=dupla?'M-26 26V-34L30 -46V14':'M10 24V-44Q34 -34 30 -8';for(const[lw,k]of[[22,LN],[9,c]]){cv(d,null,lw,k)}for(const[X,Y]of dupla?[[-38,28],[18,16]]:[[-4,26]]){g.beginPath();g.ellipse(X,Y,20,15,-.35,0,7);g.fillStyle=c;g.fill();g.lineWidth=7;g.strokeStyle=LN;g.stroke()}g.restore()}
const petala=(x,y,e,a)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);cv('M0 -20C18 -14 18 12 0 20C-16 10 -16 -12 0 -20Z','#ff9ccb',5);g.restore()};
function capim(x,y,e=1,c='#157a49'){g.save();g.translate(x,y);g.scale(e,e);cv('M-26 4L-20 -22L-8 -4L0 -34L9 -4L22 -20L26 4Z',c);g.restore()}
function flor(x,y,e,c){g.save();g.translate(x,y);g.scale(e,e);for(let i=0;i<5;i++){const a=i*1.257;bola(Math.cos(a)*13,Math.sin(a)*13,13.5,LN)}for(let i=0;i<5;i++){const a=i*1.257;bola(Math.cos(a)*12,Math.sin(a)*12,9.5,c)}bola(0,0,8,'#ffe066');g.restore()}
function banana(x,y,e,a){g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);cv('M-6 40C-34 10 -30 -34 4 -56L14 -50C2 -22 6 8 24 30C16 44 2 46 -6 40Z','#ffe14a',7);cv('M-6 8Q-30 14 -40 40M10 14Q26 24 44 26',null,20);cv('M-6 8Q-30 14 -40 40M10 14Q26 24 44 26',null,9,'#f2b62a');g.restore()}
function banner(){W=2560;H=1440;
 // céu de fim de tarde virando noite
 g.fillStyle=lg(0,0,0,900,'#22126b','#5a2cc4','#c04be0','#ff7fae','#ffc27a','#fff0b0');g.fillRect(0,0,W,H);g.fillStyle=lg(0,0,W,0,'rgba(30,160,255,.75)','rgba(60,150,255,.25)','rgba(60,30,160,0)','rgba(50,16,130,.62)');g.fillRect(0,0,W,900);
 raios(1180,880,44,260,2100,'rgba(255,250,210,.20)',4,.026);meioTom(0,0,W,460,22,'rgba(20,8,90,.30)',(x,y)=>Math.max(0,1-y/400)*.85);
 {const R=rnd(8);for(let i=0;i<120;i++){const x=R()*W,y=R()*560;if(x<900&&R()<.6)continue;bola(x,y,1.5+R()*3.6,'#fff7d8')}for(const[x,y,e]of[[1010,120,1],[1330,330,.7],[1130,300,.6],[2290,130,1],[2480,470,.7],[700,90,.8]])pt([[x,y-26*e],[x+6*e,y-6*e],[x+26*e,y],[x+6*e,y+6*e],[x,y+26*e],[x-6*e,y+6*e],[x-26*e,y],[x-6*e,y-6*e]],'#fffbe6')}
 com({},()=>{g.save();g.translate(960,215);g.rotate(-.32);cv('M-150 0C-150 -46 150 -46 150 0',null,30);cv('M-150 0C-150 -46 150 -46 150 0',null,15,'#ffd98a');bola(0,0,82,LN);bola(0,0,73,'#3f8df0');g.save();g.beginPath();g.arc(0,0,73,0,7);g.clip();bola(-14,-14,72,'#6fc0ff');cv('M-80 -22Q0 0 80 -26M-80 18Q0 40 80 14',null,10,'#bfe8ff');g.restore();cv('M-150 0C-150 46 150 46 150 0',null,30);cv('M-150 0C-150 46 150 46 150 0',null,15,'#ffd98a');g.restore()});
 nuvem(300,300,1.25,'#ffffff','#bfe0ff');nuvem(700,250,.6,'#ffe9f3','#f7b9da');nuvem(40,560,.8,'#ffffff','#ffd3e2');nuvem(1240,190,.75,'#ffd9ec','#e58fd0');nuvem(2440,300,.9,'#9a63ea','#6c3dc6');
 // montanhas de gelo e escola ao longe
 for(const[x,w,h]of[[90,460,250],[430,420,330],[720,380,230]])gelo(x,850,w,h);
 pt([[2050,900],[2050,640],[2230,640],[2230,585],[2300,530],[2370,585],[2370,640],[2640,640],[2640,900]],'#43239c',9);bola(2300,598,30,LN);bola(2300,598,23,'#fff6d0');cv('M2300 598V581M2300 598L2288 606',null,5);for(let j=0;j<2;j++)for(let i=0;i<7;i++){g.fillStyle=LN;g.fillRect(2082+i*76,672+j*88,46,60);g.fillStyle=(i*3+j)%4?'#ffd95e':'#2b1670';g.fillRect(2088+i*76,678+j*88,34,48)}
 // lago à esquerda
 pt([[-20,838],[1500,838],[1500,1460],[-20,1460]],lg(0,838,0,1300,'#5fe0f2','#1fa8e0','#1573c4'),9);for(const[x,y,l]of[[60,880,150],[420,868,120],[640,905,90],[30,1010,110],[250,1120,160],[60,1240,220],[420,1290,150]])cv(`M${x} ${y}h${l}`,null,8,'#d8fbff');
 // colina
 cv('M430 1440C480 1180 470 1010 620 950C860 880 1180 868 1420 872C1800 872 2200 900 2560 868V1440Z','#49c96b',11);cv('M452 1440C520 1200 500 1050 650 988C880 930 1180 915 1430 920C1800 925 2200 950 2560 922V1440Z','#2fae62');cv('M700 1440C900 1230 1300 1150 1700 1180C2050 1200 2350 1250 2560 1200V1440Z','#1f9156');
 cv('M432 1440C480 1180 470 1010 620 950C640 942 660 936 690 930C560 1010 560 1200 520 1440Z','#ffe3a1',0);cv('M430 1440C480 1180 470 1010 620 950',null,11);
 // árvore de algodão-doce
 const br='#8a4b3a',br2='#5f2f33';
 cv('M1560 960C1640 900 1650 800 1640 690C1632 600 1610 520 1560 440L1760 420C1740 520 1738 640 1748 740C1758 860 1790 920 1880 962C1790 950 1740 960 1700 990C1660 955 1620 950 1560 960Z',br,11);cv('M1700 985C1668 900 1690 700 1690 430L1758 424C1740 520 1738 640 1748 740C1758 860 1790 920 1876 960C1790 950 1740 960 1700 985Z',br2);cv('M1645 700Q1660 760 1650 830M1668 560Q1676 620 1668 660',null,8,br2);
 cv('M1650 742C1560 728 1460 716 1340 720C1322 722 1322 742 1342 746C1460 752 1560 772 1650 800Z',br,10);cv('M1646 780C1560 756 1460 742 1350 740C1460 752 1560 772 1648 796Z',br2);
 cv('M1735 560C1850 520 2050 510 2330 528C2352 530 2352 552 2330 554C2080 548 1880 568 1742 640Z',br,10);cv('M1742 622C1880 556 2080 540 2326 550C2080 548 1880 568 1742 636Z',br2);
 massa([[1290,330,120],[1420,210,170],[1620,120,210],[1860,130,200],[2060,230,170],[2220,350,130],[1960,380,130],[1740,360,170],[1530,370,150],[1400,400,100],[2110,420,90]],'#ff7dbb','#d43f97','#ffc1e0',30);meioTom(1200,300,1150,230,20,'rgba(120,10,90,.30)',(x,y)=>0);
 // ---- elenco, cada um na sua
 const az='rgba(255,255,255,.75)';
 // camela no lago
 g.save();g.beginPath();g.rect(0,0,W,905);g.clip();per('camela',150,520,640,{b:az});g.restore();for(const[r,a]of[[175,.9],[225,.5]]){g.beginPath();g.ellipse(135,903,r,r*.16,0,0,7);g.lineWidth=8;g.strokeStyle=`rgba(230,253,255,${a})`;g.stroke()}
 // leão de óculos na boia de gelo
 cv('M150 985C175 950 575 930 625 968C640 1000 575 1050 395 1056C235 1058 135 1030 150 985Z','#eafaff',10);cv('M157 1000C235 1030 495 1040 625 982C625 1010 555 1050 395 1056C245 1058 149 1036 157 1000Z','#93d6f3');per('leao_deita',335,612,395,{b:az});
 plutao(1003,600,82);
 // Jurema cantando no pulo
 g.beginPath();g.ellipse(700,1030,80,14,0,0,7);g.fillStyle='rgba(10,60,50,.35)';g.fill();per('jurema_canta',598,520,390,{b:az});nota(478,560,.8,-.2,'#ffe14a',1);nota(712,470,.7,.2,'#ff5f97',0);nota(560,470,.75,-.1,'#63e6ff',1);
 // Zeca joga a boia
 for(const[x,y,a,b]of[[830,1072,130,18],[1330,1150,330,34],[1880,1056,120,16]]){g.beginPath();g.ellipse(x,y,a,b,0,0,7);g.fillStyle='rgba(8,60,48,.45)';g.fill()}per('zeca_joga',822,690,390,{b:az});per('boia',838,514,150,{b:az,r:-.25});
 
 // exploradora no lombo do T-Rex
 per('heroina_senta',1232,578,450,{b:'#fffbe0',bb:34});per('trex_deita',1296,750,430,{b:az});g.save();g.beginPath();g.rect(1000,948,345,130);g.clip();g.beginPath();g.ellipse(1215,968,135,26,.03,0,7);g.fillStyle='rgba(30,12,80,.55)';g.fill();g.restore();cv('M1080 1260C1130 1160 1240 1146 1350 1152C1470 1138 1590 1130 1660 1260Z','#1f9156');for(const[x,y,e]of[[1150,1166,1.2],[1215,1156,1],[1290,1160,1.3],[1375,1158,1.1],[1450,1150,1.3],[1530,1146,1.1],[1590,1160,1.2]])capim(x,y,e);per('heroina_senta',1232,578,450);
 // Tião no galho
 per('tiao_galho',1500,508,258,{b:az,r:-.05});
 // Binho no balanço
 g.save();g.translate(-48,0);for(const[l,c]of[[17,LN],[8,'#f0d49a']])cv('M1972 548L1958 668L1960 876M2098 545L2106 660L2082 866',null,l,c);per('binho_balanco',2100,585,370,{b:az});pt([[1942,870],[2098,858],[2101,878],[1945,891]],'#d99a55',8);g.restore();
 // Zero lendo na raiz
 cv('M1748 1010C1760 960 1800 946 1850 950C1900 954 1930 985 1926 1020Z','#7c6f95',10);per('zero_senta',1792,668,400,{b:az});
 // Binho no balanço
 // preguiça pendurada
 per('preguica_pendura',2268,548,300,{b:az});for(const x of[2215,2300]){bola(x+22,556,36,LN);bola(x+22,556,28,'#8f7650');for(let i=0;i<3;i++)cv(`M${x+4+i*18} 540q-4 -26 8 -34`,null,15),cv(`M${x+4+i*18} 540q-4 -26 8 -34`,null,7,'#fff2d0')}
 // Pudim no piquenique
 g.beginPath();g.ellipse(2452,985,170,32,0,0,7);g.fillStyle=LN;g.fill();g.beginPath();g.ellipse(2452,983,160,25,0,0,7);g.fillStyle='#ff5f7e';g.fill();per('pudim_senta',2446,732,268,{b:az});
 for(const[x,y,e]of[[2150,980,1],[2010,1110,1.3],[830,1210,1.5],[1660,1260,1.6],[2330,1290,1.6],[1080,1350,1.7]])capim(x,y,e);
 for(const[x,y,e,c]of[[1640,1070,1.1,'#ffb3d6'],[1730,1090,1.2,'#fff'],[2220,1080,1.2,'#9fe8ff'],[1180,1250,1.5,'#fff'],[1450,1330,1.7,'#ffb3d6'],[1900,1330,1.7,'#9fe8ff'],[740,1330,1.6,'#ffd35e'],[2470,1180,1.4,'#fff']])flor(x,y,e,c);
 for(const[x,y,e,a]of[[1330,520,.8,.6],[1590,560,.7,-.4],[2390,560,.8,1.2],[2100,1200,1,.9],[1560,1160,1,-.7],[1230,470,.8,1.4]])petala(x,y,e,a);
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
