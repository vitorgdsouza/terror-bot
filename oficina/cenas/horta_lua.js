// E se você plantasse uma horta na Lua? Chão y=0 (poeira da Lua), regolito embaixo. Domo de raio 400 em x=0 com o canteiro (x -290..290),
// reciclador de água em x 230..330. Cratera do polo sul à esquerda (fundo x=-1300, y=330, gelo na sombra), painel solar na borda (x=-880).
const DR=400,BED=-50,RX=230;
const PERFIL=[[-3600,0],[-1850,0],[-1750,-60],[-1610,110],[-1450,285],[-1300,330],[-1150,288],[-1010,110],[-900,-170],[-800,-120],[-620,0],[3600,0]];
const supY=x=>{for(let i=1;i<PERFIL.length;i++)if(x<=PERFIL[i][0]){const[a,b]=PERFIL[i-1],[c,d]=PERFIL[i];return mix(b,d,(x-a)/(c-a))}return 0};
const CANO=[[-1300,300],[-1130,250],[-1000,90],[-905,-120],[-800,-100],[-640,-8],[-390,-8],[-300,-30]];
const CABO=[[-880,-240],[-760,-80],[-600,-6],[-405,-6]];
const _rL=rnd(21),ESTR=Array.from({length:140},()=>[_rL(),_rL(),_rL()]),BURAC=Array.from({length:26},()=>[-3200+_rL()*6400,_rL()]),PEDL=Array.from({length:160},()=>[-3300+_rL()*6600,40+_rL()*1500,6+_rL()*20,_rL()]);
function ceuLua(cam,t){g.fillStyle=gr(0,0,0,H,'#04040e','#141634');g.fillRect(0,0,W,H);
 for(const[a,b,c]of ESTR){const x=((a*W*1.6-cam.x*.06)%(W*1.6)+W*1.6)%(W*1.6)-W*.3,y=b*H*.8;g.globalAlpha=.4+.5*Math.abs(Math.sin(t*1.5+c*20));oval(x,y,1.5+c*2.5,1.5+c*2.5,'#fff',0)}g.globalAlpha=1;
 // a Terra, longe
 no(W*.84-cam.x*.03,600,.8,0,()=>{oval(0,0,92,92,gradR(-30,-30,120,'#8fd4ff','#2f7fd0','#1d4f9a'),6);for(const[a,b,r]of[[-30,-20,30],[22,26,24],[40,-36,16]])oval(a,b,r,r*.7,'#5fbf5a',0);oval(-8,40,46,10,'rgba(255,255,255,.7)',0);oval(10,-58,38,9,'rgba(255,255,255,.7)',0)})}
function sol(cam,t,al){if(al<=0)return;no(W*.14-cam.x*.03,mix(470,560,1-al),1,t*.1,()=>{g.globalAlpha*=al;for(let i=0;i<12;i++)no(0,0,1,i*.5236,()=>poli([[70,-10],[104,0],[70,10]],'#ffe58a',4));oval(0,0,62,62,gradR(-14,-14,80,'#fffbe0','#ffd84a'),6)})}
function chao(t){g.beginPath();g.moveTo(-3600,3600);for(const[x,y]of PERFIL)g.lineTo(x,y);g.lineTo(3600,3600);g.closePath();g.fillStyle=gr(0,-200,0,1600,'#b9b6c0','#8d8a96','#5f5c6a');g.fill();
 g.save();g.clip();for(const[x,y,r,q]of PEDL)oval(x,y,r*1.3,r*.8,q<.5?'#a19eab':'#6f6c7a',3,q*3,'rgba(30,25,40,.45)');
 for(const y of[420,900])linha(Array.from({length:150},(_,i)=>[-3600+i*50,y+Math.sin(i*.7+y)*16]),'rgba(40,35,50,.35)',6);g.restore();
 linha(PERFIL,LN,8);linha(PERFIL.map(([x,y])=>[x,y+7]),'#d6d3dc',6);
 for(const[x,q]of BURAC)if(x>-1900&&x<-560)continue;else no(x,2,.5+q,0,()=>{oval(0,0,70,13,'#9693a0',5);oval(0,-2,52,8,'#7a7786',0)});
 // sombra eterna dentro da cratera
 g.save();g.beginPath();g.moveTo(-1750,-60);for(const[x,y]of PERFIL.slice(3,8))g.lineTo(x,y);g.lineTo(-1010,110);g.closePath();g.fillStyle='rgba(6,8,26,.62)';g.fill();g.restore();
 // gelo no fundo
 const bri=ha('gelo')?1:.45;for(const[x,y,r]of[[-1440,300,46],[-1370,318,40],[-1300,322,52],[-1230,312,42],[-1170,296,34]])oval(x,y,r,r*.42,`rgba(200,235,255,${bri})`,4,0,'#5f8fb8');
 if(ha('gelo')&&!ha('cano'))for(let i=0;i<4;i++)estrela(-1420+i*80,270+(i%2)*30,16,t+i)}
