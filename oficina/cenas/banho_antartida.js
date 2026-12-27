// E se você tomasse um banho quente na Antártida? Chão y=0 (neve), neve fofa até y=300, gelo azul embaixo.
// Poço de água derretida (como o "Rodwell" do Polo Sul) em x=PX com o bulbo em y=BY; poço novo em PXN (depois do esgoto);
// base com gerador em x=BX; chuveiro em x=CX em cima de pedras; ninho do pinguim em x=NX.
const PX=-620,PXN=-1060,BY=640,BX=120,CX=640,NX=930;
const _rA=rnd(31),FLOCO=Array.from({length:90},()=>[_rA(),_rA(),_rA()]),GRAO=Array.from({length:170},()=>[-3000+_rA()*6000,30+_rA()*1500,4+_rA()*12,_rA()]);
const PEDRAS=Array.from({length:14},(_,i)=>[CX-150+(i%7)*50+(i>6?25:0),-14-(i>6?34:0),_rA()]);
function ceuPolar(cam,t){g.fillStyle=gr(0,0,0,H,'#6fb2e6','#dff1fb');g.fillRect(0,0,W,H);
 no(W*.2-cam.x*.03,650,1,t*.05,()=>{for(let i=0;i<12;i++)no(0,0,1,i*.5236,()=>poli([[70,-9],[100,0],[70,9]],'#fff3b0',4));oval(0,0,56,56,gradR(-12,-12,70,'#fffdf0','#ffe27a'),6)});
 for(const[a,b,c]of FLOCO){const x=((a*W*1.3+t*20*(c-.3)-cam.x*.1)%(W*1.3)+W*1.3)%(W*1.3)-W*.15,y=(b*H+t*(40+c*60))%H;oval(x,y,2+c*4,2+c*4,'rgba(255,255,255,.85)',0)}}
function serras(cam){for(const[p,y,c1,c2,h]of[[.3,-300,'#d7e9f5','#b5d2e6',300],[.55,-120,'#eef7fc','#cfe3f0',140]]){g.beginPath();const o=cam.x*(1-p);g.moveTo(-3600,300);
  for(let x=-3600;x<=3600;x+=60)g.lineTo(x+o,y-Math.abs(Math.sin(x*.0019+p*7))*h+Math.sin(x*.007)*24);g.lineTo(3600,300);g.closePath();g.fillStyle=gr(0,y-h,0,60,c1,c2);g.fill();g.lineWidth=5;g.strokeStyle='rgba(43,26,34,.35)';g.stroke()}}
function chao(t){g.fillStyle=gr(0,0,0,300,'#f4fbff','#d6ebf7');g.fillRect(-3600,0,7200,300);g.fillStyle=gr(0,300,0,1800,'#a9d6f0','#5fa3d3','#3d7fb8');g.fillRect(-3600,300,7200,3400);
 linha(Array.from({length:150},(_,i)=>[-3600+i*50,300+Math.sin(i*.8)*10]),'rgba(43,26,34,.3)',6);
 for(const[x,y,r]of GRAO)if(!((Math.abs(x-PX)<300||Math.abs(x-PXN)<260)&&y<BY+280))oval(x,y,r*1.4,r*.6,y<300?'rgba(190,220,240,.8)':'rgba(225,242,255,.5)',0);
 for(const y of[760,1150])linha(Array.from({length:150},(_,i)=>[-3600+i*50,y+Math.sin(i*.6+y)*14]),'rgba(255,255,255,.28)',5);
 txt('NEVE FOFA',-1500,150,40,'rgba(43,26,34,.45)');txt('GELO',-1500,420,46,'rgba(255,255,255,.7)');
 g.beginPath();g.moveTo(-3600,-6);for(let x=-3600;x<=3600;x+=30)g.lineTo(x,-6+Math.sin(x*.04)*4);g.lineTo(3600,16);g.lineTo(-3600,16);g.closePath();g.fillStyle='#ffffff';g.fill();g.lineWidth=6;g.strokeStyle=LN;g.stroke()}
