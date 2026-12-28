// Banho quente na Antártida, em 3D (28/12/2026). A mesma pauta do esfr_113 (2D), em versão curta no estilo aprovado da sorveteria 3D,
// com estrutura própria: sem cliente, sem família no fim; o vilão é um pinguim-de-adélia que rouba as pedras da banheira.
// Mundo em metros: chão y=0, face do corte z=1.5 (corte de GELO: mat 7). Tudo preso às palavras da narração (eventos do roteiro).
const S=Math.sin,io=k=>{k=clamp(k);return k<.5?4*k*k*k:1-((-2*k+2)**3)/2};
const WA=-1.35,WB=.35,WZ=-.75,WF=-4.6,WC=(WA+WB)/2;   // poço: x de/até, parede do fundo, profundidade final
const TX=2.7,TZ=.15,GX=-4.4,GZ=-.6;                   // banheira de barril e gerador
const MONTE=torno([[1,0],[.8,.26],[.58,.52],[.34,.78],[.12,.95],[0,1]],9);
const PED=[...Array(9)].map((_,i)=>{const a=i/9*6.283+.35;return[TX+Math.cos(a)*.98,TZ+Math.sin(a)*.66,.15+.05*((i*7)%3)/2]});
const ORDEM=[0,8,1,7,2,6,3,5,4];                       // a ordem em que o pinguim leva as pedras (as da frente primeiro)
const NEVE='#f3f7fb',GELO='#cfe5f3',MET='#8a95a4';
const prof=()=>!ha('cava')?0:ha('gerador')?WF:WF*io(clamp(de('cava')/(dur('cava','gerador')*.92)));
const lago=()=>ha('gerador')?suave(k('gerador',2.4,.9)):0;
const viagens=()=>ha('pinguim')?Math.max(0,Math.floor((de('pinguim')-1.0)/1.25)):0;
const levadas=()=>ha('ninho')?9:Math.min(9,viagens());
const salto=(a,b,u,h)=>[mix(a[0],b[0],u),mix(a[1],b[1],u)+S(clamp(u)*3.1416)*h];
const po=(x,y,z,q,R=.6,n=6,c='#ffffff')=>{if(q<=0||q>=1)return;for(let i=0;i<n;i++){const a=i/n*6.283,r=R*(1-(1-q)**2)*(.6+.4*(i*7%5)/5),s=.17*(1-q);esf(x+Math.cos(a)*r,y+.1+q*.3*(i%3),z+Math.sin(a)*r*.5,s,s,s,c,{id:'po',semSombra:1})}};
const vapor=(x,y,z,t,n=6,R=.5)=>{for(let i=0;i<n;i++){const q=(t*.45+i/n)%1,e=(.05+q*.09)*(1-q*.5),a=i/n*6.283;esf(x+Math.cos(a)*R*(1+q*.4),y+q*1.5,z-.3+S(a)*R*.3,e,e*.85,e,'#ffffff',{id:'vap',semSombra:1})}};
function cenario(t){
 put(G.pl,mul(TR(0,0,-48.5),SC(110,1,50)),NEVE,{mat:8,id:'neve'});put(G.pv,mul(TR(0,-15,1.5),SC(110,15,1)),'#ffffff',{mat:7,id:'corte',semSombra:1});
 for(const[x,z,r,h,c]of[[-38,-58,16,13,'#e6eef6'],[-16,-66,19,17,'#dde8f3'],[6,-60,14,11,'#e8f0f7'],[27,-64,18,15,'#dde8f3'],[48,-58,15,12,'#e6eef6'],[-52,-62,17,14,'#dde8f3']]){put(MONTE,mul(TR(x,-.2,z),SC(r,h,r*.7)),c,{id:'mt'+(x>0)});put(MONTE,mul(TR(x+.15*r,h*.62,z+.05),SC(r*.30,h*.38,r*.22)),'#b9cfe3',{id:'mts',semSombra:1})}
 for(const[x,z,r,h]of[[-16,-12,4,1.0],[13,-14,5,1.2],[-25,-22,7,1.4],[22,-24,7,1.6],[8,-8,2.2,.5],[-10,-6,2,.45]])esf(x,0,z,r,h,r*.6,'#f7fafd',{id:'monte'});
 // a base (módulo vermelho) e a antena
 no([TR(-8.6,0,-3.2)],()=>{for(const x of[-1.3,1.3])for(const z of[-.9,.9])tubo([x,0,z],[x,.6,z],.08,.08,'#5a6270');bx(0,1.55,0,3.4,1.9,2.4,'#d6453a',{q:.12});bx(0,2.56,0,3.55,.18,2.55,'#ffffff',{q:.06});for(const x of[-.9,0,.9])bx(x,1.7,1.21,.55,.45,.06,'#bfe6ff',{q:.04,br:.6,id:'jan'});bx(1.75,1.2,1.0,.08,1.0,.9,'#b3372e',{q:.02});cap([1.2,2.6,-.6],[1.2,4.2,-.6],.035,.03,MET);esf(1.2,4.25,-.6,.09,.09,.09,'#ff5a4a',{mat:5})});
 // gerador amarelo com chaminé
 no([TR(GX,0,GZ)],()=>{bx(0,.62,0,1.5,1.15,1.05,'#f2b134',{q:.10});bx(0,.62,.53,1.1,.62,.04,'#3f4a63',{q:.02});for(let i=0;i<5;i++)bx(0,.40+i*.11,.56,.95,.03,.02,'#2a3142',{q:.005});bx(0,1.24,0,1.3,.08,.9,'#d9962a',{q:.03});tubo([.45,1.2,-.25],[.45,2.05,-.25],.09,.08,'#5a6270');for(let i=0;i<5;i++){const q=(t*.7+i/5)%1,e=.1+q*.25;esf(.45+q*.5,2.1+q*1.6,-.25,e,e*.8,e,mixv(hx('#9aa3ad'),hx('#e9edf1'),q),{id:'fum',semSombra:1})}});
 // o poço cavado no gelo
 const f=prof();if(f<-.02){bx(WC,f/2,WZ-.05,WB-WA,-f,.1,'#b8d6ec',{q:.01});bx(WC,f-.05,(WZ+1.44)/2,WB-WA,.1,1.44-WZ,'#a9cbe6',{q:.01});for(const x of[WA-.05,WB+.05])bx(x,f/2,(WZ+1.45)/2,.1,-f,1.45-WZ,'#9fc3e0',{q:.01})}
 const l=lago();if(l>.01){esf(WC,WF-.45,1.52,.7+1.9*l,.25+.55*l,.05,'#58b6ea',{id:'agua',semSombra:1,br:.3});for(let i=0;i<6;i++){const q=(t*.9+i/6)%1;esf(WC-1.2*l+i*.45*l,WF-.7+q*.9*l,1.58,.05,.05,.02,'#ffffff',{mat:5,semSombra:1})}}
 // mangueira quente: do gerador até o poço e lá para baixo
 if(ha('gerador')){const u=clamp((de('gerador')-.6)/1.1),d=clamp((de('gerador')-1.7)/.7),A=[GX+.75,.35,GZ+.35],B=[WA+.25,.08,.95],P=bez(A,[GX+1.6,.05,.9],[WA-.8,.05,1.0],B,10),N=Math.max(1,Math.round(u*10));
  if(u>0){cobra(P.slice(0,N+1),.07,'#e0563c',{id:'mq'});if(d>0)cap(B,[B[0],mix(.08,WF+.3,d),B[2]],.07,.07,'#e0563c',{id:'mq'});for(let i=0;i<8;i++){const q=(t*1.4+i/8)%1;if(q*10<N){const p=P[Math.min(10,Math.floor(q*10))];esf(p[0],p[1]+.07,p[2]+.02,.04,.04,.04,'#ffd27a',{mat:5,semSombra:1})}}}}
 // bomba: água do lago sobe pelo poço até a banheira
 if(ha('bomba')){const u=k('bomba',.8),X=WB-.28,P=[[X,WF-.3,.95],[X,.1,.95],[X+.8,.08,1.0],[TX-1.0,.1,TZ+.55],[TX-.62,.75,TZ+.3]];let L=u*4;for(let i=0;i<4&&L>0;i++){const b=mixv(P[i],P[i+1],Math.min(1,L));cap(P[i],b,.06,.06,'#3f86c9',{id:'mf'});L-=1}if(u>=1)for(let i=0;i<10;i++){const q=(t*1.2+i/10)%1,s=q*4,j=Math.min(3,Math.floor(s)),p=mixv(P[j],P[j+1],s-j);esf(p[0],p[1]+.06,p[2]+.02,.035,.035,.035,'#bfeeff',{mat:5,semSombra:1})}}
 // monte de neve para a pá e o balde no chão
 if(!ha('fundinho')){const m=ha('balde')?1-.25*k('balde',2.2):1;esf(-1.15,0,-.35,1.0*m,.7*m,.75*m,'#ffffff',{id:'mneve'});if(ha('balde'))no([TR(-3.25,.24,.55)],()=>balde(clamp(de('balde')/1.8),0))}
}
// balde: n = neve (0..1) e a = água (0..1)
function balde(n,a){tubo([0,-.24,0],[0,.22,0],.20,.27,'#a7b6c6',{br:.5,id:'bal'});tubo([0,.2,0],[0,.24,0],.285,.29,'#7d8a99',{id:'bal2'});if(n>.02)esf(0,.22+.1*n,0,.25,.04+.16*n,.25,'#ffffff',{id:'nb'});if(a>0)esf(0,.245,0,.08,.012,.08,'#4fa9e0',{br:.6,mat:5})}
const pa=()=>no([RX(.55)],()=>{cap([0,.62,0],[0,-.55,0],.035,.035,'#a9683a');esf(0,-.78,.02,.17,.25,.05,'#b9c4d0',{br:.5})}),pic=()=>{cap([0,.35,0],[0,-.45,0],.04,.035,'#a9683a');cobra(bez([-.02,.30,-.42],[-.0,.46,-.2],[0,.46,.2],[0,.30,.42],6),z=>.06-.035*Math.abs(z-.5)*2,'#b9c4d0',{br:.5})};
function banheira(t){const w=ha('pinguim')&&!ha('ninho')?S(t*9)*.025*Math.min(1,levadas()/3):0;
 no([TR(TX,0,TZ),RZ(w)],()=>{tubo([0,0,0],[0,.88,0],.72,.78,'#b0713f',{id:'tina'});for(const y of[.16,.72])tubo([0,y,0],[0,y+.07,0],.735+y*.06,.74+y*.06,MET,{br:.4,id:'aro'});for(let i=0;i<10;i++){const a=i/10*6.283;cap([Math.cos(a)*.765,.05,Math.sin(a)*.765],[Math.cos(a)*.785,.85,Math.sin(a)*.785],.012,.012,'#8a5230',{id:'tab'})}
  const cheia=ha('banho');esf(0,.875,0,.74,.03,.74,cheia?'#6fc6ef':'#7a4527',{br:cheia?.5:0,mat:cheia?3:0,id:cheia?'agua':'fundo'});
  // cano do chuveiro, braço, crivo e registro
  cap([.9,0,-.25],[.9,2.75,-.25],.045,.045,MET,{br:.4,id:'cano'});cap([.9,2.75,-.25],[.28,2.75,-.25],.04,.04,MET,{br:.4,id:'cano'});tubo([.28,2.72,-.25],[.28,2.56,-.25],.06,.17,'#b9c4d0',{br:.5});
  no([TR(.9,1.35,-.13),RZ(ha('liga')?-de('liga')*4*(ha('congela')?0:1)-(ha('congela')?dur('liga','congela')*4:0):0)],()=>{esf(0,0,0,.08,.08,.06,'#d6453a');cap([-.16,0,.05],[.16,0,.05],.025,.025,'#d6453a')});
  // pedras que seguram a banheira
  const lv=levadas();PED.forEach((p,i)=>{if(ORDEM.indexOf(i)<lv)return;esf(p[0]-TX,p[2]*.6,p[1]-TZ,p[2]*1.3,p[2],p[2]*1.1,i%2?'#8d97a3':'#a3acb7',{id:'ped'+i%2})});
  if(ha('ninho')){const q=salta(k('ninho',.5,.35));for(let i=0;i<9;i++){const a=i/9*6.283;esf(Math.cos(a)*.6,.92,Math.sin(a)*.6,.13*q,.09*q,.12*q,i%2?'#8d97a3':'#a3acb7',{id:'ped'+i%2})}}});
 // água do chuveiro: antes cai, depois congela no ar; no banho é quente e solta vapor
 const hx0=TX+.28,hz=TZ-.25;if(entre('liga','congela'))for(let i=0;i<14;i++){const q=(t*1.9+i/14)%1;esf(hx0+(i%5-2)*.05*(1+q),2.5-q*1.6,hz+(i%3-1)*.06,.03,.05,.03,'#8fd3f3',{br:.5,id:'agua'})}
 if(ha('congela')&&!ha('banho')){const g=salta(k('congela',.6));for(let i=0;i<7;i++){const x=hx0+(i-3)*.045,L=(.35+.45*((i*5)%3)/2)*g;cap([x,2.55,hz],[x,2.55-L,hz],.035,.008,'#d6f1fb',{br:.8,id:'gelo'})}for(let i=0;i<6;i++){const y=1.0+i*.22;esf(hx0+(i%3-1)*.08,y,hz+.05,.06,.07,.06,'#d6f1fb',{br:.8,id:'gelo'})}}
 if(ha('banho')){vapor(TX,.95,TZ,t,8,.7);if(!ha('ninho'))for(let i=0;i<16;i++){const q=(t*2.1+i/16)%1;esf(hx0+(i%5-2)*.05*(1+q),2.5-q*1.6,hz+(i%3-1)*.06,.03,.05,.03,'#a8e0f6',{br:.5,id:'agua'})}}}
