// E se você abrisse uma sorveteria no meio do deserto? Chão y=0, areia embaixo. Barraca x=150, piscina de gelo x -760..-360 (muro em -840),
// yakhchal (cúpula de barro) em x=720 com poço até y=460, qanat: túnel da montanha (x -1900) até a piscina, com poços de visita.
const PX0=-760,PX1=-360,PF=46,YK=720,POCO=460,BAR=150;
const TUNEL=curva([-1880,330],[-1500,250],[-1100,150],[-770,34],40),POCOS=[-1580,-1340,-1100];
function casquinha(x,y,e,der=0,cores=['#ff9ac0','#fff0c0']){no(x,y,e,0,()=>{poli([[-22,0],[22,0],[0,58]],'#e0a25a',5);for(let i=0;i<3;i++)linha([[-16+i*12,4],[-4+i*8,40]],'rgba(120,60,20,.4)',3);const sq=1-der*.55;no(0,-4,[1+der*.25,sq],0,()=>{oval(-10,-12,19,18,cores[0],5);oval(12,-12,19,18,cores[1],5);oval(0,-32,18,17,cores[0],5)});if(der>0)for(let i=0;i<3;i++){const q=((TT*.9+i*.33)%1)*der;gota(-18+i*18,12+q*90,6+der*3)}})}
function balde(x,y,e,cheio){no(x,y,e,0,()=>{poli([[-40,-70],[40,-70],[30,0],[-30,0]],gr(-40,0,40,0,'#c9d2de','#8d9aac'),6);if(cheio)oval(0,-66,36,9,'#fffaf0',4);forma(q=>q.arc(0,-70,44,3.4,6.0),null,6)})}
const barX=()=>{const a=Math.max(.6,evento('barraca')),u=clamp(TT/a);return mix(-1150,BAR,1-(1-u)**2)};
function barraca(t,e){const bx=barX(),and=bx<BAR-2;no(bx,and?-14-Math.abs(Math.sin(t*15))*9:0,e,and?Math.sin(t*15)*.025:0,()=>{for(const x of[-120,120])no(x,and?0:-8,1,bx*.03,()=>{oval(0,0,30,30,'#7a4a2c',6);oval(0,0,9,9,'#e6c15a',4);for(let i=0;i<4;i++)no(0,0,1,i*1.57,()=>linha([[0,-26],[0,-10]],'#3a2430',5))});for(const x of[-150,150])rr(x-10,-380,20,380,6,'#8a5a30',5);rr(-170,-150,340,150,14,gr(0,-150,0,0,'#f6e2c0','#d9b88a'),7);rr(-186,-168,372,30,10,'#fff6e6',7);
  forma(q=>{q.moveTo(-200,-370);q.lineTo(200,-370);q.lineTo(230,-300);q.lineTo(-230,-300);q.closePath()},'#fff',7);for(let i=0;i<5;i++)poli([[-200+i*80,-370],[-160+i*80,-370],[-150+i*92,-300],[-196+i*92,-300]],i%2?'#fff':'#ef3b4c',0);
  for(let i=0;i<6;i++)oval(-210+i*84,-296,36,22,i%2?'#ef3b4c':'#fff',5);rr(-120,-470,240,80,18,'#7a1f3b',8);txt('SORVETE',0,-430,48,AM);
  for(let i=0;i<4;i++)casquinha(-110+i*72,-190,.75,0,[['#ff9ac0','#fff0c0'],['#8fe0d0','#fff0c0'],['#ffe07a','#ff9ac0'],['#c9a0ff','#fff0c0']][i])})}
