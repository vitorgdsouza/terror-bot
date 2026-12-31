// Barco de garrafa PET, em 3D (29/12/2026). Mundo novo: praia e mar aberto, vistos em CORTE (a face do mar em z=1.5 mostra o que fica debaixo d'água).
// Tarefa: atravessar o mar. Bicho que atrapalha: a gaivota-prateada (estudo de 29/12, The Wildlife Trusts; Audubon) e os 3 filhotes dela.
// Mundo em metros: nível do mar y=0, areia da praia em x<-3. Tudo preso às palavras da narração (eventos do roteiro).
const S=Math.sin,io=k=>{k=clamp(k);return k<.5?4*k*k*k:1-((-2*k+2)**3)/2};
const BZ=1.5,BC=.6,ROCHA=[7.5,1.0];                    // centro do barco (no corte) e a pedra das gaivotas
const MAR='#3a9fd8',FUNDO='#2a6fae',AREIA='#efd29a',PET='#cfeaf6',TAMPA='#2f6fd6',MAD='#b98a52',CINZA='#aab6c2',PRETO='#22232b',BRANCO='#fbfbf8';
const pb=(P,u)=>{const q=clamp(u)*(P.length-1),i=Math.min(P.length-2,Math.floor(q));return mixv(P[i],P[i+1],q-i)};
const onda=(x,t)=>S(t*2.1+x*.9)*.035;
const salto=(a,b,u,h)=>[mix(a[0],b[0],u),mix(a[1],b[1],u)+S(clamp(u)*3.1416)*h];
const po=(x,y,z,q,R=.6,n=6,c='#ffffff')=>{if(q<=0||q>=1)return;for(let i=0;i<n;i++){const a=i/n*6.283,r=R*(1-(1-q)**2)*(.6+.4*(i*7%5)/5),s=.14*(1-q);esf(x+Math.cos(a)*r,y+.1+q*.5*(i%3),z+Math.sin(a)*r*.5,s,s,s,c,{id:'po',semSombra:1})}};
// garrafa PET deitada ao longo de x (tamanho real ~33 cm: aqui .62)
function garrafa(x,y,z,ry=0,e=1){no([TR(x,y,z),RY(ry),SC(e,e,e)],()=>{tubo([-.31,0,0],[.14,0,0],.11,.11,PET,{br:.7,id:'pet'});tubo([-.31,0,0],[-.3,0,0],.105,.105,'#b7dcec',{id:'pet2'});tubo([.14,0,0],[.25,0,0],.11,.045,PET,{br:.7,id:'pet'});tubo([.25,0,0],[.31,0,0],.05,.05,TAMPA,{id:'tampa'});tubo([-.12,0,0],[.02,0,0],.113,.113,'#e9483a',{id:'rot'})})}
// posição das 60 garrafas do barco: 2 cascos (z = BZ±.5), 5 de comprido, 3 de largo, 2 camadas
const BOTE=[];for(const h of[-1,1])for(let c=0;c<2;c++)for(let w=0;w<3;w++)for(let l=0;l<5;l++)BOTE.push([(l-2)*.64,c*.21-.08,BZ+h*.5+(w-1)*.23]);
BOTE.sort((a,b)=>b[2]-a[2]||a[1]-b[1]);
// as 12 garrafas soltas: de onde saem e para onde vão boiando
const SOLTA=[...Array(12)].map((_,i)=>{const a=i*2.4;return{x0:-2.6+(i%3)*.2,z0:BZ+(i%2?.3:-.3),x1:-2.2+(i%6)*.85+S(a)*.3,z1:BZ-2.3+((i*5)%7)*.33,r:a}});
const JANG=[...Array(12)].map((_,i)=>[(i%4-1.5)*.64,0,BZ+(Math.floor(i/4)-1)*.23]);
const barcoX=()=>BC+(ha('vela')?4.2*io(clamp(de('vela')/Math.max(1,evento('filhotes')-evento('vela')))):0);
const barcoY=t=>(ha('seis')?.06:0)+onda(barcoX(),t);
function cenario(t){
 // mar: superfície até o horizonte, face do corte em z=1.5 (fica mais escuro com a profundidade) e fundo de areia
 put(G.pl,mul(TR(30,0,-48.5),SC(70,1,50)),MAR,{mat:3,br:.35,id:'mar'});
 for(const[y0,y1,c]of[[0,-1.2,'#4fb0e2'],[-1.2,-2.6,'#3b97d2'],[-2.6,-4.2,'#2f80bf'],[-4.2,-6,FUNDO]])put(G.pv,mul(TR(30,(y0+y1)/2,BZ),SC(70,(y0-y1)/2,1)),c,{id:'face'+y1,semSombra:1});
 bx(30,-6.2,-20.25,70,.4,43.5,'#d9b77a',{q:.02,id:'leito'});
 for(const[x,h,c]of[[-1.2,.9,'#5aa64a'],[.9,1.3,'#4c9a3e'],[2.6,.7,'#5aa64a'],[5.3,1.1,'#4c9a3e'],[9.6,.8,'#5aa64a']])for(let i=0;i<3;i++)cap([x+i*.12,-6,BZ+.08],[x+i*.12+S(t*1.3+x+i)*.12,-6+h*(1-i*.2),BZ+.08],.04,.02,c,{id:'alga'});
 for(const[x,c]of[[1.8,'#f07b6a'],[6.8,'#f6b24a']])no([TR(x,-5.8+S(t*1.6+x)*.08,BZ+.06),RY(S(t+x)*.3)],()=>{esf(0,0,0,.18,.11,.07,c,{id:'pxa'});esf(-.22,0,0,.07,.09,.03,c,{id:'pxa'});esf(.1,.03,.05,.025,.025,.02,'#15121c')});
 // praia: areia por cima e o degrau que desce para o mar, também em corte
 bx(-33,-3.05,-48.495,60,6.3,100.01,AREIA,{q:.03,mat:1,id:'areia'});put(G.pv,mul(TR(-33,-3.05,BZ+.008),SC(30,3.15,1)),'#e1bf82',{id:'faceA',semSombra:1});
 for(const[x,z,s]of[[-6,-2,1],[-9,-5,1.3],[-12,-3,.9]])no([TR(x,0,z)],()=>{for(let i=0;i<6;i++)cap([S(i*.3)*.2*i/6,i*.6,0],[S((i+1)*.3)*.2*(i+1)/6,(i+1)*.6,0],.14*s,.13*s,'#9a6b3a',{id:'coq'});for(let k=0;k<6;k++){const a=k*1.05;cap([.2,3.6*s,0],[.2+Math.cos(a)*1.4*s,3.3*s,Math.sin(a)*1.4*s],.14,.04,'#3f9a3c',{id:'fol'})}});
 // a pedra das gaivotas, com o ninho em cima
 const[rx,rz]=ROCHA;esf(rx,-.35,rz-.55,1.0,1.15,.85,'#8b8f96',{id:'rocha'});esf(rx+.75,-.25,rz-.8,.6,.75,.55,'#7c8088',{id:'rocha2'});esf(rx-.2,.78,rz-.3,.5,.12,.45,'#a8834e',{id:'ninho'});
 // pilha de garrafas na areia (some quando você leva)
 if(!ha('espalha'))for(let i=0;i<10;i++)garrafa(-6.2+(i%4)*.25,.11+Math.floor(i/4)*.2,BZ-.6+(i%3)*.25,i*.7);
 // horizonte: ilhas longe
 for(const[x,z,r]of[[18,-60,9],[40,-70,13],[-20,-75,11]])esf(x,-1,z,r,r*.35,r*.6,'#8fb7a8',{id:'ilha'});
}
function barco(t){const X=barcoX(),Y=barcoY(t);
 // garrafas soltas, depois a jangada pequena (12), depois o barco de 60
 if(entre('espalha','rede'))SOLTA.forEach((g,i)=>{const u=io(clamp(de('espalha')/2.2)),x=mix(g.x0,g.x1,u),z=mix(g.z0,g.z1,u);garrafa(x,onda(x,t)+S(t*3+i)*.03,z,g.r+u*2.5)});
 if(entre('rede','seis')){const u=io(clamp(de('rede')/.9)),af=ha('afunda')?-.42*io(clamp(de('afunda')/.5)):0;
  JANG.forEach((p,i)=>{const g=SOLTA[i],x=mix(g.x1,BC+p[0],u),z=mix(g.z1,p[2],u);garrafa(x,onda(x,t)+af,z,mix(g.r+2.5,0,u))});
  if(u>.6)for(let i=0;i<5;i++){cap([BC-1.3+i*.65,.12+af,BZ-.4],[BC-1.3+i*.65,.12+af,BZ+.4],.012,.012,'#f1e2b4',{id:'rede'});}if(u>.6)for(const z of[-.35,0,.35])cap([BC-1.35,.12+af,BZ+z],[BC+1.35,.12+af,BZ+z],.012,.012,'#f1e2b4',{id:'rede'});
  // a corda que você puxa da praia
  if(!ha('afunda')&&u<1)cap([-3.2,.95,BZ+.35],[mix(-2,BC-1.3,u),.1,BZ+.3],.018,.018,'#f1e2b4',{id:'corda'})}
 if(ha('seis')){const n=Math.min(60,Math.floor(de('seis')/1.5*60));
  no([TR(X,Y,0),RZ(S(t*1.7)*.02)],()=>{for(let i=0;i<n;i++){const p=BOTE[i],e=salta(clamp((de('seis')-i/40)/.25));garrafa(p[0],p[1],p[2],0,Math.max(.01,e))}
   if(de('seis')>1.5){const q=salta(k('seis',.4,1.5));bx(0,.27,BZ,3.3*q,.07,1.62,MAD,{q:.02,id:'deque'});for(let i=0;i<6;i++)bx(-1.4+i*.56,.31,BZ,.03,.012,1.6*q,'#8d6538',{q:.004,id:'tabua'})}
   // mastro e vela de lona: sobem quando você "faz a vela"
   if(ha('vela')){const m=io(k('vela',.5)),v=salta(k('vela',.6,.45));cap([-.2,.3,BZ-.2],[-.2,.3+2.6*m,BZ-.2],.045,.04,'#8d6538',{id:'mastro'});
    if(v>.01){const inf=.35+.12*S(t*3);no([TR(.05,.3+1.45,BZ-.2),RY(inf-.47)],()=>{bx(.62,.1,0,1.1*v,1.6*v,.04,'#efe4c6',{q:.03,id:'vela'});bx(.62,.5*v,.025,1.1*v,.12*v,.02,'#f08a2c',{q:.01,id:'faixa'});bx(.62,-.1*v,.025,1.1*v,.12*v,.02,'#f08a2c',{q:.01,id:'faixa'})});bx(.42,.3+.5,BZ-.2,1.3*v,.05,.05,'#8d6538',{q:.01});
     for(let i=0;i<4;i++){const q=(t*1.2+i/4)%1;cap([-2.6+q*1.2,1.4+i*.35,BZ],[-2.1+q*1.2,1.4+i*.35,BZ],.012,.012,'#ffffff',{mat:5,semSombra:1})}}}});
  // ondinhas que mostram o barco andando
  if(ha('vela')&&!ha('filhotes'))for(let i=0;i<5;i++){const q=(t*1.5+i/5)%1;esf(X-1.8-q*1.6,.02,BZ+.85,.12*(1-q),.02,.08,'#ffffff',{mat:5,semSombra:1})}}
}
// GAIVOTA-PRATEADA (estudo 29/12): 1) cabeça e peito brancos; 2) costas e asas cinza-prateado; 3) ponta da asa preta com pintinhas brancas;
// 4) bico amarelo com a MANCHA VERMELHA perto da ponta; 5) pernas cor-de-rosa e pé de pato. Olho claro. ~60 cm: aqui .75 de comprimento.
// o = {voa 0..1 (asas abertas), bica 0..1, sand (leva o sanduíche no bico)}
const gaivota=(t,o={})=>no([SC(1.35,1.35,1.35)],()=>gaivota0(t,o)); // maior: na tela ela tem que ler como gaivota
function gaivota0(t,o={}){const v=o.voa||0,b=o.bica||0;
 if(v<.5)for(const s of[-1,1]){cap([s*.07,.24,0],[s*.07,.03,.03],.02,.018,'#f2a3a6',{id:'gpe'});esf(s*.07,.012,.08,.06,.012,.08,'#f2a3a6',{id:'gpe'})}
 esf(0,.36,0,.17,.16,.32,BRANCO,{id:'gb'});esf(0,.43,-.05,.175,.1,.3,CINZA,{id:'gc'});bx(0,.38,-.36,.17,.05,.16,BRANCO,{q:.02,id:'gb'});
 if(v<.5)for(const s of[-1,1]){esf(s*.13,.41,-.08,.06,.12,.3,CINZA,{id:'gc'});cap([s*.1,.43,-.3],[s*.05,.42,-.56],.05,.02,PRETO,{id:'gp'});esf(s*.085,.445,-.42,.018,.012,.018,'#ffffff',{mat:5})}
 else for(const s of[-1,1]){const f=S(t*14)*.5*v;no([TR(s*.12,.44,-.02),RZ(s*f)],()=>{bx(s*.42,0,0,.84,.04,.3,CINZA,{q:.015,id:'gc'});bx(s*.95,0,-.03,.3,.035,.22,PRETO,{q:.01,id:'gp'});esf(s*1.0,.02,-.03,.03,.01,.03,'#ffffff',{mat:5})})}
 no([TR(0,.56,.24),RX(b*.7)],()=>{esf(0,.06,0,.12,.115,.13,BRANCO,{id:'gb'});for(const s of[-1,1]){esf(s*.075,.1,.07,.026,.026,.02,'#f4dc6a');esf(s*.083,.1,.085,.012,.013,.008,'#15121c')}
  cap([0,.06,.11],[0,.04,.27],.035,.022,'#f3c533',{id:'gbico'});esf(0,.025,.23,.022,.016,.022,'#e0352b',{id:'gmancha'});
  if(o.sand)no([TR(0,.02,.32)],sanduiche)})}