function domo(t){const e=salta(k('domo',.6));if(e<=0)return;no(0,0,e,0,()=>{forma(q=>q.arc(0,0,DR,Math.PI,2*Math.PI),'rgba(170,220,255,.18)',9);for(const a of[.3,.68])forma(q=>q.ellipse(0,0,DR*a,DR,0,Math.PI,2*Math.PI),null,4,'rgba(210,240,255,.45)');linha([[-DR*.94,-140],[DR*.94,-140]],'rgba(210,240,255,.45)',4);forma(q=>q.arc(0,0,DR-40,3.5,4.2),null,10,'rgba(255,255,255,.5)');rr(-DR-14,-14,2*DR+28,22,8,'#7d8797',6)});
 if(ha('ar')&&!ha('agua_q'))bolhas(-150,-30,t,5,260,10),bolhas(150,-40,t+1,5,260,10)}
function planta(x,y,s,t,mur=0,i=0){if(s<=0.01)return;const v=mc('#4fc04a','#a08a4a',mur),v2=mc('#2f8a35','#6d5a2c',mur);no(x,y,s,Math.sin(t*1.6+i)*.05+mur*.5*(i%2?1:-1),()=>{linha([[0,0],[0,-50]],LN,13);linha([[0,0],[0,-50]],v2,6);
  for(const[a,b,r,rot]of[[-22,-44,24,-.6],[22,-48,24,.6],[0,-70,22,0]])no(a,b,1,rot+mur*.8*(a<0?-1:1),()=>forma(q=>{q.moveTo(0,r*.9);q.bezierCurveTo(-r*1.1,r*.2,-r*.8,-r,0,-r);q.bezierCurveTo(r*.8,-r,r*1.1,r*.2,0,r*.9)},gr(0,-r,0,r,v,v2),5))})}
function canteiro(t){const ok=ha('semente');if(!ok)return;rr(-290,BED,580,52,12,gr(0,BED,0,0,'#a9a5b2','#7f7b8a'),6);for(let i=0;i<9;i++)oval(-250+i*62,BED+20,10,5,'rgba(60,55,70,.35)',0);
 // crescimento e murcha
 let s=0;if(ha('broto'))s=.35*suave(k('broto',.6));if(ha('seca'))s=.35;if(ha('ar'))s=mix(.35,.75,suave(k('ar',1.2)));if(ha('cano'))s=mix(.75,1,suave(k('cano',1.5)));
 let mur=0;if(entre('seca','ar'))mur=suave(k('seca',.8));if(ha('ar'))mur=mix(mur,0,1);if(entre('murcha','led'))mur=suave(k('murcha',.8));
 let asp=1;if(ha('aspira'))asp=1-suave(k('aspira',1.4));if(ha('regador'))asp=suave(k('regador',1.2));if(ha('ciclo'))asp=1;
 if(ha('seca')&&!ha('ar'))for(let i=0;i<4;i++){const u=(t*.7+i/4)%1;oval(-200+i*130,BED-60-u*160,10+u*14,10+u*14,`rgba(230,230,240,${.55*(1-u)})`,0)}
 for(let i=0;i<7;i++){const x=-240+i*80;if(ha('aspira')&&!ha('regador')){const q=clamp(k('aspira',1.4)*1.6-(i/7)*.6);planta(mix(x,380,suave(q)),mix(BED,-60,q),s*(1-q),t,mur,i)}else planta(x,BED,s*asp,t,mur,i)}
 if(ha('semente')&&!ha('broto'))for(let i=0;i<7;i++){const q=salta(k('semente',.4,i*.06));oval(-240+i*80,BED-6-20*(1-q),7,5,'#a0763e',3)}}