// o pinguim-de-adélia: chega, leva as pedras uma a uma, e no fim faz ninho na banheira
function ladrao(t){if(!ha('pinguim'))return;const d=de('pinguim'),Z=TZ+.75,PX=5.6;
 // monte de pedras dele
 const nv=ha('ninho')?0:levadas();for(let i=0;i<nv;i++)esf(PX+.25+(i%3)*.17-.17,.08+Math.floor(i/3)*.12,Z-.2+(i%2)*.1,.13,.09,.12,i%2?'#8d97a3':'#a3acb7',{id:'ped'+i%2});
 if(ha('ninho')){const u=clamp(de('ninho')/.55),p=salto([PX-.6,0],[TX,.62],u,1.2);return no([TR(p[0],p[1],u<1?mix(Z,TZ,u):TZ),RY(u<1?-1.3:0)],()=>{pinguim(t,{asa:u<1?1:0,pisca:u>=1&&(t%1.6<.5)?1:0,cabY:u>=1?S(t*2)*.25:0});if(u>=1)esf(0,.34,.34,.10,.13,.09,'#fbf7ee',{id:'ovo'})})}
 if(d<1.0){const x=mix(8.5,4.0,suave(d));return no([TR(x,0,Z),RY(-1.45)],()=>pinguim(t,{anda:1,vel:16}))}
 const c=((d-1.0)%1.25)/1.25,ida=c<.5,u=ida?c*2:(c-.5)*2,x=ida?mix(PX-.4,3.75,suave(u)):mix(3.75,PX-.4,suave(u));
 no([TR(x,0,Z),RY(ida?-1.45:1.45)],()=>pinguim(t,{anda:1,vel:16,asa:.35,bico:ida?null:()=>esf(0,0,.04,.09,.07,.08,'#a3acb7')}))}
