// "E Se Você Construísse?" · motor 2D em corte (canvas puro). Mundo em px: chão em y=0, subsolo y>0. window.quadro(t) desenha 1 quadro.
"use strict";
const _q=new URLSearchParams(location.search),W=+_q.get('w')||1080,H=+_q.get('h')||1920;
const saida=document.getElementById('saida');saida.width=W;saida.height=H;let g=saida.getContext('2d');
const mix=(a,b,k)=>a+(b-a)*k,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),suave=k=>{k=clamp(k);return k*k*(3-2*k)},salta=k=>{k=clamp(k);const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const quica=k=>{k=clamp(k);const n=7.5625,d=2.75;return k<1/d?n*k*k:k<2/d?n*(k-=1.5/d)*k+.75:k<2.5/d?n*(k-=2.25/d)*k+.9375:n*(k-=2.625/d)*k+.984375};
const rnd=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const LN='#2b1a22',AM='#ffd335',BR='#ffffff',VM='#ef3b4c';
// ---------- pincéis
function gr(x0,y0,x1,y1,...c){const G=g.createLinearGradient(x0,y0,x1,y1);c.forEach((q,i)=>G.addColorStop(i/(c.length-1),q));return G}
function gradR(x,y,r,...c){const G=g.createRadialGradient(x,y,0,x,y,r);c.forEach((q,i)=>G.addColorStop(i/(c.length-1),q));return G}
function forma(f,fill,lw=6,st=LN){g.beginPath();f(g);if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.lineJoin='round';g.lineCap='round';g.stroke()}}
const rr=(x,y,w,h,r,fill,lw=6,st)=>forma(c=>c.roundRect(x,y,w,h,r),fill,lw,st);
const oval=(x,y,a,b,fill,lw=6,rot=0,st)=>forma(c=>c.ellipse(x,y,a,b,rot,0,7),fill,lw,st);
const poli=(ps,fill,lw=6,st)=>forma(c=>{ps.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath()},fill,lw,st);
function linha(ps,cor,lw,o={}){g.save();g.lineJoin='round';g.lineCap='round';if(o.tr)g.setLineDash(o.tr);g.lineDashOffset=o.off||0;g.beginPath();ps.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.lineWidth=lw;g.strokeStyle=cor;g.stroke();g.restore()}
const parcial=(ps,k)=>{ // pedaço inicial (0..1) de um caminho
 k=clamp(k);const L=[];let T=0;for(let i=1;i<ps.length;i++){const l=Math.hypot(ps[i][0]-ps[i-1][0],ps[i][1]-ps[i-1][1]);L.push(l);T+=l}let r=T*k;const o=[ps[0]];for(let i=0;i<L.length;i++){if(r>=L[i]){o.push(ps[i+1]);r-=L[i]}else{const q=r/(L[i]||1);o.push([mix(ps[i][0],ps[i+1][0],q),mix(ps[i][1],ps[i+1][1],q)]);break}}return o};