function reciclador(t){const e=salta(k('xixi',.5));if(e<=0)return;no(RX+50,0,e,0,()=>{rr(-55,-170,110,170,14,gr(-55,0,55,0,'#eef1f7','#b7c1d0'),6);rr(-38,-150,76,52,8,'#1f2a3a',4);txt('ÁGUA',0,-124,26,'#7fd6f5');
  for(let i=0;i<3;i++)oval(-30+i*30,-70,10,10,['#ffd335','#ffd335','#7fd6f5'][i],4);linha([[-55,-40],[-120,-40],[-150,-60]],LN,18);linha([[-55,-40],[-120,-40],[-150,-60]],'#7fd6f5',9)});
 if(ha('xixi'))fluxo([[RX-5,-40],[RX-70,-40],[RX-100,-60]],t,4,.7,(x,y)=>gota(x,y-10,6),1)}
function painel(t){const e=salta(k('painel',.5));if(e<=0)return;const L=k('painel',1,.2);linha(parcial(CABO,L),LN,14);linha(parcial(CABO,L),'#ffd335',6);
 no(-880,-170,e,0,()=>{rr(-8,-90,16,92,4,'#7d8797',5);no(0,-100,1,-.35,()=>{rr(-110,-36,220,72,8,'#2a4fa8',6);for(let i=1;i<5;i++)linha([[-110+i*44,-36],[-110+i*44,36]],'#8fb8ff',3);linha([[-110,0],[110,0]],'#8fb8ff',3)})});
 if(ha('painel'))for(let i=0;i<5;i++){const u=(t*.8+i/5)%1;linha([[-1600+u*600,-700+u*480],[-1560+u*600,-670+u*480]],'rgba(255,230,140,.8)',6)}}
function cano2(t){const kq=k('cano',1.2);if(kq<=0)return;cano(CANO,kq,26,'#c9d2de','#ffffff');if(kq>=1)fluxo(CANO,t,9,.28,(x,y)=>oval(x,y,7,5,'#7fd6f5',0))}
function poca(t){if(!ha('rega'))return;const y=-Math.min(90,de('rega')*28);g.save();g.beginPath();g.arc(0,0,DR-6,Math.PI,2*Math.PI);g.closePath();g.clip();agua(-DR,DR,y,0,t,['#7fd6f5','#2f8fc6']);g.restore()}
const SETAS=[['c1',curva([-1290,250],[-1150,-420],[-520,-430],[-310,-140],20),'#7fd6f5'],['c2',curva([-280,-80],[-260,-260],[-40,-300],[0,-150],16),'#4fc04a'],['c3',curva([60,-160],[100,-420],[-150,-470],[-250,-330],16),'#ffd335'],['c4',curva([-130,-240],[40,-560],[300,-430],[290,-200],16),'#ffe58a']];
function ciclo(t){for(const[n,ps,c]of SETAS){const kk=k(n,.8);if(kk>0)seta(ps,kk,c,36)}}
function trilha(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}const p=suave(de(u[0])/.7);return{x:mix(an[1],u[1],p),dir:u[2]||1,anda:p<1&&an[1]!==u[1]}}
function pose(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}return{pose:u[1],expr:u[2],de:an[1],kp:de(u[0])/.22,...(u[3]||{})}}
function bichos(t){
 if(ha('robo')){const T=trilha([['robo',900,-1],['robo_chega',170,-1],['ciclo',230,-1]]);
  robo(T.x,0,.8,t,{dir:T.dir,anda:T.anda,expr:ha('emprego')&&!ha('problema')?'feliz':ha('problema')?'feliz':'bravo',aspira:entre('aspira','emprego')?1:(entre('robo_chega','emprego')?0:null),regador:ha('emprego'),rega:entre('regador','ciclo')||ha('problema'),coracao:ha('problema')})}
 const T=trilha([['ini',-370,1],['agua_q',-470,-1],['cratera',-640,-1],['led',-380,1],['xixi',-120,1],['robo',-330,1],['ciclo',-170,1]]);
 const P=pose([['ini','festa','feliz'],['semente','aponta','feliz'],['po','pensa','tonto'],['real','festa','grita'],['seca','sustos','susto'],['domo','aponta','feliz'],['ar','festa','feliz'],['agua_q','pensa','tonto',{dir:-1}],['cratera','aponta','feliz',{dir:-1}],['cano','festa','grita'],['noite','sustos','susto'],['murcha','pensa','tonto'],['painel','aponta','feliz',{dir:-1}],['led','festa','feliz'],['xixi','cruza','nojo'],['real3','festa','grita'],['robo','sustos','susto'],['aspira','cintura','bravo'],['emprego','aponta','feliz'],['ciclo','festa','feliz'],['problema','cintura','tonto'],['final','festa','feliz']]);
 voce(T.x,0,.85,t,{dir:T.dir,anda:T.anda,...P,dir:P.dir||T.dir})}