const pulo=t=>({me:[-.52,.86+S(t*14)*.1,.12],md:[.52,.86-S(t*14)*.1,.12],pe:[-.18,.14,.05],pd:[.18,.14,-.02],boca:.9,ex:'feliz',quad:.66});
const E=(ev,ex,an)=>({ex,exAntes:an,dt:de(ev)});
const toalha=(x,y,z)=>{bx(x-.12,y+1.38,z-.05,.32,.12,.42,'#f08aa8',{q:.05,id:'toa'});bx(x-.26,y+1.08,z+.02,.12,.55,.36,'#f08aa8',{q:.05,id:'toa'})};
const tremer=(t,ex,mais={})=>({...ex,me:[.20,.44+S(t*46)*.015,.25],md:[-.20,.40-S(t*46)*.015,.27],cab:[.08,S(t*2)*.25,0],quad:.60,tor:.08,boca:.6,...mais});
function heroina(t){const D=dur,X=(x,y,z,ry,o,mais=[])=>no([TR(x,y,z),RY(ry),...mais],()=>exploradora(t,o));
 if(!ha('congela')){const u=clamp(TT/Math.max(.6,evento('liga')+.15)),x=mix(.2,TX+.3,suave(u));if(u<1){toalha(x,0,TZ+.95);for(let i=0;i<4;i++)po(x-.6-i*.5,0,TZ+.9,(t*2.4+i*.25)%1,.4,4);return X(x,0,TZ+.95,1.4,{...corre(t*15,.40,.24),tor:.3,me:[-.26,.62,.5],md:[.26,.62,.5],cab:[-.3,-.5,0],boca:.9,ex:'feliz'})}
  toalha(TX+.3,0,TZ+.95);return X(TX+.3,0,TZ+.95,.55,{...E('liga','feliz','neutro'),md:[.42,.70+S(t*11)*.06,.42],me:[-.40,.86+S(t*7)*.08,.2],cab:[-.1,.5,0],boca:.8})}
 if(!ha('balde')){const u=clamp(de('congela')/.45),y=S(u*3.14)*.7;for(let i=0;i<5;i++){const q=(t*1.3+i/5)%1;esf(TX+.3+S(i*3)*.4,1.9-q*1.6,TZ+1.2,.04,.04,.04,'#d6f1fb',{mat:5,semSombra:1})}
  for(const s of[-1,.4,1])cap([TX+.05+s*.25,1.86,TZ+1.25],[TX+.05+s*.25,1.66,TZ+1.3],.03,.006,'#d6f1fb',{br:.8,id:'gelo'});
  return X(mix(TX+.3,TX+.05,u)+S(t*46)*.02,y,TZ+.95,.15,tremer(t,E('congela','assustado','feliz')))}
 if(!ha('fundinho')){const s=S(t*17);for(let i=0;i<9;i++){const q=(t*2.7+i*.11)%1;esf(mix(-1.5,-3.2,q),.3+S(q*3.14)*1.4,mix(-.1,.55,q),.11,.09,.1,'#ffffff',{id:'tor',semSombra:1})}
  return X(-2.2,0,.35,.45,{...E('balde','bravo','assustado'),tor:.42+s*.24,me:[-.14,.30+s*.12,.52],md:[.16,.06+s*.12,.62],cab:[-.35,-.4,0],boca:.8,pe:[-.24,.08,.16],pd:[.24,.08,-.2],quad:.56,mao:pa})}
 if(!ha('cava')){const s=S(t*9);return X(-3.0,Math.abs(S(t*4.5))*.05,.6,.1,{...E('fundinho','desconfiado','bravo'),me:[-.30,.62,.42],md:[.22,.58+s*.04,.5],cab:[.25,-.2+s*.06,0],ox:-.4,oy:-.8,boca:.4,mao:()=>no([TR(-.1,-.05,.12),RX(.65+s*.12),SC(.8,.8,.8)],()=>balde(0,1))})}
 if(!ha('gerador')){const f=prof(),s=S(t*16),q=(1-s)/2;for(let i=0;i<8;i++){const w=(t*2.4+i/8)%1;esf(WC+(i%2?.5:-.5)*w*1.6,f+.3+S(w*3.1)*(-f+1.4),.6+(i%3)*.15,.10,.08,.09,'#d6f1fb',{id:'tor',semSombra:1})}
  return X(WC-.05,f,.55,.25,{...E('cava','esforco','desconfiado'),tor:.15+s*.2,md:[.20,mix(.35,1.05,q),mix(.62,.12,q)],me:[-.10,mix(.30,.92,q),mix(.60,.2,q)],cab:[0,-.5,0],boca:.8,mao:()=>no([RX(mix(1.2,-.3,q))],pic)})}
 if(!ha('real')){const d=de('gerador');if(d<.6){const p=salto([WC,WF],[GX+1.0,0],d/.6,1.4);return X(p[0],p[1],mix(.55,.9,d/.6),-.4,{...pulo(t)},[TR(0,1,0),RZ(d/.6*6.283),TR(0,-1,0)])}
  const u=clamp((d-.6)/1.1),x=mix(GX+1.0,WA-.35,suave(u));if(u<1)return X(x,0,.9,1.45,{...corre(t*13,.34,.18),...E('gerador','esforco','feliz'),tor:.25,md:[.10,.55,.62],me:[-.10,.55,.6],cab:[0,0,0],boca:.9});
  const s=S(t*12);return X(WA-.4,0,.9,1.1,{...E('gerador','feliz','esforco'),tor:.5+s*.06,md:[.12,.25+s*.05,.62],me:[-.12,.28-s*.05,.6],cab:[.3,-.3,0],boca:.6})}
 if(!ha('banho'))return X(WB+.45,0,.95,-.7,{...E('real','assustado','feliz'),tor:.55+S(t*5)*.05,me:[-.30,.10,.40],md:[.30,.10,.40],cab:[.45,-.3,0],oy:-.8,boca:.9,quad:.5});
 if(!ha('pinguim')){const d=de('banho');if(d<.5){const p=salto([WB+.45,0],[TX,.12],d/.5,1.6);return X(p[0],p[1],mix(.95,TZ,d/.5),.1,{...pulo(t)})}const s=S(t*13);for(let i=0;i<5;i++)esf(TX-.15+i*.08,1.95+S(t*3+i)*.05,TZ+.1,.07,.06,.07,'#ffffff',{mat:5,id:'esp',semSombra:1});
  return X(TX,.12+Math.abs(S(t*6.5))*.04,TZ,.1,{...E('banho','feliz','assustado'),me:[-.32,1.0+s*.1,.22],md:[.32,1.0-s*.1,.22],cab:[.05,S(t*3)*.2,S(t*6.5)*.06],boca:1,ex:'feliz'})}
 if(!ha('ninho')){const s=S(t*12);return X(TX+.1,.12,TZ,.75,{...E('pinguim','bravo','feliz'),tor:-.15,lado:-.12,md:[.55,.75+s*.12,.25],me:[-.30,.45,.35],cab:[0,.2,0],boca:.9})}
 const d=de('ninho');if(d<.45){const p=salto([TX,.12],[TX-1.45,0],d/.45,1.3);return X(p[0],p[1],mix(TZ,TZ+.85,d/.45),.2,{...pulo(t),ex:'assustado'},[TR(0,1,0),RZ(d/.45*6.283),TR(0,-1,0)])}
 tubo([TX-1.45,.62,TZ+.85],[TX-1.45,1.42,TZ+.85],.33,.36,'#f08aa8',{id:'toa'});return X(TX-1.45+S(t*46)*.02,0,TZ+.85,.35,tremer(t,E('ninho','triste','assustado'),{boca:.3}))}