// ---------- primeiro plano: o balde de neve
function balde(t){if(ha('base'))return;const x=-200,derr=suave(k('ar_q',1.4));no(x,0,1,0,()=>{
 if(ha('ar_q')){for(let i=0;i<5;i++){const u=(t*.8+i/5)%1;oval(-30+i*15,-90-u*120,8+u*10,8+u*10,`rgba(255,255,255,${.6*(1-u)})`,0)}}
 poli([[-56,-110],[56,-110],[42,0],[-42,0]],gr(-56,0,56,0,'#c9d2de','#8d9aac'),6);forma(q=>q.arc(0,-110,60,3.4,6.0),null,6);
 const h=mix(80,10,derr);if(derr<.98)forma(q=>{q.moveTo(-52,-104);q.bezierCurveTo(-60,-104-h,60,-104-h,52,-104);q.closePath()},'#ffffff',5);
 if(ha('ar_q'))g.save(),g.beginPath(),g.rect(-42,-24,84,24),g.clip(),agua(-60,60,-18,2,t,['#7fd6f5','#2f8fc6']),g.restore();
 if(entre('semlenha','base'))for(let i=0;i<3;i++)no(-130+i*16,-6,1,.3*i-.3,()=>rr(-50,-8,100,16,8,'#9a6a3e',5),.35)})}
// ---------- o poço: cano até o gelo, bulbo de água que cresce
function bulbo(x,r,t,cor,sujo){if(r<=2)return;g.save();g.beginPath();g.ellipse(x,BY,r*1.25,r,0,0,7);g.fillStyle=sujo?'#5a4a34':'#1d4f7a';g.fill();g.clip();agua(x-r*1.3,x+r*1.3,BY-r*.55,BY+r+10,t,cor);g.restore();forma(q=>q.ellipse(x,BY,r*1.25,r,0,0,7),null,7)}
function poco(t){const p=suave(k('poco',.9));if(p<=0)return;
 for(const[x,pp,rb,sujo]of[[PX,p,mix(40,190,suave(k('bulbo',3)))*(ha('bulbo')?1:p*.6),ha('esgoto')],[PXN,suave(k('novo',.9)),mix(30,120,suave(k('novo',2.4))),0]]){if(pp<=0)continue;
  const y=(BY-rb*.8)*pp;rr(x-48,-4,96,y+8,6,'#244a6e',6);rr(x-48,-4,8,y,0,'rgba(255,255,255,.35)',0);
  if(pp>=1)bulbo(x,rb,t,sujo?['#a0824e','#6d5530']:['#7fd6f5','#2f8fc6'],sujo)}
 if(entre('esgoto','ciclo')||ha('ciclo')&&ha('esgoto')){placa('ESGOTO',PX,BY+260,44,'#a0824e',LN,{e:salta(k('esgoto',.3))})}
 if(ha('novo'))placa('POÇO NOVO',PXN,BY+190,40,'#7fd6f5',LN,{e:salta(k('novo',.3))})}
// canos: quente (do gerador ao poço) e frio (do poço à base e ao chuveiro)
const px=()=>ha('novo')?PXN:PX;
function canos(t){const kq=k('calor',1.4);if(kq<=0)return;const x=px();
 const Q=[[BX-140,-60],[x+20,-60],[x+20,BY-110]],F=[[x-20,BY-110],[x-20,-90],[BX-140,-90]],C=[[BX+150,-120],[CX-70,-120],[CX-70,-380],[CX-10,-380]];
 cano(Q,kq,20,'#e2553f','#ffb19a');if(kq>=1)fluxo(Q,t,8,.3,(a,b)=>oval(a,b,6,5,'#ffd2a0',0));
 const kf=k('bulbo',1.4);if(kf>0){cano(F,kf,20,'#7fd6f5','#e8f8ff');if(kf>=1)fluxo(F,t,8,.3,(a,b)=>oval(a,b,6,5,'#ffffff',0))}
 const kc=k('chuvc',1);if(kc<=0)return;const fr=entre('congela','isola')?suave(k('congela',.8)):0,iso=ha('isola')?suave(k('isola',1)):0;
 if(iso>0)linha(parcial(C.map(([a,b])=>[a+16,b+16]),iso),'#e2553f',12);
 cano(C,kc,20,mc('#7fd6f5','#ffffff',fr),'#e8f8ff');
 if(fr>0)for(let i=0;i<9;i++){const[a,b]=em(C,i/9+.03);estrela(a,b,10+6*fr,t+i,'#ffffff')}
 if(iso>0){const P=parcial(C,iso);for(let i=0;i<P.length;i++)if(i%2){const[a,b]=P[i];linha([[a-14,b-14],[a+14,b+14]],'#f2c84a',6)}}
 if(ha('quente'))fluxo(C,t,7,.35,(a,b)=>oval(a,b,6,5,'#ffffff',0))}