function desenharMundo(cam,t){
 const noi=entre('noite','led')?suave(k('noite',.8)):ha('led')&&!ha('xixi')?1-suave(k('led',.8))*.6:0;
 ceuLua(cam,t);sol(cam,t,1-noi);
 entrar(cam);
 chao(t);cano2(t);painel(t);
 if(ha('domo'))g.save(),g.beginPath(),g.arc(0,0,DR*salta(k('domo',.6)),Math.PI,2*Math.PI),g.closePath(),g.fillStyle='rgba(150,210,255,.12)',g.fill(),g.restore();
 canteiro(t);reciclador(t);poca(t);domo(t);
 bichos(t);
 if(noi>0){g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle=`rgba(4,6,24,${.6*noi})`;g.fillRect(0,0,W,H);g.restore();entrar(cam)}
 if(ha('led')){const a=suave(k('led',.6))*(.6+.1*Math.sin(t*3));g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;g.beginPath();g.arc(0,0,DR,Math.PI,2*Math.PI);g.closePath();g.fillStyle=gradR(0,-250,420,'rgba(255,120,220,.55)','rgba(140,90,255,.15)');g.fill();g.restore();for(const x of[-200,0,200])oval(x,-330,26,10,'#ffb0f0',4)}
 if(entre('ciclo','problema'))ciclo(t);
}
// ---------- tela
function sobreTela(t){if(!ha('po')){if(ha('titulo1'))txt('HORTA NA',W/2,270,120,BR,{e:.5+.5*salta(k('titulo1',.28)),max:960});if(ha('titulo2'))txt('LUA',W/2,410,180,AM,{e:.5+.5*salta(k('titulo2',.28)),max:960})}
 const rot=[['po','real','PÓ DE ROCHA',VM],['seca','domo','SECOU NA HORA!',VM],['domo','agua_q','ESTUFA COM AR',AM],['agua_q','cratera','E A ÁGUA?',VM],['cratera','gelo','CRATERA NO POLO SUL',AM],['cano','noite','ÁGUA ENCANADA',AM],['noite','painel','NOITE DE 2 SEMANAS',VM],['painel','xixi','SOL + LED',AM],['xixi','real3','E O XIXI?',VM],['robo','aspira','ROBÔ RABUGENTO',VM],['aspira','emprego','ASPIROU TUDO!',VM],['emprego','ciclo','REGADOR OFICIAL',AM],['ciclo','problema','CICLO FECHADO!',AM],['problema','final','REGA DEMAIS!',VM]];
 for(const[a,b,s,c]of rot)if(entre(a,b))txt(s,W/2,200,s.length>14?78:104,c,{e:.5+.5*salta(k(a,.28)),max:960,rot:-.03});
 const reais=[['real','seca','PLANTAS EM TERRA DA LUA (2022)'],['gelo','cano','GELO NAS CRATERAS DOS POLOS'],['real3','robo','98% DA ÁGUA VOLTA A SER ÁGUA']];
 for(const[a,b,s]of reais)if(entre(a,b)){placa('É REAL!',W/2,210,64,'#19a463',BR,{rot:-.04,e:salta(k(a,.3))});txt(s,W/2,315,50,BR,{e:salta(k(a,.3,.1)),max:960})}
 if(ha('ciclo')&&!ha('problema')){const it=[['c1','GELO → ÁGUA'],['c2','SALADA'],['c3','VOCÊ'],['c4','XIXI → ÁGUA']];it.forEach(([n,s],i)=>{if(ha(n))placa(s,[290,800,290,790][i],[330,330,430,430][i],42,['#7fd6f5','#4fc04a','#ffd335','#ffe58a'][i],LN,{e:salta(k(n,.3))})})}
 if(ha('final')){txt('O QUE VOCÊ',W/2,220,118,BR,{e:.5+.5*salta(k('final',.28)),max:940});txt('PLANTAVA?',W/2,350,130,AM,{e:.5+.5*salta(k('final',.28,.15)),max:960})}}
function capa(){txt('HORTA NA',W/2,190,130,BR,{max:980});txt('LUA?',W/2,345,180,AM,{max:1000})}