// filhote de gaivota: bolinha de penugem cinza com pintas escuras, bico escuro. o.bica 0..1
function filhote(t,o={}){const b=o.bica||0;for(const s of[-1,1])cap([s*.05,.08,0],[s*.05,0,.02],.015,.013,'#e8a3a0');esf(0,.16,0,.12,.11,.13,'#b9ad98',{id:'fl'});for(const[x,y,z]of[[.06,.22,-.05],[-.07,.18,.04],[.08,.13,.06],[-.03,.24,.02]])esf(x,y,z,.022,.02,.02,'#6b5f52',{id:'flp'});
 no([TR(0,.28,.06),RX(b*.9)],()=>{esf(0,.03,0,.085,.08,.085,'#c2b6a2',{id:'fl'});for(const s of[-1,1])esf(s*.045,.05,.06,.018,.02,.015,'#15121c');cap([0,.02,.07],[0,.01,.15],.02,.01,'#3a3330')})}
function sanduiche(){bx(0,0,0,.2,.04,.16,'#e8c07a',{q:.015});bx(0,.03,0,.22,.02,.18,'#6cc04a',{q:.008});bx(0,.05,0,.19,.025,.15,'#e0473a',{q:.008});bx(0,.08,0,.2,.04,.16,'#e8c07a',{q:.015})}
// remo amarelo de ponta vermelha (parece o bico da gaivota: é por isso que os filhotes bicam)
const remo=()=>no([RX(.2)],()=>{cap([0,.3,0],[0,-1.1,0],.03,.03,'#f2c230');bx(0,-1.35,0,.05,.5,.2,'#f2c230',{q:.02});bx(0,-1.56,0,.055,.12,.205,'#e0352b',{q:.02})});
function aves(t){const X=barcoX(),Y=barcoY(t),MT=[X-.2,Y+2.95,BZ-.2],[rx,rz]=ROCHA;
 // a mãe: chega voando, pousa no mastro, rouba o sanduíche e volta para a pedra; no fim pousa de novo no mastro
 if(ha('gaivota')&&!ha('baba')){const d=de('gaivota');
  if(d<1.1){const u=io(d/1.1),p=pb(bez([X+6,6.5,-2],[X+4,5,0],[X+1,4,BZ],MT,8),u);no([TR(...p),RY(-1.9+u*.6)],()=>gaivota(t,{voa:1}))}
  else if(!ha('rouba'))no([TR(...MT),RY(-.6+S(t*.9)*.5)],()=>gaivota(t,{bica:S(t*3)>.7?.3:0}));
  else{const r=de('rouba');if(r<.45){const p=mixv(MT,[X+.55,Y+1.75,BZ+.45],io(r/.45));no([TR(...p),RY(.4)],()=>gaivota(t,{voa:1,bica:.4}))}
   else{const u=clamp((r-.45)/1.6),p=pb(bez([X+.55,Y+1.75,BZ+.45],[X+2,3.4,BZ],[rx-1,2.6,rz],[rx-.1,.86,rz-.3],8),u);no([TR(...p),RY(u<1?1.2:-.8)],()=>gaivota(t,{voa:u<1?1:0,sand:1,bica:u>=1&&S(t*5)>0?.5:0}))}}}
 if(ha('baba'))no([TR(...MT),RY(-1.2)],()=>gaivota(t,{sand:1}));
 // os filhotes: no ninho da pedra; bicam a ponta vermelha do remo; no fim pulam para o barco
 if(ha('remo')){const L=[[-.35,0],[0,.15],[.3,-.05]];L.forEach(([dx,dz],i)=>{
  if(!ha('baba')){const bica=ha('filhotes')?Math.max(0,S(t*16+i*2)):0;no([TR(rx-.4+dx,.86,rz-.1+dz),RY(-1.5)],()=>filhote(t,{bica}))}
  else{const d=de('baba')-i*.25,u=clamp(d/.5),A=[rx-.4+dx,.86],B=[X+.3+(i-1)*.45+(i===1?.45:0),Y+.31+(i===1?1.32:0)],p=salto(A,B,u,1.2);no([TR(p[0],p[1],mix(rz-.1+dz,BZ+(i===1?.05:.35),u)),RY(u<1?-1.5:.2+S(t*2+i)*.3)],()=>filhote(t,{bica:u>=1&&S(t*6+i)>.6?.4:0}))}})}}
