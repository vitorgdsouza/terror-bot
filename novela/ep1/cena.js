// Fora da Chamada · episódio 1 · planos. Tempos vêm de dados.js (vozes de verdade).
const Q={};EP.forEach(x=>Q[x.id]=x);const _z={t:0,d:0},S=i=>(Q[i]||_z).t,E=i=>S(i)+(Q[i]||_z).d,DE=(i,k)=>S(i)+(Q[i]||_z).d*k;
const A3=E('a3'),TIT=A3+.8,B1=S('b1'),COR=B1-.8,BAT=E('b1')+.12,SALA=S('c1')-.8,APAGA=E('e2')+.02,BOR=E('f2')+.35,VOL=E('f3')+.3,CAD=VOL+.5,FINAL=E('g3')+.12;
const vol=(id,t)=>{const i=Math.floor((t-id.t)*24),e=id.e;return i<0||i>=e.length?0:((e[i]||0)*2+(e[i-1]||0)+(e[i+1]||0))/4};
const falando=t=>EP.find(x=>!x.mudo&&t>=x.t-.02&&t<x.t+x.d);
// rosto com boca da fala quando o personagem está falando
const R=(id,t,F={},grita)=>{const x=falando(t);if(!x||x.q!==id)return F;const a=vol(x,t);return a>.06?(grita&&a>.62?{...F,boca:'grito'}:{...F,boca:'fala',fala:a}):F};
const am=(id,t)=>{const x=falando(t);return x&&x.q===id?vol(x,t):0};
const luzCor=(c,a,m='multiply')=>{g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation=m;g.globalAlpha=a;g.fillStyle=c;g.fillRect(0,0,W,H);g.restore()};
const foco=(x,y,r,c,a=1)=>{g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;oval(x,y,r,r,gr(x,y,r,c,'rgba(0,0,0,0)'),0);g.restore()};
const treme=(t,a)=>[Math.sin(t*61)*a+Math.sin(t*37)*a*.6,Math.cos(t*53)*a];
// desfoque de câmera: desenha a camada em 1/4 do tamanho, borra uma vez só e amplia
const _dc=document.createElement('canvas');_dc.width=W/4;_dc.height=H/4;const _dg=_dc.getContext('2d');
const desfoca=(px,f)=>{const m=g.getTransform(),g0=g,al=g.globalAlpha;_dg.setTransform(1,0,0,1,0,0);_dg.clearRect(0,0,W/4,H/4);_dg.setTransform(m.a/4,m.b/4,m.c/4,m.d/4,m.e/4,m.f/4);g=_dg;try{f()}finally{g=g0}g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=al;g.filter=`blur(${px}px)`;g.imageSmoothingQuality='high';g.drawImage(_dc,0,0,W,H);g.restore()};
// ---------- pessoas sentadas na sala
const PES=[1.12,.06];
function turma(t,o={}){const so=o.so,sem=o.sem||[];const quer=id=>!sem.includes(id)&&(!so||so.includes(id));
 const P=o.P||{};
 if(quer('re'))lugar('re',S13.re,{F:R('re',t,{hum:'serio'}),vx:-.3,ml:'punho',mr:'punho',br:[-.45,1.1,.5,1.7],obj:{r:prancheta},...P.re},t);
 if(quer('gi'))lugar('gi',S13.gi,{F:R('gi',t,{hum:'feliz',ox:.7,oy:-.3}),vx:.35,br:[-.5,1.2,.9,2.5],ml:'punho',mr:'punho',obj:{r:celular},...P.gi},t);
 if(quer('pudim'))lugar('pudim',S13.pudim,{F:R('pudim',t,{hum:'feliz'}),vx:0,br:[-.5,1.2,.55,1.9],ml:'punho',mr:'punho',obj:{r:coxinha},f:mochilaAberta,...P.pudim},t);
 if(quer('teo'))lugar('teo',S13.teo,{F:R('teo',t,{hum:'rindo'},1),vx:-.2,rotC:Math.sin(t*2.2)*.07,br:[-1.1,-2.3-.2*Math.sin(t*7),1.1,2.3+.2*Math.sin(t*7)],ml:'aberta',mr:'aberta',...P.teo},t);
 if(quer('zero'))lugar('zero',S13.zero,{F:R('zero',t,{hum:'sono'}),vx:-.2,ml:'bolso',mr:'bolso',inc:-.06,...P.zero},t);
 if(quer('lua'))lugar('lua',S13.lua,{F:R('lua',t,{hum:'normal',oy:.8}),vx:-.15,cab:.08,br:[-.5,1.2,.5,-1.2+.12*Math.sin(t*9)],ml:'punho',mr:'punho',f:()=>no(0,-262,1,0,()=>poli([[-52,-14],[52,-14],[66,14],[-66,14]],'#fffdf5',6)),...P.lua},t)}