// base com o gerador (chaminé solta fumaça)
function base(t){const e=salta(k('base',.5));if(e<=0)return;const tre=ha('calor')?Math.sin(t*40)*1.5:0;no(BX,0,e,0,()=>{
 for(const x of[-150,150])rr(x-12,-60,24,64,4,'#6d7686',5);
 rr(-180,-300,360,240,16,gr(0,-300,0,-60,'#e2553f','#b8342a'),7);rr(-190,-316,380,30,10,'#f4fbff',6);for(const x of[-110,-30])rr(x,-260,56,50,8,'#ffe9a0',5);
 txt('BASE',100,-235,40,BR);
 no(tre,0,1,0,()=>{rr(-60,-200,180,120,12,'#5d6472',6);txt('GERADOR',30,-140,30,AM);for(let i=0;i<3;i++)oval(-30+i*40,-100,10,10,i===1?'#7fe07f':'#ffd335',3)});
 rr(130,-420,34,130,6,'#4a4f5c',6);if(ha('base'))for(let i=0;i<4;i++){const u=(t*.45+i/4)%1;oval(147+Math.sin(t*2+i)*16+u*40,-430-u*220,18+u*30,18+u*30,`rgba(230,235,242,${.7*(1-u)})`,4,0,'rgba(43,26,34,.25)')}})}
// chuveiro em cima das pedras: o pinguim leva as pedras e o box entorta
function nPedras(){if(!ha('rouba'))return 14;if(ha('ninho'))return 14;return Math.max(7,14-Math.floor(de('rouba')/.7))}
function chuveiro(t){const e=salta(k('chuvc',.5));if(e<=0)return;const n=nPedras(),tor=(14-n)/7*.12;
 for(let i=0;i<n;i++){const[a,b,q]=PEDRAS[i];oval(a,b,26,17,q<.5?'#9aa0ab':'#7d8490',5)}
 no(CX,-50,e,tor,()=>{rr(-150,-330,300,20,8,'#cfd6e4',6);rr(-150,-20,300,22,8,'#cfd6e4',6);for(const x of[-150,130])rr(x,-330,20,330,6,'#cfd6e4',6);
  rr(-130,-310,260,290,0,'rgba(190,230,255,.18)',0);oval(-60,-326,40,12,'#8d9aac',5);
  if(ha('quente')){for(let i=0;i<9;i++){const u=(t*1.6+i/9)%1;linha([[-80+i*6,-316+u*240],[-82+i*6,-296+u*240]],'#9be0ff',5)}
   for(let i=0;i<5;i++){const u=(t*.4+i/5)%1;oval(-100+i*50+Math.sin(t+i)*14,-120-u*300,26+u*34,22+u*28,`rgba(255,255,255,${.55*(1-u)})`,0)}}
  if(entre('congela','isola'))for(let i=0;i<4;i++)poli([[-80+i*14,-312],[-74+i*14,-312],[-77+i*14,-280]],'#e8f8ff',3)})}
