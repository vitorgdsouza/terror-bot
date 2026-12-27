// VIDA: camada de mola por cima do motor.js (27/12, pedido do Vitor: mais dinâmica, câmera, animação e expressões).
// Carregar DEPOIS das cenas. Braços, tronco, cabeça e cabelo passam do ponto e assentam sozinhos; toda troca de humor tem bounce de 0,40 s.
const VD={};let VT=-9,VDT=0,VPL=null;
const tempo=(t,plano)=>{const d=t-VT;if(d<-1e-6||d>.2||plano!==VPL)for(const k in VD)delete VD[k];VDT=Math.max(0,Math.min(.1,d));VT=t;VPL=plano};
const estado=id=>VD[id]||(VD[id]={m:{},hum:null});
function mola(id,n,alvo,w=21,z=.42){const m=estado(id).m,s=m[n]||(m[n]={x:alvo,v:0,t:VT});if(s.t!==VT){const h=VDT/4;for(let i=0;i<4;i++){s.v+=(w*w*(alvo-s.x)-2*z*w*s.v)*h;s.x+=s.v*h}s.t=VT}return s.x}
const pula=k=>{k=clamp(k);const c=2.4;return 1+(c+1)*(k-1)**3+c*(k-1)**2};
const _boneco=boneco,_rosto=rosto,_cabeca=cabeca;
boneco=function(id,P,t){if(P.seco||P.rot)return _boneco(id,P,t);const st=estado(id),x=P.xm??P.x,y=P.ym??P.y;if(st.px!=null&&Math.hypot(x-st.px,y-st.py)>420){delete VD[id];return boneco(id,P,t)}
 if(st.tp!==VT){st.vx=VDT&&st.px!=null?(x-st.px)/VDT:0;st.vy=VDT&&st.py!=null?(y-st.py)/VDT:0;st.px=x;st.py=y;st.tp=VT}
 const br=(P.br||PADRAO.br).map((a,i)=>mola(id,'b'+i,a,i%2?19:23,i%2?.36:.44)),f=P.F?.boca==='fala'||P.F?.boca==='grito'?(P.F.fala??.9):0,vel=clamp((st.vx||0)*(P.dir||1)/1100,-1,1),
  sq=mola(id,'sq',(P.sq??1)+f*.028+clamp(-(st.vy||0)/7000,-.12,.12),24,.3),inc=mola(id,'inc',(P.inc||0),17,.38),cab=mola(id,'cab',(P.cab||0)-f*.045,18,.34),vx=mola(id,'vx',P.vx??0,24,.55),sw=mola(id,'sw',(P.sw||0)-vel*.75-(P.inc||0)*.4,10,.24);
 no(P.x,P.y,[1/Math.sqrt(Math.max(.4,sq)),sq],0,()=>_boneco(id,{...P,x:0,y:0,br,inc,cab,vx:clamp(vx,-1.05,1.05),sw},t))};
// expressão: a antiga achata (0,10 s), a nova entra, passa do ponto e assenta (0,30 s)
rosto=function(id,F,vx,t){const st=estado(id),h=F.hum||'normal';if(st.hum==null)st.hum=st.ant=h,st.th=-9;else if(st.hum!==h){st.ant=st.hum;st.hum=h;st.th=VT}const e=VT-st.th;let G={...F};
 if(e<.4){const A=HUM[st.ant],B=HUM[h],v=e<.1,q=v?0:pula((e-.1)/.3),k=v?1-.88*e/.1:.12+.88*q;G.ab=(v?A.ab:(F.ab??B.ab))*k;G.sob=mix(A.sob,F.sob??B.sob,q)+(v?e*70:0);G.ang=mix(A.ang,F.ang??B.ang,q);if(!F.boca&&v)G.boca=A.boca}
 if(F.fala>.3)G.sob=(G.sob??HUM[h].sob)-9*F.fala;const i=Math.floor(t*1.7+id.length*3);G.ox=clamp((F.ox??vx*.6)+(rnd(i)-.5)*.16,-1.1,1.1);
 _rosto(id,G,vx,t);
 if(F.boch>.02){const E=ELENCO[id],[w,hh]=E.cab,m=1+.10*Math.sin(t*19);for(const s of[-1,1])oval(vx*w*.3+s*w*.56,hh*.5,w*.40*F.boch*(s>0?m:2-m),hh*.34*F.boch*(s>0?m:2-m),E.pele,6);no(vx*w*.34,hh*.56+Math.sin(t*19)*2,1,0,()=>{oval(0,0,13,8,'#6e1f2e',5);if(F.resto)poli([[-14,-4],[14,-4],[10,14],[-9,15]],'#e79a3c',5)})}};
cabeca=function(id,F,vx,c,sw,t){const st=estado(id),e=VT-(st.th??-9),k=e<.4?Math.sin(e/.4*Math.PI*2)*.07*(1-e/.4):0;no(0,0,[1+k,1-k],0,()=>_cabeca(id,F,vx,c,sw,t))};
// câmera na mão + chaves com chegada em mola: ks=[t,x,y,z,rot,dur]
function camKs(t,ks){let c=ks[0].slice(1,5);for(let i=1;i<ks.length;i++){const k=ks[i],d=k[5]||.35;if(t<k[0])break;const u=clamp((t-k[0])/d),q=k[6]?u*u*(3-2*u):u<1?1-(1-u)**3*(1-u*2.2*(1-u)):1;c=c.map((v,j)=>mix(v,k[j+1],q))}return[c[0]+Math.sin(t*1.7)*5+Math.sin(t*3.9)*2.5,c[1]+Math.cos(t*1.3)*5+Math.sin(t*4.7)*2.5,c[2],c[3]+Math.sin(t*1.1)*.007]}
// desfoque de movimento: n amostras por quadro quando a câmera corre
const _ac=document.createElement('canvas');_ac.width=W;_ac.height=H;const _ag=_ac.getContext('2d');
function comBorrao(t,n,f){if(n<2)return f(t);const g0=g;for(let k=0;k<n;k++){g=_ag;f(t+k/n/24*.8);g=g0;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1/(k+1);g.drawImage(_ac,0,0)}g.globalAlpha=1}
// linhas de impacto e raios
function linhasImpacto(x,y,t,cor,n=26,r0=430){const s=Math.floor(t*14);no(x,y,1,0,()=>{for(let i=0;i<n;i++){const a=i/n*6.283+rnd(i+s)*.2,r=r0+rnd(i*3+s)*160,b=.012+rnd(i+s*2)*.03;poli([[Math.cos(a)*r,Math.sin(a)*r],[Math.cos(a-b)*1500,Math.sin(a-b)*1500],[Math.cos(a+b)*1500,Math.sin(a+b)*1500]],cor,0)}})}
function raios(x,y,t,c,al){g.save();g.globalAlpha=al;no(x,y,1,t*.35,()=>{for(let i=0;i<12;i++){const a=i*.5236;poli([[0,0],[Math.cos(a)*1900,Math.sin(a)*1900],[Math.cos(a+.26)*1900,Math.sin(a+.26)*1900]],c,0)}});g.restore()}