function lugar(id,x,P,t){const {f,rotC,y=60,...q}=P;const d=()=>sentado(id,x,y,q,t);if(rotC)no(x,y,1,rotC,()=>{g.translate(-x,-y);d()});else d();if(!P.semMesa)carteira(x,y+22,1,{f})}
// ---------- 1 e fim: seis de costas diante do borrão (primeira imagem = última)
function borraoPlano(t,q,u,o={}){const cx=S13.lua-30,z=mix(o.z0||1.4,o.z1||1.6,suave(u)),cy=mix(-420,-470,suave(u));
 camera(cx,cy,z,mix(-.012,.012,u),()=>{sala(cx,cy,z,t,{luz:0,aviso:6});borrao(S13.lua,-10,1.12);
  luzCor('#33468c',.45);foco(S13.lua,-430,720,'rgba(90,235,170,.34)',.7+.3*Math.sin(t*5));foco(S13.lua-10,-560,420,'rgba(180,255,220,.25)');
  const F=[['zero',-335,1.0,130],['re',-215,1.0,140],['gi',245,1.0,130],['teo',-285,1.12,330],['pudim',290,1.14,340],['binho',5,1.22,620]];
  for(const[id,dx,e,fy]of F){const vira=o.vira?.[id]||0,a=am(id,t);boneco(id,{x:cx+dx,y:fy-a*4,e,costas:!vira,vx:vira||0,F:vira?R(id,t,{hum:'medo',ox:-.5}):{},br:id==='gi'?[-.3,-1.5,.3,1.5]:[-.28,-.1,.28,.1],inc:Math.sin(t*1.4+dx)*.012,...(o.P?.[id]||{})},t)}
  if(o.conta)[['re',4,-215,-470],['gi',5,245,-470],['binho',6,5,-235]].forEach(([id,n,dx,y],i)=>{const q=t-S('a1')-i*.42;if(q>0)no(cx+dx,y,1+.7*Math.exp(-q*14)*Math.cos(q*26),-.05+i*.05,()=>{oval(0,0,62,62,'#fff6d8',9);g.font='900 82px "Archivo Black"';g.textAlign='center';g.fillStyle='#e8413b';g.fillText(n,0,30)})})});
 luzCor('#0a1236',.12);vig(.55)}
// ---------- olhos no escuro
const OLHOS={re:[235,600],gi:[830,470],pudim:[330,950],teo:[850,900],zero:[700,1170],lua:[560,725],binho:[260,1240]};
function parOlhos(id,x,y,z,o,t){const c={binho:[24,19,24],re:[25,17,15],pudim:[33,13,15],gi:[25,20,22],zero:[24,17,16],teo:[23,19,22],lua:[27,22,21]}[id];const pis=((t*1.0+id.charCodeAt(0)*.37)%2.3)<.11?.05:1;no(x,y,z,0,()=>{for(const s of[-1,1]){if(id==='zero'&&s<0)continue;olho(s*c[0],0,c[1],c[2],{ab:(o.ab??1)*pis,ox:o.ox||0,oy:o.oy||0,p:.52,iris:{gi:'#c0508a',lua:'#6f62c8',re:'#5b8fd8'}[id]});if(o.sob!=null&&pis===1)no(s*c[0],-c[2]-14-o.sob,1,s*.35,()=>rr(-c[1],-5,c[1]*2,10,5,'#3a4478',0))}if(id==='re')for(const s of[-1,1])rr(s*25-24,-21,48,42,11,null,6,'#2c4c96')})}
// ---------- título no quadro
function titulo(t){const u=t-TIT;g.fillStyle='#17362f';g.fillRect(0,0,W,H);for(let i=0;i<9;i++)no(200+rnd(i)*700,300+rnd(i+4)*1300,1,-.5+rnd(i)*.4,()=>rr(-420,-50,840,100,50,'rgba(220,240,230,.035)',0));
 const z=1+u*.03;no(W/2,H/2,z,0,()=>{g.translate(-W/2,-H/2);
  for(let i=0;i<6;i++){const k=clamp((u-.12-i*.1)/.09);if(k>0){const x=330+i*62+(i===5?0:0);forma(c=>{c.moveTo(x+rnd(i)*8,560);c.lineTo(x-6+rnd(i+3)*8,mix(560,760,k))},null,15,'#eef6f0');forma(c=>{c.moveTo(x+rnd(i)*8,560);c.lineTo(x-6+rnd(i+3)*8,mix(560,760,k))},null,4,'rgba(23,54,47,.45)')}}
  const k7=clamp((u-.84)/.1);if(k7>0)forma(c=>{c.moveTo(742,540);c.lineTo(728,mix(540,782,k7))},null,13,'#4f9dff'); // o sétimo risco é de CANETA (pista)
  const kt=(u-1.05);if(kt>0){const s=1+.5*Math.exp(-kt*13)*Math.cos(kt*22);no(W/2,1010,s,-.02,()=>{g.textAlign='center';g.lineJoin='round';for(const[tx,y,f]of[['FORA DA',0,132],['CHAMADA',142,150]]){g.font=`900 ${f}px "Archivo Black"`;g.lineWidth=26;g.strokeStyle='#0d211d';g.strokeText(tx,0,y);g.fillStyle='#fff6d8';g.fillText(tx,0,y)}linha([[-300,176],[310,168]],'#4f9dff',10)});
   g.globalAlpha=clamp((kt-.2)*6);g.font='700 58px "Comic Relief"';g.textAlign='center';g.fillStyle='#dfeee6';g.fillText('18h. Faltam 12 horas.',W/2,1330);g.globalAlpha=1}});vig(.55)}
// ---------- corredor: corrida
function corridaPlano(t){const u=(t-COR)/(BAT-COR),v=900,x=600+(t-COR)*v,ph=t*13,c=corrida(ph),z=mix(1.75,1.2,suave(u*1.15)),cx=x+mix(-60,190,suave(u)),cy=mix(-440,-370,u)+Math.sin(ph*2)*8,tr=treme(t,3);
 camera(cx+tr[0],cy+tr[1],z,Math.sin(t*2)*.018-.02,()=>{corredor(cx,cy,z,t,1);const al=-Math.abs(Math.cos(ph))*22;
  boneco('binho',{x,y:60+al,inc:.33,cab:.02+Math.sin(ph*2)*.03,vx:.7,sw:-1.15+Math.sin(ph*2)*.16,F:R('binho',t,{hum:'susto',ox:.8,boca:'dentes'},1),ml:'aberta',mr:'aberta',atras:['l'],...c,br:t>S('b1')?[c.br[0],c.br[1],1.5+.2*Math.sin(ph),1.7]:c.br,frente:cracha},t);
  for(let i=0;i<5;i++){const w=(t*3.4+i/5)%1;oval(x-110-w*190,46-w*36,20+w*26,(16+w*18),`rgba(170,185,230,${.32*(1-w)})`,0)}poeira(t,cx,cy)});vig()}