function dunas(cam,t){for(const[p,y,c1,c2,am]of[[.3,-260,'#f2cf8c','#e3b26a',110],[.55,-110,'#eab873','#d49a52',70]]){g.beginPath();const o=cam.x*(1-p);g.moveTo(-3600,400);for(let x=-3600;x<=3600;x+=40)g.lineTo(x+o,y+Math.sin(x*.0024+p*9)*am+Math.sin(x*.0063)*am*.4);g.lineTo(3600,400);g.closePath();g.fillStyle=gr(0,y-am,0,60,c1,c2);g.fill();g.lineWidth=5;g.strokeStyle='rgba(43,26,34,.45)';g.stroke()}}
function montanha(){forma(q=>{q.moveTo(-2700,4);q.lineTo(-2150,-720);q.lineTo(-1980,-640);q.lineTo(-1820,-860);q.lineTo(-1420,4);q.closePath()},gr(0,-860,0,0,'#b98a6a','#8a5d44'),8);forma(q=>{q.moveTo(-1880,-780);q.lineTo(-1820,-860);q.lineTo(-1750,-710);q.lineTo(-1800,-740);q.closePath()},'#fff',5)}
function areia(t){g.fillStyle=gr(0,0,0,900,'#e9b874','#c98f50');g.fillRect(-3600,0,7200,3600);
 const cam2=(y,c,a)=>{g.beginPath();g.moveTo(-3600,3600);for(let x=-3600;x<=3600;x+=50)g.lineTo(x,y+Math.sin(x*.004+y)*a);g.lineTo(3600,3600);g.closePath();g.fillStyle=c;g.fill();g.lineWidth=6;g.strokeStyle='rgba(43,26,34,.35)';g.stroke()};
 cam2(420,gr(0,400,0,900,'#d9a05e','#c48a4c'),24);cam2(760,'#a8744a',20);
 // aquífero sob a montanha
 forma(q=>q.ellipse(-1900,380,320,90,0,0,7),gr(0,300,0,470,'#6fc6ef','#2f86c6'),6);
 const r=rnd(9);for(let i=0;i<120;i++){const x=-3000+r()*6000,y=80+r()*1300,q=6+r()*16;if(Math.abs(x-YK)<220&&y<POCO+40)continue;oval(x,y,q*1.3,q*.8,r()>.5?'#f5d7a0':'#a8744a',3,r()*3,'rgba(43,26,34,.45)')}
 g.beginPath();g.moveTo(-3600,-4);for(let x=-3600;x<=3600;x+=30)g.lineTo(x,-4+Math.sin(x*.05)*3);g.lineTo(3600,14);g.lineTo(-3600,14);g.closePath();g.fillStyle='#f6d595';g.fill();g.lineWidth=6;g.strokeStyle=LN;g.stroke()}
function cacto(x,e,t){no(x,0,e,Math.sin(t*1.2+x)*.01,()=>{rr(-22,-220,44,224,22,'#4fa35a',6);rr(-78,-150,30,70,15,'#4fa35a',6);rr(-60,-96,40,26,12,'#4fa35a',0);rr(48,-180,30,80,15,'#4fa35a',6);rr(20,-118,44,26,12,'#4fa35a',0);oval(0,-226,12,10,'#ff8fb0',4)})}
// piscina rasa + muro de sombra
function piscina(t){const lvl=nivel(),ice=gelo(),cv=ha('piscina')?suave(k('piscina',.9)):0;if(cv<=0)return;
 forma(q=>q.rect(PX0,0,PX1-PX0,(PF+12)*cv),'#a8744a',6);
 if(lvl>0.01){const y=PF-lvl*(PF-6);if(ice<.98)agua(PX0+6,PX1-6,y,PF+6,t,['#7fd6f5','#2f8fc6']);if(ice>0){g.save();g.globalAlpha*=ice;rr(PX0+6,y-2,PX1-PX0-12,PF+8-y,6,gr(0,y,0,PF,'#f2fcff','#a9e2f7'),5);for(const a of[-680,-560,-450])linha([[a,y+4],[a+30,PF-4],[a+60,y+10]],'rgba(255,255,255,.9)',4);g.restore()}}
 // muro alto
 {const e=suave(k('muro',.6));if(e>0){const h=560*e;rr(-860,-h,64,h+8,6,gr(-860,0,-796,0,'#d9a56a','#b07a48'),7);for(let j=0;j<h/40-1;j++)linha([[-856,-j*40-30],[-800,-j*40-30]],'rgba(90,50,20,.35)',4);
  if(!ha('ciclo')&&!ha('camelo'))g.save(),g.globalAlpha=.18*e,poli([[-796,-h],[PX1+40,0],[-796,0]],'#2b1a22',0),g.restore()}}
 if(ha('solta')&&!ha('dia')){const n=k('solta',.6);for(let i=0;i<5;i++){const x=PX0+50+i*85,u=(TT*.6+i*.2)%1;linha(Array.from({length:12},(_,j)=>[x+Math.sin(j*.9+TT*4+i)*12,-20-u*120-j*36]),`rgba(255,150,90,${.8*n*(1-u)})`,7);no(x,-470-u*120,1,-Math.PI/2,()=>poli([[18,0],[-8,-16],[-8,16]],`rgba(255,150,90,${n*(1-u)})`,0))}}}
