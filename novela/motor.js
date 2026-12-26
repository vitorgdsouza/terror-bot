// FORA DA CHAMADA: motor 2D da novela de bonecos palito (26/12). Boneco com esqueleto: pés em (0,0), altura ~600.
// Nada aqui copia o vídeo de referência: cabeças de formatos diferentes, coloridas, roupas e rostos próprios. Sem cicatriz, sem cachecol.
let g=null;const LN='#1b1922';
const mix=(a,b,k)=>a+(b-a)*k,clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),suave=x=>{x=clamp(x);return x*x*(3-2*x)},pol=(x,y,a,r)=>[x+Math.sin(a)*r,y+Math.cos(a)*r];
const salta=x=>{x=clamp(x);return 1-Math.pow(2,-9*x)*Math.cos(x*9)};
function no(x,y,e,rot,f){g.save();g.translate(x,y);if(rot)g.rotate(rot);if(e!==1)Array.isArray(e)?g.scale(e[0],e[1]):g.scale(e,e);f();g.restore()}
function forma(f,fill,lw=7,st=LN){g.beginPath();f(g);if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.lineJoin='round';g.lineCap='round';g.stroke()}}
const oval=(x,y,a,b,fill,lw=7,rot=0,st=LN)=>forma(c=>c.ellipse(x,y,a,b,rot,0,6.2832),fill,lw,st),rr=(x,y,w,h,r,fill,lw=7,st=LN)=>forma(c=>c.roundRect(x,y,w,h,r),fill,lw,st);
const poli=(p,fill,lw=7,st=LN)=>forma(c=>{p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath()},fill,lw,st);
function linha(ps,cor,lw){g.beginPath();g.moveTo(ps[0][0],ps[0][1]);if(ps.length===3){const[a,b,c]=ps;const k=.62;g.lineTo(mix(a[0],b[0],k),mix(a[1],b[1],k));g.quadraticCurveTo(b[0],b[1],mix(c[0],b[0],k),mix(c[1],b[1],k));g.lineTo(c[0],c[1])}else for(const p of ps.slice(1))g.lineTo(p[0],p[1]);g.lineWidth=lw;g.strokeStyle=cor;g.lineCap='round';g.lineJoin='round';g.stroke()}
const gl=(x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q},gr=(x,y,r,...c)=>{const q=g.createRadialGradient(x,y,0,x,y,r);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
// mecha de cabelo/pano que balança: raiz, comprimento, ângulo, largura, atraso
function mecha(x,y,L,a,w,sw,cor,lw=7){const n=8,A=[],B=[];let px=x,py=y;for(let i=0;i<=n;i++){const u=i/n,an=a+sw*u*u,ww=w*(1-u*.86)*(u<.12?.75:1);A.push([px-Math.cos(an)*ww/2,py+Math.sin(an)*ww/2]);B.unshift([px+Math.cos(an)*ww/2,py-Math.sin(an)*ww/2]);px+=Math.sin(an)*L/n;py+=Math.cos(an)*L/n}forma(c=>{const P=[...A,...B];c.moveTo(P[0][0],P[0][1]);for(let i=1;i<P.length;i++){const q=P[i],r=P[(i+1)%P.length];c.quadraticCurveTo(q[0],q[1],(q[0]+r[0])/2,(q[1]+r[1])/2)}c.closePath()},cor,lw)}
// ---------- elenco. pele = cor da cabeça e das mãos
const ELENCO={
 binho:{nome:'BINHO',pele:'#ffe9b8',som:'#f0cf8a',roupa:'#f6c22e',roupa2:'#d99a14',calca:'#3f5878',tenis:'#e8573f',cabelo:'#4a2f22',alt:1,cab:[70,84],larg:62},
 re:{nome:'RÊ',pele:'#dfe9f7',som:'#b4c7e2',roupa:'#2f5fb5',roupa2:'#214685',calca:'#27314a',tenis:'#f2f4f8',cabelo:'#1f2a52',alt:1.04,cab:[76,76],larg:50},
 pudim:{nome:'PUDIM',pele:'#ffd9b0',som:'#eeb47c',roupa:'#b9713a',roupa2:'#8f5226',calca:'#5d4a3c',tenis:'#f0a23c',cabelo:'#6b3d1f',alt:.95,cab:[98,80],larg:80},
 gi:{nome:'GI',pele:'#ffdce4',som:'#f3b3c3',roupa:'#ff5f97',roupa2:'#d83a74',calca:'#3a2c4d',tenis:'#ffffff',cabelo:'#7a2f6e',alt:.98,cab:[74,78],larg:50},
 zero:{nome:'ZERO',pele:'#d9d6dd',som:'#aeaab5',roupa:'#5d5b68',roupa2:'#42404b',calca:'#2b2932',tenis:'#c33b3b',cabelo:'#23212a',alt:1.1,cab:[68,78],larg:60},
 teo:{nome:'TÉO',pele:'#d8f0cf',som:'#a9d49a',roupa:'#fafaf2',roupa2:'#4fae5a',calca:'#7a4fa0',tenis:'#ff8a2a',tenis2:'#3aa7e0',cabelo:'#c9562a',alt:1.02,cab:[70,88],larg:52},
 lua:{nome:'LUA',pele:'#e4def5',som:'#bcb1de',roupa:'#4b3f86',roupa2:'#342b63',calca:'#2a2450',tenis:'#1f1b3a',cabelo:'#20265a',alt:.94,cab:[72,80],larg:54}};
// ---------- rosto. F={ab:abertura 0..1.3, ox,oy: olhar, sob: altura da sobrancelha, ang: raiva(+)/tristeza(-), boca, fala:0..1}
const HUM={normal:{ab:1,sob:0,ang:0,boca:'reta'},feliz:{ab:1,sob:-6,ang:-.1,boca:'sorriso'},medo:{ab:1.28,sob:-16,ang:-.42,boca:'treme'},susto:{ab:1.35,sob:-22,ang:-.2,boca:'o'},bravo:{ab:.72,sob:9,ang:.42,boca:'dentes'},serio:{ab:.68,sob:5,ang:.18,boca:'reta'},desconfia:{ab:.55,sob:3,ang:.25,boca:'torta'},triste:{ab:.8,sob:-7,ang:-.45,boca:'triste'},rindo:{ab:0,sob:-9,ang:-.1,boca:'riso'},grito:{ab:1.3,sob:-18,ang:-.3,boca:'grito'},sono:{ab:.42,sob:0,ang:-.05,boca:'reta'},fala:{ab:1,sob:-3,ang:0,boca:'fala'}};
function boca(tp,x,y,f=0){const v='#6e1f2e',lg='#f0707d';no(x,y,1,0,()=>{
 if(tp==='reta')linha([[-15,0],[15,0]],LN,7);
 else if(tp==='sorriso')forma(c=>{c.moveTo(-24,-5);c.quadraticCurveTo(0,20,24,-5)},null,7);
 else if(tp==='torta')forma(c=>{c.moveTo(-18,4);c.quadraticCurveTo(2,4,18,-7)},null,7);
 else if(tp==='triste')forma(c=>{c.moveTo(-18,8);c.quadraticCurveTo(0,-8,18,8)},null,7);
 else if(tp==='treme')forma(c=>{c.moveTo(-22,3);for(let i=0;i<4;i++)c.quadraticCurveTo(-16+i*11,i%2?12:-7,-11+i*11,3)},null,6);
 else if(tp==='o')oval(0,5,11,15,v,6);
 else if(tp==='dentes'){rr(-24,-9,48,20,8,'#fffdf5',6);linha([[-22,1],[22,1]],LN,4);for(const a of[-10,2,13])linha([[a,-8],[a,10]],LN,3)}
 else if(tp==='riso'){forma(c=>{c.moveTo(-29,-9);c.quadraticCurveTo(0,-3,29,-9);c.quadraticCurveTo(24,32,0,32);c.quadraticCurveTo(-24,32,-29,-9)},v,6);oval(0,23,14,7,lg,0);rr(-19,-7,38,8,3,'#fffdf5',0)}
 else if(tp==='grito'){oval(0,12,23,29,v,7);oval(0,27,13,9,lg,0);rr(-13,-12,26,8,3,'#fffdf5',0)}
 else{const a=4+f*17;oval(0,2+a*.3,15-f*2,a,v,6);if(f>.45)oval(0,4+a*.75,8,a*.3,lg,0)}})}
function olho(x,y,a,b,o){if(o.ab<=.06){forma(c=>{c.moveTo(x-a,y+3);c.quadraticCurveTo(x,y-(o.riso?15:-9),x+a,y+3)},null,7);return}
 const h=Math.max(3,b*Math.min(1.25,o.ab));oval(x,y,a,h,'#fffefa',6);g.save();g.beginPath();g.ellipse(x,y,a-2,h-2,0,0,6.2832);g.clip();const p=o.p||.52,px=x+(o.ox||0)*a*.42,py=y+(o.oy||0)*h*.35;if(o.iris)oval(px,py,a*(p+.2),a*(p+.2),o.iris,0);oval(px,py,a*p,a*p*1.12,LN,0);oval(px-a*.2,py-a*.24,a*.17,a*.17,'#fff',0);g.restore();if(o.olheira)forma(c=>{c.moveTo(x-a*.8,y+h+7);c.quadraticCurveTo(x,y+h+15,x+a*.8,y+h+7)},null,4,'rgba(80,60,130,.5)')}
function rosto(id,F,vx,t){const E=ELENCO[id],[w,h]=E.cab,H={...HUM[F.hum||'normal'],...F},pis=((t+id.length*1.37+id.charCodeAt(1)*.11)%3.4)<.12&&H.ab>.2?.05:H.ab,dx=vx*w*.34,k=1-Math.abs(vx)*.22;
 const cfg={binho:[24,19,24,0],re:[25,17,15,2],pudim:[33,13,15,4],gi:[25,20,22,0],zero:[24,17,16,3],teo:[23,19,22,2],lua:[27,22,21,4]}[id],[ex,ea,eb,ey]=cfg;
 for(const s of[-1,1]){const kk=k*(1-Math.max(0,s*vx)*.28);if(id==='zero'&&s===-1&&!F.semFranja)continue;const a=ea*kk*(id==='teo'&&s===1?.78:1),b=eb*(id==='teo'&&s===1?.78:1);
  olho(dx+s*ex*k,ey,a,b,{ab:pis,ox:H.ox??vx*.6,oy:H.oy||0,riso:H.boca==='riso'||H.boca==='sorriso',p:id==='pudim'?.62:id==='lua'?.46:.5,iris:{gi:'#c0508a',lua:'#6f62c8',re:'#5b8fd8'}[id],olheira:id==='lua'});
  if(id==='gi')for(const j of[0,1])linha([[dx+s*(ex*k+a*.8),ey-b*.62-j*7],[dx+s*(ex*k+a*1.38),ey-b*.95-j*9]],LN,5);
  no(dx+s*ex*k,ey-eb-15+H.sob,1,s*H.ang,()=>rr(-ea*kk*1.05,-5,ea*kk*2.1,id==='pudim'?9:id==='zero'?14:11,5,E.cabelo,0))}
 if(id==='re'){for(const s of[-1,1])rr(dx+s*ex*k-24*k,ey-21,48*k,42,11,'rgba(190,225,255,.10)',7,'#1d4fa0');linha([[dx-4,ey-3],[dx+4,ey-3]],'#1d4fa0',7)}
 if(id==='pudim')for(const s of[-1,1])oval(dx+s*58*k,28,17,11,'rgba(240,110,90,.42)',0);
 if(id==='gi')for(const s of[-1,1])oval(dx+s*47*k,28,12,8,'rgba(255,80,130,.4)',0);
 if(id==='teo')for(const[a,b]of[[-46,26],[-37,34],[-52,36],[46,26],[38,35],[53,36]])oval(dx+a*k,b,3.4,3.4,'#6fae5e',0);
 oval(dx+vx*13,ey+eb+(id==='re'?9:5),id==='pudim'?10:6,id==='pudim'?7:5,E.som,0);
 boca(H.boca,dx+vx*6,h*.6+(id==='re'?2:0),F.fala||0)}
function cabeloLua(sw,t){const[w,h]=ELENCO.lua.cab,C=ELENCO.lua.cabelo;for(const s of[-1,1])mecha(s*w*.62,-20,340,s*.09,96,sw+Math.sin(t*1.3+s)*.05,C,8);rr(-w*1.0,-h*.7,w*2.0,230,50,C,0)}
// ---------- cabeça de cada um (centro em 0,0)
function crânio(id,E){const[w,h]=E.cab,f=gr(-w*.35,-h*.4,w*2.1,'#ffffff',E.pele,E.pele,E.som);
 if(id==='re')rr(-w,-h,w*2,h*2,30,f,8);
 else if(id==='teo')forma(c=>{c.moveTo(0,-h*1.12);c.bezierCurveTo(w*.62,-h*.72,w*1.08,-h*.1,w*.98,h*.36);c.bezierCurveTo(w*.86,h*1.08,-w*.86,h*1.08,-w*.98,h*.36);c.bezierCurveTo(-w*1.08,-h*.1,-w*.62,-h*.72,0,-h*1.12)},f,8);
 else if(id==='gi')forma(c=>{c.moveTo(0,-h);c.bezierCurveTo(w*1.24,-h,w*1.14,h*.34,w*.52,h*.8);c.quadraticCurveTo(0,h*1.18,-w*.52,h*.8);c.bezierCurveTo(-w*1.14,h*.34,-w*1.24,-h,0,-h)},f,8);
 else oval(0,0,w,h,f,8)}
function cabeca(id,F,vx,costas,sw,t){const E=ELENCO[id],[w,h]=E.cab,C=E.cabelo,C2='rgba(255,255,255,.16)';
 // atrás
 if(id==='gi')no(-vx*46+(costas?0:-30),-h*.72,1,0,()=>{for(const[a,b,L]of[[-.95,74,215],[-.4,78,255],[-.66,104,275]])mecha(8,2,L,a-(vx||.2)*.3,b,sw*1.3+.35+Math.sin(t*2.1+a*3)*.1,C,8);oval(6,-4,24,20,'#ff5f97',7)});
 if(id==='zero')forma(c=>{c.moveTo(-w*1.22,h*.86);c.bezierCurveTo(-w*1.6,-h*.7,-w*.6,-h*1.5,w*.12,-h*1.42);c.bezierCurveTo(w*1.05,-h*1.36,w*1.55,-h*.4,w*1.2,h*.86);c.closePath()},gl(0,-h,0,h,'#74717f',E.roupa2),8);
 if(id==='binho'){for(const s of[-1,1])oval(s*w*.99,8,11,17,E.pele,7)}
 if(id==='pudim')for(const s of[-1,1])oval(s*w*.98,10,12,18,E.pele,7);
 crânio(id,E);
 if(costas){if(id==='binho')forma(c=>{c.moveTo(-w,0);c.bezierCurveTo(-w*1.05,-h*1.1,w*1.05,-h*1.1,w,0);c.bezierCurveTo(w*.7,h*.5,-w*.7,h*.5,-w,0)},C,7);
  if(id==='re')rr(-w-4,-h-6,w*2+8,h*1.72,30,C,8);if(id==='gi')forma(c=>{c.ellipse(0,-10,w*.98,h*.9,0,0,6.29)},C,7);if(id==='teo')forma(c=>{c.ellipse(0,-6,w*.94,h*.76,0,0,6.29)},C,7);
  if(id==='lua'){rr(-w*1.06,-h*1.02,w*2.12,h*2+190,70,C,8)}if(id==='zero')oval(0,0,w*1.2,h*1.22,E.roupa,8);if(id==='pudim')forma(c=>{c.ellipse(0,14,w*.95,h*.66,0,0,6.29)},C,7)}
 else rosto(id,F,vx,t);
 // na frente
 const f=vx*16;
 if(id==='binho'){mecha(8+f,-h*.72,112,2.62,34,sw*1.6+Math.sin(t*3)*.12,C,7);mecha(-14+f,-h*.72,86,3.6,28,sw*1.3,C,7);mecha(30+f,-h*.66,72,2.1,24,sw*1.2,C,7);if(!costas)forma(c=>{c.moveTo(-w*.93,-h*.26);c.bezierCurveTo(-w*1.0,-h*1.22,w*1.0,-h*1.22,w*.93,-h*.26);c.quadraticCurveTo(w*.55,-h*.72,f,-h*.56);c.quadraticCurveTo(-w*.5,-h*.74,-w*.93,-h*.26)},C,7);}
 if(id==='re'&&!costas){forma(c=>{c.moveTo(-w-7,h*.62);c.lineTo(-w-7,-h*.4);c.quadraticCurveTo(-w-5,-h-12,-w*.3,-h-12);c.lineTo(w*.3,-h-12);c.quadraticCurveTo(w+5,-h-12,w+7,-h*.4);c.lineTo(w+7,h*.62);c.lineTo(w*.8,h*.62);c.lineTo(w*.8,-h*.42);c.lineTo(-w*.8,-h*.42);c.lineTo(-w*.8,h*.62);c.closePath()},C,7);linha([[-w*.4,-h*.86],[w*.1,-h*.86]],'rgba(140,180,255,.5)',8);rr(w*.42+f,-h*.72,40,13,6,'#ff5a4a',5)}
 if(id==='pudim'){forma(c=>{c.moveTo(-w*1.0,-h*.3);c.bezierCurveTo(-w*1.0,-h*1.5,w*1.0,-h*1.5,w*1.0,-h*.3);c.closePath()},gl(0,-h*1.3,0,-h*.3,'#ffa94a','#ee7d1c'),8);for(const a of[-.55,-.18,.2,.56])forma(c=>{c.moveTo(a*w,-h*.44);c.quadraticCurveTo(a*w*.9,-h*.9,a*w*.5,-h*1.12)},null,4,'rgba(130,60,10,.45)');rr(-w*1.07,-h*.56,w*2.14,31,15,'#ffc27a',7);no(0,-h*1.22,1,sw*.8,()=>oval(0,-14,25,23,'#fff2dc',7))}
 if(id==='gi'&&!costas){forma(c=>{c.moveTo(-w*.99,-h*.02);c.bezierCurveTo(-w*1.34,-h*1.5,w*1.34,-h*1.5,w*.99,-h*.02);c.bezierCurveTo(w*.86,-h*.5,w*.4,-h*.72,-w*.18+f,-h*.78);c.bezierCurveTo(-w*.4,-h*.62,-w*.8,-h*.46,-w*.95,-h*.06)},C,7);for(const s of[-1,1])no(s*w*.92,h*.34,1,Math.sin(t*3)*.15+sw,()=>poli([[0,-4],[5,8],[17,9],[8,17],[11,29],[0,22],[-11,29],[-8,17],[-17,9],[-5,8]],'#ffd84a',4))}
 if(id==='zero'){if(!costas){forma(c=>{c.moveTo(-w*1.0,h*.2);c.bezierCurveTo(-w*1.16,-h*1.36,w*1.16,-h*1.4,w*1.0,-h*.04);c.bezierCurveTo(w*.6,-h*.66,w*.3,-h*.66,w*.06+f,-h*.52);c.bezierCurveTo(-w*.05,-h*.1,-w*.3,h*.34,-w*.62,h*.52);c.quadraticCurveTo(-w*.9,h*.4,-w*.96,h*.12)},C,7);forma(c=>{c.moveTo(-w*1.0,h*.8);c.bezierCurveTo(-w*1.32,-h*.6,-w*.5,-h*1.24,w*.1,-h*1.2);c.bezierCurveTo(w*.86,-h*1.16,w*1.28,-h*.4,w*1.0,h*.8)},null,20,E.roupa);forma(c=>{c.moveTo(-w*1.0,h*.8);c.bezierCurveTo(-w*1.32,-h*.6,-w*.5,-h*1.24,w*.1,-h*1.2);c.bezierCurveTo(w*.86,-h*1.16,w*1.28,-h*.4,w*1.0,h*.8)},null,3,'rgba(255,255,255,.25)')}}
 if(id==='teo'){const K=[[-58,-.34,19],[60,-.34,19],[-50,-.66,22],[52,-.68,22],[-30,-.96,24],[34,-.98,24],[2,-.84,23],[-12,-1.2,23],[17,-1.22,22]];for(const[a,b,r]of K)oval(a+f*.6+sw*20*(-b),b*h,r+3,r+2,LN,0);for(const[a,b,r]of K)oval(a+f*.6+sw*20*(-b),b*h,r-4,r-5,C,0);for(const[a,b,r]of K)forma(c=>c.arc(a+f*.6+sw*20*(-b)-2,b*h,r*.45,2.6,5.6),null,4,'rgba(255,200,150,.45)')}
 if(id==='lua'&&!costas){forma(c=>{c.moveTo(-w*1.04,h*.62);c.bezierCurveTo(-w*1.34,-h*1.52,w*1.34,-h*1.52,w*1.04,h*.62);c.bezierCurveTo(w*.86,h*.1,w*.86,-h*.2,w*.72,-h*.42);c.lineTo(w*.2+f,-h*.44);c.lineTo(w*.1+f,-h*.62);c.lineTo(-w*.06+f,-h*.44);c.lineTo(-w*.72,-h*.42);c.bezierCurveTo(-w*.86,-h*.2,-w*.86,h*.1,-w*1.04,h*.62)},C,7);no(w*.56+f,-h*.62,1,.3,()=>forma(c=>{c.arc(0,0,15,.6,5.2);c.quadraticCurveTo(-3,0,12,9)},'#ffe58a',5));linha([[-w*.5,-h*.82],[-w*.12,-h*.92]],'rgba(130,150,255,.5)',7)}}
// ---------- mãos e tênis
function mao(x,y,a,tp,E,e=1){no(x,y,e,-a,()=>{const p=E.pele;if(tp==='bolso')return;
 if(tp==='aberta'){for(const[q,l]of[[-.62,24],[-.2,30],[.2,30],[.6,26]]){const[u,v]=pol(0,12,q,l);linha([[0,10],[u,v]],LN,18);}linha([[-8,8],[-26,8]],LN,17);oval(0,10,18,18,p,6);for(const[q,l]of[[-.62,24],[-.2,30],[.2,30],[.6,26]]){const[u,v]=pol(0,12,q,l);linha([[0,10],[u,v]],p,9)}linha([[-8,8],[-26,8]],p,8)}
 else if(tp==='aponta'){linha([[0,12],[0,46]],LN,19);oval(0,12,18,17,p,6);linha([[0,16],[0,46]],p,10);for(const q of[-9,0,9])linha([[q,20],[q,26]],LN,3)}
 else{oval(0,12,20,18,p,7);for(const q of[-8,1,10])linha([[q,18],[q,27]],LN,4)}})}
function tenis(x,y,a,cor,o={}){no(x,y,1,a,()=>{forma(c=>{c.moveTo(-23,-22);c.lineTo(17,-24);c.quadraticCurveTo(26,-6,56,-2);c.quadraticCurveTo(66,4,64,18);c.lineTo(-25,18);c.closePath()},cor,7);rr(-28,11,95,14,7,'#fffdf6',6);for(const q of[0,1,2])linha([[13+q*10,-15+q*5],[23+q*9,-21+q*7]],'#fffdf6',5);if(o.solto)forma(c=>{c.moveTo(20,-14);c.bezierCurveTo(44,-34,54,-10,38,2);c.bezierCurveTo(58,10,76,-2,84,16)},null,5,'#fffdf6')})}
// ---------- tronco
function tronco(id,E,L,costas,t){const w=E.larg,A=E.roupa,B=E.roupa2,h=-168; // ombro em y=h, quadril em 0
 if(id==='lua'){forma(c=>{c.moveTo(-w*.66,h);c.quadraticCurveTo(0,h-22,w*.66,h);c.bezierCurveTo(w*1.05,-30,w*1.2,90,w*1.32,176);c.quadraticCurveTo(0,204,-w*1.32,176);c.bezierCurveTo(-w*1.2,90,-w*1.05,-30,-w*.66,h)},gl(-w,0,w,0,'#5f51a6',A,B),8);if(!costas){linha([[0,h+18],[0,186]],B,7);for(let i=0;i<4;i++)oval(13,h+46+i*56,6,6,'#ffe58a',4)}return}
 const lg=id==='zero'?[.82,1.06,40]:id==='pudim'?[.86,1.06,14]:id==='binho'?[.8,1.1,26]:[.82,.8,8];
 if(id==='binho')oval(0,h+2,46,25,B,7);
 forma(c=>{c.moveTo(-w*lg[0],h+10);c.quadraticCurveTo(0,h-24,w*lg[0],h+10);c.bezierCurveTo(w*(lg[1]+.08),h*.55,w*lg[1],-20,w*lg[1],lg[2]);c.quadraticCurveTo(0,lg[2]+20,-w*lg[1],lg[2]);c.bezierCurveTo(-w*lg[1],-20,-w*(lg[1]+.08),h*.55,-w*lg[0],h+10)},gl(-w,0,w,0,A,A,B),8);
 g.save();g.beginPath();g.moveTo(-w*lg[0],h+8);g.quadraticCurveTo(0,h-22,w*lg[0],h+8);g.lineTo(w*lg[1],lg[2]);g.lineTo(-w*lg[1],lg[2]);g.closePath();g.clip();
 if(id==='pudim')for(let i=0;i<4;i++)rr(-120,h+26+i*48,240,20,0,'#e6b27a',0);if(id==='teo')for(let i=0;i<6;i++)rr(-120,h+6+i*32,240,15,0,B,0);g.restore();
 if(id==='binho'&&!costas){rr(-34,-42,68,44,14,B,6);for(const s of[-1,1])linha([[s*13,h+16],[s*15,h+62]],'#fff6dc',6)}
 if(id==='zero'&&!costas){linha([[0,h+18],[0,42]],B,6);for(const s of[-1,1])poli([[s*12,-18],[s*50,-18],[s*54,28],[s*12,28]],B,5)}
 if(id==='re'&&!costas){poli([[-20,h-6],[0,h+58],[20,h-6]],'#fff',6);poli([[-7,h+10],[7,h+10],[9,h+48],[0,h+60],[-9,h+48]],'#ff5a4a',4);linha([[0,h+60],[0,4]],B,6);rr(17,h+62,22,15,3,'#ffd84a',4)}
 if(id==='gi'&&!costas){poli([[-22,h-4],[22,h-4],[15,8],[-15,8]],'#fff3f7',6);for(const s of[-1,1])poli([[s*20,h-6],[s*37,h+40],[s*19,h+56]],B,5)}
 if(id==='teo'){for(const s of[-1,1])linha([[s*24,h+2],[s*22,8]],'#ffb52e',11)}
 if(id==='pudim')for(const s of[-1,1])forma(c=>{c.moveTo(s*50,h+2);c.quadraticCurveTo(s*62,h+70,s*66,h+112)},null,15,'#3f7f6a')}
// ---------- boneco completo
// P={x,y,e,dir,vx(rosto -1..1),costas,inc(inclina),cab,qy(quadril desce),pe:[cL,cL2,cR,cR2],br:[aL,aL2,aR,aR2],ml,mr(mãos),F(rosto),sw(balanço),obj:{r:fn,l:fn},chao}
const PADRAO={pe:[-.13,-.02,.13,.02],br:[-.32,-.12,.32,.12]};
function boneco(id,P,t){if(P.rot){const y0=-300*ELENCO[id].alt*(P.e||1);no(P.x,P.y+y0,1,P.rot,()=>boneco(id,{...P,rot:0,x:0,y:-y0,chao:0},t));return}const E=ELENCO[id],e=(P.e||1)*E.alt,vx=P.vx??0,sw=(P.sw||0)+Math.sin(t*1.9+id.length)*.04,res=Math.sin(t*2.3+id.length*2)*3,pe=P.pe||PADRAO.pe,br=P.br||PADRAO.br,C=138,B=88;
 no(P.x,P.y,[e*(P.dir||1),e],0,()=>{if(P.chao!==0)oval(0,4,96,13,'rgba(8,6,20,.38)',0);
  // quadril: o pé mais baixo encosta no chão
  const alc=i=>Math.cos(pe[i])*C*.98+Math.cos(pe[i+1])*C,hy=-Math.max(alc(0),alc(2))-22+(P.qy||0),inc=(P.inc||0),ox=P.qx||0;
  const perna=(i,s,cor)=>{const q=[ox+s*16,hy-4],j=pol(q[0],q[1],pe[i],C),f=pol(j[0],j[1],pe[i+1],C);if(id!=='lua'||1){linha([q,j,f],LN,25);linha([q,j,f],cor,12)}tenis(f[0],f[1]+3,-(pe[i+1])*.75+(P.ta?.[i/2]||0),i===2&&E.tenis2?E.tenis2:E.tenis,{solto:id==='binho'&&i===2})};
  perna(0,-1,E.calca);perna(2,1,E.calca);
  no(ox,hy,1,inc,()=>{const h=-168+res*.5,om=id==='pudim'?62:id==='zero'?48:id==='binho'?47:39,man=id==='teo'?'#fafaf2':E.roupa;
   const bracoF=(i,s,mt,ob)=>{if(typeof ob==="function")ob={f:ob};const q=[s*om,h+20],bol=mt==='bolso',a=bol?s*.42:br[i],a2=bol?-s*.62:br[i+1],j=pol(q[0],q[1],a,B),f=pol(j[0],j[1],a2,bol?70:B);linha([q,j,f],LN,id==='binho'||id==='zero'?34:26);linha([q,j,[mix(j[0],f[0],.86),mix(j[1],f[1],.86)]],man,id==='binho'||id==='zero'?21:13);if(!bol){if(ob&&ob.tras)ob.f(f[0],f[1],a2);mao(f[0],f[1],a2,mt||'punho',E,id==='pudim'?1.12:1);if(ob&&!ob.tras)ob.f(f[0],f[1],a2)}};
   if(id==='pudim')rr(-74,h+8,148,140,34,'#3f7f6a',8);
   const atras=P.atras||[];if(atras.includes('l'))bracoF(0,-1,P.ml,P.obj?.l);if(atras.includes('r'))bracoF(2,1,P.mr,P.obj?.r);
   linha([[0,h+4],[0,h-34]],LN,26);linha([[0,h+4],[0,h-34]],E.som,13);
   if(id==='lua'&&!P.costas)no(0,h-34-E.cab[1]*.86+res,1,(P.cab||0)*.5,()=>cabeloLua(sw,t));
   tronco(id,E,0,P.costas,t);if(P.frente)P.frente(h);
   no(0,h-34-E.cab[1]*.86+res,1,(P.cab||0)-inc*.5+Math.sin(t*1.3+id.length)*.015,()=>cabeca(id,P.F||{},vx,P.costas,sw,t));
   if(!atras.includes('l'))bracoF(0,-1,P.ml,P.obj?.l);if(!atras.includes('r'))bracoF(2,1,P.mr,P.obj?.r)})})}
// ---------- objetos
const prancheta=(x,y,a)=>no(x,y+6,1,-.12,()=>{rr(-36,-58,72,92,7,'#a9713f',6);rr(-28,-46,56,72,3,'#fffdf5',4);for(let i=0;i<4;i++)linha([[-19,-32+i*14],[17,-32+i*14]],'#9fb0c8',4);rr(-15,-66,30,16,5,'#c3ccd8',5)});
const celular=(x,y,a)=>no(x,y-8,1,.1,()=>{g.save();g.globalCompositeOperation='screen';oval(-20,-20,150,150,gr(-20,-20,150,'rgba(190,220,255,.5)','rgba(150,190,255,0)'),0);g.restore();rr(-21,-42,42,78,9,'#2a2440',6);oval(0,-26,6,6,'#cfe6ff',0)});
const lanche=(x,y,a)=>no(x,y+18,1,.05,()=>{rr(-34,-18,68,40,10,'#e8b05a',6);rr(-38,-4,76,12,5,'#6fc06a',4);rr(-34,-26,68,20,10,'#f3c777',6)});
const caderno=(x,y,a)=>no(x+20,y-6,1,-.06,()=>{rr(-46,-54,92,108,8,'#26214d',7);rr(-34,-42,68,84,4,'#3a3376',0);forma(c=>{c.arc(2,-2,19,.6,5.3);c.quadraticCurveTo(-4,-2,16,8)},'#ffe58a',4);for(let i=0;i<6;i++)oval(-46,-42+i*17,5,5,'#c3ccd8',3)});
const cracha=h=>no(-4,h+96,1,.07,()=>{linha([[-22,-92],[0,-24],[24,-92]],'#d8433a',6);forma(c=>{c.moveTo(-26,-24);c.lineTo(27,-24);c.lineTo(27,20);c.lineTo(17,29);c.lineTo(9,18);c.lineTo(-2,31);c.lineTo(-11,20);c.lineTo(-26,30);c.closePath()},'#fffdf5',5);rr(-18,-15,17,20,3,'#9fc0e8',0);linha([[5,-10],[19,-10]],'#8a94a8',4);linha([[5,1],[16,1]],'#8a94a8',4)});