// ---------- portão
function portaoPlano(t){const PX2=9000,u=t-BAT,k=salta(clamp((t-BAT+.22)/.22))*1,b=Math.exp(-Math.max(0,u)*4);
 const bv=S('b2'),b3=S('b3'),b4=S('b4'),fim=SALA;
 // 3 enquadramentos: portão bate (baixo) · chicote até o Zero · susto · Zero de perto
 let cx=PX2-20,cy=-430,z=1.12,rot=-.05*b;const tr=treme(t,t<BAT?0:26*b);
 const w=suave(clamp((t-(bv-.28))/.26)),cz=suave(clamp((t-(b4-.12))/.3));
 cx=mix(cx,PX2+640,w);cy=mix(cy,-520,w);z=mix(z,1.62,w);
 if(t>b3-.05){const q=salta(clamp((t-b3+.05)/.28));cx=mix(PX2+640,PX2+268,q);cy=mix(-520,-490,q);z=mix(1.62,1.13,q);const pr=suave(clamp((t-b3-.75)/.8));cx=mix(cx,PX2+500,pr);cy=mix(cy,-520,pr);z=mix(z,1.62,pr)}
 if(cz>0){cx=mix(cx,PX2+690,cz);cy=mix(cy,-640,cz);z=mix(z,2.7+ (t-b4)*.12,cz);rot=mix(rot,-.05,cz)}
 camera(cx+tr[0],cy+tr[1],z,rot,()=>{corredor(cx,cy,z,t,.7);portao(PX2,clamp((t-BAT+.22)/.22)>=1?1:mix(.0,1,clamp((t-BAT+.22)/.22)**2),b*.6);
  // Zero na sombra
  const ap=clamp((t-(bv-.1))/.25),fz=t>b3&&t<b3+1?{hum:'sono',ox:-1}:{hum:'sono',ox:t>b4?-.8:-.4};
  boneco('zero',{x:PX2+690,y:56,inc:.09,ml:'bolso',mr:'bolso',pe:[-.05,.0,.42,-.5],vx:-.35,F:R('zero',t,fz),cab:-.08},t);
  if(ap<1){g.save();g.globalAlpha=(1-ap)*.93;rr(PX2+545,-820,330,900,60,'#0b0f24',0);g.restore();const pi=((t*1.4)%1)<.1?.1:1;oval(PX2+707,-622,15,12*pi,'#fff',0);oval(PX2+701,-622,6,7*pi,LN,0)}
  // Binho
  const assusta=t>b3-.02,q=t-b3,pulo=assusta?Math.max(0,Math.sin(clamp(q/.42)*Math.PI))*150:0;
  if(t>BAT-.12){const esm=t<BAT+.3?1-.24*Math.exp(-Math.max(0,u)*9):1;const pa=assusta?suave(clamp((q-.75)/.8)):0,pw=corrida(q*9,.45*Math.sin(pa*Math.PI));no(PX2+(assusta?-10:10)+pa*300,70-pulo,[1/esm,esm],0,()=>boneco('binho',{x:0,y:0,chao:pulo>5?0:1,costas:!assusta,vx:assusta?.75:0,sw:assusta&&q<.5?-1.4:Math.sin(t*3)*.08,inc:assusta?-.16*Math.exp(-q*2):0,F:R('binho',t,{hum:q<.7?'grito':'susto',ox:1},q<.7),
   br:assusta?(q<.55?[-2.3,-2.8,2.3,2.8]:[-.5-.2*am('binho',t),.9+.1*Math.sin(t*14),.9+.25*Math.sin(t*6),1.9+.3*Math.sin(t*6)]):[-2.2+.05*Math.sin(t*20)*b,-2.7,2.2,2.7],pe:pulo>5?[-.6,.5,.6,-.5]:pa>.02&&pa<.98?pw.pe:[-.16,-.02,.16,.02],ml:assusta?'aberta':'punho',mr:assusta?'aberta':'punho',frente:assusta?cracha:undefined},t))}
  poeira(t,cx,cy)});
 if(t>=BAT&&t<BAT+.1){g.fillStyle=`rgba(255,255,255,${.75*(1-(t-BAT)/.1)})`;g.fillRect(0,0,W,H)}vig(.62)}