function nivel(){if(!ha('enche'))return 0;if(entre('dia','sozinha'))return 1-suave(k('dia',.5));let l=ha('sozinha')?suave(k('sozinha',.8,1)):suave(k('enche',.8));if(ha('bebe')&&!ha('ciclo'))l*=1-suave(k('bebe',1.3));return l}
function gelo(){if(entre('congela','dia'))return k('congela',.6);return ha('ciclo')?1:0}
// yakhchal: cúpula em cone, poço de gelo com palha
function yakhchal(t){const e=salta(k('cupula',.5));if(e<=0)return;
 // poço em corte
 const p=suave(k('poco',.6));if(p>0){const y=POCO*p;forma(q=>{q.rect(YK-190,0,380,y)},'#3a2430',0);rr(YK-210,-4,20,y+24,4,'#c48a54',5);rr(YK+190,-4,20,y+24,4,'#c48a54',5);rr(YK-210,y,420,24,6,'#c48a54',5);
  const n=Math.min(10,Math.floor(de('poco')*3.6));for(let i=0;i<n;i++){const L=Math.floor(i/2),x=YK-90+(i%2)*180,yy=y-30-L*70;if(yy<20)break;rr(x-84,yy-26,168,52,10,gr(0,yy-26,0,yy+26,'#f2fcff','#a9e2f7'),5);if(ha('palha'))for(let s=0;s<6;s++)linha([[x-80+s*28,yy+30],[x-62+s*28,yy+38]],'#f2c84a',6)}}
 no(YK,0,e,0,()=>{const pts=[];for(let i=0;i<=20;i++){const u=i/20,x=mix(-280,280,u),h=640*Math.pow(1-Math.abs(u*2-1),.75);pts.push([x,-h])}forma(q=>{pts.forEach((p2,i)=>i?q.lineTo(...p2):q.moveTo(...p2));q.closePath()},gradR(-80,-380,520,'#f0c48a','#d49a5e','#a9703e'),8);
  for(let j=1;j<9;j++){const y=-j*68,w=280*Math.pow(1-j*68/660,1/.75);linha([[-w,y],[w,y]],'rgba(110,60,30,.35)',5)}
  forma(q=>{q.moveTo(-50,0);q.lineTo(-50,-90);q.bezierCurveTo(-50,-150,50,-150,50,-90);q.lineTo(50,0);q.closePath()},'#3a2430',6);
  oval(0,-650,24,16,'#c48a54',5);if(ha('dura'))for(let i=0;i<3;i++){const u=(t*.5+i/3)%1;oval(-120+i*120+Math.sin(t+i)*10,-200-u*60,10,10,'rgba(200,240,255,.7)',0)}})}
function qanat(t){const kq=k('qanat',2.4);if(kq<=0)return;const p=parcial(TUNEL,kq);linha(p,LN,146);linha(p,'#3a2430',130);
 for(const x of POCOS){const q=em(TUNEL,0);const tx=x,ty=TUNEL.reduce((a,b)=>Math.abs(b[0]-x)<Math.abs(a[0]-x)?b:a)[1];const ok=p.at(-1)[0]>=x-20;if(!ok)continue;rr(tx-16,-6,32,ty,6,'#3a2430',5);forma(c=>{c.moveTo(tx-90,2);c.quadraticCurveTo(tx-50,-70,tx-22,-60);c.lineTo(tx-22,2);c.closePath()},'#c48a54',5);forma(c=>{c.moveTo(tx+90,2);c.quadraticCurveTo(tx+50,-70,tx+22,-60);c.lineTo(tx+22,2);c.closePath()},'#c48a54',5)}
 if(ha('sozinha')){const w=k('sozinha',1.2);linha(parcial(TUNEL,w).map(([x,y])=>[x,y+34]),'#4fb7ee',56);fluxo(TUNEL,t,10,.35,(x,y)=>oval(x,y+34,9,7,'#e8f8ff',0),w)}}
