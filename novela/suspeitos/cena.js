// "Um deles não existe": os sete suspeitos. Usa os planos e ajudantes do ep1/cena.js (sobrescreve quadro e thumb).
const NOM={binho:'BINHO',re:'RÊ',pudim:'PUDIM',gi:'GI',zero:'ZERO',teo:'TÉO',lua:'LUA'};
const PISTA={binho:'O crachá dele rasgou',re:'Contou seis. São sete',pudim:'Tem farelo na mochila',gi:'A live tem 0 pessoas',zero:'Já sabia do portão',teo:'Ri na hora errada',lua:'Ela sabe quem é'};
const ORD=['binho','re','pudim','gi','zero','teo','lua'];
function parede(cx,z,t,luz){const v0=cx-W/z,v1=cx+W/z;g.fillStyle=gl(0,-1900,0,0,'#26345f','#3f538f','#4b62a3');g.fillRect(v0,-2600,v1-v0,2600);
 for(let i=0;i<11;i++){const y=-120-i*110;linha([[v0,y],[v1,y]],i%2?'rgba(255,255,255,.13)':'rgba(255,255,255,.34)',i%2?4:7);if(i%2===0)for(let k=Math.floor(v0/760);k<=v1/760+1;k++){g.font='900 42px "Archivo Black"';g.textAlign='left';g.fillStyle='rgba(255,255,255,.5)';g.fillText(`${(1+i*.1).toFixed(1).replace('.',',')} m`,k*760-330,y-12)}}
 g.fillStyle=gl(0,0,0,700,'#5a4552','#2b2038');g.fillRect(v0,0,v1-v0,2000);for(const y of[50,150,330])linha([[v0,y],[v1,y]],'rgba(20,12,30,.3)',5);rr(v0,-22,v1-v0,26,0,'#1b2650',0);
 g.save();g.globalCompositeOperation='screen';g.globalAlpha=luz;poli([[cx-120,-1900],[cx+120,-1900],[cx+520,170],[cx-520,170]],gl(0,-1900,0,170,'rgba(255,240,205,.55)','rgba(255,225,170,.10)'),0);oval(cx,60,470,80,gr(cx,60,470,'rgba(255,235,190,.35)','rgba(255,220,160,0)'),0);g.restore()}
// atuação de cada um: s = segundos de fala, u = 0..1, a = volume
const AT={
 binho:(s,u,a)=>({F:{hum:s<1.7?'bravo':s<3.6?'medo':'susto',ox:Math.sin(s*3)},vx:s<1.7?.15:.55*Math.sin(s*3),inc:s<1.7?-.05:.05*Math.sin(s*8),br:s<1.7?[-.5,1.0,.5,-1.0]:[-.7-.4*a,-1.7-.6*a,.7+.4*a,1.7+.6*a],ml:s<1.7?'punho':'aberta',mr:s<1.7?'punho':'aberta',dy:s>4.2?-46*Math.abs(Math.sin((s-4.2)*9)):0}),
 re:(s,u,a)=>({F:{hum:u>.55?'desconfia':'serio',ox:u>.55?Math.sin(s*2.4):0},vx:u>.55?.45*Math.sin(s*2.4):0,inc:.05*suave(u*2),br:u>.55?[-.4,1.1,1.25,1.65]:[-.45,1.1,.5,1.8+.1*Math.sin(s*7)],ml:'punho',mr:u>.55?'aponta':'punho',obj:u>.55?{l:prancheta}:{r:prancheta}}),
 pudim:(s,u,a)=>{const m=s>1.45&&s<2.25,f=s>=2.1;return{F:{hum:s<1.4?'feliz':f?'normal':'feliz',oy:s<1.4?.4:0,ox:f?-.6:0,...(m?{boca:'fala',fala:.5+.5*Math.sin(s*22)}:{})},vx:f?-.2:.1,br:[-.4,-.1,s<1.35?.7:mix(.7,.35,suave((s-1.35)*5)),s<1.35?1.9:f?mix(2.8,.6,suave((s-2.1)*3)):mix(1.9,2.95,suave((s-1.35)*5))],ml:'aberta',mr:'punho',obj:s<1.75?{r:coxinha}:undefined,cab:f?.07:0}},
 gi:(s,u,a)=>({F:{hum:s<2.8?'desconfia':'feliz',ox:s<2.8?-.9:.7},vx:s<2.8?-.5:.5,cab:s<2.8?0:.12*Math.sin(s*5),inc:s<2.8?0:.06*Math.sin(s*5),br:s<2.8?[-1.1,-1.7,.8,2.3]:[-.7,-2.7+.3*Math.sin(s*7),.95,2.5],ml:s<2.8?'aponta':'aberta',mr:'punho',obj:{r:celular},sw:s<2.8?0:.5*Math.sin(s*5)}),
 zero:(s,u,a)=>({F:{hum:'sono',ox:u>.75?.9:0,ab:u>.75?.7:.42},vx:u>.75?.4:0,ml:'bolso',mr:'bolso',inc:-.04,cab:.05*Math.sin(s*1.4),pe:[-.05,.0,.4,-.45]}),
 teo:(s,u,a)=>s<3.6?{F:{hum:'rindo'},vx:.4*Math.sin(s*5),inc:.1*Math.sin(s*7),br:[-1.2-.5*Math.sin(s*9),-2.3,1.2+.5*Math.sin(s*9+1),2.3],ml:'aberta',mr:'aberta',dy:-20*Math.abs(Math.sin(s*7))}:{F:{hum:'medo',ox:Math.sin(s*3)},vx:.5*Math.sin(s*3),br:[-.3,.95,.3,-.95],ml:'punho',mr:'punho'},
 lua:(s,u,a)=>({F:{hum:'normal',ab:1.1},vx:0,cab:-.04,br:[-.3,1.0,.35,mix(1.2,2.1,suave(u*2))],ml:'punho',mr:'punho',obj:{r:caderno}})};