// ---------- plano-sequência da sala: Binho entra e a câmera vai com ele
const chave=(t,ks)=>{if(t<=ks[0][0])return ks[0].slice(1);for(let i=1;i<ks.length;i++)if(t<ks[i][0]){const u=suave((t-ks[i-1][0])/(ks[i][0]-ks[i-1][0]));return ks[i].slice(1).map((v,j)=>mix(ks[i-1][j+1],v,u))}return ks[ks.length-1].slice(1)};
function sequencia(t){const c=i=>S(i),fc=E('c7');
 const [bx]=chave(t,[[SALA,330],[c('c1')-.05,650],[c('c2')+Q.c2.d*.55,690],[c('c3')+.1,1150],[E('c3')-.25,1190],[c('c4')+.7,1600],[c('c6'),1610],[c('c7')-.1,1650],[fc,2080]]);
 const [cx,cy,z]=chave(t,[[SALA,300,-640,1.55],[SALA+.75,640,-500,1.3],[c('c1')+.35,840,-520,1.75],[c('c2')-.05,840,-520,1.8],[c('c2')+.3,760,-560,1.95],[E('c2')-.1,780,-560,2.1],[c('c3')+.25,1330,-510,1.6],[DE('c3',.56),1360,-520,1.72],[DE('c3',.62),1185,-440,2.35],[DE('c3',.93),1180,-440,2.6],[c('c4')+.25,1800,-480,1.55],[E('c4')-.05,1840,-500,1.95],[c('c5')+.1,2290,-520,1.7],[E('c5')+.12,2300,-530,1.8],[c('c6')-.12,1845,-520,2.25],[E('c6')+.2,1850,-525,2.4],[c('c7')+.25,1830,-560,1.45],[fc+.1,2060,-600,1.3]]);
 const vel=chave(t+.05,[[0,0]])&&((chaveX(t+.06)-chaveX(t-.06))/.12);function chaveX(q){return chave(q,[[SALA,330],[c('c1')-.05,650],[c('c2')+Q.c2.d*.55,690],[c('c3')+.1,1150],[E('c3')-.25,1190],[c('c4')+.7,1600],[c('c6'),1610],[c('c7')-.1,1650],[fc,2080]])[0]}
 const anda=clamp(Math.abs(vel)/260),ph=chaveX(t)/62,cr=corrida(ph,.55*anda+.02);
 camera(cx,cy,z,Math.sin(t*.9)*.006,()=>{sala(cx,cy,z,t,{luz:1});
  // Zero passa por trás e vai sentar
  const zx=mix(250,S13.zero,clamp((t-(SALA+.5))/(c('c5')-SALA-.4))),zs=zx>=S13.zero-2;
  if(!zs){const pz=corrida(zx/70,.4);boneco('zero',{x:zx,y:-6,e:.94,vx:.6,ml:'bolso',mr:'bolso',pe:pz.pe,F:{hum:'sono',ox:.4},inc:.05},t)}
  const olhaB=x=>clamp((bx-x)/320,-1,1);const f2=t>c('c2')&&t<E('c2');
  turma(t,{sem:zs?['lua']:['zero','lua'],P:{
   re:{F:R('re',t,{hum:t>c('c2')+.5&&t<c('c3')?'desconfia':'serio',ox:olhaB(950)}),vx:olhaB(950)*.5,inc:t>c('c1')&&t<E('c1')?.05:0},
   gi:{F:R('gi',t,{hum:'feliz',ox:t>c('c3')+Q.c3.d*.6?-.6:.7}),vx:t>c('c3')+Q.c3.d*.6?-.4:.4,cab:.08*Math.sin(t*4),br:[-.5-.3*am('gi',t),-1.9-.4*am('gi',t),.9,2.5],ml:'aberta'},
   pudim:{F:R('pudim',t,{hum:t>c('c6')-.35?'triste':'feliz',ox:t>c('c5')?.9:olhaB(1850),riso:0}),vx:t>c('c5')?.45:olhaB(1850)*.4,br:[-.5,1.2,t>c('c4')&&t<E('c4')?-.2:.55,t>c('c4')&&t<E('c4')?-1.4:1.9],cab:t>c('c6')-.3?.09:0},
   teo:t>c('c5')-.1&&t<c('c6')?{F:R('teo',t,{hum:'rindo'},1),br:[-2.2,-2.8,2.2,2.8],rotC:.12*Math.sin((t-c('c5'))*7),y:20}:{F:{hum:t>c('c6')+.5?'triste':'rindo'},br:t>c('c6')+.5?[-.5,1.1,.5,-1.1]:[-1.1,-2.3-.2*Math.sin(t*7),1.1,2.3+.2*Math.sin(t*7)]},
   zero:{F:R('zero',t,{hum:'sono',ox:-.6})}}});
  const pr=t>c('c7'),esc_=t<c('c3');
  boneco('binho',{x:bx,y:200-Math.abs(Math.cos(ph))*10*anda-am('binho',t)*5,e:1.1,vx:t<c('c2')?.55:f2?.45*Math.sin(t*5):pr?.8*Math.sin((t-c('c7'))*3.2):t>c('c4')?.55:.5,inc:.06*anda+(f2?.04*Math.sin(t*9):0),...(anda>.08?{pe:cr.pe}:{}),
   br:esc_?[-.45,.95,.5,-1.25+.05*Math.sin(t*12)]:pr?[-.9,-1.9,.9,1.9]:anda>.1?cr.br:[-.4,-.1,.4,.1],ml:esc_?'punho':'aberta',mr:esc_?'punho':'aberta',sw:-.4*anda*Math.sign(vel||1)+Math.sin(ph*2)*.1*anda,
   F:R('binho',t,{hum:t>DE('c3',.6)&&t<E('c3')?'desconfia':f2?'medo':t<c('c2')?'susto':pr?'desconfia':t>c('c4')?'normal':'triste',ox:f2?Math.sin(t*6):pr?Math.sin((t-c('c7'))*3.2):.7}),frente:cracha},t);
  poeira(t,cx,cy)});
 // porta em primeiro plano abrindo
 const ab=clamp((t-SALA)/.4);if(ab<1){g.fillStyle='#120d14';g.fillRect(0,0,W*(1-suave(ab))*.62,H);g.fillRect(W-W*(1-suave(ab))*.62,0,W,H)}vig(.4)}
// ---------- vista de cima
function decima(t,t0,t1,o={}){const u=clamp((t-t0)/(t1-t0)),z=mix(o.z0||.95,o.z1||.6,suave(u)),r=mix(o.r0??-.12,o.r1??.1,suave(u));
 camera(0,0,z,r,()=>{salaDeCima(t,{olha:(id,x,y)=>o.olha?clamp((t-t0-.1)*4)*(Math.atan2(0-x,-(0-y))):0});foco(0,0,900,'rgba(255,245,215,.22)');
  topo('binho',0,o.by??60,o.gira?Math.sin((t-t0)*3)*.9:0,t,{br:70});});
 g.save();g.fillStyle=gr(W/2,H/2,H*.62,'rgba(6,8,26,0)','rgba(6,8,26,.12)','rgba(6,8,26,.86)');g.fillRect(0,0,W,H);g.restore()}