let _fx=null,_ft=-1;
function desenharMundo(cam0,t){const alvo=follow(cam0,t);if(!_fx||t<_ft||t-_ft>.3)_fx={x:alvo.x,y:alvo.y,z:alvo.z};else{const m=1-Math.exp(-(t-_ft)*6.5);for(const q of['x','y','z'])_fx[q]=mix(_fx[q],alvo[q],m)}_ft=t;const cam={...cam0,..._fx};
 const noi=entre('noite','dia')?k('noite',.8)*(1-k('dia',.7)):0,qte=1;
 ceu('quente','noite',noi,cam,t);
 entrar(cam);
 if(noi<.5){const s=1+qte*.5;no(cam.x*.85+300,-900,s,t*.15,()=>{for(let i=0;i<12;i++)no(0,0,1,i*.5236,()=>poli([[104,-14],[150+Math.sin(t*5+i)*10,0],[104,14]],'#ffd84a',5));oval(0,0,88,88,gradR(-20,-20,110,'#fff3a0','#ffc22e'),7)})}else no(cam.x*.85-200,-880,1,0,()=>{oval(0,0,80,80,gradR(-20,-20,110,'#fffbe0','#f0dfa0'),7);oval(-22,-10,15,13,'#dcc98a',0)});
 if(qte>.3&&!ha('noite'))for(let i=0;i<6;i++){const y=-60-i*90;linha(Array.from({length:30},(_,j)=>[cam.x-700+j*50,y+Math.sin(j*.7+t*5+i)*8]),'rgba(255,240,200,.25)',5)}
 dunas(cam,t);montanha();for(const[x,e]of[[-1250,1.1],[420,.8],[1150,1.2],[-120,.7]])cacto(x,e,t);
 areia(t);qanat(t);piscina(t);yakhchal(t);barraca(t,1+(ha('barraca')?.12*Math.exp(-de('barraca')*7)*Math.cos(de('barraca')*22):0));
 bichos(t);
 if(entre('ciclo','problema'))ciclo(t);
}
const SETAS=[['c1',[[-1800,290],[-1300,200],[-800,40]],'#4fb7ee'],['c2',curva([-560,-40],[-420,-700],[420,-800],[600,-420],20),'#9be0ff'],['c3',curva([560,-120],[480,-260],[360,-300],[300,-200],12),'#ffd84a'],['c4',curva([-160,-380],[-80,-520],[40,-520],[60,-320],12),'#fffaf0']];
function ciclo(t){for(const[n,ps,c]of SETAS){const kk=k(n,.8);if(kk>0)seta(ps,kk,c,40)}}
// ---------- ação (v2, 27/12: dinâmico, uma coisa acontecendo a cada 2 s)
const po=(x,y,q,n=12,R=150,c='245,214,150')=>{if(q<=0||q>=1)return;for(let i=0;i<n;i++){const a=i/n*Math.PI,r=R*(1-(1-q)**2)*(.6+.4*((i*7)%5)/5);oval(x-Math.cos(a)*r,y-Math.sin(a)*r*.7,30*(1-q)+6,26*(1-q)+6,`rgba(${c},${.9*(1-q)})`,0)}};
const pa=()=>{linha([[0,-80],[0,60]],LN,16);linha([[0,-80],[0,60]],'#c98a4a',8);poli([[-22,56],[22,56],[20,108],[0,124],[-20,108]],'#c3ccd8',5)};
const picareta=()=>{linha([[0,-92],[0,56]],LN,16);linha([[0,-92],[0,56]],'#c98a4a',8);linha(curva([-62,-70],[-30,-104],[30,-104],[62,-70],10),LN,24);linha(curva([-62,-70],[-30,-104],[30,-104],[62,-70],10),'#c3ccd8',13)};
const plugue=()=>{linha(curva([0,10],[-30,90],[-140,60],[-200,150],14),LN,15);linha(curva([0,10],[-30,90],[-140,60],[-200,150],14),'#3f4a63',8);rr(-20,-34,40,46,8,'#3f4a63',5);for(const x of[-9,9])rr(x-4,-58,8,26,2,'#e6c15a',4)};
const bloco=(e=1)=>no(0,0,e,0,()=>{rr(-76,-104,152,100,14,gr(0,-104,0,0,'#f2fcff','#8fd6f2'),7);linha([[-50,-80],[-20,-40]],'#fff',9);linha([[20,-86],[44,-52]],'rgba(255,255,255,.8)',7)});
const dur=(a,b)=>Math.max(.5,evento(b)-evento(a));
const CEL=[-2.2,-1.75,-.94,-1.4];
const tun=u=>em(TUNEL,clamp(u));
function heroi(t){const V=(x,y,o)=>voce(x,y,1,t,{look:'sorveteira',...o}),c=f=>Math.sin(t*f),ab=f=>Math.abs(Math.sin(t*f));
 if(!ha('derrete')){const bx=barX();if(bx<BAR-2){for(let i=0;i<6;i++){const u=(t*2.6+i/6)%1;oval(bx-260-u*200,-8-u*60,14+u*30,12+u*24,`rgba(245,214,150,${.8*(1-u)})`,0)}return V(bx-232,0,{expr:'grita',anda:1,rot:.24,bracos:[.35,-.1+c(15)*.06,.25,-.15+c(15)*.06]})}po(-150,0,k('barraca',.6,.02));const q=k('barraca',.5),h=ab(6)*70;return V(-40,-h,{expr:'grita',bracos:[CEL[0]+c(12)*.3,CEL[1],CEL[2]-c(12)*.3,CEL[3]],rot:c(6)*.08,semSombra:1})}
 if(!ha('tomada')){const q=k('derrete',dur('derrete','tomada')),x=-60+Math.sin(t*4.4)*70;return V(x,-ab(9)*34,{expr:'susto',anda:1,dir:Math.cos(t*4.4)>0?1:-1,bracos:[-2.5+c(17)*.35,-1.5,-.55+c(13)*.5,-1.2+c(17)*.4],mao:()=>casquinha(0,-16,1.35,q),semSombra:1})}
 if(!ha('noite')){const D=dur('tomada','noite'),u=clamp(de('tomada')/(D*.42));if(u<1)return V(mix(-60,-205,suave(u)),0,{dir:1,anda:1,expr:'feliz',bracos:[1.4,.4,.35,-.35],mao:plugue,maoRot:1.57});const q=k('tomada',D*.58,D*.42);for(let i=0;i<8;i++){const a=i*.785+t;if(q<.5)linha([[-120+Math.cos(a)*60,-90+Math.sin(a)*60],[-120+Math.cos(a)*(96+c(40)*16),-90+Math.sin(a)*(96+c(40)*16)]],i%2?'#ffd84a':'#fff',9)}return V(-205-160*suave(q),-Math.sin(q*3.14)*250,{expr:'grita',dir:1,rot:-q*6.283,bracos:CEL,semSombra:1})}
 if(!ha('piscina')){const u=clamp(de('noite')/dur('noite','piscina')),x=mix(-365,-500,suave(u));for(let i=0;i<3;i++){const q=(t*1.3+i/3)%1;oval(x+70+q*70,-255-q*30,8+q*16,7+q*12,`rgba(230,240,255,${.7*(1-q)})`,0)}return V(x+c(48)*5,0,{expr:'susto',anda:u<1,dir:-1,bracos:[.75+c(40)*.08,-.7,2.35+c(40)*.08,3.85]})}
 if(!ha('muro')){const s=Math.sin(t*15);for(let i=0;i<10;i++){const u=(t*2.6+i*.1)%1;oval(-560+u*230+i*7,-10-Math.sin(u*3.1)*(150+i*12),10+i%3*5,9+i%3*4,'#e9b874',4)}return V(-620,30*k('piscina',.6),{expr:'bravo',bracos:[1.2+s*.5,.3+s*.5,1.0+s*.55,.35+s*.6],rot:s*.12,mao:pa,maoRot:-.5+s*.5})}
 if(!ha('enche')){const e=suave(k('muro',.6)),s=c(18);for(let i=0;i<4;i++){const u=(t*2.2+i/4)%1;no(-760+i*14-u*50,-560*e-150+u*150,1,u*4,()=>rr(-24,-12,48,24,4,'#d9a56a',5))}return V(-828,-560*e-Math.abs(s)*20,{expr:'grita',semSombra:1,bracos:[1.9+s*.5,1.1,1.1-s*.5,.5],rot:s*.07})}
 if(!ha('solta')){const D=dur('enche','solta'),u=clamp(de('enche')/.45);if(u<1)return V(mix(-828,-790,u)+150*u,mix(-560,0,u*u)-Math.sin(u*3.1)*90,{expr:'grita',rot:-u*6.283,semSombra:1,bracos:CEL});po(-640,0,k('enche',.5,.45));for(let i=0;i<16;i++){const q=(t*2.3+i/16)%1;gota(-560+q*170,-150-Math.sin(q*2.6)*60+q*q*170,8)}return V(-650,0,{expr:'feliz',bracos:[.9,.1+c(10)*.1,.3+c(10)*.15,-.2],rot:.06+c(10)*.05,mao:()=>balde(0,40,1,0),maoRot:1.25})}
 if(!ha('congela')){const w=Math.sin(t*3.2);return V(-560+w*150,-ab(9)*26,{expr:'feliz',anda:1,dir:Math.cos(t*3.2)>0?1:-1,bracos:[-2.0+c(18)*.5,-1.6+c(18)*.4,-1.1-c(18)*.5,-1.5-c(18)*.4],mao:()=>poli([[0,0],[-34,-40],[-26,-110],[0,-140],[26,-110],[34,-40]],'#4fa35a',6)})}
 if(!ha('dia')){const w=Math.sin(t*2.6),d=Math.cos(t*2.6)>0?1:-1,gi=ha('real')&&k('real',1.1)<1;for(let i=0;i<5;i++)oval(-560+w*165-d*(30+i*24),2,10-i,5,'rgba(255,255,255,.9)',0);return V(-560+w*165,gi?-Math.sin(k('real',1.1)*3.14)*230:4,{expr:'grita',dir:d,rot:gi?k('real',1.1)*12.566:-.16*d*d+c(5)*.12,semSombra:1,bracos:[2.7+c(5)*.3,3.1,.35-c(5)*.3,-.05]})}
 if(!ha('cupula')){const u=clamp(de('dia')/dur('dia','cupula')),x=mix(-560,430,u*u*(3-2*u)),h=ab(9)*44;for(let i=0;i<8;i++){const q=(t*2+i/8)%1;gota(x-60-q*150+i*10,-330+q*330,7)}for(let i=0;i<5;i++){const q=(t*2.6+i/5)%1;oval(x-90-q*160,-6-q*46,12+q*24,10+q*20,`rgba(245,214,150,${.8*(1-q)})`,0)}V(x,-h,{expr:'susto',anda:1,rot:.13,bracos:[-1.9,-1.45,-1.24,-1.69],semSombra:1});no(x+24,-h-372,1,.06+c(13)*.06,()=>bloco(1.25-.35*u));return}
 if(!ha('poco')){const pw=ha('parede');if(pw){const q=(t*2.3)%1;po(YK-262,-120,q,6,60,'196,138,84');return V(YK-350-(q<.3?0:26*Math.sin(q*3.1)),0,{expr:'bravo',dir:1,bracos:[1.7,-.4,q<.3?-.05:.9,q<.3?-.05:-.9],rot:q<.3?.12:-.08})}const e=k('cupula',.5);po(YK,-20,k('cupula',.8),18,360,'212,154,94');return V(mix(430,YK-350,e),-Math.sin(k('cupula',.6)*3.1)*260,{expr:'grita',rot:-k('cupula',.6)*6.283,bracos:CEL,semSombra:1})}
 if(!ha('dura')){const q=(t*1.8)%1,pl=ha('palha');const N=pl?9:1;for(let i=0;i<N;i++){const u=(q+i/N)%1,X=mix(YK-300,YK-20,u),Y=mix(-300,40,u*u)-Math.sin(u*3.1)*110;if(pl)no(X,Y,1,u*7+i,()=>{linha([[-26,0],[26,0]],LN,14);linha([[-26,0],[26,0]],'#f2c84a',8)});else no(X,Y+40,.8,u*5,()=>bloco(.9))}return V(YK-350,0,{expr:pl?'feliz':'grita',dir:1,bracos:[mix(-2.1,.7,suave(q*2)),mix(-1.7,.3,suave(q*2)),mix(-1.0,.2,suave(q*2)),mix(-1.4,-.1,suave(q*2))],rot:mix(-.14,.16,suave(q*2))})}
 if(!ha('agua_q')){const D=dur('dura','agua_q'),u=clamp(de('dura')/(D*.4)),v=clamp((de('dura')-D*.45)/(D*.5));if(u<1)return V(mix(YK-350,YK,u),mix(0,-650,Math.sin(u*1.571))-Math.sin(u*3.1)*120,{expr:'grita',semSombra:1,rot:-u*6.283,bracos:CEL});const h=640*Math.pow(1-Math.abs(v),.75);po(YK+330,0,k('dura',.6,D*.95));return V(YK+v*330,-Math.max(0,h),{expr:'grita',semSombra:1,rot:.5*Math.min(1,v*6),bracos:[CEL[0]+c(16)*.3,CEL[1],CEL[2]-c(16)*.3,CEL[3]]})}
 if(!ha('qanat')){const x=-560+Math.sin(t*3)*70;if(k('agua_q',1)<1||1)for(let i=0;i<1;i++){const q=(t*.9)%1;gota(x+118,-120+q*150,10)}return V(x,-ab(8)*18,{expr:'susto',dir:1,anda:1,bracos:[-1.9+c(16)*.2,-1.0,.1+c(20)*.18,-.6+c(20)*.2],mao:()=>balde(0,-20,1,0),maoRot:3.14+c(20)*.25})}
 if(!ha('sozinha')){const[x,y]=tun(k('qanat',2.4)*.97),s=c(16);for(let i=0;i<8;i++){const u=(t*2.6+i/8)%1;oval(x+30-u*150,y-6-Math.sin(u*3.1)*46,7+i%3*3,6+i%3*2,'#d9a05e',3)}no(x-34,y+58,.46,0,()=>voce(0,0,1,t,{look:'sorveteira',expr:'bravo',semSombra:1,rot:s*.12,bracos:[mix(.4,-1.4,(1-s)/2),mix(.2,-1.1,(1-s)/2),mix(.35,-1.2,(1-s)/2),mix(.1,-.8,(1-s)/2)],mao:picareta,maoRot:mix(1.1,-.4,(1-s)/2)}));return}
 if(!ha('camelo')){const u=k('sozinha',1.2);if(u<1){const[x,y]=tun(u);no(x,y+30+c(18)*4,.46,Math.sin(t*9)*.12-.1,()=>{rr(-90,-6,180,24,12,'#ff5a8a',6);voce(0,-6,1,t,{look:'sorveteira',expr:'grita',semSombra:1,bracos:[2.8+c(12)*.3,3.1,.3-c(12)*.3,-.1]})});return}const v=clamp((de('sozinha')-1.2)/1.0);for(let i=0;i<26;i++){const q=(t*1.6+i/26)%1;if(v<1)gota(-600+(i%9-4)*q*46,-q*(560-i*9)*Math.sin(q*2.2+.4),9)}if(v<1)rr(-636,-Math.sin(v*3.14)*420,72,Math.sin(v*3.14)*420+20,30,'rgba(111,198,239,.85)',6);const h=v<1?Math.sin(v*3.14)*430:ab(7)*70;return V(-600+(v>=1?0:0),-h,{expr:'grita',semSombra:1,rot:v<1?-v*6.283:c(7)*.12,bracos:CEL})}
 if(!ha('bebe')){const q=k('camelo_chega',.55);return V(mix(-420,-120,suave(q)),-Math.sin(q*3.1)*190,{expr:'susto',dir:-1,rot:q*6.283,semSombra:q>0&&q<1,bracos:q>0?CEL:[2.4+c(12)*.3,2.9,.6,.1]})}
 if(!ha('paga')){const s=c(13);po(30,0,(t*2)%1,8,70);return V(-70+s*10,0,{expr:'bravo',dir:-1,rot:-.42+s*.06,anda:1,bracos:[.35,.05+s*.08,.2,-.02+s*.08]})}
 if(!ha('dubai')){const s=c(15);for(const[a,f]of[[-14,0],[14,.5]]){const q=(t*2.6+f)%1;linha([[-355+a,-150],[-355+a*.8,-150+q*76]],'#fffdf5',9)}balde(-355,0,1.05,1);return V(-470,0,{expr:'feliz',dir:1,bracos:[.35,-.12+s*.35,.25,-.12-s*.35],rot:.05+s*.04})}
 if(!ha('ciclo')){const a=t*13;if(de('dubai')<dur('dubai','ciclo')*.62){rr(-6,-116,120,116,16,gr(-6,0,114,0,'#c98a4a','#8a5a30'),7);rr(-12,-124,132,20,8,'#fff6e6',6);const hx=54+Math.cos(a)*34,hy=-160+Math.sin(a)*24;linha([[54,-124],[54,-150],[hx,hy]],LN,17);linha([[54,-124],[54,-150],[hx,hy]],'#c3ccd8',9);for(let i=0;i<5;i++){const q=(t*1.8+i/5)%1;oval(54+(i-2)*26*q*2,-130-q*110,9,9,['#ff9ac0','#fff0c0','#8fe0d0'][i%3],4)}return V(-76,0,{expr:'bravo',dir:1,rot:c(13)*.05,bracos:[.9,.0,-.1+Math.sin(a)*.22,-.55+Math.cos(a)*.3]})}return V(-60,-ab(7)*90,{expr:'grita',semSombra:1,rot:c(7)*.1,bracos:[CEL[0],CEL[1],-1.3,-1.5],mao:()=>casquinha(0,-16,1.6,0,['#fffaf0','#ffe0b0'])})}
 if(!ha('problema')){const w=Math.sin(t*2.8);return V(-20+w*170,-ab(10)*30,{expr:'grita',anda:1,dir:Math.cos(t*2.8)>0?1:-1,bracos:[-2.0,-1.6,-1.1,-1.5],mao:()=>casquinha(0,-14,1.2,0)})}
 if(!ha('familia')){return V(-40,-ab(5)*10,{expr:'susto',dir:-1,bracos:[2.2,2.9,.1+c(5)*.06,-.12],mao:()=>casquinha(0,-14,1.4,0,['#fffaf0','#ffe0b0'])})}
 const u=k('familia',1.9),x=mix(-40,YK-250,suave(u)),v=clamp((de('familia')-1.9)/.6);if(u<1){for(let i=0;i<6;i++){const q=(t*2.8+i/6)%1;oval(x-90-q*200,-8-q*56,14+q*30,12+q*26,`rgba(245,214,150,${.85*(1-q)})`,0)}return V(x,-ab(11)*52,{expr:'grita',anda:1,rot:.2,semSombra:1,bracos:[-2.4+c(18)*.4,-1.6,-1.0,-1.45],mao:()=>casquinha(0,-14,1.3,.3)})}
 V(mix(YK-250,YK,v),mix(0,-655,Math.sin(v*1.571))-Math.sin(v*3.1)*100+(v>=1?c(9)*5:0),{expr:v<1?'grita':'susto',semSombra:1,rot:v<1?-v*6.283:c(6)*.1,bracos:[CEL[0]+c(8)*.25,CEL[1],-1.45+c(8)*.1,-1.55],mao:()=>casquinha(0,-14,1.4,.4)})}