const pulo=t=>({me:[-.52,.86+S(t*14)*.1,.12],md:[.52,.86-S(t*14)*.1,.12],pe:[-.18,.14,.05],pd:[.18,.14,-.02],boca:.9,ex:'feliz',quad:.66});
const E=(ev,ex,an)=>({ex,exAntes:an,dt:de(ev)});
function heroina(t){const X=(x,y,z,ry,o,mais=[])=>no([TR(x,y,z),RY(ry),...mais],()=>exploradora(t,o)),BX=barcoX(),BY=barcoY(t)+.31;
 // 1) corre pela areia com duas garrafas e joga no mar
 if(!ha('espalha')){const u=clamp(TT/Math.max(.6,evento('espalha')-.1)),x=mix(-7.4,-3.5,suave(u));for(let i=0;i<3;i++)po(x-.5-i*.4,.1,BZ+.1,(t*2.4+i*.3)%1,.35,4,'#f6e2b6');
  return X(x,.1,BZ+.1,1.45,{...corre(t*15,.40,.24),tor:.2,me:[-.3,.25,.45],md:[.3,.25,.45],cab:[-.1,-.3,0],boca:.8,ex:'feliz',mao:()=>no([TR(0,0,.05),RY(1.57)],()=>garrafa(0,0,0))})}
 // 2) vê as garrafas fugindo
 if(!ha('rede')){const d=de('espalha'),s=S(t*9);return X(-3.5,.1,BZ+.1,1.2,{...E('espalha','assustado','feliz'),me:[-.4,.35+s*.08,.4],md:[.42,d<.4?.9:.45-s*.08,.45],cab:[-.1,.3,0],tor:.1,boca:.9,oy:-.3})}
 // 3) puxa a rede da praia
 if(!ha('afunda')){const s=S(t*11),q=(1+s)/2;return X(-3.4+q*.06,.1,BZ+.3,1.75,{...E('rede','esforco','assustado'),tor:-.25+q*.15,me:[-.12,.3+q*.12,mix(.55,.25,q)],md:[.14,.42+q*.12,mix(.62,.3,q)],cab:[.2,0,0],boca:.8,pe:[-.15,.08,.2],pd:[.15,.08,-.25]})}
 // 4) pula na jangada e afunda até a cintura
 if(!ha('seis')){const d=de('afunda');if(d<.4){const p=salto([-3.4,.1],[BC,.2],d/.4,1.1);return X(p[0],p[1],BZ+.05,1.4,pulo(t))}
  const y=mix(.2,-1.05,io(clamp((d-.4)/.5)));po(BC,0,BZ+.2,clamp((d-.4)/.7),.9,8,'#e9f7ff');const s=S(t*12);for(let i=0;i<2;i++){const q=(t*1.3+i*.5)%1;esf(BC,.01,BZ-.14,.25+q*.7,.01,.12+q*.3,'#ffffff',{mat:5,semSombra:1,id:'anel'})}
  return X(BC,y,BZ-.14,.1,{...E('afunda','assustado','feliz'),me:[-.5,.75+s*.15,.25],md:[.5,.75-s*.15,.25],cab:[-.2,0,0],boca:1,oy:-.5})}
 // 5) boia na água fazendo conta, sobe no barco de 60 garrafas
 if(!ha('real')){const d=de('seis');if(d<1.7){const s=S(t*7);{const q=(t*1.3)%1;esf(BC-1.9,.01,BZ-.14,.25+q*.7,.01,.12+q*.3,'#ffffff',{mat:5,semSombra:1,id:'anel'})}return X(BC-1.9,-1.05+S(t*3)*.04,BZ-.14,.6,{...E('seis','desconfiado','assustado'),me:[-.45,.55+s*.1,.3],md:[.18,.95,.4],cab:[.2,.3,0],boca:.4,ox:.6,oy:.6})}
  const u=clamp((d-1.7)/.5);if(u<1){const p=salto([BC-1.9,-1.05],[BX-.6,BY],u,1.3);return X(p[0],p[1],BZ+mix(-.14,.1,u),.6,pulo(t))}
  return X(BX-.6,BY,BZ+.1,.2,{...E('seis','feliz','esforco'),...pulo(t),quad:.66})}
 // 6) de pé no barco, toda orgulhosa
 if(!ha('parado')){const s=S(t*4);return X(BX-.6,BY,BZ+.1,.3+s*.1,{...E('seis','feliz','feliz'),me:[-.3,.1,.1],md:[.3,.1,.1],tor:-.1,cab:[-.1,s*.3,0],boca:.7})}
 // 7) o barco não anda: senta e pensa
 if(!ha('vela')){const s=S(t*6);return X(BX-.6,BY-.25,BZ+.15,.4,{...E('parado','desconfiado','feliz'),quad:.42,pe:[-.15,.08,.45],pd:[.15,.08,.45],me:[-.2,.25,.5],md:[.05,.62+s*.03,.42],cab:[.15,-.2,.1],boca:.3,ox:-.6})}
 // 8) iça a vela puxando a corda, mão por mão
 if(!ha('gaivota')){const s=S(t*10),q=(1+s)/2;cap([BX-.2,BY+1.8,BZ-.2],[BX-.35,BY+.7,BZ+.25],.012,.012,'#f1e2b4');
  return X(BX-.45,BY,BZ+.35,2.6,{...E('vela','esforco','desconfiado'),tor:.1,me:[-.12,mix(.9,.4,q),.4],md:[.12,mix(.4,.9,q),.4],cab:[-.3,0,0],boca:.8})}
 // 9) come o sanduíche; a gaivota chega
 if(!ha('rouba')){const s=S(t*7);return X(BX+.3,BY,BZ+.35,-.3,{...E('gaivota','feliz','esforco'),md:[.2,.55+Math.max(0,s)*.2,.45],me:[-.35,.15,.2],cab:[-.25,.4,0],boca:.4+Math.max(0,s)*.5,mao:sanduiche})}
 // 10) roubada! corre atrás e sacode o punho
 if(!ha('remo')){const d=de('rouba'),s=S(t*16);return X(BX+.3+Math.min(.5,d*.4),BY,BZ+.35,d<.5?.2:1.3,{...E('rouba','bravo','assustado'),me:[-.3,.2,.3],md:[.35,.75+s*.1,.25],cab:[-.35,.2,0],tor:.1,boca:.9,...(d<.9?corre(t*16,.3,.2):{})})}
 // 11) rema com o remo amarelo; os filhotes bicam a ponta vermelha
 if(!ha('baba')){const f=ha('filhotes'),s=S(t*(f?3:7)),q=(1+s)/2;return X(BX+.9,BY,BZ+.2,1.6,{...E(f?'filhotes':'remo',f?'assustado':'esforco','bravo'),tor:.2+q*.15,me:[-.05,mix(.35,.7,q),.55],md:[.12,mix(.15,.5,q),.6],cab:[-.1,f?.5:0,0],boca:.8,oy:f?-.4:0,mao:()=>no([RX(f?.9:mix(.9,1.4,q))],remo)})}
 // 12) babá de gaivota: sentada, um filhote no capacete e dois no colo
 const s=S(t*5);return X(BX+.3,BY-.25,BZ+.05,.15,{...E('baba','desconfiado','assustado'),quad:.42,pe:[-.18,.08,.45],pd:[.18,.08,.45],me:[-.3,.2,.45],md:[.3,.2,.45],cab:[.1,s*.15,0],boca:.3})}