// ---------- aviso
function avisoPlano(t){const t0=S('d1')-.12,u=(t-t0)/(E('d1')-t0),k=suave(clamp((u-.72)/.16)); // foco: papel -> rosto da Rê refletindo
 const z=mix(1.0,1.16,u);no(W/2,H/2,z,mix(.03,-.01,u),()=>{g.translate(-W/2,-H/2);g.fillStyle=gl(0,0,W,0,'#8a5a3a','#6b4229');g.fillRect(-200,-200,W+400,H+400);for(let i=0;i<9;i++)rr(-200+i*170,-200,5,H+400,0,'rgba(40,20,10,.22)',0);
  no(0,0,1,0,()=>{if(k>.02)desfoca(k*8,()=>aviso(500,820,2.35,6));else aviso(500,820,2.35,6)});
  const dy=suave(clamp((t-DE('d1',.55))/(Q.d1.d*.14))),en=salta(clamp((t-DE('d1',.12))/.25)),px=mix(1500,mix(850,640,dy),en),py=mix(765,1215,dy)+Math.sin(t*9)*4;
  if(en>0)no(px,py,3.1,Math.PI/2,()=>{linha([[0,-260],[0,-10]],LN,30);linha([[0,-260],[0,-14]],ELENCO.re.roupa,18);mao(0,0,0,'aponta',ELENCO.re)})});
 no(1010,mix(1750,1690,u)+500,2.6,0,()=>{const f=()=>boneco('re',{x:0,y:200,vx:-.75,F:R('re',t,{hum:'serio',ox:-.9}),chao:0,br:[-.3,-.1,.3,.1]},t);k<.98?desfoca((1-k)*9,f):f()});vig(.5)}
// ---------- Zero de perto
function zeroPerto(t,t0,frase,o={}){const u=t-t0,cx=S13.zero+6,cy=-468,z=2.55+u*(o.v||.16);camera(cx,cy,z,mix(.03,-.03,clamp(u/2.4)),()=>{desfoca(5,()=>sala(cx,cy,z,t,{luz:o.luz??.55}));if(o.luz===0)luzCor('#2a3a78',.5);
  const ab=t>S(frase)-.1;(o.pe?boneco:sentado)('zero',...(o.pe?[{x:cx-6,y:160,chao:0,vx:mix(-.35,0,clamp(u*2)),ml:'bolso',mr:'bolso',F:R('zero',t,{hum:'serio',ab:.8,ox:0}),cab:.03},t]:[S13.zero,60,{vx:mix(-.4,0,suave(u*2)),ml:'bolso',mr:'bolso',cab:mix(.12,0,suave(u*2)),F:R('zero',t,{hum:ab?'serio':'sono',ab:ab?.85:.42,ox:0,oy:0})},t]));if(!o.pe)carteira(S13.zero,82,1);if(o.luz===0)foco(cx,-520,460,'rgba(90,235,170,.13)')});vig(.75)}
// ---------- tiras de olhos
function tiras(t){const P0=E('d2')+.25,O=['re','gi','pudim','teo','lua','zero','binho'],h=H/7;g.fillStyle='#0a0c1c';g.fillRect(0,0,W,H);
 O.forEach((id,i)=>{const u=(t-P0-i*.17)/.12;if(u<0)return;const k=salta(clamp(u)),x=(i%2?1:-1)*(1-k)*W,C=ELENCO[id];g.save();g.beginPath();const y0=i*h;g.moveTo(x-20,y0+(i?16:0));g.lineTo(W+x+20,y0-(i?16:0));g.lineTo(W+x+20,y0+h-22);g.lineTo(x-20,y0+h+8);g.closePath();g.clip();g.fillStyle=gl(0,y0,W,y0+h,C.roupa2,C.roupa);g.fillRect(x-20,y0-30,W+60,h+60);
  const q=(t-P0-i*.17);no(W/2+x+(i%2?-1:1)*q*26,y0+h*.5+({zero:-8,re:10,pudim:-40,teo:20}[id]||12),4.1,0,()=>cabeca(id,{hum:id==='pudim'?'normal':id==='zero'?'serio':id==='lua'?'normal':id==='binho'?'medo':'desconfia',ox:t>P0+1.28?Math.sin((t-P0)*9+i*2)*1:(i%2?-.9:.9)},0,0,0,t));g.restore();
  g.save();g.translate(x,0);linha([[-20,y0+(i?16:0)],[W+20,y0-(i?16:0)]],'#0a0c1c',16);g.restore()});vig(.3)}
