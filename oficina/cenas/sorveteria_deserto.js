// E se você abrisse uma sorveteria no meio do deserto? Chão y=0, areia embaixo. Barraca x=150, piscina de gelo x -760..-360 (muro em -840),
// yakhchal (cúpula de barro) em x=720 com poço até y=460, qanat: túnel da montanha (x -1900) até a piscina, com poços de visita.
const PX0=-760,PX1=-360,PF=46,YK=720,POCO=460,BAR=150;
const TUNEL=curva([-1880,330],[-1500,250],[-1100,150],[-770,34],40),POCOS=[-1580,-1340,-1100];
function casquinha(x,y,e,der=0,cores=['#ff9ac0','#fff0c0']){no(x,y,e,0,()=>{poli([[-22,0],[22,0],[0,58]],'#e0a25a',5);for(let i=0;i<3;i++)linha([[-16+i*12,4],[-4+i*8,40]],'rgba(120,60,20,.4)',3);const sq=1-der*.55;no(0,-4,[1+der*.25,sq],0,()=>{oval(-10,-12,19,18,cores[0],5);oval(12,-12,19,18,cores[1],5);oval(0,-32,18,17,cores[0],5)});if(der>0)for(let i=0;i<3;i++){const q=((TT*.9+i*.33)%1)*der;gota(-18+i*18,12+q*90,6+der*3)}})}
function balde(x,y,e,cheio){no(x,y,e,0,()=>{poli([[-40,-70],[40,-70],[30,0],[-30,0]],gr(-40,0,40,0,'#c9d2de','#8d9aac'),6);if(cheio)oval(0,-66,36,9,'#fffaf0',4);forma(q=>q.arc(0,-70,44,3.4,6.0),null,6)})}
function barraca(t,e){no(BAR,0,e,0,()=>{for(const x of[-150,150])rr(x-10,-380,20,380,6,'#8a5a30',5);rr(-170,-150,340,150,14,gr(0,-150,0,0,'#f6e2c0','#d9b88a'),7);rr(-186,-168,372,30,10,'#fff6e6',7);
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
function piscina(t){const lvl=nivel(),ice=gelo();
 forma(q=>q.rect(PX0,0,PX1-PX0,PF+12),'#a8744a',6);
 if(lvl>0.01){const y=PF-lvl*(PF-6);if(ice<.98)agua(PX0+6,PX1-6,y,PF+6,t,['#7fd6f5','#2f8fc6']);if(ice>0){g.save();g.globalAlpha*=ice;rr(PX0+6,y-2,PX1-PX0-12,PF+8-y,6,gr(0,y,0,PF,'#f2fcff','#a9e2f7'),5);for(const a of[-680,-560,-450])linha([[a,y+4],[a+30,PF-4],[a+60,y+10]],'rgba(255,255,255,.9)',4);g.restore()}}
 // muro alto
 {const e=suave(k('muro',.6));if(e>0){const h=560*e;rr(-860,-h,64,h+8,6,gr(-860,0,-796,0,'#d9a56a','#b07a48'),7);for(let j=0;j<h/40-1;j++)linha([[-856,-j*40-30],[-800,-j*40-30]],'rgba(90,50,20,.35)',4);
  if(!ha('ciclo')&&!ha('camelo'))g.save(),g.globalAlpha=.18*e,poli([[-796,-h],[PX1+40,0],[-796,0]],'#2b1a22',0),g.restore()}}
 if(ha('solta')&&!ha('dia')){const n=k('solta',.6);for(let i=0;i<5;i++){const x=PX0+50+i*85,u=(TT*.6+i*.2)%1;linha(Array.from({length:12},(_,j)=>[x+Math.sin(j*.9+TT*4+i)*12,-20-u*120-j*36]),`rgba(255,150,90,${.8*n*(1-u)})`,7);no(x,-470-u*120,1,-Math.PI/2,()=>poli([[18,0],[-8,-16],[-8,16]],`rgba(255,150,90,${n*(1-u)})`,0))}}}
function nivel(){let l=ha('piscina')?suave(k('piscina',.8)):0;if(ha('bebe')&&!ha('paga'))l*=1-suave(k('bebe',1.4));return l}
function gelo(){if(entre('congela','dia'))return k('congela',1.4);if(entre('dia','cupula'))return 1-k('poca',.9);if(entre('cupula','camelo'))return 1;if(ha('ciclo'))return 1;return 0}
// yakhchal: cúpula em cone, poço de gelo com palha
function yakhchal(t){const e=salta(k('cupula',.5));if(e<=0)return;
 // poço em corte
 const p=suave(k('poco',.6));if(p>0){const y=POCO*p;forma(q=>{q.rect(YK-190,0,380,y)},'#3a2430',0);rr(YK-210,-4,20,y+24,4,'#c48a54',5);rr(YK+190,-4,20,y+24,4,'#c48a54',5);rr(YK-210,y,420,24,6,'#c48a54',5);
  const n=Math.min(10,Math.ceil(clamp(de('poco')/2.4)*10));for(let i=0;i<n;i++){const L=Math.floor(i/2),x=YK-90+(i%2)*180,yy=y-30-L*70;if(yy<20)break;rr(x-84,yy-26,168,52,10,gr(0,yy-26,0,yy+26,'#f2fcff','#a9e2f7'),5);if(ha('palha'))for(let s=0;s<6;s++)linha([[x-80+s*28,yy+30],[x-62+s*28,yy+38]],'#f2c84a',6)}}
 no(YK,0,e,0,()=>{const pts=[];for(let i=0;i<=20;i++){const u=i/20,x=mix(-280,280,u),h=640*Math.pow(1-Math.abs(u*2-1),.75);pts.push([x,-h])}forma(q=>{pts.forEach((p2,i)=>i?q.lineTo(...p2):q.moveTo(...p2));q.closePath()},gradR(-80,-380,520,'#f0c48a','#d49a5e','#a9703e'),8);
  for(let j=1;j<9;j++){const y=-j*68,w=280*Math.pow(1-j*68/660,1/.75);linha([[-w,y],[w,y]],'rgba(110,60,30,.35)',5)}
  forma(q=>{q.moveTo(-50,0);q.lineTo(-50,-90);q.bezierCurveTo(-50,-150,50,-150,50,-90);q.lineTo(50,0);q.closePath()},'#3a2430',6);
  oval(0,-650,24,16,'#c48a54',5);if(ha('dura'))for(let i=0;i<3;i++){const u=(t*.5+i/3)%1;oval(-120+i*120+Math.sin(t+i)*10,-200-u*60,10,10,'rgba(200,240,255,.7)',0)}})}
function qanat(t){const kq=k('qanat',2.4);if(kq<=0)return;const p=parcial(TUNEL,kq);linha(p,LN,78);linha(p,'#3a2430',62);
 for(const x of POCOS){const q=em(TUNEL,0);const tx=x,ty=TUNEL.reduce((a,b)=>Math.abs(b[0]-x)<Math.abs(a[0]-x)?b:a)[1];const ok=p.at(-1)[0]>=x-20;if(!ok)continue;rr(tx-16,-6,32,ty,6,'#3a2430',5);forma(c=>{c.moveTo(tx-90,2);c.quadraticCurveTo(tx-50,-70,tx-22,-60);c.lineTo(tx-22,2);c.closePath()},'#c48a54',5);forma(c=>{c.moveTo(tx+90,2);c.quadraticCurveTo(tx+50,-70,tx+22,-60);c.lineTo(tx+22,2);c.closePath()},'#c48a54',5)}
 if(ha('sozinha')){const w=k('sozinha',1.2);linha(parcial(TUNEL,w),'#4fb7ee',26);fluxo(TUNEL,t,10,.35,(x,y)=>oval(x,y,8,6,'#e8f8ff',0),w)}}
function desenharMundo(cam,t){
 const noi=entre('noite','dia')?k('noite',.8)*(1-k('dia',.7)):0,qte=1;
 ceu('quente','noite',noi,cam,t);
 entrar(cam);
 if(noi<.5){const s=1+qte*.5;no(cam.x*.85+300,-900,s,t*.15,()=>{for(let i=0;i<12;i++)no(0,0,1,i*.5236,()=>poli([[104,-14],[150+Math.sin(t*5+i)*10,0],[104,14]],'#ffd84a',5));oval(0,0,88,88,gradR(-20,-20,110,'#fff3a0','#ffc22e'),7)})}else no(cam.x*.85-200,-880,1,0,()=>{oval(0,0,80,80,gradR(-20,-20,110,'#fffbe0','#f0dfa0'),7);oval(-22,-10,15,13,'#dcc98a',0)});
 if(qte>.3&&!ha('noite'))for(let i=0;i<6;i++){const y=-60-i*90;linha(Array.from({length:30},(_,j)=>[cam.x-700+j*50,y+Math.sin(j*.7+t*5+i)*8]),'rgba(255,240,200,.25)',5)}
 dunas(cam,t);montanha();for(const[x,e]of[[-1250,1.1],[420,.8],[1150,1.2],[-120,.7]])cacto(x,e,t);
 areia(t);qanat(t);piscina(t);yakhchal(t);barraca(t,salta(k('barraca',.5)));
 bichos(t);
 if(entre('ciclo','problema'))ciclo(t);
}
const SETAS=[['c1',[[-1800,290],[-1300,200],[-800,40]],'#4fb7ee'],['c2',curva([-560,-40],[-420,-700],[420,-800],[600,-420],20),'#9be0ff'],['c3',curva([560,-120],[480,-260],[360,-300],[300,-200],12),'#ffd84a'],['c4',curva([-160,-380],[-80,-520],[40,-520],[60,-320],12),'#fffaf0']];
function ciclo(t){for(const[n,ps,c]of SETAS){const kk=k(n,.8);if(kk>0)seta(ps,kk,c,40)}}
function trilha(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}const p=suave(de(u[0])/.7);return{x:mix(an[1],u[1],p),dir:u[2]||1,anda:p<1&&an[1]!==u[1]}}
function pose(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}return{pose:u[1],expr:u[2],de:an[1],kp:de(u[0])/.22,...(u[3]||{})}}
function bichos(t){
 // camela
 if(ha('camelo')){const T=trilha([['camelo',-120,-1],['camelo_chega',-300,-1],['paga',380,-1],['ciclo',-380,1],['problema',400,-1]]);const ab=entre('bebe','paga')?(1-k('cheia',.5))*k('bebe',.5):0;
  camelo(T.x,0,.95,t,{dir:T.dir,anda:T.anda,abaixa:ab,mastiga:ha('cliente'),expr:ha('problema')?'malandra':'',mao:ha('cliente')?()=>casquinha(0,-10,1.1,0,['#8fe0d0','#fff0c0']):null});
  if(ha('paga')&&!ha('ciclo'))balde(T.x-150,0,1,ha('balde'))}
 const T=trilha([['ini',-40,1],['noite',-560,1],['cupula',500,1],['agua_q',-1340,1],['camelo',-60,-1],['leite_q',-20,1],['ciclo',-20,1]]);
 const P=pose([['ini','festa','feliz'],['derrete','segura','susto',{mao:()=>casquinha(0,-16,1,k('derrete',1.5))}],['tomada','cruza','bravo'],['noite','pensa','feliz'],['piscina','aponta','feliz',{dir:-1}],['congela','festa','grita'],['dia','sustos','susto'],['cupula','aponta','feliz'],['dura','festa','feliz'],['agua_q','pensa','tonto'],['qanat','aponta','feliz',{dir:-1}],['sozinha','festa','grita'],['camelo','sustos','susto',{dir:-1}],['bebe','cintura','bravo',{dir:-1}],['leite_q','pensa','tonto'],['paga','festa','grita',{dir:1}],['dubai','segura','feliz',{mao:()=>casquinha(0,-16,1)}],['ciclo','festa','feliz'],['problema','cintura','tonto',{dir:1}],['cliente','cruza','bravo',{dir:1}],['final','festa','feliz']]);
 voce(T.x,0,1,t,{dir:T.dir,anda:T.anda,...P,dir:P.dir||T.dir})}
// ---------- tela
function sobreTela(t){if(!ha('derrete')){if(ha('titulo1'))txt('SORVETERIA NO',W/2,270,112,BR,{e:.5+.5*salta(k('titulo1',.28)),max:960});if(ha('titulo2'))txt('DESERTO',W/2,400,150,AM,{e:.5+.5*salta(k('titulo2',.28)),max:960})}
 const rot=[['derrete','tomada','DERRETEU!',VM],['tomada','noite','SEM TOMADA',VM],['congela','real','GELO DE MADRUGADA',AM],['dia','cupula','VIROU POÇA',VM],['cupula','agua_q','YAKHCHAL',AM],['qanat','camelo','QANAT: ÁGUA SEM BOMBA',AM],['bebe','leite_q','BEBEU TUDO!',VM],['paga','dubai','PAGA EM LEITE',AM],['ciclo','problema','CICLO FECHADO!',AM],['cliente','final','CLIENTE CALOTEIRA',VM]];
 for(const[a,b,s,c]of rot)if(entre(a,b))txt(s,W/2,200,s.length>14?78:104,c,{e:.5+.5*salta(k(a,.28)),max:960,rot:-.03});
 if(entre('real','dia')){placa('É REAL!',W/2,210,64,'#19a463',BR,{rot:-.04,e:salta(k('real',.3))});txt('NO IRÃ, HÁ MAIS DE 2 MIL ANOS',W/2,315,52,BR,{e:salta(k('real',.3,.1)),max:960})}
 if(entre('parede','agua_q'))placa('PAREDE DE 2 M',W/2,330,50,BR,LN,{e:salta(k('parede',.3))});
 if(entre('palha','agua_q'))placa('GELO + PALHA',W/2,430,50,'#f2c84a',LN,{e:salta(k('palha',.3))});
 if(entre('dura','agua_q'))placa('ATÉ O FIM DO VERÃO',W/2,530,50,'#9be0ff',LN,{e:salta(k('dura',.3))});
 if(entre('dubai','ciclo')){placa('É REAL!',W/2,330,60,'#19a463',BR,{rot:-.04,e:salta(k('dubai',.3))});txt('SORVETE DE LEITE DE CAMELA',W/2,430,50,BR,{e:salta(k('dubai',.3,.1)),max:960})}
 if(ha('ciclo')&&!ha('problema')){const it=[['c1','ÁGUA'],['c2','GELO'],['c3','SORVETE'],['c4','LEITE']];it.forEach(([n,s],i)=>{if(ha(n))placa(s,[150,360,610,885][i],330,44,[ '#4fb7ee','#9be0ff','#ffd84a','#fffaf0'][i],LN,{e:salta(k(n,.3))})})}
 if(ha('final')){txt('QUAL SABOR',W/2,220,118,BR,{e:.5+.5*salta(k('final',.28)),max:940});txt('VOCÊ VENDIA?',W/2,350,118,AM,{e:.5+.5*salta(k('final',.28,.15)),max:960})}}
function capa(){txt('SORVETERIA NO',W/2,190,118,BR,{max:980});txt('DESERTO?',W/2,330,150,AM,{max:1000})}