function bichos(t){
 if(ha('camelo')&&!ha('familia')){const q=k('camelo_chega',.6),x=mix(-1250,-300,suave(clamp(de('camelo')/Math.max(.5,dur('camelo','camelo_chega'))))),ab=entre('bebe','paga')?suave(k('bebe',.35)):0,pr=ha('problema'),s=ha('ciclo')?-300:x;
  camelo(s,-(q>0&&q<1?0:x<-310?Math.abs(Math.sin(t*12))*30:0),.95,t,{dir:pr?1:-1,anda:x<-310,abaixa:ab,mastiga:pr,expr:pr?'malandra':''});
  if(pr)for(let i=0;i<4;i++){const u=(t*.9+i/4)%1;no(-170+Math.sin(i*2+t)*50,-420-u*160,.9*(1-u*.4),Math.sin(t*3+i)*.2,()=>forma(p=>{p.moveTo(0,18);p.bezierCurveTo(-44,-14,-20,-46,0,-22);p.bezierCurveTo(20,-46,44,-14,0,18)},'#ff5a8a',5))}}
 if(ha('familia')){const u=k('familia',1.9),f=ha('final');for(let i=4;i>=0;i--){const alvo=YK+[-420,-250,300,470,-590][i],x=mix(-420-i*230,alvo,suave(clamp(de('familia')/(2.2+i*.16)))),an=Math.abs(x-alvo)>4;camelo(x,-(an?Math.abs(Math.sin(t*12+i))*42:Math.abs(Math.sin(t*4+i))*12),[.95,.8,.9,.72,.6][i],t+i*.4,{dir:x<YK?1:-1,anda:an,mastiga:!an,expr:'malandra'});if(an)po(x-120,0,(t*2.2+i*.2)%1,7,90)}}
 heroi(t)}