// ---------- closes da acusação
function closeP(id,t,t0,P,o={}){const x=S13[id],u=t-t0,cx=x+(o.dx||0)+(o.vx||0)*u,cy=(o.cy||-425),z=(o.z||2.1)+u*(o.v||.1),tr=treme(t,o.tr||0);camera(cx+tr[0],cy+tr[1],z,(o.rot||0)+(o.vr||0)*u,()=>{desfoca(4,()=>sala(cx,cy,z,t,{luz:o.luz??.7}));if(o.tras)desfoca(3,()=>turma(t,o.tras));turma(t,{so:[id],P:{[id]:P}});o.f&&o.f(cx,cy,z)});if(o.cor)luzCor(...o.cor);vig(o.vig??.6)}
function acusa(t){
 if(t<S('d4')-.05)return closeP('gi',t,S('d3')-.35,{F:R('gi',t,{hum:'desconfia',ox:Math.sin(t*2.6)}),vx:.35*Math.sin(t*2.6),br:[-.5,1.2,mix(.9,.5,suave((t-S('d3')+.3)*2)),mix(2.5,.9,suave((t-S('d3')+.3)*2))]},{z:2.0,rot:.05,vr:-.02,cor:['#8fa4ff',.35]});
 if(t<S('d6')-.12){const b=t-S('d5')+.12,k=b>0?salta(b/.25):0;return closeP('teo',t,S('d4')-.05,{F:R('teo',t,{hum:k>0?'susto':'medo',riso:0,ox:k>0?1:Math.sin(t*7)}),vx:k>0?.5:.4*Math.sin(t*3),rotC:0,br:[-1-.35*Math.sin(t*5),-2.1-.4*Math.sin(t*5),1+.35*Math.sin(t*5+1),2.1+.4*Math.sin(t*5+1)]},{z:1.9,dx:70,tr:2.2,rot:-.05,f:()=>{if(k>0)boneco('binho',{x:S13.teo+190,y:mix(800,250,k),e:1.12,chao:0,vx:-.35,F:R('binho',t,{hum:'medo',ox:-.7}),br:[-.5,-1.9,2.3,2.7],ml:'aberta',mr:'aberta',frente:cracha},t)}})}
 if(t<S('d7')-.15){const k=clamp((t-DE('d6',.3))/(Q.d6.d*.4));return closeP('re',t,S('d6')-.12,{F:R('re',t,{hum:k>.8?'medo':'serio',ox:mix(.8,0,k)}),vx:mix(.4,0,k),br:[-.45,1.1,.45,mix(1.7,1.0,k)]},{z:1.85,v:.28,rot:.09,vr:-.035,luz:mix(.7,.25,k),cy:-430,cor:['#6f80d8',.25+.25*k]})}
 if(t<E('d7')+.12){const u=(t-S('d7'))/Q.d7.d;return closeP('pudim',t,S('d7')-.15,{F:R('pudim',t,{hum:u>.35?'medo':'normal',oy:u>.35?-.2:0,ox:u>.35?.5:0}),vx:.05,br:[-.4,1.2,mix(.55,.25,clamp(u*2)),mix(1.9,2.75,suave(u*1.6))],ml:'punho'},{z:1.8,v:.2,luz:.25,cy:-415,rot:-.02,f:()=>{foco(S13.pudim+40,-520,430,'rgba(255,200,110,.42)')}})}
 // todos olham para ele em silêncio
 const cx=1850,cy=-480,z=.98;camera(cx,cy,z,0,()=>{sala(cx,cy,z,t,{luz:.8});turma(t,{sem:['lua'],P:{re:{F:{hum:'desconfia',ox:1},vx:.6},gi:{F:{hum:'desconfia',ox:1},vx:.6,br:[-.5,1.2,.5,.9]},teo:{F:{hum:'desconfia',ox:-1},vx:-.6,rotC:0,br:[-.5,1.1,.5,-1.1]},zero:{F:{hum:'sono',ox:-1},vx:-.6},pudim:{F:{hum:'normal',oy:-.2},br:[-.4,1.2,.25,2.7]}}});boneco('binho',{x:2090,y:210,e:1.1,vx:-.6,F:{hum:'desconfia',ox:-1},br:[-.3,-.1,.3,.1],frente:cracha},t)});vig(.5)}
// ---------- a Lua fala
function luaPlano(t){const a=E('d7')+.75,e1=S('e1'),u=clamp((t-a)/(APAGA-a)),pan=suave(clamp((t-a)/.55)),zz=suave(clamp((t-e1+.1)/(APAGA-e1)));
 const cx=mix(mix(1900,S13.lua-60,pan),S13.lua+2,zz),cy=mix(-480,-405,zz),z=mix(mix(1.0,1.18,pan),3.0,zz*zz*.75+zz*.25);
 const lig=t>DE('e2',.5)?(rnd(Math.floor(t*15))>.42?.6:.08):.55,ol=t>e1-.05,cd=suave(clamp((t-DE('e2',.38))/.5));
 camera(cx,cy,z,mix(0,-.035,zz),()=>{sala(cx,cy,z,t,{luz:lig});luzCor('#4b5cb0',mix(.0,.5,pan));foco(S13.lua,-520,520,'rgba(150,175,255,.35)');
  turma(t,{so:['lua','zero','teo'],P:{zero:{F:{hum:'serio',ox:1},vx:.7},teo:{F:{hum:'medo',ox:1},vx:.7,rotC:0,br:[-.5,1.1,.5,-1.1]},lua:{F:R('lua',t,{hum:'normal',oy:ol?0:.8,ab:ol?1.1:.7}),vx:0,cab:ol?0:.1,br:[-.5,1.2,mix(.5,.35,cd),mix(-1.2,2.1,cd)],mr:'punho',obj:cd>.4?{r:caderno}:undefined}}});
  if(zz<.5)desfoca(8,()=>boneco('binho',{x:S13.lua-330,y:330,e:1.45,costas:1,vx:0},t));poeira(t,cx,cy)});
 if(lig<.3)luzCor('#0b1030',.55);vig(mix(.45,.75,zz))}