// câmera de cada um: [cx,cy,z,rot] do começo ao fim
const CAM={binho:[[-20,-330,1.35,.05],[20,-470,2.0,-.04]],re:[[0,-390,1.4,0],[0,-500,2.25,.06]],pudim:[[70,-420,1.6,-.04],[10,-470,2.2,.02]],gi:[[-60,-440,2.0,.07],[30,-430,1.55,-.05]],zero:[[0,-420,1.45,-.05],[10,-590,3.0,.03]],teo:[[0,-400,1.35,.06],[0,-490,2.3,0]],lua:[[0,-300,1.25,0],[0,-470,3.1,-.03]]};
function ficha(id,u){const n=ORD.indexOf(id)+1,k=salta(clamp((u-.12)/.3)),p=clamp((u-.55)/.55);no(mix(-900,0,k),0,1,0,()=>{no(W/2,300,1,-.022,()=>{g.save();g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=26;g.shadowOffsetY=12;rr(-440,-175,880,330,16,'#f6f0dc',0);g.restore();rr(-440,-175,880,330,16,null,8);rr(-440,-175,880,74,16,'#c23a34',8);g.textAlign='left';g.font='900 44px "Archivo Black"';g.fillStyle='#fff';g.fillText(`SUSPEITO ${n} DE 7`,-405,-122);
  g.font='900 128px "Archivo Black"';g.fillStyle='#1f2438';g.fillText(NOM[id],-405,22);const tx=PISTA[id];g.font='700 56px "Comic Relief"';g.fillStyle='#c23a34';g.fillText(tx.slice(0,Math.ceil(tx.length*p)),-405,112)})})}