// câmera: [evento, atraso, olho, alvo, abertura]
const CAM=[['ini',0,[-5.4,2.0,13.5],[-5.4,.9,.8],.55],['espalha',.1,[-.8,3.6,12.5],[-.8,0,-.2],.6],['rede',0,[-2.1,2.6,15],[-2.1,.4,.8],.6],['afunda',0,[.4,.2,9.8],[.6,-.4,.8],.56],
 ['seis',0,[-.2,.6,11.5],[-.1,-.2,.6],.6],['real',.1,[.4,3.4,15],[.4,.5,.3],.62],['parado',0,[.4,1.8,9.2],[.2,1.0,1.0],.52],['vela',.1,[0,2.8,12.5],[0,1.7,.4],.58,1],
 ['gaivota',0,[.3,3.0,9.6],[.1,2.35,.6],.56,1],['rouba',0,[.8,2.6,10.6],[.8,1.8,.4],.6,1],['remo',0,[1.0,1.9,10.6],[1.0,1.0,.5],.58,1],['filhotes',0,[6.6,1.9,10.2],[6.6,1.0,.6],.6],['baba',.1,[.4,2.7,12.6],[.4,1.75,.6],.56,1]];
function camera(t){const Q=CAM.map(c=>evento(c[0])+c[1]);let i=0;for(let j=0;j<CAM.length;j++)if(TT>=Q[j]-.2)i=j;const A=n=>{const c=CAM[n],dv=clamp(TT-Q[n]+.2,0,4)*.15,s=n%2?1:-1,bx=c[5]?barcoX():0;return[som(c[2],[s*dv+bx,dv*.22,-dv*1.4]),som(c[3],[bx,0,0])]};
 let[e,c]=A(i),q=i?io((TT-Q[i]+.2)/.52):1,f=CAM[i][4];if(q<1){const[a,b]=A(i-1);e=mixv(a,e,q);c=mixv(b,c,q);f=mix(CAM[i-1][4],f,q)}
 for(const n of['afunda','rouba']){const x=de(n);if(x>0&&x<1.2){const m=Math.exp(-x*3.2)*.08;e[1]+=S(t*61)*m;c[1]+=S(t*53)*m}}
 return{e,c,fov:f}}