// ---------- escuro
function escuro(t){g.fillStyle='#04050d';g.fillRect(0,0,W,H);const nasc=clamp((t-APAGA-.18)/.12),ap=clamp((t-BOR)/1.2),z=2.55+(t-APAGA)*.06,sust=t>BOR+1.15;
 const inv=falando(t);for(const id in OLHOS){let[x,y]=OLHOS[id];const lx=(OLHOS.lua[0]-x)/400,ly=(OLHOS.lua[1]-y)/400;let o={ab:nasc};
  if(id==='pudim'&&t>S('f1')-.15&&t<S('f2')){o.ab=1.35;o.oy=.9;o.sob=2}if(id==='zero'&&t>S('f1')&&t<S('f2')+.9){o.ox=-1;o.ab=t>S('f2')?.45:.8}
  if(id==='zero'&&t>E('f2')+.15)o.ox=1;
  if(id!=='lua'&&t>BOR+.1){o.ox=clamp(lx,-1,1);o.oy=clamp(ly,-1,1);o.ab=1.3;if(sust)o.sob=4}
  if(id==='lua'){if(t>BOR+1.25)continue;o.ab=t>BOR?1.3:1;o.ox=t>BOR+.2?Math.sin(t*20)*.6:0;g.save();parOlhos('lua',x,y,z,o,t);
   if(ap>0){g.beginPath();for(let i=0;i<7;i++){const k=clamp(ap*7-i);if(k>0)linha([[x-150,y-66+i*22],[x-150+300*k,y-74+i*22]],'#04050d',30)}if(ap<1){const i=Math.min(6,Math.floor(ap*7)),k=ap*7-i;no(x-150+300*k,y-74+i*22,1.9,-.5,()=>{rr(-34,-20,68,40,8,'#f08aa0',6);rr(-34,-20,24,40,6,'#5b7fd0',5)});for(let j=0;j<9;j++)oval(x-100+rnd(j+i)*200,y+30+((t*400+j*60)%260),4,3,'#d9d2dc',0)}}g.restore();continue}
  parOlhos(id,x,y,z*(id==='binho'&&t>S('f3')-.2?mix(1,1.35,suave((t-S('f3')+.2)*3)):1),o,t)}
 if(t<APAGA+.12){g.fillStyle=`rgba(200,220,255,${.5*(1-(t-APAGA)/.12)})`;g.fillRect(0,0,W,H)}}
// ---------- a luz volta
function volta(t){const u=t-VOL,lig=u<.3?(rnd(Math.floor(t*22))>.5?.7:0):0,gi=S('g1');
 if(t<gi-.15||u<1.0){const q=suave(clamp((u-.25)/.9)),cx=mix(S13.lua-40,S13.lua,q),cy=mix(-330,-470,q),z=mix(1.75,1.28,q),tr=treme(t,8*Math.exp(-u*3));camera(cx+tr[0],cy+tr[1],z,mix(.05,0,q),()=>{sala(cx,cy,z,t,{luz:lig});borrao(S13.lua,-10,1.12);luzCor('#33468c',.5);foco(S13.lua,-430,720,'rgba(90,235,170,.38)');carteira(S13.lua,82,1);
   const k=clamp((t-CAD)/.27);no(S13.lua+190,mix(-330,150,k*k),1.15,mix(-.3,1.35,k)+(k>=1?0:0),()=>{caderno(-20,6);if(k>=1)poli([[-30,-60],[-14,-46],[4,-62],[22,-48],[40,-60],[40,-40],[-30,-40]],'#fffdf5',4)});farelos(S13.lua,-20,VOL,t);poeira(t,cx,cy)});vig(.7);return}
 const k=t-gi+.15,cx=S13.lua-420,cy=-560,z=1.95+k*.12,tr=treme(t,3);camera(cx+tr[0],cy+tr[1],z,-.06,()=>{desfoca(4,()=>sala(cx,cy,z,t,{luz:0}));luzCor('#33468c',.5);foco(cx,-600,560,'rgba(90,235,170,.34)');boneco('teo',{x:cx-190,y:30,vx:.6,F:{hum:'medo',ox:1},chao:0,br:[-.4,1.0,.4,-1.0]},t);boneco('gi',{x:cx+40,y:50,e:1.08,vx:.55*Math.cos(k*4),F:R('gi',t,{hum:'susto',ox:Math.cos(k*4)},1),br:[-.8,-2.5,.8,2.5],ml:'aberta',mr:'aberta',sw:Math.sin(t*8)*.3,chao:0},t)});vig(.7)}
function muda(t){const t0=S('g2')-.28,k=clamp((t-DE('g2',.30))/(Q.g2.d*.34)),fim=E('g2')+.3,r=suave(clamp((t-DE('g2',.74))/.25)),u=(t-t0)/(fim-t0);
 no(W/2,H/2,mix(1.1,1.42,suave(u)),mix(-.05,.03,u),()=>{g.translate(-W/2,-H/2);g.fillStyle=gl(0,0,W,0,'#4d4660','#2f3050');g.fillRect(-200,-200,W+400,H+400);for(let i=0;i<9;i++)rr(-200+i*170,-200,5,H+400,0,'rgba(10,10,30,.3)',0);aviso(540,760,2.3,6,5,k)});
 luzCor('#46589c',.42);g.save();g.globalCompositeOperation='screen';oval(540,900,900,900,gr(540,900,900,'rgba(90,235,170,.30)','rgba(0,0,0,0)'),0);g.restore();
 no(mix(1900,850,r),2330,2.7,0,()=>{boneco('re',{x:0,y:200,vx:-.6,F:R('re',t,{hum:'medo',ox:-.8}),chao:0,br:[-.4,-2.6,.3,.1]},t)});vig(.7)}