const _quadroEp=quadro;
quadro=function(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';g.fillStyle='#05060f';g.fillRect(0,0,W,H);
 if(t<EP[0].a){ // abertura: as sete tiras + a frase
  S13.abre=1;tirasS(t,-.12,.15);const k=clamp((t-1.1)/.18);if(k>0)no(W/2,H/2,1+.5*Math.exp(-(t-1.1)*12)*Math.cos((t-1.1)*20),-.03,()=>{rr(-560,-200,1120,390,0,'#0a0c1c',0);g.textAlign='center';for(const[tx,y,f,c]of[['UM DELES',-28,168,'#fff6d8'],['NÃO EXISTE',142,140,'#ffd23e']]){g.font=`900 ${f}px "Archivo Black"`;g.fillStyle=c;g.fillText(tx,0,y)}});return}
 if(t<APG){const x=EP.find((x,i)=>i===EP.length-1||t<EP[i+1].a),id=x.id,s=t-x.t,u=clamp((t-x.a)/(x.d+.7)),a=vol(x,t),J=AT[id](Math.max(0,s),clamp(s/x.d),a),[A,B]=CAM[id],k=suave(u),al=ELENCO[id].alt;
  let[cx,cy,z,ro]=A.map((v,i)=>mix(v,B[i],k));cy*=al;const im=Math.exp(-(t-x.a)*9);z*=1+.35*im;const tr=treme(t,10*im+(id==='binho'&&s>4.2?4:0)),lu=id==='lua'?(s>x.d*.55?(rnd(Math.floor(t*15))>.42?.7:.12):.7):1;
  camera(cx+tr[0],cy+tr[1],z,ro,()=>{parede(cx*.0,z,t,lu);const F=a>.06&&!(id==='pudim'&&s>1.4&&s<2.05)?{...J.F,boca:'fala',fala:a}:J.F;boneco(id,{x:0,y:60+(J.dy||0)-a*5,sw:Math.sin(t*2)*.07,...J,F,frente:id==='binho'?cracha:undefined},t);poeira(t,cx,cy)});
  if(id==='lua'){luzCor('#3d4fa8',.35);if(lu<.2)luzCor('#0b1030',.6)}vig(id==='lua'?.72:.45);ficha(id,t-x.a);legenda(t);
  const fl=t-x.a;if(fl<.16){g.fillStyle=`rgba(255,255,255,${.95*(1-fl/.16)})`;g.fillRect(0,0,W,H)}return}
 // apagou: sete pares de olhos, um é apagado
 g.fillStyle='#04050d';g.fillRect(0,0,W,H);const q=t-APG,ap=clamp((q-.55)/.95);for(const id in OLHOS){const[x,y]=OLHOS[id];if(id==='lua'){if(ap>=1)continue;parOlhos(id,x,y,2.6,{ab:clamp(q*7),ox:q>.5?Math.sin(t*20)*.5:0},t);for(let i=0;i<7;i++){const k=clamp(ap*7-i);if(k>0)linha([[x-150,y-66+i*22],[x-150+300*k,y-74+i*22]],'#04050d',30)}if(ap>0){const i=Math.min(6,Math.floor(ap*7)),k=ap*7-i;no(x-150+300*k,y-74+i*22,1.9,-.5,()=>{rr(-34,-20,68,40,8,'#f08aa0',6);rr(-34,-20,24,40,6,'#5b7fd0',5)})}continue}
  parOlhos(id,x,y,2.6,{ab:clamp(q*7-.3)*(q>.6?1.3:1),ox:q>.6?clamp((OLHOS.lua[0]-x)/400,-1,1):0,oy:q>.6?clamp((OLHOS.lua[1]-y)/400,-1,1):0,sob:q>1.5?4:undefined},t)}
 if(q>1.55)no(W/2,1590,1+.4*Math.exp(-(q-1.55)*13),-.02,()=>{g.textAlign='center';g.font='900 104px "Archivo Black"';g.lineJoin='round';g.lineWidth=24;g.strokeStyle='#000';g.strokeText('QUEM É O 7º?',0,0);g.fillStyle='#ffd23e';g.fillText('QUEM É O 7º?',0,0)});
 if(q<.12){g.fillStyle=`rgba(255,255,255,${.6*(1-q/.12)})`;g.fillRect(0,0,W,H)}};
// tiras de olhos com tempo próprio
function tirasS(t,t0,p){const O=['re','gi','pudim','teo','lua','zero','binho'],h=H/7;g.fillStyle='#0a0c1c';g.fillRect(0,0,W,H);O.forEach((id,i)=>{const u=(t-t0-i*p)/.12;if(u<0)return;const k=salta(clamp(u)),x=(i%2?1:-1)*(1-k)*W,C=ELENCO[id],y0=i*h;g.save();g.beginPath();g.moveTo(x-20,y0+(i?16:0));g.lineTo(W+x+20,y0-(i?16:0));g.lineTo(W+x+20,y0+h-22);g.lineTo(x-20,y0+h+8);g.closePath();g.clip();g.fillStyle=gl(0,y0,W,y0+h,C.roupa2,C.roupa);g.fillRect(x-20,y0-30,W+60,h+60);
 no(W/2+x+(i%2?-1:1)*(t-t0)*22,y0+h*.5+({zero:-8,re:10,pudim:-40,teo:20}[id]||12),4.1,0,()=>cabeca(id,{hum:id==='pudim'||id==='lua'?'normal':id==='zero'?'serio':id==='binho'?'medo':'desconfia',ox:Math.sin(t*7+i*2)},0,0,0,t));g.restore();linha([[x-20,y0+(i?16:0)],[W+x+20,y0-(i?16:0)]],'#0a0c1c',16)});vig(.3)}