// câmera: [evento, atraso, olho, alvo, abertura]
const CAM=[['ini',0,[1.5,2.2,11.8],[1.7,1.45,0],.54],['liga',.15,[3.4,2.1,7.4],[3.0,1.65,.3],.50],['congela',0,[3.3,2.3,7.0],[3.0,1.75,.4],.50],['balde',0,[-2.0,2.2,8.4],[-2.2,1.0,0],.50],['fundinho',0,[-2.6,1.9,6.6],[-3.0,1.3,.5],.48],
 ['cava',0,[-.4,.0,9.4],[-.5,-1.9,0],.50],['gerador',.25,[-2.4,-.2,15.6],[-2.2,-1.7,0],.58],['real',0,[-.3,-2.8,11.6],[-.4,-4.2,0],.52],['banho',.1,[2.2,2.2,7.8],[2.6,1.35,.2],.50],['pinguim',0,[3.8,1.6,9.8],[3.5,.95,0],.54],['ninho',.15,[1.5,1.8,8.8],[1.9,1.05,.3],.50]];
function camera(t){const Q=CAM.map(c=>evento(c[0])+c[1]);let i=0;for(let j=0;j<CAM.length;j++)if(TT>=Q[j]-.2)i=j;const A=n=>{const c=CAM[n],dv=clamp(TT-Q[n]+.2,0,4)*.15,s=n%2?1:-1;return[som(c[2],[s*dv,dv*.22,-dv*1.4]),[...c[3]]]};
 let[e,c]=A(i),q=i?io((TT-Q[i]+.2)/.52):1,f=CAM[i][4];if(q<1){const[a,b]=A(i-1);e=mixv(a,e,q);c=mixv(b,c,q);f=mix(CAM[i-1][4],f,q)}
 for(const n of['congela','cava','ninho']){const x=de(n);if(x>0&&x<1.2){const m=Math.exp(-x*3.2)*.09;e[1]+=S(t*61)*m;c[1]+=S(t*53)*m}}
 return{e,c,fov:f}}