function ninho(t){const n=ha('ninho')?24:ha('rouba')?14-nPedras():0;for(let i=0;i<n;i++){const a=(i%8)*24-84,b=-10-Math.floor(i/8)*18;oval(NX+a+(i%2)*6,b,16,11,i%3?'#9aa0ab':'#7d8490',4)}}
// ---------- setas do ciclo
const SETAS=[['c1',curva([BX-180,-200],[-200,-520],[PXN,-420],[PXN+60,BY-260],20),'#ff8a6a'],['c2',curva([PXN-260,BY+40],[PXN-320,BY-260],[PXN-150,BY-300],[PXN-40,BY-200],14),'#9be0ff'],['c3',curva([PXN+140,BY-200],[0,-300],[300,-620],[CX-100,-420],20),'#7fd6f5'],['c4',curva([CX+60,-10],[CX+80,500],[0,BY+380],[PX+200,BY+60],24),'#c9a46a']];
function ciclo(t){for(const[n,ps,c]of SETAS){const kk=k(n,.8);if(kk>0)seta(ps,kk,c,34)}}
// ---------- personagens
function trilha(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}const p=suave(de(u[0])/.7);return{x:mix(an[1],u[1],p),dir:u[2]||1,anda:p<1&&an[1]!==u[1]}}
function pose(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}return{pose:u[1],expr:u[2],de:an[1],kp:de(u[0])/.22,...(u[3]||{})}}
function bichos(t){
 if(ha('pinguim')){let x,dir=-1,anda=1,pedra=0,ex='malandro',choca=0,toalha=0;
  if(!ha('rouba')){x=mix(1500,CX+120,suave(de('pinguim')/1.4));anda=x>CX+125}
  else if(!ha('ninho')){const ph=(de('rouba')/1.4)%1,ida=ph<.5,u=suave(ida?ph*2:(ph-.5)*2);x=ida?mix(CX+120,NX-40,u):mix(NX-40,CX+120,u);dir=ida?1:-1;pedra=ida;anda=1}
  else if(!ha('problema')){x=mix(NX-40,NX,suave(de('ninho')/.6));anda=de('ninho')<.6;dir=-1;ex='feliz';choca=de('ninho')>.6}
  else{x=mix(NX,CX+200,suave(de('problema')/.9));anda=de('problema')<.9;dir=-1;ex='feliz';toalha=1}
  pinguim(x,choca?-14:0,.78,t,{dir,anda,pedra,expr:ex,choca,toalha,asa:ha('fila')?-.9+Math.sin(t*9)*.2:.12})}
 const T=trilha([['ini',-60,-1],['semlenha',-90,1],['base',-60,1],['poco',-430,-1],['real',-20,1],['congela',380,1],['quente',CX,1],['pinguim',CX-260,1],['coco_q',-120,-1],['esgoto',PXN+190,-1],['ciclo',-160,1],['problema',CX-260,1]]);
 const P=pose([['ini','festa','feliz',{dir:-1}],['ar_q','pensa','tonto',{dir:-1}],['fundinho','sustos','susto',{dir:-1}],['semlenha','cintura','tonto'],['base','aponta','feliz'],['poco','aponta','feliz',{dir:-1}],['real','festa','grita'],['congela','sustos','susto'],['isola','aponta','feliz'],['quente','festa','feliz'],['pinguim','sustos','susto'],['real2','pensa','tonto'],['ninho','aponta','feliz'],['coco_q','cruza','nojo'],['esgoto','aponta','feliz',{dir:-1}],['ciclo','festa','feliz'],['problema','cintura','tonto'],['fila','sustos','susto'],['final','festa','feliz']]);
 const O=acao(t,T);voce(O.x??T.x,O.y||0,.82,t,{dir:T.dir,anda:T.anda,...P,dir:P.dir||T.dir,...O})}