function follow(cam,t){let a=null;const F=(x,y,z)=>{a=[x,y,z]};
 if(!ha('derrete')&&barX()<BAR-2)F(barX()-60,-290,1.12);
 else if(entre('muro','enche'))F(-740,-560*suave(k('muro',.6))*.62-210,1.0);
 else if(entre('dia','cupula')){const u=clamp(de('dia')/dur('dia','cupula'));F(mix(-560,430,u*u*(3-2*u))+60,-300,1.12)}
 else if(entre('dura','agua_q'))F(YK+60,-420,.92);
 else if(entre('qanat','sozinha')){const[x,y]=tun(k('qanat',2.4));F(x+20,y-110,1.35)}
 else if(entre('sozinha','camelo')){const u=k('sozinha',1.2);if(u<1){const[x,y]=tun(u);F(x+30,y-120,1.3)}else F(-600,-330,.95)}
 else if(ha('familia')){const u=k('familia',1.9);F(mix(-120,YK,suave(clamp(de('familia')/2.4))),mix(-260,-430,suave(k('familia',.8,1.8))),mix(1.05,.86,suave(k('familia',.8,1.8))))}
 return a?{...cam,x:a[0],y:a[1],z:a[2]}:cam}
// ---------- tela
function sobreTela(t){if(!ha('derrete')){if(ha('titulo1'))txt('SORVETERIA NO',W/2,270,112,BR,{e:.5+.5*salta(k('titulo1',.28)),max:960});if(ha('titulo2'))txt('DESERTO',W/2,400,150,AM,{e:.5+.5*salta(k('titulo2',.28)),max:960})}
 const rot=[['derrete','tomada','DERRETEU!',VM],['tomada','noite','CADÊ A TOMADA?',VM],['piscina','muro','CAVA!',AM],['muro','enche','MURO DE SOMBRA',AM],['congela','real','GELO DE MADRUGADA',AM],['dia','cupula','CORRE COM O GELO!',VM],['cupula','agua_q','YAKHCHAL',AM],['qanat','camelo','QANAT: ÁGUA SEM BOMBA',AM],['agua_q','qanat','ACABOU A ÁGUA',VM],['bebe','paga','BEBEU TUDO!',VM],['paga','dubai','PAGA EM LEITE',AM],['ciclo','problema','CICLO FECHADO!',AM],['familia','final','DEBANDADA!',VM]];
 for(const[a,b,s,c]of rot)if(entre(a,b))txt(s,W/2,200,s.length>14?78:104,c,{e:.5+.5*salta(k(a,.28)),max:960,rot:-.03});
 if(entre('real','dia')){placa('É REAL!',W/2,210,64,'#19a463',BR,{rot:-.04,e:salta(k('real',.3))});txt('NO IRÃ, HÁ MAIS DE 2 MIL ANOS',W/2,315,52,BR,{e:salta(k('real',.3,.1)),max:960})}
 if(entre('parede','agua_q'))placa('PAREDE DE 2 M',W/2,330,50,BR,LN,{e:salta(k('parede',.3))});
 if(entre('palha','agua_q'))placa('GELO + PALHA',W/2,430,50,'#f2c84a',LN,{e:salta(k('palha',.3))});
 if(entre('dura','agua_q'))placa('ATÉ O FIM DO VERÃO',W/2,530,50,'#9be0ff',LN,{e:salta(k('dura',.3))});
 if(entre('dubai','ciclo')){placa('É REAL!',W/2,330,60,'#19a463',BR,{rot:-.04,e:salta(k('dubai',.3))});txt('SORVETE DE LEITE DE CAMELA',W/2,430,50,BR,{e:salta(k('dubai',.3,.1)),max:960})}
 if(ha('ciclo')&&!ha('problema')){const it=[['c1','ÁGUA'],['c2','GELO'],['c3','SORVETE'],['c4','LEITE']];it.forEach(([n,s],i)=>{if(ha(n))placa(s,[150,360,610,885][i],330,44,[ '#4fb7ee','#9be0ff','#ffd84a','#fffaf0'][i],LN,{e:salta(k(n,.3))})})}
 if(ha('final')){txt('QUAL SABOR',W/2,220,118,BR,{e:.5+.5*salta(k('final',.28)),max:940});txt('VOCÊ SERVIA?',W/2,350,118,AM,{e:.5+.5*salta(k('final',.28,.15)),max:960})}}
function capa(){txt('SORVETERIA NO',W/2,190,118,BR,{max:980});txt('DESERTO?',W/2,330,150,AM,{max:1000})}