function mundo(t){cenario(t);banheira(t);heroina(t);ladrao(t);const cam=R3&&R3._cam&&R3._thumb?R3._cam:camera(t),f=prof();return{cam,noite:0,neb:[.90,.94,.985],furos:f<-.02?[[WA,WB,f,WZ]]:[],lamp:[0,0,0,0]}}
const relogio=t=>{if(!entre('banho','pinguim'))return;const u=clamp((t-evento('banho')-.3)/Math.max(.5,dur('banho','pinguim')-.5)),s=Math.round(120*(1-u)),txt=`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;letreiro(txt,430,118,s<30?'#ff6a57':'#bfeeff',1)};
window.sobre=(t,cm)=>{const J=[['ini','congela','BANHO QUENTE','#fffaf0',250,96,.1],['ini','congela','NA ANTÁRTIDA?','#F8CC54',370,140,.35],['congela','balde','CONGELOU!','#bfeeff',300,140],['balde','fundinho','NEVE NO BALDE','#fffaf0',300,110],['fundinho','cava','SÓ ISSO?!','#ff6a57',300,150],
 ['cava','gerador','CAVA!','#F8CC54',300,160],['gerador','real','CALOR DO GERADOR','#ffb27a',300,96],['real','banho','É REAL!','#7fe08a',290,150],['real','banho','POLO SUL · POÇO NO GELO','#fffaf0',400,54,.4],['banho','pinguim','BANHO QUENTE!','#F8CC54',290,120],['pinguim','ninho','LADRÃO!','#ff6a57',300,160],['ninho',null,'VIROU NINHO!','#F8CC54',300,140]];
 for(const[a,b,x,c,y,z,at]of J){const i=evento(a)+(at||.1),f=b?evento(b)-.05:R3.total-.4;if(t>=i&&t<f)letreiro(x,y,z,c,(t-i)/.38,(t-f+.15)/.15)}relogio(t);
 const cl=Math.max(clamp(1-t/.14),R3?clamp((t-R3.total+.12)/.12):0);if(cl>0){g.fillStyle=`rgba(235,248,255,${cl})`;g.fillRect(0,0,W,H)}};
window.capa=(t,cm)=>{letreiro('BANHO QUENTE',215,112,'#fffaf0',9);letreiro('NA ANTÁRTIDA?',365,170,'#F8CC54',9)};