// ---------- o que as mãos fazem em cada trecho (27/12, regra do Vitor: braços visíveis, fazendo a tarefa; nada parado de braço para cima)
const pa_=()=>{linha([[-6,-70],[4,64]],LN,16);linha([[-6,-70],[4,64]],'#c98a4a',8);poli([[-16,60],[24,56],[22,104],[4,122],[-16,106]],'#c3ccd8',5)};
const pica_=()=>{linha([[0,-92],[0,56]],LN,16);linha([[0,-92],[0,56]],'#c98a4a',8);linha(curva([-62,-70],[-30,-104],[30,-104],[62,-70],10),LN,24);linha(curva([-62,-70],[-30,-104],[30,-104],[62,-70],10),'#c3ccd8',13)};
const fita_=()=>{oval(0,0,26,26,'#f2c84a',5);oval(0,0,10,10,'#fff3c4',4)};
const pedra_=()=>oval(0,6,24,16,'#9aa0ab',5);
const toalha_=()=>{rr(-46,-14,92,40,10,'#ff8fb1',5);for(let i=0;i<3;i++)linha([[-36+i*30,-10],[-36+i*30,22]],'#ffd0de',5)};
function fase(L){let u=null;for(const n of L)if(ha(n))u=n;return u}
function neveVoando(x0,x1,t,f){for(let i=0;i<7;i++){const u=(t*f+i/7)%1;oval(mix(x0,x1,u),-120-Math.sin(u*3.1)*140+u*60,9+i%3*4,9+i%3*4,'#ffffff',4)}}
function acao(t,T){const c=f=>Math.sin(t*f);
 switch(fase(['ini','ar_q','fundinho','semlenha','base','poco','real','congela','isola','quente','pinguim','real2','ninho','coco_q','esgoto','ciclo','problema','fila','final'])){
  case 'ini':{const s=c(7);neveVoando(-80,-200,t,1.6);return{x:-40,expr:'feliz',bracos:[1.1+s*.6,.3+s*.5,.9+s*.6,.2+s*.6],rot:s*.08,mao:pa_,maoRot:-.4+s*.6}}
  case 'ar_q':return{expr:'tonto',bracos:[1.9,1.2,.9+c(5)*.25,-1.75+c(5)*.3]};
  case 'fundinho':return{expr:'susto',bracos:[.5+c(9)*.15,.2,.4-c(9)*.15,.1],rot:c(9)*.05};
  case 'semlenha':{const w=Math.sin(t*2.6);return{x:-90+w*90,anda:1,dir:Math.cos(t*2.6)>0?1:-1,expr:'tonto',bracos:[2.2,-1.1,.6+c(11)*.3,.2+c(11)*.3]}}
  case 'base':{const s=c(9);return{expr:'feliz',bracos:[1.9,1.2,.2+s*.5,-.1+s*.4],rot:s*.04}}
  case 'poco':case 'real':{const q=(t*2.2)%1,s=q<.6?-1+q/.6*.4:mix(-.6,1,(q-.6)/.4),a=(1-s)/2;
   if(q<.3)for(let i=0;i<6;i++){const u=q/.3;oval(PX+110+Math.cos(-2.4+i*.4)*u*120,-20-Math.sin(-2.4+i*.4)*-u*90-u*80,8,8,'#d8f5ff',4)}
   return{x:PX+190,dir:-1,expr:q<.3?'grita':'bravo',bracos:[mix(.4,-1.6,a),mix(.2,-1.2,a),mix(.35,-1.3,a),mix(.1,-.9,a)],rot:s*.12,mao:pica_,maoRot:mix(1.1,-.5,a)}}
  case 'congela':return{expr:'susto',bracos:[1.75+c(40)*.08,.35,1.4-c(40)*.08,2.75],rot:c(46)*.04};
  case 'isola':{const a=t*7;return{x:CX-250,expr:'feliz',bracos:[.9+Math.cos(a)*.35,.2+Math.sin(a)*.5,.8+Math.sin(a)*.35,.1+Math.cos(a)*.5],mao:fita_,rot:c(7)*.03}}
  case 'quente':{const s=c(12);return{expr:'feliz',bracos:[1.0+s*.4,-.2-s*.5,.9-s*.4,-.3+s*.5],rot:s*.05}}
  case 'pinguim':return{expr:'susto',bracos:[.8+c(14)*.25,.0,.7-c(14)*.25,-.1],rot:c(14)*.05};
  case 'real2':return{expr:'tonto',bracos:[1.9,1.2,.95+c(6)*.2,-1.75+c(6)*.25]};
  case 'ninho':{const q=(de('ninho')/1.6)%1,ida=q<.5,u=suave(ida?q*2:(q-.5)*2),x=ida?mix(CX-260,NX-170,u):mix(NX-170,CX-260,u);return{x,anda:1,dir:ida?1:-1,expr:'feliz',bracos:[.6,.1,.5,.0],mao:ida?pedra_:null}}
  case 'coco_q':return{expr:'nojo',bracos:[2.2,-1.1+c(20)*.15,.6+c(9)*.4,.1+c(9)*.4]};
  case 'esgoto':{const q=(t*2.2)%1,s=q<.6?-1+q/.6*.4:mix(-.6,1,(q-.6)/.4),a=(1-s)/2;if(de('esgoto')<.7)return{expr:'feliz',bracos:[.6,.1,.5,0],mao:pica_,maoRot:.9};return{x:PXN+190,dir:-1,expr:'bravo',bracos:[mix(.4,-1.6,a),mix(.2,-1.2,a),mix(.35,-1.3,a),mix(.1,-.9,a)],rot:s*.12,mao:pica_,maoRot:mix(1.1,-.5,a)}}
  case 'ciclo':{const s=c(2.2);return{expr:'feliz',bracos:[1.9,1.4,-.35+s*.6,-.2+s*.6]}}
  case 'problema':{const s=c(10);return{expr:'tonto',bracos:[-.6+s*.3,-1.4,-.5-s*.3,-1.3],mao:toalha_,maoRot:s*.4}}
  case 'fila':return{expr:'susto',bracos:[1.9,1.4,-.35+c(9)*.4,-.2],rot:c(9)*.04};
  case 'final':{const s=c(4)>0;return{expr:'feliz',bracos:s?[1.9,1.4,-.35,-.2]:[-.35,-.2,1.24,1.74]}}
 }return{}}