const em=(ps,k)=>parcial(ps,k).at(-1);
function curva(a,b,c,d,n=24){return Array.from({length:n+1},(_,i)=>{const t=i/n,u=1-t;return[0,1].map(j=>u*u*u*a[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t*t*t*d[j])})}
function no(x,y,e,rot,f,al=1){if(al<=0||e===0)return;g.save();g.translate(x,y);g.rotate(rot||0);if(Array.isArray(e))g.scale(...e);else g.scale(e,e);g.globalAlpha*=al;f();g.restore()}
function cano(ps,k,w,cor,cor2,dentro){if(k<=0)return;const p=parcial(ps,k);linha(p,LN,w+12);linha(p,cor,w);linha(p.map(q=>[q[0]-w*.18,q[1]-w*.1]),cor2,w*.2);if(dentro)dentro(p)}
function fluxo(ps,t,n,vel,f,k=1){for(let i=0;i<n;i++){const q=(i/n+t*vel)%1;if(q<=k)f(...em(ps,q),q,i)}}
const FT=(n,p='Bloco')=>`${n}px ${p}`;
function txt(s,x,y,n,co=BR,o={}){g.save();g.translate(x,y);g.rotate(o.rot||0);const e=o.e??1;g.scale(e,e);g.globalAlpha*=o.al??1;g.font=FT(n);g.textAlign=o.a||'center';g.textBaseline='middle';g.lineJoin='round';const L=g.measureText(s).width;if(o.max&&L>o.max)g.scale(o.max/L,o.max/L);g.strokeStyle=LN;g.lineWidth=n*.24;g.strokeText(s,0,n*.05);g.strokeText(s,0,0);g.fillStyle=co;g.fillText(s,0,0);g.restore();return L}
function placa(s,x,y,n,f,c,o={}){no(x,y,o.e??1,o.rot||0,()=>{g.font=FT(n);const w=g.measureText(s).width+n*1.1,h=n*1.6;rr(-w/2,-h/2,w,h,n*.35,f,n*.13);g.fillStyle=c;g.textAlign='center';g.textBaseline='middle';g.fillText(s,0,n*.05)},o.al??1)}
// ---------- setas, água, brilho
function seta(ps,k,cor,w=26){if(k<=0)return;const p=parcial(ps,k),a=p.at(-1),b=p[Math.max(0,p.length-3)],an=Math.atan2(a[1]-b[1],a[0]-b[0]);const pt=()=>no(a[0],a[1],w/26,an,()=>poli([[34,0],[-14,-32],[-14,32]],cor,9));linha(p,LN,w+14);pt();linha(p,cor,w);no(a[0],a[1],w/26,an,()=>poli([[30,0],[-12,-27],[-12,27]],cor,0))}
function agua(x0,x1,y,yb,t,cor=['#4fb7ee','#1f73c4'],clip){if(yb-y<2)return;g.save();if(clip)clip();g.beginPath();g.moveTo(x0,yb);for(let x=x0;x<=x1+12;x+=12)g.lineTo(x,y+Math.sin(x*.018+t*3)*5+Math.sin(x*.041-t*2.2)*3);g.lineTo(x1,yb);g.closePath();g.globalAlpha*=.88;g.fillStyle=gr(0,y,0,yb,...cor);g.fill();g.globalAlpha/=.88;g.beginPath();for(let x=x0;x<=x1+12;x+=12){const q=y+Math.sin(x*.018+t*3)*5+Math.sin(x*.041-t*2.2)*3;x===x0?g.moveTo(x,q):g.lineTo(x,q)}g.lineWidth=7;g.strokeStyle='#e8f8ff';g.stroke();g.restore()}
const estrela=(x,y,r,t,c='#fff6b0')=>no(x,y,1+Math.sin(t*8)*.15,t*.6,()=>poli(Array.from({length:8},(_,i)=>{const a=i*Math.PI/4,q=i%2?r*.32:r;return[Math.cos(a)*q,Math.sin(a)*q]}),c,4));
const gota=(x,y,r,rot=0)=>no(x,y,1,rot,()=>{forma(c=>{c.moveTo(0,-r*1.7);c.bezierCurveTo(r*1.2,-r*.2,r,r,0,r);c.bezierCurveTo(-r,r,-r*1.2,-r*.2,0,-r*1.7)},'#56bdf2',Math.max(2,r*.3));oval(-r*.3,r*.1,r*.2,r*.32,'#e8f8ff',0)});
const poeira=(x,y,k,n=9,c='#c99a6b',R=130)=>{if(k<=0||k>=1)return;const r=rnd(n*7);for(let i=0;i<n;i++){const a=i/n*6.28+r(),q=R*suave(k*1.3)*(.5+r()*.6);oval(x+Math.cos(a)*q,y+Math.sin(a)*q*.55-20*k,(26+r()*22)*(1-k),(26+r()*22)*(1-k),c,3)}};
// ---------- olhos e bichos
function olho(x,y,r,o={}){const pis=o.pisca??0,ab=o.ab??1;oval(x,y,r,r*1.12*Math.max(.06,ab*(1-pis)),'#fff',r*.2);if(ab*(1-pis)>.25){const px=(o.ox||0)*r*.35,py=(o.oy||0)*r*.35;oval(x+px,y+py,r*.56,r*.62,'#1d1420',0);oval(x+px-r*.18,y+py-r*.24,r*.19,r*.22,'#fff',0)}}
const piscar=(t,s=0)=>((t+s)%3.3)<.12?1:0;
function braco(x0,y0,a1,a2,l,w,manga,pele){const x1=x0+Math.cos(a1)*l,y1=y0+Math.sin(a1)*l,x2=x1+Math.cos(a2)*l,y2=y1+Math.sin(a2)*l;linha([[x0,y0],[x1,y1],[x2,y2]],LN,w+11);linha([[x0,y0],[x1,y1],[mix(x1,x2,.72),mix(y1,y2,.72)]],manga,w);oval(x2,y2,w*.6,w*.6,pele,5);return[x2,y2]}
// "você": capacete de obra amarelo com lanterna, moletom laranja, calça verde-água. Pés em (x,y); altura ~300
const POSES={parado:[1.9,1.4,1.24,1.74],festa:[-2.2,-1.75,-.94,-1.4],pensa:[1.9,1.2,.95,-1.75],aponta:[1.9,1.4,-.35,-.2],sustos:[2.6,-2.0,.55,-1.15],segura:[1.5,.25,1.2,-.05],nariz:[2.2,-1.1,.95,-2.05],dorme:[1.75,1.6,1.4,1.55],cruza:[1.75,.35,1.4,2.75],cintura:[2.35,.55,.8,2.6]};
// LOOKS: cada construção usa um personagem diferente (voce(x,y,e,t,{look:'mergulhadora',...})). Crie outros à vontade.
// pele, pele2 (sombra), roupa, roupa2, calca, calca2, cabelo, tipo de cabelo e chapéu
const LOOKS={
 obra:{},
 mergulhadora:{pele:'#e0a37a',pele2:'#c58458',roupa:'#2b6fb8',roupa2:'#1f5490',calca:'#1f5490',calca2:'#184373',cabelo:'#7a2f1c',pent:'rabo',chapeu:'oculos'},
 astronauta:{manga:'#ff8a34',manga2:'#e56c1a',luva:'#3f7be0',braco:60,pele:'#8a5636',pele2:'#6f4127',roupa:'#eef1f7',roupa2:'#cfd6e4',calca:'#eef1f7',calca2:'#cfd6e4',cabelo:'#241a1c',pent:'curto',chapeu:'bolha'},
 polar:{pele:'#d9a072',pele2:'#bd8255',roupa:'#b8423a',roupa2:'#8f2f2a',calca:'#5b4a6e',calca2:'#463857',cabelo:'#1f1a22',pent:'franja',chapeu:'pelo'},
 arqueologa:{pele:'#f0bd94',pele2:'#d79a6e',roupa:'#c9a662',roupa2:'#a98746',calca:'#7d6a45',calca2:'#625234',cabelo:'#c8652a',pent:'tranca',chapeu:'explorador'},sorveteira:{pele:'#f0bd94',pele2:'#d79a6e',roupa:'#c9a662',roupa2:'#a98746',calca:'#7d6a45',calca2:'#625234',cabelo:'#c8652a',pent:'tranca',chapeu:'explorador',manga:'#fff3d6',manga2:'#f0d9a8',luva:'#c98a5a',braco:54},
 mecanico:{pele:'#6f4630',pele2:'#573423',roupa:'#3a7d54',roupa2:'#2b6041',calca:'#2f3f5c',calca2:'#243148',cabelo:'#d9d4d0',pent:'curto',chapeu:'bone',barba:'#d9d4d0'},
 cliente1:{pele:'#8f5a3a',pele2:'#744529',roupa:'#e2556e',roupa2:'#b93d55',calca:'#2f3f5c',calca2:'#243148',cabelo:'#1f1a22',pent:'cachos'},
 cliente2:{pele:'#f0bd94',pele2:'#d79a6e',roupa:'#7a59c4',roupa2:'#5d409f',calca:'#3b6e57',calca2:'#2c5542',cabelo:'#d9a23a',pent:'curto',barba:'#d9a23a'},
 crianca:{pele:'#eab78c',pele2:'#cf9568',roupa:'#ffd335',roupa2:'#e0ae14',calca:'#d94f70',calca2:'#b53b59',cabelo:'#3a221a',pent:'cachos'}};
function cabeloTras(L){if(!L.cabelo)return;const c=L.cabelo;if(L.pent==='rabo')forma(q=>{q.moveTo(50,-50);q.bezierCurveTo(130,-70,120,40,84,60);q.bezierCurveTo(96,10,80,-10,56,-14);q.closePath()},c,6);if(L.pent==='tranca')for(let i=0;i<4;i++)oval(-72-i*3,28+i*26,17-i*2,17,c,6);if(L.pent==='cachos')for(const[a,b,r]of[[-66,-34,30],[66,-34,30],[-74,4,24],[74,4,24],[0,-72,36],[-38,-66,32],[38,-66,32]])oval(a,b,r,r,c,6)}
function cabeloFrente(L){if(!L.cabelo)return;const c=L.cabelo;if(L.pent==='cachos'){for(const[a,b,r]of[[-44,-46,20],[-14,-54,21],[18,-54,21],[46,-44,20]])oval(a,b,r,r,c,0);return}forma(q=>{q.moveTo(-72,-10);q.bezierCurveTo(-84,-96,84,-96,72,-10);if(L.pent==='franja'){q.quadraticCurveTo(50,-34,0,-34);q.quadraticCurveTo(-50,-34,-72,-10)}else{q.bezierCurveTo(56,-40,20,-52,-6,-38);q.bezierCurveTo(-34,-52,-58,-40,-72,-10)}q.closePath()},c,6)}
function chapeu(L){switch(L.chapeu){
 case'oculos':linha([[-74,-34],[74,-34]],LN,15);linha([[-74,-34],[74,-34]],'#ffb02e',7);rr(-50,-62,100,42,18,'rgba(150,225,255,.85)',7);linha([[-30,-52],[-14,-32]],'rgba(255,255,255,.8)',6);break;
 case'bolha':oval(0,-2,104,102,'rgba(190,230,255,.22)',8);forma(q=>q.arc(0,-2,82,3.5,4.4),null,9,'rgba(255,255,255,.75)');rr(-60,84,120,24,12,'#cfd6e4',6);break;
 case'pelo':for(let i=0;i<13;i++){const a=2.75+i/12*3.92;oval(Math.cos(a)*84,Math.sin(a)*84-2,23,23,'#f3e6d2',5)}for(let i=0;i<13;i++){const a=2.75+i/12*3.92;oval(Math.cos(a)*84,Math.sin(a)*84-2,19,19,'#f3e6d2',0)}break;
 case'explorador':oval(0,-38,116,20,'#a98746',7);forma(q=>{q.moveTo(-64,-42);q.bezierCurveTo(-60,-122,-14,-104,0,-98);q.bezierCurveTo(14,-104,60,-122,64,-42);q.closePath()},'#c9a662',7);rr(-64,-60,128,18,4,'#6b3f27',4);break;
 case'bone':forma(q=>{q.moveTo(-72,-26);q.bezierCurveTo(-76,-108,76,-108,72,-26);q.closePath()},'#d23c2e',7);forma(q=>{q.moveTo(30,-36);q.quadraticCurveTo(100,-44,122,-18);q.quadraticCurveTo(70,-24,28,-22);q.closePath()},'#a82c22',6);break}}
function voce(x,y,e,t,o={}){const L=LOOKS[o.look||R.personagem||'obra']||{};const A=POSES[o.pose||'parado'],B=POSES[o.de||o.pose||'parado'],k=suave((o.kp??1)),an=o.bracos||A.map((v,i)=>mix(B[i],v,k)),pele=L.pele||'#b9774a',pel2=L.pele2||'#a2643b',mo=L.roupa||'#ff8a34',mo2=L.roupa2||'#e56c1a',ca=L.calca||'#2f9aa0';const ex=o.expr||'feliz',dir=o.dir||1,res=Math.sin(t*3.2)*2.5,and=o.anda?Math.sin(t*11):0,pul=o.pula?Math.abs(Math.sin(t*8))*22:0;
 no(x,y-pul,[e*dir,e],o.rot||0,()=>{if(!o.semSombra)oval(0,2+pul,78,11,'rgba(20,10,20,.28)',0);
  for(const s of[-1,1]){const q=and*26*s;linha([[s*24,-104],[s*25+q*.4,-58],[s*26+q,-20]],LN,49);linha([[s*24,-104],[s*25+q*.4,-58],[s*26+q,-20]],s<0?(L.calca2||'#26858b'):ca,38);rr(s*26+q-24,-32,58,32,13,'#7b4a2c',6)}
  const lb=L.braco||46,b1=()=>braco(-46,-176+res,an[0],an[1],lb,30,L.manga2||mo2,L.luva||pel2),b2=()=>braco(46,-176+res,an[2],an[3],lb,30,L.manga||mo,L.luva||pele);if(an.length&&!L.manga){b1()} // traje com capacete-bolha: braços por CIMA do capacete e em outra cor (26/12: "os braços não estão aparecendo")
  forma(c=>{c.moveTo(-50,-196+res);c.bezierCurveTo(-66,-150,-60,-100,-54,-88);c.quadraticCurveTo(0,-74,54,-88);c.bezierCurveTo(60,-100,66,-150,50,-196+res);c.quadraticCurveTo(0,-214+res,-50,-196+res)},gr(-60,0,60,0,mo,mo,mo2),7);
  rr(-30,-134,60,34,10,mo2,4);linha([[-8,-192+res],[-9,-166+res]],'#fff3e0',5);linha([[9,-192+res],[10,-170+res]],'#fff3e0',5);
  let m=L.manga?[0,0]:b2();
  no(0,-262+res*1.4,1,(o.cab||0)+Math.sin(t*2.1)*.025,()=>{
   cabeloTras(L);oval(-70,6,14,19,pel2,6);oval(70,6,14,19,pele,6);
   forma(c=>{c.moveTo(-70,-20);c.bezierCurveTo(-78,52,-40,74,0,74);c.bezierCurveTo(40,74,78,52,70,-20);c.bezierCurveTo(60,-80,-60,-80,-70,-20)},gradR(-20,-10,110,pele,pele,pel2),7);if(L.barba)forma(q=>{q.moveTo(-70,14);q.bezierCurveTo(-66,96,66,96,70,14);q.bezierCurveTo(46,42,24,30,0,32);q.bezierCurveTo(-24,30,-46,42,-70,14)},L.barba,5);cabeloFrente(L);
   const ol={tonto:.45,sono:.3,susto:1.25,bravo:.8,nojo:.6}[ex]??1,ox=o.ox??.25,oy=o.oy??0;
   if(ex==='dorme'){for(const s of[-1,1])forma(c=>c.arc(s*30,6,15,.2,2.94),null,6)}else for(const s of[-1,1])olho(s*30,2,19,{ab:ol,pisca:piscar(t),ox,oy});
   const sb={susto:-16,bravo:9,nojo:5,tonto:2}[ex]??-5,ic={bravo:.4,susto:-.25,nojo:.25,tonto:-.3}[ex]??-.08;for(const s of[-1,1])no(s*31,-27+sb*.6,1,s*ic,()=>linha([[-15,0],[15,0]],'#3a2018',9));
   oval(6,24,9,7,L.pele2||'#94562f',0);for(const s of[-1,1])oval(s*50,32,12,8,'rgba(255,110,80,.35)',0);
   if(ex==='feliz')forma(c=>{c.moveTo(-20,40);c.quadraticCurveTo(2,66,26,38);c.closePath()},'#7a1f2b',5);else if(ex==='grita'){oval(3,50,21,15+Math.abs(Math.sin(t*14))*7,'#7a1f2b',5);oval(3,58,12,7,'#ef6b77',0)}else if(ex==='susto')oval(3,50,11,14,'#7a1f2b',5);else if(ex==='nojo')forma(c=>{c.moveTo(-18,52);c.quadraticCurveTo(-8,42,2,52);c.quadraticCurveTo(12,60,22,48)},null,6);else if(ex==='tonto'||ex==='triste')forma(c=>{c.moveTo(-16,54);c.quadraticCurveTo(3,40,22,54)},null,6);else forma(c=>{c.moveTo(-13,48);c.quadraticCurveTo(4,56,20,46)},null,6);
   if(o.look||R.personagem?(L.chapeu||L.cabelo):0){chapeu(L)}else{
   // capacete
   forma(c=>{c.moveTo(-76,-24);c.bezierCurveTo(-80,-112,80,-112,76,-24);c.closePath()},gradR(-24,-70,120,'#ffe873','#ffc81f','#eba400'),7);rr(-88,-34,176,20,10,'#ffc81f',6);rr(-11,-94,22,62,9,'#ffdc4f',5);
   oval(0,-46,17,17,'#5d6472',5);oval(0,-46,10,10,o.lanterna?'#fffbd0':'#cfd6df',0);if(o.lanterna){g.save();g.globalCompositeOperation='screen';oval(0,-46,60,60,gradR(0,-46,60,'rgba(255,250,190,.9)','rgba(255,240,150,0)'),0);g.restore()}
   }if(o.bolha)chapeu({chapeu:'bolha'});if(o.sujo){for(const[a,b,r]of[[-40,30,9],[36,-4,7],[14,44,6],[-52,-60,12],[40,-66,9]])oval(a,b,r*1.4,r,'#6d4128',0)}});
  if(L.manga){b1();m=b2()}if(o.mao)no(m[0],m[1],1,o.maoRot||0,()=>o.mao());if(an[2]<0&&an[0]<-1.5||0){}
 })}
const seta2=(x,y,a,c,al=1,e=1)=>no(x,y,e,a,()=>poli([[26,0],[-4,-22],[-4,-9],[-26,-9],[-26,9],[-4,9],[-4,22]],c,5),al);
function peixe(x,y,e,t,c=['#ffb13a','#f0762d'],dir=1){no(x,y+Math.sin(t*2+x)*6,[e*dir,e],Math.sin(t*2.4+x)*.05,()=>{no(-46,0,[1-.25*Math.abs(Math.sin(t*9+x)),1],0,()=>poli([[4,0],[-38,-28],[-28,0],[-38,28]],c[1],6));forma(q=>{q.moveTo(-50,0);q.bezierCurveTo(-20,-46,40,-40,58,0);q.bezierCurveTo(40,40,-20,46,-50,0)},gr(0,-36,0,36,c[0],c[1]),6);for(const a of[-18,8])linha([[a,-27],[a-5,0],[a,27]],'rgba(255,255,255,.65)',8);olho(34,-8,11,{ox:.4});linha([[46,10],[54,8]],LN,4)})}
const bolhas=(x,y,t,n=6,h=320,r=9)=>{for(let i=0;i<n;i++){const q=((t*.45+i/n)%1+1)%1;oval(x+Math.sin(t*3+i*2)*14,y-q*h,r*(.5+q),r*(.5+q),'rgba(215,245,255,.4)',3,0,'rgba(240,252,255,.9)')}};
function alga(x,y,h,t,c='#2f9a6a'){for(const s of[-1,1]){const p=Array.from({length:9},(_,i)=>[x+s*12+Math.sin(t*1.4+i*.6+x)*i*5,y-h*i/8*(s<0?1:.75)]);linha(p,LN,25);linha(p,c,15)}}
function coral(x,y,e,c){no(x,y,e,0,()=>{const R=[[0,0,0,-120],[0,-50,-58,-104],[0,-70,56,-130],[-36,-84,-34,-140],[36,-108,78,-112]];for(const[a,b,d,f]of R)linha([[a,b],[d,f]],LN,38);for(const[a,b,d,f]of R)linha([[a,b],[d,f]],c,26)})}
// polvo(x,y): y é a base dos braços. o.mao(i,x,y) desenha o que cada ponta segura; o.br = quantos braços erguidos
function polvo(x,y,e,t,o={}){const c=o.c||['#ff8fb6','#d9487f'];no(x,y,e,0,()=>{const P=[];for(let i=0;i<8;i++){const s=i<4?-1:1,q=i<4?3-i:i-4,al=o.ergue?-1:1;const bx=s*(16+q*20),L=150+q*34;const pts=Array.from({length:12},(_,j)=>{const u=j/11;return[bx+s*u*(o.ergue?[100,88,44,70][q]:44+q*52)+Math.sin(t*3+i+u*5)*11*u,(o.ergue?mix(0,-[110,240,350,175][q],u*u)+Math.sin(u*3.1)*46:u*L*.42+Math.sin(u*4+t*2+i)*9)]});P.push(pts);linha(pts,LN,41-q*2)}P.forEach((p,i)=>{linha(p,i%2?c[1]:'#ee6a98',29-(i<4?3-i:i-4)*2);p.forEach((z,j)=>{if(j>2&&j%2)oval(z[0],z[1]+5,4.5,4.5,'#ffd0e0',0)})});
  const w=Math.sin(t*2.4)*4;forma(q=>{q.moveTo(-78,14);q.bezierCurveTo(-96,-70,-120,-206-w,0,-216-w);q.bezierCurveTo(120,-206-w,96,-70,78,14);q.quadraticCurveTo(0,44,-78,14)},gradR(-30,-140,190,'#ffb9d2',c[0],c[1]),8);for(const[a,b,r]of[[-52,-160,13],[-28,-184,8],[56,-150,10]])oval(a,b,r,r*.8,'rgba(255,255,255,.4)',0);
  for(const s of[-1,1])olho(s*33,-50,25,{pisca:piscar(t,.8),ox:o.ox??0,oy:o.oy??0,ab:o.expr==='malandro'?.65:1});if(o.expr==='malandro')for(const s of[-1,1])linha([[s*56,-92],[s*18,-78]],LN,9);
  for(const s of[-1,1])oval(s*60,-20,13,9,'rgba(255,70,120,.45)',0);if(o.mastiga)oval(0,-6,17,8+Math.abs(Math.sin(t*11))*8,'#7a1f3b',5);else forma(q=>{q.moveTo(-22,-14);q.quadraticCurveTo(0,14,24,-15);q.closePath()},'#7a1f3b',5);
  if(o.chefe)no(0,-198-w,1,.06,()=>{for(const[a,b,r]of[[-40,-50,34],[38,-52,34],[0,-72,40]])oval(a,b,r,r,'#fff',7);for(const[a,b,r]of[[-40,-50,30],[38,-52,30],[0,-72,36],[0,-44,34]])oval(a,b,r,r,'#fff',0);rr(-56,-36,112,42,8,'#fff',7)});
  if(o.mao)P.forEach((p,i)=>o.mao(i,p[11][0],p[11][1]))})}
// Seu Tatu: o vizinho reclamão. Barriga no chão em (x,y)
function tatu(x,y,e,t,o={}){const an=o.anda?Math.sin(t*13):0,ca='#b98d5e',c2='#8d6540',ro='#e9b78f';no(x,y+(o.anda?-Math.abs(an)*4:0),[e*(o.dir||1),e],o.rot||0,()=>{
  linha([[-88,-34],[-120,-22],[-146,-8]],LN,24);linha([[-88,-34],[-120,-22],[-146,-8]],c2,14);
  for(const[a,s]of[[-48,1],[-14,-1],[28,1],[54,-1]]){linha([[a,-24],[a+an*9*s,-5]],LN,29);linha([[a,-24],[a+an*9*s,-5]],ro,18)}
  oval(12,-32,72,24,ro,6);
  no(88,-54+Math.sin(t*3)*2,1,(o.cab||0),()=>{for(const s of[-1,1])no(-14+s*13,-34,1,s*.3,()=>oval(0,-10,10,21,s<0?'#d79d78':ro,5));forma(c=>{c.moveTo(-34,-22);c.bezierCurveTo(-10,-44,26,-26,60,2);c.bezierCurveTo(70,12,58,22,44,20);c.bezierCurveTo(10,24,-30,26,-34,-22)},ro,6);forma(c=>{c.moveTo(-32,-20);c.bezierCurveTo(-10,-46,18,-34,32,-20);c.bezierCurveTo(10,-14,-12,-12,-32,-20)},ca,5);oval(61,6,9,8,'#4a2a2a',3);
   olho(-4,-12,13,{pisca:piscar(t,1.3),ox:o.ox??.4,oy:o.oy??0,ab:o.expr==='bravo'?.7:1});olho(24,-10,12,{pisca:piscar(t,1.3),ox:o.ox??.4,oy:o.oy??0,ab:o.expr==='bravo'?.7:1});if(o.expr==='bravo'){linha([[-18,-32],[6,-23]],LN,6);linha([[36,-29],[17,-21]],LN,6)}
   if(o.expr==='ri'){forma(c=>{c.moveTo(12,12);c.quadraticCurveTo(28,30+Math.abs(Math.sin(t*16))*8,46,12);c.closePath()},'#7a1f2b',4)}else linha([[20,14],[34,17],[46,14]],LN,4);if(o.oculos)for(const a of[-4,24])oval(a,-12,16,16,null,4);if(o.gravata)poli([[-24,20],[-6,30],[-24,40],[-40,30]],VM,4)});
  forma(c=>{c.moveTo(-98,-28);c.bezierCurveTo(-100,-112,60,-124,72,-34);c.quadraticCurveTo(-10,-14,-98,-28)},gradR(-30,-90,150,'#d9b182',ca,c2),7);
  for(let i=0;i<5;i++){const a=-60+i*26;forma(c=>{c.moveTo(a,-27);c.quadraticCurveTo(a-12,-70,a+6,-96+Math.abs(i-2)*7)},null,5,c2)}
  if(o.boia){oval(-6,-24,104,27,VM,7);for(let i=0;i<5;i++)no(-88+i*41,-24+Math.sin(i*.8)*8,1,.2,()=>rr(-9,-21,18,42,5,'#fff',0));oval(-6,-24,104,27,null,7)}
  if(o.mala)no(-20,-122,1,Math.sin(t*9)*.04,()=>{rr(-46,-36,92,64,10,'#3f7fc4',6);rr(-16,-52,32,18,8,null,7);linha([[-20,-36],[-20,28]],'#2b5c94',7);linha([[20,-36],[20,28]],'#2b5c94',7)})})}
// Camela: pés no chão em (x,y), olha para a direita (dir -1 vira). o.abaixa 0..1 (pescoço até o chão), o.anda, o.mastiga, o.mao() desenha algo na boca
function camelo(x,y,e,t,o={}){const c='#d9a560',c2='#b9823f',cl='#f0c98a',an=o.anda?Math.sin(t*9):0,ab=suave(o.abaixa||0);no(x,y,[e*(o.dir||1),e],0,()=>{
  oval(0,4,150,14,'rgba(40,20,10,.25)',0);
  for(const[a,s,cc]of[[-80,1,c2],[60,-1,c2],[-56,-1,c],[84,1,c]]){const q=an*24*s,p=[[a,-210],[a+q*.3,-110],[a+q,-8]];linha(p,LN,40);linha(p,cc,28);oval(a+q,-8,22,12,'#8a5a30',5);oval(a+q*.3,-110,16,14,cc,0)}
  linha(curva([-118,-250],[-150,-230],[-150,-170],[-140,-150],10),LN,14);linha(curva([-118,-250],[-150,-230],[-150,-170],[-140,-150],10),c2,7);oval(-140,-146,12,16,'#7a4a24',4);
  forma(q=>{q.moveTo(-125,-230);q.bezierCurveTo(-130,-300,-90,-300,-60,-292);q.bezierCurveTo(-40,-400,40,-400,56,-292);q.bezierCurveTo(100,-296,135,-280,128,-226);q.bezierCurveTo(110,-180,-110,-176,-125,-230)},gradR(-10,-330,220,cl,c,c2),7);
  oval(-4,-360,30,14,'rgba(255,255,255,.22)',0,-.2);
  const nx=mix(170,190,ab),ny=mix(-420,-40,ab),pc=curva([110,-262],[150,-280],[mix(140,200,ab),mix(-330,-120,ab)],[nx-14,ny+20],16);linha(pc,LN,64);linha(pc,c,50);linha(pc.map(q=>[q[0]-10,q[1]]),cl,12);
  no(nx,ny,1,mix(.15,.9,ab)+Math.sin(t*2)*.03,()=>{for(const s of[-1,1])oval(-28+s*8,-30,9,16,c2,5,s*.3);forma(q=>{q.moveTo(-40,-18);q.bezierCurveTo(-30,-44,40,-40,64,-8);q.bezierCurveTo(74,10,60,26,40,24);q.bezierCurveTo(0,30,-46,22,-40,-18)},gradR(0,-20,90,cl,c),6);oval(58,0,6,5,'#5a3418',0);
   const m=o.mastiga?Math.abs(Math.sin(t*10))*6:0;linha([[30,16+m*.4],[48,14+m],[62,12]],LN,5);
   olho(4,-14,13,{pisca:piscar(t,.6),ox:o.ox??.5,oy:o.oy??0,ab:o.expr==='malandra'?.6:1});for(let i=0;i<3;i++)linha([[-6+i*8,-28],[-10+i*9,-38]],LN,4);if(o.expr==='malandra')linha([[-12,-32],[18,-26]],LN,7);
   if(o.mao)no(66,16,1,0,o.mao)});
  if(o.lenco)poli([[96,-268],[150,-300],[140,-236]],VM,5)})}
// Robô rabugento (base na Lua): rodas no chão em (x,y), olha para a direita (dir -1 vira). o.expr 'bravo'|'feliz', o.anda,
// o.aspira (mangueira de aspirador na frente, 0..1 de força), o.regador (segura um regador), o.rega (água saindo), o.coracao
function robo(x,y,e,t,o={}){const an=o.anda?Math.sin(t*14):0,c='#c9d2de',c2='#8d9aac',ex=o.expr||'bravo';no(x,y,[e*(o.dir||1),e],o.anda?an*.02:0,()=>{
  oval(0,4,96,11,'rgba(20,10,20,.28)',0);
  for(const a of[-48,48]){no(a,-30,1,(o.anda?t*9:0),()=>{oval(0,0,30,30,'#3a3f4c',6);linha([[-20,0],[20,0]],'#7d8797',6);linha([[0,-20],[0,20]],'#7d8797',6)})}
  rr(-78,-178,156,140,22,gr(-78,0,78,0,c,c,c2),7);rr(-46,-140,92,58,10,'#3a3f4c',5);for(let i=0;i<3;i++)oval(-26+i*26,-111,9,9,['#ef3b4c','#ffd335','#4fd37a'][i],0,0);
  if(o.aspira!=null){const f=o.aspira;const p=curva([60,-90],[150,-90],[150,-20],[210,-10],14);linha(p,LN,30);linha(p,'#5b6478',20);poli([[196,-34],[250,-30],[256,8],[196,10]],'#7d8797',6);
   if(f>0)for(let i=0;i<6;i++){const u=((t*2.6+i/6)%1);const px=mix(420,250,u),py=-20+Math.sin(i*2.1+t*3)*60*(1-u);linha([[px,py],[px+30*(1-u),py]],'rgba(255,255,255,.7)',5)}}
  const ab=ex==='bravo'?.55:1;
  no(0,-232+Math.sin(t*3)*3,1,(o.cab||0)+Math.sin(t*1.7)*.03,()=>{linha([[0,-56],[0,-92]],LN,8);oval(0,-98,13,13,Math.sin(t*6)>0?'#ef3b4c':'#ffb0b8',5);
   rr(-72,-58,144,112,26,gr(-72,0,72,0,'#e9eef5',c,c2),7);rr(-56,-40,112,74,18,'#1f2a3a',5);
   olho(-20,-4,20,{ab,pisca:piscar(t,.4),ox:o.ox??.4,oy:o.oy??0});olho(24,-4,20,{ab,pisca:piscar(t,.4),ox:o.ox??.4,oy:o.oy??0});
   if(ex==='bravo'){linha([[-42,-30],[-4,-20]],'#ffd335',7);linha([[46,-30],[8,-20]],'#ffd335',7);linha([[-14,24],[2,20],[18,24]],'#ffd335',5)}
   else forma(q=>{q.moveTo(-16,18);q.quadraticCurveTo(2,34,20,18)},null,5,'#ffd335')});
  const m=braco(-70,-150,2.2,1.9,40,22,c2,'#7d8797');
  if(o.regador)no(92,-120,1,o.rega?-.35:0,()=>{linha([[-40,-40],[-10,-62],[26,-40]],LN,8);rr(-42,-44,74,62,12,'#3fae6a',6);poli([[30,-30],[86,-56],[92,-46],[32,-14]],'#3fae6a',5);oval(90,-52,9,12,'#2f8a52',4,-.5);
   if(o.rega)for(let i=0;i<7;i++){const u=((t*1.8+i/7)%1);gota(96+u*40+Math.sin(i)*10,-48+u*170,6)}});
  else braco(70,-150,.9,1.5,40,22,c2,'#7d8797');
  if(o.coracao)for(let i=0;i<3;i++){const u=(t*.6+i/3)%1;no(60+i*30,-300-u*120,.6+u*.4,0,()=>forma(q=>{q.moveTo(0,16);q.bezierCurveTo(-34,-8,-18,-34,0,-16);q.bezierCurveTo(18,-34,34,-8,0,16)},VM,5),1-u)}})}
// Papai Noel (24/12): o.barr = tamanho da barriga (1 normal), o.fuligem 0..1, o.expr como em voce()
// Pinguim-de-adélia (gelo da Antártida, 26/12): pés em (x,y), olha para a direita (dir -1 vira). o.anda, o.pedra (pedrinha no bico),
// o.expr 'feliz'|'malandro'|'susto', o.toalha (toalha rosa no ombro), o.choca (sentado no ninho, sem pés), o.asa (ângulo da asa)
function pinguim(x,y,e,t,o={}){const an=o.anda?Math.sin(t*14):0,pr='#1f2230',br='#fbfbf8';no(x,y+(o.anda?-Math.abs(an)*5:0),[e*(o.dir||1),e],an*.07,()=>{
  if(!o.semSombra)oval(0,2,74,10,'rgba(20,10,20,.25)',0);
  if(!o.choca)for(const s of[-1,1])oval(s*24+an*s*8+10,-6,26,10,'#f29db0',5);
  forma(q=>{q.moveTo(0,-250);q.bezierCurveTo(70,-252,92,-120,80,-50);q.bezierCurveTo(72,-4,-72,-4,-80,-50);q.bezierCurveTo(-92,-120,-70,-252,0,-250)},gradR(-20,-180,210,'#3c4256',pr),7);
  forma(q=>{q.moveTo(16,-172);q.bezierCurveTo(74,-166,80,-70,62,-30);q.bezierCurveTo(36,-6,-14,-8,-24,-40);q.bezierCurveTo(-30,-110,-14,-168,16,-172)},br,0);
  no(-50,-150,1,(o.asa??.12)+an*.22,()=>forma(q=>{q.moveTo(0,0);q.bezierCurveTo(-34,20,-38,94,-16,124);q.bezierCurveTo(4,84,12,30,0,0)},pr,6));
  oval(40,-206,21,21,br,5);olho(42,-206,13,{pisca:piscar(t,1.3),ox:.55,oy:o.expr==='susto'?-.3:0,ab:o.expr==='malandro'?.55:o.expr==='susto'?1.2:1});
  if(o.expr==='malandro')linha([[20,-228],[60,-220]],LN,7);
  no(80,-194,1,o.pedra?.1:0,()=>{poli([[-10,-12],[34,-1],[-10,10]],'#2a2a33',5);if(o.pedra)oval(40,6,16,12,'#9aa0ab',5)});
  if(o.toalha)forma(q=>{q.moveTo(-64,-196);q.bezierCurveTo(-24,-230,40,-226,64,-196);q.lineTo(46,-174);q.bezierCurveTo(14,-196,-30,-194,-54,-166);q.closePath()},'#ff8fc0',5)})}
function noel(x,y,e,t,o={}){const A=POSES[o.pose||'parado'],B=POSES[o.de||o.pose||'parado'],k=suave(o.kp??1),an=A.map((v,i)=>mix(B[i],v,k)),f=o.fuligem||0,vm=mc('#e2333c','#5b2730',f),v2=mc('#b3202c','#3f1a22',f),br=mc('#ffffff','#a8a2a6',f),pele='#f3bd98',b=(o.barr??1),res=Math.sin(t*3)*3,and=o.anda?Math.sin(t*11):0,pul=o.pula?Math.abs(Math.sin(t*8))*20:0,ex=o.expr||'feliz';
 no(x,y-pul,[e*(o.dir||1)*(o.sx||1),e*(o.sy||1)],o.rot||0,()=>{if(!o.semSombra)oval(0,2+pul,96*b,12,'rgba(20,10,20,.28)',0);
  for(const s of[-1,1]){const q=and*26*s;linha([[s*32,-92],[s*33+q,-28]],LN,56);linha([[s*32,-92],[s*33+q,-28]],v2,44);rr(s*33+q-30,-48,60,18,8,br,5);rr(s*33+q-32,-32,70,34,14,'#3a2a30',6)}
  braco(-66*Math.min(1.25,b),-182+res,an[0],an[1],46,36,v2,'#3f7a4a');
  forma(c=>{const w=88*b;c.moveTo(-58,-212+res);c.bezierCurveTo(-w*1.08,-186,-w*1.12,-92,-w*.72,-72);c.quadraticCurveTo(0,-52,w*.72,-72);c.bezierCurveTo(w*1.12,-92,w*1.08,-186,58,-212+res);c.quadraticCurveTo(0,-234+res,-58,-212+res)},gradR(-26,-160,150*b,mc('#f4525a','#6d333c',f),vm,v2),7);
  forma(c=>{const w=84*b;c.moveTo(-w,-112);c.quadraticCurveTo(0,-84,w,-112);c.lineTo(w*.98,-92);c.quadraticCurveTo(0,-62,-w*.98,-92);c.closePath()},'#33242a',5);rr(-22,-112,44,34,7,AM,6);linha([[0,-206],[0,-118]],br,18);
  const m=braco(66*Math.min(1.25,b),-182+res,an[2],an[3],46,36,vm,'#4f9a5c');
  no(0,-270+res*1.4,1,(o.cab||0)+Math.sin(t*2)*.025,()=>{
   for(const s of[-1,1])oval(s*68,8,13,18,pele,6);oval(0,6,72,66,gradR(-16,-10,100,'#ffd3b4',pele,'#dd9c74'),7);
   forma(c=>{c.moveTo(-74,4);c.bezierCurveTo(-92,70,-54,128,0,134);c.bezierCurveTo(54,128,92,70,74,4);c.bezierCurveTo(60,34,30,30,0,26);c.bezierCurveTo(-30,30,-60,34,-74,4)},gr(0,0,0,130,br,mc('#d7e0ea','#8b858c',f)),7);
   for(const s of[-1,1])linha(curva([s*22,64],[s*30,84],[s*24,100],[s*10,114],8),'rgba(120,130,150,.5)',5);
   if(ex==='dorme')for(const s of[-1,1])forma(c=>c.arc(s*27,-4,13,.2,2.94),null,6);else for(const s of[-1,1])olho(s*27,-6,17,{ab:{tonto:.45,susto:1.25,bravo:.8,nojo:.6,forca:.18}[ex]??1,pisca:piscar(t,.6),ox:o.ox??.25,oy:o.oy??0});
   for(const s of[-1,1])no(s*30,-34-(ex==='susto'?9:0),1,s*(ex==='susto'?-.3:ex==='forca'||ex==='bravo'?.4:-.05),()=>rr(-19,-6,38,13,7,br,4));
   for(const s of[-1,1])oval(s*48,20,14,10,'rgba(255,80,70,.5)',0);oval(2,14,15,13,'#ef8f74',5);
   for(const s of[-1,1])forma(c=>{c.moveTo(0,30);c.bezierCurveTo(s*16,18,s*50,28,s*58,44);c.bezierCurveTo(s*38,56,s*14,52,0,38);c.closePath()},br,5);
   if(ex==='grita'||ex==='susto')oval(0,62,15,13+(ex==='grita'?Math.abs(Math.sin(t*13))*7:0),'#7a1f2b',5);else if(ex==='mastiga')oval(0,58,13+Math.sin(t*14)*3,7+Math.abs(Math.sin(t*14))*7,'#7a1f2b',5);else if(ex==='forca')rr(-15,52,30,12,4,'#fff',5);else if(ex==='nojo'||ex==='tonto')forma(c=>{c.moveTo(-14,64);c.quadraticCurveTo(0,52,14,64)},null,6);else forma(c=>{c.moveTo(-15,54);c.quadraticCurveTo(0,72,15,54);c.closePath()},'#7a1f2b',5);
   if(!o.semGorro){const w=Math.sin(t*3)*5;forma(c=>{c.moveTo(-74,-34);c.bezierCurveTo(-66,-122,20,-150,78,-104);c.bezierCurveTo(96,-86,102,-60,100+w,-38);c.bezierCurveTo(84,-64,72,-66,72,-34);c.closePath()},gradR(-20,-90,130,mc('#f4525a','#6d333c',f),vm,v2),7);rr(-86,-52,172,34,17,br,6);oval(100+w,-28,21,21,br,6)}
   if(f>.2)for(const[a,c,r]of[[-42,14,10],[38,26,8],[10,-22,7],[-20,86,11],[26,100,9]])oval(a,c,r*1.4,r,`rgba(50,40,46,${f*.8})`,0)});
  if(o.mao)no(m[0],m[1],1,0,()=>o.mao())})}
// rena: pés em (x,y); o.meia = meias nos cascos
function rena(x,y,e,t,o={}){const c='#a9703f',c2='#7d4d28',an=o.anda?Math.sin(t*12+x):0;no(x,y+Math.sin(t*3+x)*(o.voa?9:0),[e*(o.dir||1),e],o.rot||0,()=>{
  [[-58,1],[-34,-1],[40,1],[62,-1]].forEach(([a,s],i)=>{const q=an*22*s;linha([[a,-78],[a+q,-10]],LN,27);linha([[a,-78],[a+q,-10]],i%2?c:c2,16);if(o.meia)no(a+q,-8,salta(o.meia),0,()=>{rr(-16,-32,32,38,10,['#ef3b4c','#3f9d5a','#58a9e8','#ffb03a'][i],5);rr(-17,-36,34,12,6,'#fff',4)});else rr(a+q-12,-14,24,16,5,'#3a2a24',4)});
  no(-90,-128,1,Math.sin(t*9)*.3,()=>oval(-8,-4,17,11,'#f3e2c8',5));oval(0,-112,96,50,gradR(-20,-130,120,'#c78d56',c,c2),7);oval(6,-84,58,18,'#e9cfa8',0);
  linha([[70,-128],[104,-196]],LN,57);linha([[70,-128],[104,-196]],c,45);linha([[68,-146],[110,-138]],'#ef3b4c',15);oval(92,-132,11,11,AM,4);
  no(112,-214,1,Math.sin(t*2.3+x)*.06+(o.cab||0),()=>{for(const s of[-1,1]){const P=[[s*12-6,-34],[s*26-6,-82],[s*18-6,-122]];linha(P,LN,18);linha([[s*24-6,-76],[s*52-6,-104]],LN,16);linha(P,'#e0b98a',9);linha([[s*24-6,-76],[s*52-6,-104]],'#e0b98a',8)}
   no(-30,-22,1,-.5,()=>oval(-10,0,20,11,c,5));forma(q=>{q.moveTo(-36,-18);q.bezierCurveTo(-22,-52,24,-46,40,-14);q.bezierCurveTo(72,-10,78,28,52,34);q.bezierCurveTo(10,42,-40,30,-36,-18)},gradR(-6,-20,80,'#c78d56',c),6);oval(48,12,26,20,'#e9cfa8',0);oval(62,2,12,10,'#2b1a22',3);oval(59,-1,3,3,'#fff',0);olho(6,-14,13,{pisca:piscar(t,x*.01),ox:.4,ab:o.susto?1.25:1});olho(29,-15,11,{pisca:piscar(t,x*.01),ox:.4,ab:o.susto?1.25:1});linha([[42,24],[56,24]],LN,4)})})}
// vira-lata caramelo: pés em (x,y)
function caramelo(x,y,e,t,o={}){const c='#e0a050',c2='#b9762f',cl='#f7dfb4',ex=o.expr||'feliz',an=o.anda?Math.sin(t*13):0;if(ex==='dorme'){no(x,y,[e*(o.dir||1),e],0,()=>{oval(0,-34,96,36+Math.sin(t*2)*3,gradR(-20,-50,110,'#efb769',c,c2),7);linha(curva([-84,-26],[-120,-20],[-110,4],[-60,-2],10),LN,24);linha(curva([-84,-26],[-120,-20],[-110,4],[-60,-2],10),c,14);oval(72,-28,44,30,c,6);oval(98,-20,20,15,cl,5);oval(112,-26,8,7,LN,0);no(58,-46,1,.7,()=>oval(0,0,13,26,c2,5));forma(q=>q.arc(80,-32,9,.2,2.94),null,5)});return}
 no(x,y+(o.pula?-Math.abs(Math.sin(t*9))*16:0),[e*(o.dir||1),e],0,()=>{no(-72,-92,1,(ex==='bravo'?-.2:Math.sin(t*16)*.45)-.3,()=>{linha(curva([0,0],[-26,-20],[-30,-52],[-14,-70],10),LN,26);linha(curva([0,0],[-26,-20],[-30,-52],[-14,-70],10),c,15)});
  [[-50,1],[-28,-1],[34,-1],[54,1]].forEach(([a,s],i)=>{const q=an*18*s;linha([[a,-64],[a+q,-10]],LN,30);linha([[a,-64],[a+q,-10]],i%2?c:c2,19);rr(a+q-14,-16,34,18,8,cl,5)});
  oval(0,-86,80,40,gradR(-20,-104,110,'#efb769',c,c2),7);oval(16,-62,44,13,cl,0);linha([[48,-118],[70,-92]],'#ef3b4c',17);
  no(74,-140,1,(o.cab||0)+(ex==='bravo'?Math.sin(t*30)*.02:Math.sin(t*2.6)*.05),()=>{for(const s of[-1,1])no(s*36-4,-28,1,s*(ex==='bravo'?.9:.35),()=>forma(q=>{q.moveTo(-14,-4);q.bezierCurveTo(-20,30,-8,48,4,46);q.bezierCurveTo(18,40,20,10,14,-6);q.closePath()},c2,6));oval(0,-8,48,42,gradR(-14,-24,72,'#efb769',c),7);oval(20,10,31,22,cl,5);oval(34,-2,12,9,LN,0);oval(31,-5,4,3,'#fff',0);
   const ab=ex==='bravo'?.7:1.05;olho(-10,-18,13,{pisca:piscar(t,2),ox:.5,oy:o.oy??0,ab});olho(16,-20,12,{pisca:piscar(t,2),ox:.5,oy:o.oy??0,ab});if(ex==='bravo'){linha([[-24,-38],[-2,-28]],LN,7);linha([[30,-37],[12,-29]],LN,7);rr(6,14,34,13,4,'#fff',4);for(const a of[14,23,32])linha([[a,15],[a,26]],LN,3)}else{forma(q=>{q.moveTo(6,16);q.quadraticCurveTo(22,36,40,14);q.closePath()},'#7a1f2b',4);oval(24,28,9,12+Math.abs(Math.sin(t*9))*4,'#ff8fa0',4)}
   if(o.gorro)no(-4,-44,o.gorro,-.15,()=>{forma(q=>{q.moveTo(-36,4);q.bezierCurveTo(-30,-56,30,-64,58,-20);q.bezierCurveTo(40,-30,36,-20,34,4);q.closePath()},'#e2333c',6);rr(-42,-6,82,18,9,'#fff',5);oval(58,-16,12,12,'#fff',5)});if(o.osso)no(44,20,1,.1,osso)})})}
function osso(){for(const a of[-26,26])for(const b of[-8,8])oval(a,b,11,11,'#fff6e0',6);rr(-28,-8,56,16,6,'#fff6e0',6);for(const a of[-26,26])for(const b of[-6,6])oval(a,b,8,8,'#fff6e0',0);rr(-28,-5,56,10,2,'#fff6e0',0)}
const presente=(x,y,w,h,c,f,e=1,rot=0)=>no(x,y,e,rot,()=>{rr(-w/2,-h,w,h,7,c,6);rr(-w*.1,-h,w*.2,h,0,f,0);rr(-w/2-6,-h-6,w+12,h*.26,6,c,6);rr(-w*.1,-h-6,w*.2,h*.26,0,f,0);for(const s of[-1,1])no(0,-h-8,1,s*.6,()=>oval(s*2,-14,11,18,f,5))});
// ---------- cenário de superfície
const CEU={dia:['#4aa6ea','#bfe6fb'],quente:['#f2a04c','#ffe3a4'],chuva:['#55667f','#a4b2c2'],noite:['#141a4a','#3d4a8f'],tarde:['#f08a5d','#ffd8a0']};
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mc=(a,b,k)=>{const A=hex(a),B=hex(b);return`rgb(${A.map((v,i)=>Math.round(mix(v,B[i],k)))})`};
function ceu(de,pa,k,cam,t){const a=CEU[de],b=CEU[pa];g.fillStyle=gr(0,0,0,H,mc(a[0],b[0],k),mc(a[1],b[1],k));g.fillRect(0,0,W,H);const n=(de==='noite'?1-k:0)+(pa==='noite'?k:0);if(n>0){const r=rnd(5);for(let i=0;i<90;i++){const s=.5+.5*Math.sin(t*3+i);g.globalAlpha=n*(.35+.6*s);oval(r()*W,r()*H*.75,1.5+r()*2.4,1.5+r()*2.4,'#fff',0)}g.globalAlpha=1}return n}
function nuvem(x,y,e,c='#fff',s='#cfdfee'){no(x,y,e,0,()=>{const f=c2=>{c2.moveTo(-110,30);c2.bezierCurveTo(-160,20,-140,-40,-90,-32);c2.bezierCurveTo(-70,-90,20,-90,36,-42);c2.bezierCurveTo(80,-70,130,-20,104,8);c2.bezierCurveTo(120,30,90,36,70,32);c2.closePath()};forma(f,gr(0,-70,0,36,c,s),6)})}
function arvore(x,y,e,t,c=['#59b944','#2f8a35'],frutas=0){no(x,y,e,Math.sin(t*1.3+x)*.012,()=>{forma(c2=>{c2.moveTo(-26,6);c2.quadraticCurveTo(-14,-80,-20,-170);c2.lineTo(20,-170);c2.quadraticCurveTo(14,-80,30,6);c2.closePath()},gr(-24,0,26,0,'#9a6a3e','#6d4526'),7);const B=[[-72,-206,64],[70,-214,66],[0,-286,82],[-44,-262,58],[48,-262,60],[0,-200,70]];g.beginPath();B.forEach(([a,b,r])=>{g.moveTo(a+r,b);g.arc(a,b,r,0,7)});g.lineWidth=14;g.strokeStyle=LN;g.stroke();g.fillStyle=gradR(-30,-300,240,c[0],c[1]);g.fill();for(const[a,b,r]of B)oval(a-r*.25,b-r*.3,r*.45,r*.3,'rgba(255,255,255,.16)',0);
  [[-70,-190],[66,-186],[-8,-232],[92,-244],[-96,-240],[30,-296]].forEach(([a,b],i)=>{const q=salta(clamp(frutas*6-i));if(q>0)no(a,b,q,Math.sin(t*2+i)*.1,()=>{linha([[0,-26],[0,-14]],LN,5);forma(c2=>{c2.moveTo(0,-18);c2.bezierCurveTo(26,-16,22,24,0,26);c2.bezierCurveTo(-24,24,-22,-14,0,-18)},gr(-16,-16,16,24,'#ffcf3a','#f0622d'),5)})})})}
function morros(cam,t){for(const[p,y,c1,c2,am]of[[.35,-250,'#9fd77f','#7cc25f',90],[.6,-120,'#7fcf52','#5cb23c',60]]){g.beginPath();const o=cam.x*(1-p);g.moveTo(-3000,400);for(let x=-3000;x<=3000;x+=40)g.lineTo(x+o,y+Math.sin(x*.0031+p*9)*am+Math.sin(x*.0074)*am*.35);g.lineTo(3000,400);g.closePath();g.fillStyle=gr(0,y-am,0,60,c1,c2);g.fill();g.lineWidth=5;g.strokeStyle='rgba(43,26,34,.55)';g.stroke()}}
const _r1=rnd(11),PEDR=Array.from({length:230},()=>[-1900+_r1()*3800,110+_r1()*2300,8+_r1()*26,_r1()]),TUFO=Array.from({length:130},()=>[-1800+_r1()*3600,_r1()]);
function solo(t){ // camadas de terra com franja de grama
 g.fillStyle=gr(0,0,0,700,'#8a5132','#a9603a');g.fillRect(-3000,0,6000,720);
 const cam=(y,c,a)=>{g.beginPath();g.moveTo(-3000,2700);for(let x=-3000;x<=3000;x+=50)g.lineTo(x,y+Math.sin(x*.0043+y)*a+Math.sin(x*.011)*a*.4);g.lineTo(3000,2700);g.closePath();g.fillStyle=c;g.fill();g.lineWidth=6;g.strokeStyle='rgba(43,26,34,.4)';g.stroke()};
 cam(640,gr(0,600,0,1300,'#c4683c','#b25732'),30);cam(1420,gr(0,1400,0,2000,'#c99a55','#a97c40'),36);cam(2050,'#6d6f80',30);
 for(const[x,y,r,q]of PEDR){oval(x,y,r*1.25,r*.85,q<.5?'#d99a72':q<.8?'#8f5a3e':'#b8aeb0',4,q*3,'rgba(43,26,34,.55)');oval(x-r*.3,y-r*.25,r*.4,r*.2,'rgba(255,255,255,.22)',0,q*3)}
 for(let i=0;i<26;i++){const x=-1700+i*137;forma(c=>{c.moveTo(x,60);c.bezierCurveTo(x+22,120,x-26,150,x+12,210+(i*37%60))},null,7,'#6b3f27')}
 g.beginPath();g.moveTo(-3000,-6);g.lineTo(3000,-6);for(let x=3000;x>=-3000;x-=54){const h=46+((x*7919)%31+31)%31;g.quadraticCurveTo(x-6,h+16,x-27,h*.55);g.quadraticCurveTo(x-44,h*.4,x-54,h)}g.closePath();g.fillStyle=gr(0,-10,0,80,'#7fdc3f','#3f9d2c');g.fill();g.lineWidth=6;g.strokeStyle=LN;g.stroke()}
function grama(t){for(const[x,q]of TUFO){const s=Math.sin(t*2+x)*4;linha([[x,-2],[x-7+s,-22-q*12]],'#4fb033',5);linha([[x+4,-2],[x+10+s,-26-q*10]],'#6fd03f',5);if(q>.8)oval(x+10+s,-34-q*10,7,7,q>.92?'#ffd84a':'#ff8fb0',3)}}
function cerca(x0,x1){for(let x=x0;x<=x1;x+=120)rr(x-10,-108,20,112,6,'#b98352',5);for(const y of[-88,-50])rr(x0-30,y,x1-x0+60,18,6,'#cf9a63',5)}
function chuva(t,al,yc=H){if(al<=0||yc<=0)return;g.save();g.setTransform(1,0,0,1,0,0);g.beginPath();g.rect(0,0,W,yc);g.clip();g.globalAlpha=al*.6;const r=rnd(3);for(let i=0;i<150;i++){const x=r()*W*1.2,v=1500+r()*900,y=(r()*H+t*v)%H,l=40+r()*40;linha([[x-y*.12,y],[x-y*.12-l*.12,y+l]],'#cfeaff',3)}g.restore()}
// ---------- palavras, eventos, câmera
let R;const lim=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
const EV={};function evento(nome){return EV[nome]??1e9}
let TT=0;const de=n=>TT-evento(n),k=(n,d=.5,at=0)=>clamp((TT-evento(n)-at)/d),ha=n=>TT>=evento(n),entre=(a,b)=>ha(a)&&!ha(b);
function camera(){const K=R.camera;let c={x:K[0].x,y:K[0].y,z:K[0].z};for(let i=1;i<K.length;i++){const q=K[i],p=suave(clamp((TT-evento(q.ev)-(q.at||0))/(q.d||.7)));if(p<=0)continue;c={x:mix(c.x,q.x,p),y:mix(c.y,q.y,p),z:c.z*Math.pow(q.z/c.z,p)}}
 const u=K.filter(q=>!q.ev||TT>=evento(q.ev)).at(-1),dt=TT-(u.ev?evento(u.ev):0);c.z*=1+Math.min(.05,dt*.008);c.x+=Math.sin(TT*.7)*5;c.y+=Math.cos(TT*.9)*5;for(const s of R.tremores||[]){const d=TT-evento(s);if(d>0&&d<.6){c.x+=Math.sin(TT*80)*16*(1-d/.6);c.y+=Math.cos(TT*71)*16*(1-d/.6)}}return c}
function legenda(c,s){const G=c._g;if(!G)return;const q=G.find((x,i)=>s>=x.i-.02&&s<(G[i+1]?G[i+1].i:x.f+.6));if(!q)return;let n=68;g.font=FT(n);const e=n*.3,to=q.p.reduce((a,p)=>a+g.measureText(p.v).width+e,-e);if(to>930)n*=930/to;g.font=FT(n);const L=q.p.map(p=>g.measureText(p.v).width),T=L.reduce((a,b)=>a+b,0)+n*.3*(L.length-1);const kk=.9+.1*salta((s-q.i)/.16);g.save();g.translate(W/2,1395);g.scale(kk,kk);let x=-T/2;q.p.forEach((p,i)=>{const at=s>=p.i-.02&&(!q.p[i+1]||s<q.p[i+1].i-.02);txt(p.v,x+L[i]/2,0,n,at?AM:BR);x+=L[i]+n*.3});g.restore()}
function preparar(){for(const c of R.cenas){const G=[];let A=null;for(const p of c.palavras||[]){const v=p.t,t=A?A.p.reduce((a,x)=>a+x.v.length+1,0)+v.length:0;if(!A||A.fim||A.p.length>=3||t>18){A={i:p.i,p:[]};G.push(A)}A.p.push({v,i:p.i,f:p.f});A.f=p.f;if(/[.,:;!?…]["]?$/.test(v))A.fim=1}c._g=G}
 for(const[n,v]of Object.entries(R.eventos)){const c=R.cenas[v[0]];if(!c)throw'evento sem cena: '+n;let s=0;if(typeof v[1]==='number')s=v[1];else{const w=(c.palavras||[]).find(x=>lim(x.t)===lim(v[1]));if(w)s=w.i;else if(!R._semvoz)console.warn('palavra não achada',n,v[1])}EV[n]=c.inicio+s+(v[2]||0)}}
window.abrir=async r=>{R=r;const f=new FontFace('Bloco',`url(${r.fonte})`);await f.load();document.fonts.add(f);preparar();return r.total};
window.quadro=(t,q=.93)=>{TT=t;const c=R.cenas.find(x=>t<x.inicio+x.dur)||R.cenas.at(-1);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;const cam=R._cam||camera();desenharMundo(cam,t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;if(R._thumb)capa(t);else{sobreTela(t,cam);legenda(c,t-c.inicio)}return saida.toDataURL('image/jpeg',q)};
const entrar=c=>{g.setTransform(c.z,0,0,c.z,W/2-c.x*c.z,H/2-c.y*c.z)};