thumb=function(){tirasS(9,0,.01);g.setTransform(1,0,0,1,0,0);no(W/2,H/2-30,1,-.03,()=>{rr(-600,-250,1200,480,0,'#0a0c1c',0);g.textAlign='center';for(const[tx,y,f,c]of[['QUEM É',-50,190,'#fff6d8'],['O INTRUSO?',150,134,'#ffd23e']]){g.font=`900 ${f}px "Archivo Black"`;g.fillStyle=c;g.fillText(tx,0,y)}});no(850,1790,1,-.05,()=>{rr(-190,-66,380,118,26,'#e8413b',9);g.font='900 46px "Archivo Black"';g.textAlign='center';g.fillStyle='#fff';g.fillText('7 SUSPEITOS',0,16)})};
// thumb nova (Vitor, 26/12: a de tiras ficou parecida com a do ep. 1): os sete em pé, com plaquinha
thumb=function(){const t=1.05;g.setTransform(1,0,0,1,0,0);g.filter='none';
 g.fillStyle=gl(0,0,0,H,'#ffcf3a','#ffb21f','#f08a1c');g.fillRect(0,0,W,H);
 for(let i=0;i<8;i++){const y=640+i*150;linha([[0,y],[W,y]],i%2?'rgba(120,50,0,.16)':'rgba(120,50,0,.32)',i%2?5:9)}
 g.fillStyle='#8a3d12';g.fillRect(0,1760,W,160);g.fillStyle='rgba(255,255,255,.12)';g.fillRect(0,1760,W,10);
 const placa=n=>h=>no(0,h+80,1,-.03+.02*(n%3),()=>{rr(-66,-50,132,100,10,'#1b2036',7);g.font='900 74px "Archivo Black"';g.textAlign='center';g.fillStyle='#fff';g.fillText(n,0,18)});
 const seg={ml:'punho',mr:'punho',br:[-.42,1.02,.42,-1.02]};
 const B=[['zero',175,1330,1.13,{hum:'sono',ox:.8},.4],['lua',400,1345,1.2,{hum:'normal',ab:1.15,ox:0},0],['re',680,1345,1.12,{hum:'desconfia',ox:-.9},-.4],['teo',915,1330,1.1,{hum:'medo',ox:-.8},-.4]];
 const A=[['gi',225,1850,1.32,{hum:'desconfia',ox:.9},.4],['binho',540,1880,1.36,{hum:'susto',ox:0},0],['pudim',865,1850,1.38,{hum:'normal',ox:-.7},-.15]];let n=0;
 for(const L of[B,A])for(const[id,x,y,e,F,vx]of L){n++;boneco(id,{x,y,e,vx,F,...seg,frente:placa(n)},t)}
 no(W/2,0,1,0,()=>{g.textAlign='center';g.lineJoin='round';for(const[tx,y,f,c]of[['QUEM É',232,196,'#ffffff'],['O INTRUSO?',430,146,'#ff3b30']]){g.font=`900 ${f}px "Archivo Black"`;g.lineWidth=34;g.strokeStyle='#14172a';g.strokeText(tx,0,y);g.fillStyle=c;g.fillText(tx,0,y)}})};
// 27/12 (Vitor): thumbs invertidas. A fila é a do ep. 1 (ganha o selo); as tiras são a do vídeo dos suspeitos
const _fila=thumb;thumb=function(){_fila();no(900,1650,1,-.06,()=>{rr(-135,-64,270,116,26,'#2456d6',9);g.font='900 78px "Archivo Black"';g.textAlign='center';g.fillStyle='#fff';g.fillText('EP. 1',0,22)})};