// cano do esgoto: a água suja do banho desce do chuveiro até o poço velho (aparece no "E o cocô?")
function ralo(t){const kk=k('coco_q',1.6);if(kk<=0)return;const D=[[CX,-30],[CX,60],[PX+40,60],[PX+40,BY-150]];cano(D,kk,26,'#a0824e','#d8c09a');if(kk>=1)fluxo(D,t,5,.22,(a,b,q,i)=>{if(i%2){oval(a,b,9,7,'#6d5530',0);return}no(a,b-4,1,0,()=>{oval(0,6,20,12,'#7a5a2e',4);oval(0,-6,14,9,'#7a5a2e',4);oval(0,-15,7,6,'#7a5a2e',4);oval(-5,2,3,3,'#fff',0);oval(5,2,3,3,'#fff',0)})})}
function desenharMundo(cam,t){
 ceuPolar(cam,t);entrar(cam);serras(cam);chao(t);
 poco(t);ralo(t);canos(t);base(t);ninho(t);chuveiro(t);balde(t);
 bichos(t);
 if(entre('ciclo','problema'))ciclo(t)}
// ---------- tela
function sobreTela(t){if(!ha('ar_q')){if(ha('titulo1'))txt('BANHO QUENTE NA',W/2,270,100,BR,{e:.5+.5*salta(k('titulo1',.28)),max:980});if(ha('titulo2'))txt('ANTÁRTIDA',W/2,400,150,AM,{e:.5+.5*salta(k('titulo2',.28)),max:980})}
 const rot=[['ar_q','semlenha','NEVE É QUASE SÓ AR',VM],['semlenha','base','SEM LENHA',VM],['base','real','CALOR DO GERADOR',AM],['congela','isola','CONGELOU NO CANO!',VM],['isola','pinguim','CANO EMBRULHADO',AM],['pinguim','real2','LADRÃO DE PEDRA!',VM],['ninho','coco_q','VIZINHO NOVO',AM],['coco_q','esgoto','E O COCÔ?',VM],['ciclo','problema','CICLO FECHADO!',AM]];
 for(const[a,b,s,c]of rot)if(entre(a,b))txt(s,W/2,200,s.length>14?78:104,c,{e:.5+.5*salta(k(a,.28)),max:960,rot:-.03});
 const reais=[['real','congela','O POÇO DO POLO SUL É ASSIM'],['real2','ninho','ADÉLIA ROUBA PEDRA DO VIZINHO'],['esgoto','ciclo','O POÇO VELHO VIRA ESGOTO'],['regra','fila','REGRA DO POLO SUL NO VERÃO']];
 for(const[a,b,s]of reais)if(entre(a,b)){placa('É REAL!',W/2,210,64,'#19a463',BR,{rot:-.04,e:salta(k(a,.3))});txt(s,W/2,315,50,BR,{e:salta(k(a,.3,.1)),max:960})}
 if(entre('regra','final'))placa('2 MIN · 2X POR SEMANA',W/2,ha('fila')?230:430,56,AM,LN,{e:salta(k('regra',.3,.2))});
 if(ha('ciclo')&&!ha('problema')){const it=[['c1','CALOR'],['c2','GELO → ÁGUA'],['c3','BANHO'],['c4','BANHO → GELO']];it.forEach(([n,s],i)=>{if(ha(n))placa(s,[290,790,290,790][i],[330,330,430,430][i],42,['#ff8a6a','#9be0ff','#7fd6f5','#c9a46a'][i],LN,{e:salta(k(n,.3))})})}
 if(ha('final')){txt('2 MINUTOS',W/2,220,130,AM,{e:.5+.5*salta(k('final',.28)),max:940});txt('OU NEM ENTRAVA?',W/2,350,100,BR,{e:.5+.5*salta(k('final',.28,.15)),max:980})}}
function capa(){txt('BANHO QUENTE NA',W/2,190,104,BR,{max:990});txt('ANTÁRTIDA?',W/2,330,150,AM,{max:1000})}