// ---------- legenda: 2 a 3 palavras por vez, na cor de quem fala
const CORL={binho:'#ffd23e',re:'#8fc0ff',pudim:'#ffab5c',gi:'#ff8ab4',zero:'#e4e2ec',teo:'#9be98a',lua:'#c9b8ff'};
function legenda(t){const x=EP.find(x=>!x.mudo&&t>=x.t-.02&&t<x.t+x.d+.12);if(!x)return;const w=x.w,B=[];let b=[];w.forEach((p,i)=>{b.push(i);const n=b.reduce((s,j)=>s+w[j][0].length+1,0);if(b.length>=3||n>=15||/[.!?:,]$/.test(p[0])){B.push(b);b=[]}});if(b.length)B.push(b);
 const s=t-x.t;let k=0;B.forEach((q,i)=>{if(s>=w[q[0]][1]-.04)k=i});const q=B[k],tx=q.map(i=>w[i][0]).join(' ').replace(/\.\.\.$/,'...').toUpperCase().replace(/[.]$/,m=>/\.\.\.$/.test(q.map(i=>w[i][0]).join(' '))?m:''),a=s-w[q[0]][1],e=1+.16*Math.exp(-Math.max(0,a)*16);
 no(W/2,1500,e,0,()=>{let f=92;g.font=`900 ${f}px "Archivo Black"`;const L=g.measureText(tx).width;if(L>940){f*=940/L;g.font=`900 ${f}px "Archivo Black"`}g.textAlign='center';g.lineJoin='round';g.lineWidth=24;g.strokeStyle='#0a0c1c';g.strokeText(tx,0,0);g.fillStyle=CORL[x.q];g.fillText(tx,0,0)})}
// ---------- montagem
function quadro(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';g.fillStyle='#05060f';g.fillRect(0,0,W,H);
 if(t<S('a2')-.06)borraoPlano(t,0,t/9,{conta:Q.a1.mudo&&t>=S('a1')});
 else if(t<S('a3')-.06){const u=t-S('a2');const cx=S13.lua,cy=-600,z=2.7+u*.2;camera(cx,cy,z,.05,()=>{desfoca(5,()=>sala(cx,cy,z,t,{luz:0}));luzCor('#2a3a78',.55);foco(cx,-600,460,'rgba(90,235,170,.34)');boneco('re',{x:cx,y:40,chao:0,vx:.15,F:R('re',t,{hum:'medo',ab:1.0,sob:-6,ox:.2})},t)});vig(.75)}
 else if(t<TIT){const u=t-S('a3'),cx=S13.lua,k=suave(clamp((t-A3+.05)/.9)),z=mix(2.0+u*.1,3.6,k),cy=mix(-560,-520,k);if(t<A3+.02)camera(cx,cy,z,-.06,()=>{desfoca(4,()=>sala(cx,cy,z,t,{luz:0}));luzCor('#2a3a78',.55);foco(cx,-600,560,'rgba(90,235,170,.34)');boneco('zero',{x:cx-190,y:130,chao:0,vx:.3,F:{hum:'serio',ox:.6},ml:'bolso',mr:'bolso'},t);boneco('pudim',{x:cx+210,y:150,chao:0,vx:-.4,F:{hum:'medo',ox:-.6}},t);boneco('binho',{x:cx+10,y:70,e:1.1,chao:0,vx:.1,F:R('binho',t,{hum:'susto'},1),br:[-.9,-2.3,.9,2.3],ml:'aberta',mr:'aberta',frente:cracha},t)});
   else{const tr=treme(t,6);camera(cx+tr[0],-560+tr[1],mix(1.3,4.6,k*k),k*.12,()=>{sala(cx,-560,1.3,t,{luz:0});borrao(S13.lua,-10,1.12);luzCor('#33468c',.5);foco(S13.lua,-430,720,'rgba(90,235,170,.4)')});luzCor('#ff3040',.22*Math.abs(Math.sin(t*22)))}vig(.75)}
 else if(t<COR)titulo(t);
 else if(t<BAT-.22)corridaPlano(t);
 else if(t<SALA)portaoPlano(t);
 else if(t<DE('c7',.42))sequencia(t);
 else if(t<S('d1')-.12)decima(t,DE('c7',.42),S('d1')-.12,{z0:1.15,z1:.66,gira:1});
 else if(t<E('d1')+.2)avisoPlano(t);
 else if(t<E('d2')+.25)zeroPerto(t,E('d1')+.2,'d2');
 else if(t<S('d3')-.35)tiras(t);
 else if(t<E('d7')+.75)acusa(t);
 else if(t<APAGA)luaPlano(t);
 else if(t<VOL)escuro(t);
 else if(t<S('g2')-.28)volta(t);
 else if(t<S('g3')-.45)muda(t);
 else if(t<FINAL)zeroPerto(t,S('g3')-.45,'g3',{luz:0,pe:1,v:.3});
 else borraoPlano(t,1,0,{});
 if(t<TIT||t>=COR)legenda(t)}

// ---------- thumb: os sete olhares e a pergunta
function thumb(){g.setTransform(1,0,0,1,0,0);g.fillStyle='#0a0c1c';g.fillRect(0,0,W,H);g.save();g.translate(0,500);g.scale(1,(H-500)/H);tiras(S('d3')-.36);g.restore();g.setTransform(1,0,0,1,0,0);g.fillStyle='#0a0c1c';g.fillRect(0,0,W,505);
 no(W/2,0,1,0,()=>{g.textAlign='center';g.lineJoin='round';for(const[tx,y,f,c]of[['UM DELES',225,168,'#fff6d8'],['NÃO EXISTE',415,138,'#ffd23e']]){g.font=`900 ${f}px "Archivo Black"`;g.lineWidth=20;g.strokeStyle='#000';g.strokeText(tx,0,y);g.fillStyle=c;g.fillText(tx,0,y)}});
 no(845,512,1,-.04,()=>{rr(-205,-62,410,112,26,'#e8413b',9);g.font='900 52px "Archivo Black"';g.textAlign='center';g.fillStyle='#fff';g.fillText('7 SUSPEITOS',0,13)})}