function mundo(t){cenario(t);barco(t);aves(t);heroina(t);const cam=R3&&R3._cam&&R3._thumb?R3._cam:camera(t);return{cam,noite:0,neb:[.86,.93,.98],furos:[],lamp:[0,0,0,0]}}
window.sobre=(t,cm)=>{const J=[['ini','espalha','BARCO DE','#fffaf0',250,110,.1],['ini','espalha','GARRAFA PET?','#F8CC54',380,140,.35],['espalha','rede','FUGIRAM!','#ff6a57',300,150],['rede','afunda','NA REDE!','#fffaf0',300,140],['afunda','seis','AFUNDOU!','#ff6a57',300,150],
 ['seis','real','1 GARRAFA = 2 kg','#bfeeff',300,96],['seis','real','60 GARRAFAS!','#F8CC54',420,110,1.3],['real','parado','É REAL!','#7fe08a',290,150],['real','parado','2010 · 12.500 GARRAFAS','#fffaf0',400,58,.3],['real','parado','128 DIAS NO PACÍFICO','#fffaf0',470,58,.6],
 ['parado','vela','NÃO ANDA...','#fffaf0',300,120],['vela','gaivota','VELA!','#F8CC54',300,160],['rouba','remo','LADRA!','#ff6a57',300,160],['filhotes','baba','BICA O VERMELHO!','#ff6a57',300,96],['baba',null,'BABÁ DE GAIVOTA?','#F8CC54',300,110]];
 for(const[a,b,x,c,y,z,at]of J){const i=evento(a)+(at||.1),f=b?evento(b)-.05:R3.total-.4;if(t>=i&&t<f)letreiro(x,y,z,c,(t-i)/.38,(t-f+.15)/.15)}
 const cl=Math.max(clamp(1-t/.14),R3?clamp((t-R3.total+.12)/.12):0);if(cl>0){g.fillStyle=`rgba(235,248,255,${cl})`;g.fillRect(0,0,W,H)}};
window.capa=(t,cm)=>{letreiro('BARCO DE',215,120,'#fffaf0',9);letreiro('GARRAFA PET?',360,150,'#F8CC54',9)};
