// Direção: transforma o roteiro (com os tempos das palavras) em câmera, atuação, legendas e placares.
let NOITE=0,INIG=null,INILG=null,INIMG=null,R,CEN,INI,INIL,INIM,HER,ALI,ALIL,horda=[],bando=[],FONTE_OK=false;
const esc=t=>t.toUpperCase();
async function iniciar(rot){R=rot;const f=new FontFace('Bloco',`url(${rot.fonte})`);await f.load();document.fonts.add(f);
 CEN=montarCenario(R.ambiente||'fazenda');
 const iv=R.inimigo.visual||{},hv=R.heroi.visual||{},av={...hv};delete av.chapeu;
 INI=malha(R.inimigo.bicho,iv,'multidao');INIL=malha(R.inimigo.bicho,iv,1);INIM=malha(R.inimigo.bicho,iv,2);HER=malha(R.heroi.bicho,hv);if(R.inimigo.brilho_uv){const g={...iv,uv:1};INIG=malha(R.inimigo.bicho,g,'multidao');INILG=malha(R.inimigo.bicho,g,1);INIMG=malha(R.inimigo.bicho,g,2)}ALI=malha(R.heroi.bicho,av,'multidao');ALIL=malha(R.heroi.bicho,av,true);
 const e=INI.esp*(R.inimigo.escala||1),r=rnd(3),n=R.inimigo.na_tela||9000,larg=Math.ceil(Math.sqrt(n));
 for(let j=0;j<n/larg;j++)for(let i=0;i<larg;i++)horda.push([(i-larg/2+.5+(j%2)*.5)*e+(r()-.5)*e*.35,0,-(j*e*1.05)+(r()-.5)*e*.3,(r()-.5)*.3,(R.inimigo.escala||1)*(.9+r()*.22),r()*6.28,1,(r()-.5)*.22]);
 const b=ALI.esp*(R.heroi.escala||1);for(let k=0;k<1000;k++){const fila=Math.floor((Math.sqrt(8*k+1)-1)/2),q=k-fila*(fila+1)/2;bando.push([(q-fila/2)*b*1.05+(r()-.5)*b*.3,0,b*1.1+fila*b*.95+(r()-.5)*b*.25,Math.PI+(r()-.5)*.35,(R.heroi.escala||1)*(.82+r()*.2),r()*6.28,0,(r()-.5)*.14])}
 bando.sort((a,b)=>Math.hypot(a[0],a[2])-Math.hypot(b[0],b[2]));return R.total}
// ---------- tempo das palavras
const lim=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
function quando(c,p,def=0){if(typeof p==='number')return p;const w=(c.palavras||[]).find(x=>lim(x.t)===lim(p));return w?w.i:def}
// ---------- atuação
function pose(m,a,t,o={}){const rot={},des={},esc={};const pis=((t+.7)%3.1)<.13?1:0;let palp=pis?-1:(o.palp??.0);
 const R0=(k,v)=>rot[k]=v;const ave=R.heroi.bicho&&m===HER;
 R0(5,[Math.sin(t*2.1)*.04+(o.cab?.[0]||0),Math.sin(t*1.1)*.06+(o.cab?.[1]||0),o.cab?.[2]||0]);R0(7,[Math.sin(t*2)*.05,Math.sin(t*2.6)*.14,0]);
 let boca=o.boca||0;R0(6,[boca,0,0]);if(o.orelha)R0(10,[o.orelha,0,0]); // orelha: abaixa as orelhas (pivô 10) para trás
 if(a==='brava'){palp=pis?-1:-.26;R0(5,[.1,0,Math.sin(t*22)*.012])}
 if(a==='mastiga'){R0(6,[.1+.16*Math.abs(Math.sin(t*9)),0,0]);palp=pis?-1:-.3}
 if(a==='grita'){R0(6,[.55+.1*Math.sin(t*30),0,0]);R0(5,[-.28,Math.sin(t*20)*.03,0]);R0(8,[0,0,-.8-.4*Math.sin(t*26)]);R0(9,[0,0,.8+.4*Math.sin(t*26)])}
 if(a==='bate_asa'){R0(8,[0,0,-.7-.6*Math.sin(t*24)]);R0(9,[0,0,.7+.6*Math.sin(t*24)])}
 if(a==='esforco'){const k=.5+.5*Math.sin(t*26);des[0]=[0,-.16,0];esc[0]=[1.1+.03*k,.86-.03*k,1.06];palp=-.8;R0(5,[.15,0,Math.sin(t*40)*.03]);R0(8,[0,0,-.35]);R0(9,[0,0,.35])}
 if(a==='dorme'){des[0]=[0,-.42,0];palp=-1;R0(5,[.35+.05*Math.sin(t*2),0,.12]);des[1]=[0,0,.3];des[2]=[0,0,.3];if(m.sono){des[0]=[0,0,0];des[1]=des[2]=[0,0,0];R0(5,[.17+.04*Math.sin(t*2),0,.1])}}
 if(a==='danca'){des[0]=[Math.sin(t*9)*.12,Math.abs(Math.sin(t*9))*.12,0];R0(5,[0,Math.sin(t*9)*.4,Math.sin(t*9)*.15]);R0(8,[0,0,-.6-.5*Math.sin(t*18)]);R0(9,[0,0,.6+.5*Math.sin(t*18)])}
 if(a==='esconde'){des[0]=[0,-.28,0];palp=.1;R0(5,[.3,Math.sin(t*3)*.08,0]);R0(7,[-.35,2.5,0]);o.olhar=[Math.sin(t*2)>0?1:-1,-.3]} // panda-vermelho: se agacha e enrola o rabo na frente
 if(a==='susto'){palp=.25;R0(5,[-.12,Math.sin(t*34)*.03,0]);esc[12]=[1,1,1]}
 if(m.sono&&a!=='susto'&&a!=='grita'&&palp>-.16)palp=-.16; // preguiça: olho sempre meio fechado
 if(palp<0)esc[11]=[1,1-3.3*palp,1];else des[11]=[0,palp*.3,-.03];
 if(o.olhar)des[12]=[o.olhar[0]*.05,o.olhar[1]*.05,0];
 return matrizes(m,rot,des,esc)}
// ---------- desenho 3D
const _b=new Float32Array(8*20000);
function lote(P,m,lista,pm,vel){if(!lista.length)return;let n=0;for(const i of lista){_b.set([i[0],i[1],i[2],i[3],i[4],i[5],i[6],i[7]],n*8);n++;if(n>=20000)break}
 gl.bindVertexArray(m.vao);gl.bindBuffer(gl.ARRAY_BUFFER,m.ib);gl.bufferData(gl.ARRAY_BUFFER,_b.subarray(0,n*8),gl.DYNAMIC_DRAW);gl.uniformMatrix4fv(P.u.P,false,pm);gl.uniform1f(P.u.vel,vel);gl.drawArraysInstanced(gl.TRIANGLES,0,m.n,n)}
const IDM=new Float32Array(Array(16).fill(M.id()).flat());
function mundo(t,cam,atores){ // cam:{e,c,fov}; atores:[{m,lod,lista,pm,vel}]
 const{e,c}=cam,th=CEN.th,sol=(()=>{const v=cam.sol?cam.sol:th.lar==='acacias'?[-.5,.55,-.55]:[-.45,.8,-.42],l=Math.hypot(...v);return v.map(x=>x/l)})();
 const d=Math.hypot(e[0]-c[0],e[1]-c[1],e[2]-c[2]),raio=clamp(cam.raio||d*1.25,9,150),V=M.olhar(e,c,[Math.sin(cam.rol||0),Math.cos(cam.rol||0),0]),VP=M.mul(M.persp(cam.fov*Math.PI/180,W/H,.12,2600),V);
 const cs=cam.sombra||c,L=M.mul(M.orto(raio,1,raio*5),M.olhar([cs[0]+sol[0]*raio*2.4,cs[1]+sol[1]*raio*2.4,cs[2]+sol[2]*raio*2.4],cs));
 const f=[c[0]-e[0],c[1]-e[1],c[2]-e[2]].map(x=>x/d);
 const lotes=[];for(const a of atores){if(!a.lod){lotes.push(a);continue}const p=[],q=[],mi=[];const lim2=a.perto||28;for(const i of a.lista){const x=i[0]-e[0],y=-e[1],z=i[2]-e[2],pr=x*f[0]+y*f[1]+z*f[2],D=Math.hypot(x,y,z);if(D>(cam.longe||700))continue;
   if(D>14){const w=VP[3]*i[0]+VP[7]*2+VP[11]*i[2]+VP[15],sx=(VP[0]*i[0]+VP[4]*2+VP[8]*i[2]+VP[12])/w,sy=(VP[1]*i[0]+VP[5]*2+VP[9]*i[2]+VP[13])/w,mg=1+9/D*3;if(w<0||Math.abs(sx)>mg||Math.abs(sy)>mg)continue}
   (D<lim2?p:a.mini&&D>a.longeMini?mi:q).push(i)}lotes.push({...a,lista:p},{...a,m:a.lod,lista:q,longe:1});if(mi.length)lotes.push({...a,m:a.mini,lista:mi.map(i=>[...i.slice(0,6),0,i[7]]),pm:IDM,longe:2})}
 gl.useProgram(P1.p);const u=P1.u;gl.uniform1f(u.T,t);gl.uniformMatrix4fv(u.VP,false,VP);gl.uniformMatrix4fv(u.LVP,false,L);gl.uniform3fv(u.sol,sol);gl.uniform3fv(u.olho,e);const NT=[1-.88*NOITE,1-.86*NOITE,1-.66*NOITE],cb=cor(th.ceuB).map((x,i)=>x*1.12*NT[i]*(1-.1*NOITE));gl.uniform3fv(u.ceuB,cb);
 const lz=cor(th.luz||'#fff3dc');gl.uniform3fv(u.luz,lz.map((x,i)=>x*1.55*(1-.8*NOITE)));gl.uniform3fv(u.amb,cor('#b8d0ee').map((x,i)=>x*.86*[1-.55*NOITE,1-.6*NOITE,1-.2*NOITE][i]));gl.uniform2f(u.nev,cam.nev?.[0]??110,cam.nev?.[1]??1900);gl.uniform1f(u.smRes,SMR);
 gl.enable(gl.DEPTH_TEST);gl.bindFramebuffer(gl.FRAMEBUFFER,smF);gl.viewport(0,0,SMR,SMR);gl.clear(gl.DEPTH_BUFFER_BIT);gl.uniform1i(u.sombra,1);gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(2,4);
 gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,null);gl.uniform1i(u.SM,1);
 for(const a of lotes)if(a.longe!==2||raio>=60)lote(P1,a.m,raio>=60&&a.longe?a.lista.slice(0,6000):a.lista,a.pm,a.vel);lote(P1,CEN.m,[[0,0,0,0,1,0,0,0]],IDM,0);
 gl.disable(gl.POLYGON_OFFSET_FILL);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniform1i(u.sombra,0);gl.bindTexture(gl.TEXTURE_2D,smT);
 for(const a of lotes)lote(P1,a.m,a.lista,a.pm,a.vel);lote(P1,CEN.m,[[0,0,0,0,1,0,0,0]],IDM,0);
 gl.useProgram(P2.p);gl.depthFunc(gl.LEQUAL);gl.uniform3fv(P2.u.a,cor(th.ceu).map((x,i)=>x*NT[i]));gl.uniform3fv(P2.u.b,cb);gl.uniform3fv(P2.u.sol,sol);gl.uniform3f(P2.u.X,V[0],V[4],V[8]);gl.uniform3f(P2.u.Y,V[1],V[5],V[9]);gl.uniform3f(P2.u.Z,V[2],V[6],V[10]);gl.uniform1f(P2.u.asp,W/H);gl.uniform1f(P2.u.tf,Math.tan(cam.fov*Math.PI/360));gl.drawArrays(gl.TRIANGLES,0,3);
 cam.VP=VP}
function naTela(cam,p){const v=cam.VP,w=v[3]*p[0]+v[7]*p[1]+v[11]*p[2]+v[15];return[(1+(v[0]*p[0]+v[4]*p[1]+v[8]*p[2]+v[12])/w)*W/2,(1-(v[1]*p[0]+v[5]*p[1]+v[9]*p[2]+v[13])/w)*H/2]}
// ---------- planos de câmera. k = 0..1 dentro da cena, s = segundos
const uma=(y,o={})=>[[o.x||0,o.y||0,o.z||0,y,(R.heroi.escala||1)*(o.e||1),0,0,0]];
function exercito(t,dist,anda=1){const z0=-dist,v=INI.esp*.32*(R.inimigo.escala||1);const uv=NOITE>.5&&INIG;return{m:uv?INIG:INI,lod:uv?INILG:INIL,mini:uv?INIMG:INIM,longeMini:INI.esp*16*(R.inimigo.escala||1),lista:horda.map(i=>[i[0],0,i[2]+z0,i[3],i[4],i[5],anda,i[7]]),pm:pose(INI,'',t,{boca:.18+.14*Math.sin(t*3),palp:-.35}),vel:INI.passo}}
function aliados(t,n,s=1,entra=null){return{m:ALI,lod:ALIL,perto:22,lista:bando.slice(0,Math.floor(n)).map((i,q)=>{let y=0,e=i[4];if(entra){const k=salta((t-entra(q))/.45);e*=Math.max(.01,k);y=Math.max(0,1-k)*2.5}return[i[0],y+Math.abs(Math.sin(t*6+i[5]))*.05,i[2],i[3],e,i[5],0,i[7]]}),pm:pose(ALI,'',t+.4,{palp:-.2}),vel:9}}
function plano(c,s,k,t){const hh=Math.max(HER.alt,HER.esp*.75)*(R.heroi.escala||1),ih=Math.max(INI.alt,INI.esp*.72)*(R.inimigo.escala||1),ie=INI.esp*(R.inimigo.escala||1),nb=c._bando0??0;const h=(y,a,o)=>({m:HER,lista:uma(y,o),pm:pose(HER,a||'',t,o),vel:0});
 switch(c.plano){
 case'enxame':{const a=suave(k);return{cam:{e:[mix(-4,3,k),mix(ih*9,ih*4.2,a),mix(ie*1.5,-ie*2.5,k)],c:[0,0,mix(-ie*10,-ie*9,k)],fov:52,raio:110,sombra:[0,0,-ie*6],perto:60},a:[{...exercito(t,ie*1.5),perto:ie*3.2}]}}
 case'horizonte':{return{cam:{e:[mix(-ie*.5,ie*.25,k),ih*.34*(c.alto||1),mix(2,-ie*.2,k)],c:[mix(ie*.2,0,k),ih*.62,-ie*3],fov:58,raio:55,sombra:[0,0,-ie*2]},a:[{...exercito(t,ie*1.2),perto:ie*3}]}}
 case'boca':{const i=horda.reduce((a,b)=>Math.abs(b[0])+Math.abs(b[2])<Math.abs(a[0])+Math.abs(a[2])?b:a),z=-ie*1.2+i[2],y=ih*(c.boca_y||.76);const x=exercito(t,ie*1.2,0);const ore=c.orelha?-1.15*suave((s-quando(c,c.orelha,c.dur*.5))/.35):0;x.pm=pose(INI,'',t,{boca:c.orelha?.03:.12+.5*suave((k-.35)*3),palp:c.orelha?-.15:-.45,cab:[-.05,0,0],orelha:ore});x.perto=ie*2.4;return{cam:{e:[i[0]+mix(ih*.42,ih*.2,suave(k))*(c.boca_dist||1),y+ih*.06,z+mix(ih*1.9,ih*1.28,suave(k))*(c.boca_dist||1)],c:[i[0],y,z+ih*.4],fov:50,raio:22},a:[x]}}
 case'heroi_frente':{const z=suave(k),af=c.afasta||1;return{cam:{e:[mix(.5,.15,z)*hh*af,mix(.62,.86,z)*hh*(c.alvo||1),-mix(2.7,1.75,z)*hh*af],c:[0,hh*.8*(c.alvo||1),0],fov:44,raio:14},a:[h(Math.PI,c.atua,{olhar:[0,0]}),{...aliados(t,Math.min(nb,420)),perto:9}]}}
 case'heroi_lado':{return{cam:{e:[mix(-2.9,-2.4,k)*hh,hh*.75,mix(-1.3,-1.7,k)*hh],c:[0,hh*.62,-hh*.12],fov:40,raio:14},a:[h(Math.PI-.25,c.atua),aliados(t,nb)]}}
 case'heroi_lar':{const a=suave(k);return{cam:{e:[mix(1.2,-1.6,a)*hh,mix(1.6,2.6,a)*hh,mix(-3.4,-5.4,a)*hh],c:[hh*.5,hh*.9,mix(2,4,a)*hh],fov:52,raio:34},a:[h(Math.PI+.3,c.atua),aliados(t,nb)]}}
 case'cerco':{const a=suave(k),z=mix(ie*2.6,ie*1.3,k);return{cam:{e:nb?[mix(.9,.3,a)*hh,mix(3.7,3.1,a)*hh,mix(6.4,5.4,a)*hh]:[mix(1.3,.7,a)*hh,mix(1.2,1,a)*hh,mix(3.6,2.7,a)*hh],c:[0,nb?hh*1.2:hh*1.15,-ie*.8],fov:55,raio:70,sombra:[0,0,-ie*1.2]},a:[h(Math.PI,c.atua),{...exercito(t,z),perto:ie*3.5},aliados(t,nb)].slice(0,nb?3:2)}}
 case'orbita':{const a=mix(c.de??1.9,c.ate??.9,suave(k)),r=hh*2.5;return{cam:{e:[Math.sin(a)*r,hh*.85,Math.cos(a)*r],c:[0,hh*.62,-hh*.2],fov:46,raio:40,sombra:[0,0,-ie]},a:[h(Math.PI,c.atua),{...exercito(t,ie*2.4),perto:ie*3},aliados(t,nb)]}}
 case'poster':{return{cam:{e:[.35*hh,mix(.72,.66,k)*hh,mix(2.75,2.5,k)*hh],c:[0,hh*1.22,-hh*.5],fov:58,raio:60,sol:[.45,.75,.6],sombra:[0,0,-ie*.8]},a:[h(.08,c.atua||'susto'),{...exercito(t,ie*.95),perto:ie*3},...(c.fedor?fedor(t,2,-6,-ie*9.5,1.7).map(l=>({...l,lista:l.lista.slice(0,680)})):[])]}}
 case'marcha':{return{cam:{e:[mix(-ie,ie*.4,k),ih*2.3,mix(ie*1.4,ie*.6,k)],c:[0,0,-ie*5],fov:55,raio:85,sombra:[0,0,-ie*4]},a:[{...exercito(t,ie*.3-0*k),perto:ie*3}]}}
 case'recruta':{const m=c._marcos||[];const n=m.reduce((q,x)=>s>=x.i?q+x.n:q,nb);const ent=q=>{let ac=nb;for(const x of m){if(q<ac+x.n)return c.inicio+x.i+(q-ac)*Math.min(.08,.9/x.n);ac+=x.n}return 0};const a=suave(s/ c.dur);
   return{cam:{e:[mix(1,-.8,a)*hh,mix(1.5,2.9,a)*hh,-mix(4.2,6.2,a)*hh],c:[0,mix(.95,.5,a)*hh,mix(0,2.2,a)*hh],fov:52,raio:30},a:[h(Math.PI,c.atua||(m.some(x=>s>x.i&&s<x.i+.6)?'bate_asa':'')),aliados(t,n,1,ent)]}}
 case'planos':{return{cam:{e:[mix(-2,2,k)*hh,hh*6.6,mix(-1.2,-.2,k)*hh],c:[0,0,hh*2.3],fov:50,raio:22,rol:mix(-.1,.12,k)},a:[h(Math.PI,c.atua),aliados(t,nb)]}}
 case'frente_a_frente':{return{cam:{e:[mix(-3,2,k),mix(9,12,k),mix(9,12,k)],c:[0,4.2,-ie*1.6],fov:58,raio:75,sombra:[0,0,-ie]},a:[h(Math.PI),aliados(t,nb),{...exercito(t,ie*1.9,.6),perto:ie*3}]}}
 case'surpresa':{ // o herói faz força, sai de lado e revela o ovo (ou outro objeto) que se mexe
   const q=quando(c,c.revela,c.dur*.45),k2=suave((s-q+.15)/.5),ov=malha(c.objeto||'ovo'),e=(c.objeto_escala||1.05)*Math.max(.01,salta((s-q+.05)/.4)),tr=s>q+.9?Math.sin(t*38)*.05*((Math.sin(t*5)>-.2)?1:0):0,ab=c.abre?suave((s-quando(c,c.abre,c.dur*.8))/.35):0;
   const qr=c.rola?quando(c,c.rola,c.dur*.7):1e9,dz=s>qr?Math.pow(s-qr,1.6)*(c.rola_vel||2.2):0; // "rola": o objeto sai rolando para trás do herói (+z)
   const qd=c.derrete?quando(c,c.derrete,c.dur*.7):1e9,u=suave((s-qd)/1.8); // "derrete": o objeto baixa e espalha numa poça
   const pm=matrizes(ov,{0:[0,0,tr*(1-u)],5:[dz/((c.objeto_escala||1.05)*.5),0,0],10:[-.5*ab,0,.12*ab]},{10:[0,.42*ab,0]},c.derrete?{5:[1+.25*u,Math.max(.04,1-.94*u),1+.25*u]}:{});const a=[h(Math.PI-.35*k2,s<q?'esforco':'susto',{x:-.72*hh*k2,z:-.1,cab:[.1,s>q?-.45:0,0]}),{m:ov,lista:[[.4,0,-.1+dz,Math.PI,e,0,0,0]],pm,vel:0},aliados(t,nb)];
   if(c.derrete&&u>0)a.push({m:malha('poca'),lista:[[.4,0,-.1,0,e*(1.1+1.6*u),0,0,0]],pm:IDM,vel:0});
   if(ab>0.02)a.push({m:_filhote(),lista:[[.4,.5*e+.14*ab,-.1,Math.PI,.155*e,0,0,0]],pm:pose(INI,'',t,{palp:-.1,boca:.1}),vel:0});
   if(c.rola)return{cam:{e:[mix(.3,1.6,k2)*hh,hh*mix(1.05,1.9,k2),-mix(3,4.2,k2)*hh],c:[-.12*hh*k2,hh*.5,dz*.55],fov:mix(46,60,k2),raio:30},a};
   return{cam:{e:[mix(.3,.1,k2)*hh,hh*1.05,-mix(3,3.5,k2)*hh+ab*hh*.75],c:[-.12*hh*k2,hh*mix(.62,.5,Math.max(k2*.5,ab)),0],fov:mix(46,56,k2),raio:15},a}}
 }return plano2(c,s,k,t,{hh,ih,ie,nb,h})}
// planos da parte 2 (24/12): placar real, ninho, bomba de fedor, nariz, fuga, filhote e a mãe
const _r7=rnd(77),NUV=Array.from({length:900},()=>[_r7(),_r7(),_r7(),_r7()]);
function fedor(t,s,x,z,R=1){ // nuvem em cogumelo de blocos verdes; s = segundos desde o estouro
 if(s<0)return[];const L=[];NUV.forEach(([a,b,c,d],i)=>{const an=a*6.283,cres=suave(s/1.1),topo=i<520;let px,py,pz,e;if(topo){const u=Math.acos(2*b-1),r=(9+c*5)*cres*R;px=Math.sin(u)*Math.cos(an)*r*1.25;py=(15*cres+Math.cos(u)*r*.62)*R;pz=Math.sin(u)*Math.sin(an)*r*1.25;e=(1.7+d*1.9)}else if(i<680){const r=(2+c*2.2)*R;px=Math.cos(an)*r;pz=Math.sin(an)*r;py=b*15*cres*R;e=1.5+d*1.2}else{const r=(8+c*46*cres)*cres*R;px=Math.cos(an)*r;pz=Math.sin(an)*r;py=(1+b*3.4)*cres;e=1.6+d*1.8}
  L.push([x+px+Math.sin(t+i)*.4,Math.max(.4,py),z+pz,an+t*.3,e*R*salta(s*2.4),0,0,(d-.5)*.6])});return[{m:malha('bloco',{cor:'#9ad22c'}),lista:L,pm:IDM,vel:0}]}
const nevoa=(t,x,y,z,L,n=60)=>({m:malha('bloco',{cor:'#9ad22c'}),lista:NUV.slice(0,n).map(([a,b,c,d],i)=>[x+(a-.5)*L+Math.sin(t*.8+i)*.6,y+(b-.4)*L*.8+Math.sin(t+i*2)*.3,z+(c-.5)*L,i+t*.4,.16+d*.34,0,0,(d-.5)*.6]),pm:IDM,vel:0});
function bebe(t,x,z,yaw,o={}){return{m:malha(R.inimigo.bicho,{cor:'#8d78cf',cor2:'#ffb765'}),lista:[[x,Math.abs(Math.sin(t*7))*(o.pula?.22:.03),z,yaw,.235,0,0,.12]],pm:pose(INI,'',t,{palp:.12,boca:.12+.1*Math.abs(Math.sin(t*7)),cab:[o.olha??-.25,Math.sin(t*2)*.12,Math.sin(t*3)*.08]}),vel:0}}
const ESQ=[['#e8434f','#b52a38',-3,.5],['#3f8fe8','#2a63b0',-1.55,-.3],['#ffcf33','#dba115',1.55,-.3],['#ff8fc0','#dd5f98',3,.5]],GALO={cor:'#b5461f',cor2:'#1f6a55',crista:'#ff2f3f',galo:1};
function mamae(t,x,z,yaw,o={}){return{m:malha(R.inimigo.bicho,{cor:'#5a3f98',cor2:'#ff6fa3'}),lista:[[x,0,z,yaw,4.6,0,0,0]],pm:pose(INI,'',t,o),vel:0}}
function plano2(c,s,k,t,{hh,ih,ie,nb,h}){const cor2=q=>quando(c,q,0);switch(c.plano){
 case'chegada':{const m=c._marcos||[],n=m.reduce((q,x)=>s>=x.i?q+x.n:q,nb),ent=q=>{let ac=nb;for(const x of m){if(q<ac+x.n)return c.inicio+x.i+(q-ac)*Math.min(.06,.9/x.n);ac+=x.n}return 0};const a=suave(clamp(s/c.dur));
  return{cam:{e:[mix(1.5,-3,a)*hh,mix(1.7,8.2,a)*hh,-mix(4.4,9.5,a)*hh],c:[0,mix(.9,0,a)*hh,mix(0,8,a)*hh],fov:54,raio:mix(24,62,a),sombra:[0,0,mix(0,14,a)]},a:[h(Math.PI,m.some(x=>s>x.i&&s<x.i+.7)?'bate_asa':'grita'),{...aliados(t,n,1,ent),perto:14}]}}
 case'exercitos':{const a=suave(k);return{cam:{e:[mix(-5,1,a),mix(19,23,a),mix(29,33,a)],c:[0,-1,-ie*1.1],fov:58,raio:95,sombra:[0,0,-4]},a:[h(Math.PI,'bate_asa'),{...aliados(t,nb),perto:16},{...exercito(t,ie*2.4,.5),perto:ie*3}]}}
 case'nariz':{const i=horda.reduce((a,b)=>Math.abs(b[0])+Math.abs(b[2])<Math.abs(a[0])+Math.abs(a[2])?b:a),z=-ie*1.2+i[2],a=suave(k),x=exercito(t,ie*1.2,0);x.pm=pose(INI,'',t,{boca:.05,palp:-.2,olhar:[0,-1],cab:[-.12-Math.abs(Math.sin(t*7))*.09,0,0]});x.perto=ie*2.4;return{cam:{e:[i[0]+mix(-ih*.5,-ih*.16,a),ih*mix(.8,.92,a),z+mix(ih*1.75,ih*1.38,a)],c:[i[0],ih*.84,z+ih*.4],fov:44,raio:20},a:[x]}}
 case'ninho':{const a=suave(k),N=Math.floor(clamp(s/(c.dur*.62))*230),L=[];let q=0;for(let y=0;y<9&&q<N;y++){const n=11-y;for(let j=0;j<n&&q<N;j++)for(let i=0;i<n&&q<N;i++,q++)L.push([(i-(n-1)/2)*.72+((y*7+i)%3-.9)*.05,y*.62+Math.max(0,1-(N-q)/14)*3.2,-5.2+(j-(n-1)/2)*.72,i+j*2,.62,0,0,((i*3+j*5+y)%5-2)*.09])}
  const pod=c.apodrece?suave((s-quando(c,c.apodrece,c.dur*.6))/1.1):0;const lt=(b,l)=>({m:malha(b),lista:l,pm:IDM,vel:0});const al=aliados(t,nb);al.pm=pose(ALI,s<c.dur*.6?'esforco':'bate_asa',t);al.perto=24;
  return{cam:{e:[mix(-9,8,a),mix(5,7.4,a),mix(-15,-17,a)],c:[0,2.4,-3.4],fov:54,raio:34,sombra:[0,0,-2]},a:[h(Math.PI,s<c.dur*.6?'esforco':'grita',{x:-4.6,z:-4}),al,lt('ovo',pod<.5?L:[]),lt('ovopodre',pod>=.5?L:[]),...(pod>0?[nevoa(t,0,4.6,-5.2,7*pod+1,Math.floor(70*pod))]:[])]}}
 case'bomba':{const q0=quando(c,c.lanca,c.dur*.3),q1=quando(c,c.estoura,c.dur*.6),u=clamp((s-q0)/(q1-q0)),z=mix(-3,-58,u),y=s<q0?0:Math.sin(u*Math.PI)*24,s2=s-q1,tre=s2>0&&s2<.8?Math.sin(t*80)*.7*(1-s2/.8):0;
  const ex=exercito(t,ie*3.2,s2>0?0:.7);ex.perto=ie*2.6;if(s2>0)ex.pm=pose(INI,'',t,{boca:.5,palp:.3,cab:[-.3,Math.sin(t*22)*.1,0]});const bo={m:malha('bomba'),lista:s2<0?[[0,y,z,t*2,2.1,0,0,0]]:[],pm:matrizes(malha('bomba'),{5:[u*9,0,s<q0?Math.sin(t*50)*.05:0]}),vel:0};
  const seg=suave(u);return{cam:{e:[mix(-7,-3,seg)+tre,mix(4.6,15,seg)+tre*.5,mix(13,24,seg)+Math.max(0,s2)*4],c:[0,mix(3,s2>0?13:9,seg),mix(-6,-46,seg)],fov:56,raio:85,sombra:[0,0,-34],nev:[140,1900]},a:[h(Math.PI,s<q0?'brava':'festa'),{...aliados(t,nb),perto:20},ex,bo,...fedor(t,s2,0,-58)]}}
 case'nojo':{const i=horda.reduce((a,b)=>Math.abs(b[0])+Math.abs(b[2])<Math.abs(a[0])+Math.abs(a[2])?b:a),z=-ie*1.2+i[2],a=suave(k),x=exercito(t,ie*1.2,0),q=quando(c,c.braco,c.dur*.5),b=suave((s-q+.3)/.4);
  const rot={5:[-.1+Math.sin(t*3)*.05,Math.sin(t*13)*.16,Math.sin(t*9)*.05],6:[.3+.12*Math.sin(t*15),0,0],7:[0,Math.sin(t*6)*.25,0],8:[-1.5-.35*Math.sin(t*21),.3,0],9:[-1.5-.35*Math.cos(t*21),-.3,0]};x.pm=matrizes(INI,rot,{},{11:[1,3.4,1]});x.perto=ie*2.4;
  return{cam:{e:[i[0]+mix(ih*.5,ih*.34,b),ih*mix(.86,.72,b),z+mix(ih*1.9,ih*1.55,b)],c:[i[0],ih*mix(.8,.64,b),z+ih*.3],fov:50,raio:24},a:[x,nevoa(t,i[0],ih*.85,z+3.4,10,85)]}}
 case'fuga':{const q=Math.max(0,s-.35),v=q*q*7+q*10,ex=exercito(t,ie*1.6,1);ex.lista=ex.lista.map(i=>[i[0]+Math.sin(i[5])*q*2,0,i[2]-v*(1+.12*Math.sin(i[5]*3)),mix(i[3],Math.PI*(i[5]>3.1?1:-1),suave(s/.5)),i[4],i[5],1,i[7]]);ex.vel=INI.passo*2.6;ex.perto=ie*2.4;const al=aliados(t,nb);al.pm=pose(ALI,'danca',t);al.perto=20;const a=suave(k);
  return{cam:{e:[mix(-3.4,-1,a),mix(5,6.4,a),mix(11,14,a)],c:[0,3.4,-ie*1.5],fov:58,raio:80,sombra:[0,0,-14]},a:[h(Math.PI,'danca'),al,ex,nevoa(t,0,6,-ie*3.4,30,70)]}}
 case'filhote':{const a=suave(k),q=quando(c,c.nasceu,c.dur*.4),e=salta((s-q+.2)/.35),ov=malha('ovo'),r=[{m:HER,lista:uma(Math.PI-.55,{x:-1.05}),pm:pose(HER,s<q?'susto':'',t,{cab:[.1,.2,0],palp:s<q?0:-.12}),vel:0}];
  if(s<q-.2)r.push({m:ov,lista:[[.95,0,-.1,Math.PI,1.05,0,0,0]],pm:matrizes(ov,{0:[0,0,Math.sin(t*40)*.06]}),vel:0});else{const b=bebe(t,1,-.1,Math.PI+.6,{pula:1});b.lista[0][4]*=Math.max(.01,e);r.push(b,{m:malha('bloco',{cor:'#efe6d2'}),lista:NUV.slice(0,14).map(([x,y,z,d],i)=>[.95+(x-.5)*2.4,.08,-.1+(z-.5)*2,i,.14+d*.16,0,0,0]),pm:IDM,vel:0})}
  const al=aliados(t,nb);al.lista=al.lista.map(i=>[i[0],i[1],i[2]+3.4,i[3],i[4],i[5],0,i[7]]);return{cam:{e:[mix(.9,-.5,a),mix(2,1.7,a),-mix(7.4,6,a)],c:[0,.95,0],fov:46,raio:16},a:[...r,al]}}
 case'mae':{const q=c.surge!=null?quando(c,c.surge,c.dur*.4):-9,u=suave((s-q)/1.5),a=suave(k),M2=malha(R.inimigo.bicho,{cor:'#5a3f98',cor2:'#ff6fa3'}),T=s>q?Math.abs(Math.sin((s-q)*5.2))*.35*(1-u*.8):0;
  const mae={m:M2,lista:[[1.2,mix(-34,0,u),-56,0,4.6,0,0,0]],pm:pose(INI,'',t,{boca:.1+.35*suave((s-q-1.3)/.4),palp:-.2,cab:[.36,Math.sin(t*1.4)*.08,0]}),vel:0};const al=aliados(t,nb);al.pm=pose(ALI,'susto',t);
  return{cam:{e:[mix(.9,.3,a)+T,mix(3.2,2.5,a)+T,mix(9.8,8.8,a)],c:[mix(0,.6,u),mix(1.6,9.5,u),-20],fov:mix(50,64,u),raio:80,sombra:[0,0,-22]},a:[{m:HER,lista:uma(Math.PI,{x:-.9}),pm:pose(HER,'susto',t,{cab:[-.35*u,0,0]}),vel:0},bebe(t,.95,0,Math.PI,{olha:-.3-.3*u,pula:u>.5}),mae]}}
 // planos da parte 3 (24/12): esquadrão colorido, raio de fedor, filhote no meio, família e o galo titã
 case'esquadrao':{const a=suave(k),L=[];ESQ.forEach(([cor,cor2,x,z],i)=>{const q=c.entram?quando(c,c.entram[i],i*.5):-9,e=salta((s-q+.05)/.35);if(e<=0.01)return;const dd=s-q;L.push({m:malha('galinha',{cor,cor2}),lista:[[x,Math.max(0,1-dd*3)*3,z,Math.PI,Math.max(.01,e)*.98,0,0,0]],pm:pose(ALI,dd<.7?'grita':'brava',t+i*.3),vel:0})});
  const qj=c.jurema!=null?quando(c,c.jurema,c.dur*.7):-9,al=aliados(t,nb);al.lista=al.lista.map(i=>[i[0],i[1],i[2]+6,i[3],i[4],i[5],0,i[7]]);al.perto=20;
  return{cam:{e:[mix(-1.4,1,a),mix(1.6,2.2,a),-mix(13.6,14.6,a)],c:[0,1.9,1],fov:48,raio:28},a:[...(s>qj-.05?[h(Math.PI,s<qj+.8?'grita':'brava',{z:-1.1})]:[]),...L,al]}}
 case'raio':{const q=quando(c,c.lanca,c.dur*.3),u=clamp((s-q)/.55),a=suave(k),tre=s>q?Math.sin(t*70)*.06:0,L=[];const de=[0,1.5,-1.6],pa=[1.2,20,-38];
  if(s>q)for(let i=0;i<340;i++){const[x,y,z,d]=NUV[i],f=(x+t*1.6)%1;if(f>u)continue;const r=mix(.25,2.6,f),an=y*6.283+t*7;L.push([mix(de[0],pa[0],f)+Math.cos(an)*r*z,mix(de[1],pa[1],f)+Math.sin(an)*r*z,mix(de[2],pa[2],f),an,mix(.25,1.6,f)*(.7+d*.6),0,0,0])}
  const at=s-q>.55,m=mamae(t,1.2,-52,0,{cab:at?[-.3,Math.sin(t*15)*.2,0]:[.3,0,0],boca:at?.45:.15,palp:at?.2:-.42});const E=ESQ.map(([cor,cor2,x,z],i)=>({m:malha('galinha',{cor,cor2}),lista:[[x,0,z,Math.PI,.98,0,0,0]],pm:pose(ALI,s>q-.1?'grita':'brava',t+i*.3),vel:0}));
  return{cam:{e:[mix(-1.2,.2,a)+tre,mix(3,3.6,a)+tre,mix(12.5,14,a)],c:[.3,mix(7,10,a),-22],fov:62,raio:80,sombra:[0,0,-22]},a:[h(Math.PI,s>q-.1?'grita':'brava',{z:-1.1}),...E,m,{m:malha('bloco',{cor:'#9ad22c'}),lista:L,pm:IDM,vel:0},...(at?[nevoa(t,1.2,22,-34,16*suave((s-q-.5)/1),90)]:[])]}}
 case'brava':{const a=suave(k),q=c.ruge!=null?quando(c,c.ruge,c.dur*.6):1e9;return{cam:{e:[mix(13,8,a),mix(17,19,a),mix(-4,-9,a)],c:[1.2,mix(21,22.5,a),-42],fov:50,raio:70,sombra:[0,0,-40]},a:[mamae(t,1.2,-52,0,{boca:s>q?.62:.08,palp:-.22,cab:[s>q?-.05:.2,Math.sin(t*(s>q?16:1.6))*.05,0]})]}}
 case'meio':{const a=suave(k),q=c.entra!=null?quando(c,c.entra,c.dur*.2):-9,x=mix(5,0,suave((s-q)/.6));const b=bebe(t,x,-3.4,s<q+.6?-Math.PI/2:mix(0,Math.PI,suave((s-(c.vira!=null?quando(c,c.vira,c.dur*.7):1e9))/.3)),{pula:1,olha:-.3});b.lista[0][4]=.3;
  return{cam:{e:[mix(-2.4,-.8,a),mix(2,1.5,a),mix(4.6,3.4,a)],c:[.5,mix(5,6.6,a),-24],fov:64,raio:70,sombra:[0,0,-18]},a:[h(Math.PI,'susto',{x:-1.5,z:-1}),b,mamae(t,1.2,-46,0,{boca:.1,palp:.1,cab:[.45,Math.sin(t*1.5)*.06,0]})]}}
 case'familia':{const a=suave(k),q=c.senta!=null?quando(c,c.senta,c.dur*.4):-9,u=suave((s-q)/.5),tre=s>q+.3&&s<q+.9?Math.sin(t*70)*.16:0;const m=mamae(t,mix(9,4.6,u),mix(-34,13,u),Math.PI*u,{boca:.12,palp:.1,cab:[.2,-.35*u,.08]});m.lista[0][1]=u<1?Math.sin(u*Math.PI)*4:0;m.lista[0][4]=2.3;const al=aliados(t,nb);al.pm=pose(ALI,'danca',t);al.perto=20;al.lista=al.lista.map(i=>[i[0]-3,i[1],i[2]+3,i[3],i[4],i[5],0,i[7]]);
  const b=bebe(t,1.5,-1.6,Math.PI,{pula:1});b.lista[0][4]=.3;return{cam:{e:[mix(-1,0,a)+tre,mix(3.6,3,a)+tre,-mix(17,19,a)],c:[1.6,mix(5.4,6,a),0],fov:62,raio:40},a:[h(Math.PI,'danca',{x:-1.2,z:-1.4}),b,al,m]}}
 case'galo':{const q=c.surge!=null?quando(c,c.surge,c.dur*.5):-9,u=suave((s-q)/1.3),a=suave(k),T=s>q?Math.abs(Math.sin((s-q)*5.4))*.4*(1-u*.8):0,qc=c.canta!=null?quando(c,c.canta,c.dur*.8):1e9,g2=malha('galinha',GALO);
  const G={m:g2,lista:[[-3,mix(-44,0,u),-46,0,13,0,0,0]],pm:pose(g2,s>qc&&s<qc+1.4?'grita':'brava',t),vel:0};const b=bebe(t,1.7,-.6,Math.PI,{pula:u<.5,olha:-.5*u});b.lista[0][4]=.3;const m=mamae(t,12,-9,Math.PI-.25,{boca:.2,palp:.25,cab:[-.15*u,0,0]});m.lista[0][4]=2.3;
  return{cam:{e:[mix(.8,.2,a)+T,mix(3.2,2.6,a)+T,mix(11,10,a)],c:[mix(0,-.6,u),mix(3,11.5,u),-20],fov:mix(52,66,u),raio:85,sombra:[0,0,-22]},a:[h(Math.PI,'susto',{x:-1,cab:[-.35*u,0,0]}),b,m,G]}}
 // parte nova (25/12): um gigante sobe de dentro da lagoa ATRÁS do herói (ex.: a bisavó megatério). "gigante": bicho do ELENCO,
 // "surge": palavra em que começa a subir, "ruge": palavra em que abre a boca, "gigante_escala" (padrão 5), "gigante_z" (padrão 16)
 case'gigante':{const q=c.surge!=null?quando(c,c.surge,c.dur*.3):-9,u=suave((s-q)/1.4),a=suave(k),T=s>q?Math.abs(Math.sin((s-q)*5))*.3*(1-u*.8):0,qr=c.ruge!=null?quando(c,c.ruge,c.dur*.7):1e9,G=malha(c.gigante||'megaterio'),ge=c.gigante_escala||5,gz=c.gigante_z??16;
  const gig={m:G,lista:[[0,mix(-G.alt*ge*1.1,0,u),gz,Math.PI,ge,0,0,0]],pm:pose(G,'',t,{boca:s>qr?.4+.12*Math.sin(t*9):.06,palp:s>qr?.1:-.3,cab:[s>qr?-.25:.3-.3*u,Math.sin(t*1.3)*.07,0]}),vel:0};const al=aliados(t,nb);al.pm=pose(ALI,'susto',t);al.perto=22;
  const gota={m:malha('bloco',{cor:'#7cc8ec'}),lista:u>0&&u<1?NUV.slice(0,60).map(([x,y,z,d],i)=>[(x-.5)*ge*3,Math.max(.3,u*ge*2.4*(.4+y)),gz+(z-.5)*ge*1.6,i+t,.25+d*.4,0,0,0]):[],pm:IDM,vel:0};
  return{cam:{e:[mix(1.8,.9,a)*hh+T,mix(1.1,1.5,a)*hh+T,-mix(4.4,5.6,a)*hh],c:[0,mix(.7*hh,G.alt*ge*.55,u),mix(0,gz,u)],fov:mix(50,64,u),raio:mix(20,60,u),sombra:[0,0,gz*.6]},a:[h(Math.PI,'susto',{cab:[-.3*u,0,0]}),al,gig,gota]}}
 case'desertor':{ // 26/12: UM inimigo sai da fila (com visual próprio, ex. capa) e para do lado do herói, virado para o exército
  const q=c.sai!=null?quando(c,c.sai,c.dur*.15):c.dur*.15,dd=c.anda_dur||c.dur*.42,u=clamp((s-q)/dd),w=suave(u),vira=suave((s-q-dd)/.6),D=malha(R.inimigo.bicho,{...(R.inimigo.visual||{}),...(c.desertor_visual||{capa:1})});
  const z0=-ie*2.2,x1=hh*(c.lado??2.6),px=mix(0,x1,suave(clamp(u*1.6-.5))),pz=mix(z0+ie*.2,-hh*.3,w),anda=u>0&&u<1?1:0,yaw=mix(Math.atan2(px-0,1)*0,Math.PI,vira);
  const des={m:D,lista:[[px,0,pz,yaw,(R.inimigo.escala||1),0,anda,0]],pm:pose(D,'',t,{boca:.08,palp:-.2,cab:[.05,vira>.5?Math.sin(t*1.5)*.08:0,0]}),vel:anda?D.passo:0};
  const ex=exercito(t,ie*2.2,0);ex.perto=ie*3;const ang=mix(.45,-2.0,suave(k)),r=hh*5.8,cx=hh*1.3;
  return{cam:{e:[cx+Math.sin(ang)*r,hh*mix(1.5,1.05,suave(k)),Math.cos(ang)*r],c:[mix(0,cx,suave(k)),hh*.8,mix(-ie*.9,-hh*.1,suave(k))],fov:52,raio:mix(40,24,suave(k)),sombra:[cx,0,-ie*.5]},a:[h(Math.PI,s<q+dd?'brava':'susto'),des,ex]}}
 // parte 2 dos leões (27/12): pinguim pré-histórico, fusão no Super Zeca, canhão de neve, leões na neve, cochilo e as onças
 case'antigo':{const q=c.surge!=null?quando(c,c.surge,c.dur*.2):0,u=salta((s-q)/.5),a=suave(k),G=malha('pinguim',{africano:0,cor:'#5a4436',cor2:'#e9d9bd',bico:'#d98a3a',mancha:'#5a4436'});
  return{cam:{e:[mix(-1.6,1.2,a)*hh,mix(1.3,.7,a)*hh,-mix(5.2,4.3,a)*hh],c:[.55*hh,hh*1.05,0],fov:46,raio:16},a:[h(Math.PI-.5,'susto',{x:-1.0,cab:[-.3,.3,0]}),{m:G,lista:[[1.55,0,.3,Math.PI+.12,Math.max(.01,u)*1.95,0,0,0]],pm:pose(G,s>q+.8?'bate_asa':'',t,{palp:-.2}),vel:0}]}}
 case'fusao':{const q=c.junta!=null?quando(c,c.junta,c.dur*.35):c.dur*.35,q2=c.vira!=null?quando(c,c.vira,c.dur*.8):c.dur*.8,u=clamp((s-q)/Math.max(.5,q2-q)),a=suave(k),al=aliados(t,Math.min(nb,900)),g2=salta((s-q2)/.5);al.perto=16;
  al.lista=al.lista.map((i,n)=>{const v=suave(clamp(u*1.7-(n%97)/97*.7)),an=v*7+n,rr=(1-v)*Math.hypot(i[0],i[2])*.8+1.6*v,x=mix(i[0],Math.cos(an)*rr,Math.min(1,v*2)),z=mix(i[2],3+Math.sin(an)*rr,Math.min(1,v*2)),y=v*(1+(n%23)*.42);return[x,Math.max(0,y),z,i[3]+v*9,i[4]*(s>q2?Math.max(.01,1-(s-q2)*6):1),i[5],0,i[7]]});
  const luz=s>q2-.15?NUV.slice(0,150).map(([x,y,z,d],i)=>{const w=clamp((s-q2+.15)/.8),r=2+w*16*(.4+x);return[Math.cos(y*6.28)*r,1+z*13*(.3+w),3+Math.sin(y*6.28)*r,i,(.35+d*.6)*(1-w)+.01,0,0,0]}):[];
  const Z=malha('pinguim',{chapeu:'boia',bazuca:1}),as=[al,{m:malha('bloco',{cor:'#ffffff'}),lista:luz,pm:IDM,vel:0}];if(s>q2)as.push({m:Z,lista:[[0,0,3,Math.PI,6.2*Math.max(.01,g2),0,0,0]],pm:pose(Z,'grita',t),vel:0});else as.push(h(Math.PI,'grita',{y:u*3}));
  const tr=s>q2?Math.sin(t*70)*.25*Math.max(0,1-(s-q2)/.7):Math.sin(t*50)*.05*u;return{cam:{e:[mix(-9,7,a)+tr,mix(3.4,2.2,a)+tr,-mix(17,20,a)],c:[0,mix(3,6.6,suave(u)),2],fov:58,raio:34,sombra:[0,0,3]},a:as}}
 case'super':{const a=suave(k),Z=malha('pinguim',{chapeu:'boia',bazuca:1});return{cam:{e:[mix(8,-5,a),mix(2.2,4.5,a),-mix(17,20,a)],c:[0,mix(11.8,11.2,a),2],fov:60,raio:30,sombra:[0,0,2]},a:[{m:Z,lista:[[0,0,3,Math.PI,6.2,0,0,0]],pm:pose(Z,'brava',t,{palp:-.2}),vel:0}]}}
 case'canhao':{const q=c.lanca!=null?quando(c,c.lanca,c.dur*.25):c.dur*.25,a=suave(k),Z=malha('pinguim',{chapeu:'boia',bazuca:1}),ex=exercito(t,ie*3.4,s<q+.7?.7:0);ex.perto=ie*2.6;const B=[],N=[];
  for(let n=0;n<26;n++){const t0=q+n*.13,v=(s-t0)/.95,x1=(NUV[n][0]-.5)*46,z1=-ie*(4+NUV[n][1]*7);if(v>=0&&v<1)B.push([mix(1.24,x1,v),mix(11.8,1,v)+Math.sin(v*Math.PI)*8,mix(-6,z1,v),v*8,1.5+v*1.6,0,0,0]);if(v>=1)for(let j=0;j<26;j++){const w=Math.min(1,(v-1)*1.5),[x,y,z,d]=NUV[(n*26+j)%900],r=1+w*8*(.3+x);N.push([x1+Math.cos(y*6.28)*r,Math.max(.1,Math.sin(w*Math.PI)*5*z+.12),z1+Math.sin(y*6.28)*r,j,(.7+d*1.5),0,0,0])}}
  if(s>q+.8)ex.pm=pose(INI,'',t,{boca:.45,palp:.3,cab:[-.25,Math.sin(t*18)*.15,0]});const tr=s>q&&s<q+3.4?Math.sin(t*64)*.13:0,re=s>q&&s<q+3.4?Math.abs(Math.sin((s-q)/.13*Math.PI))*.12:0;
  return{cam:{e:[mix(-20,-13,a)+tr,mix(13,22,a)+tr,mix(15,22,a)],c:[mix(-2.5,-3,a),mix(8.5,4,a),mix(-6,-30,a)],fov:62,raio:85,sombra:[0,0,-30]},a:[{m:Z,lista:[[0,0,0,0+Math.sin(t*2)*.12,6.2,0,0,0]],pm:pose(Z,'brava',t,{cab:[-re,0,0]}),vel:0},ex,{m:malha('bolaneve'),lista:B,pm:IDM,vel:0},{m:malha('bloco',{cor:'#f6fbff'}),lista:N,pm:IDM,vel:0}]}}
 case'neve_leoes':{const a=suave(k),ex=exercito(t,ie*1.1,0),qd=c.dorme!=null?quando(c,c.dorme,c.dur*.6):1e9,w=suave((s-qd)/.7),L=NUV.slice(0,420).map(([x,y,z,d],i)=>[(x-.5)*60,.06,-ie*.6-y*60,i,.9+d*2.2,0,0,0]).map(i=>[i[0],-i[4]*.42,...i.slice(2)]),F=NUV.slice(420,800).map(([x,y,z,d],i)=>[(x-.5)*44,((y*22-t*3.4)%22+22)%22,6-z*46,t+i,.12+d*.16,0,0,0]);
  ex.lista=ex.lista.map(i=>[i[0],Math.abs(Math.sin(t*5+i[5]))*(1-w)*.8-w*.72*i[4],i[2],i[3]+(1-w)*Math.sin(t*2+i[5]*3)*.9,i[4],i[5],0,i[7]]);ex.perto=ie*2.6;ex.longeMini=ie*9;ex.pm=pose(INI,'',t,w>.5?{palp:-1,cab:[.34,.2,.12],boca:.02}:{palp:.2,boca:.35+.15*Math.sin(t*9),cab:[-.15,Math.sin(t*4)*.3,Math.sin(t*5)*.15]});
  return{cam:{e:[mix(-4,3,a),mix(ih*1.25,ih*2.3,a),mix(ie*.5,ie*1.1,a)],c:[0,ih*.3,-ie*2.6],fov:56,raio:48,sombra:[0,0,-ie*2]},a:[ex,{m:malha('bloco',{cor:'#f4faff'}),lista:L,pm:IDM,vel:0},{m:malha('bloco',{cor:'#ffffff'}),lista:F,pm:IDM,vel:0}]}}
 case'oncas':{const q=c.surge!=null?quando(c,c.surge,c.dur*.35):c.dur*.35,u=suave((s-q+.35)/1.0),a=suave(k),M1=malha('onca',{},'multidao'),M2=malha('onca',{},1),on=1.7,pm=pose(M1,'',t,{palp:-.28,boca:.12,cab:[.05,0,0]});
  const lista=horda.map(i=>[i[0]*1.02,0,-i[2]+mix(74,c.perto?7.5:12,u),Math.PI+i[3],i[4]*on,i[5],u<1?1:.0,i[7]]);const tr=s<q+.7&&s>q-.3?Math.sin(t*60)*.1:0,w=c.perto?1:0;
  return{cam:{e:[mix(-1.4,1.1,a)*hh+tr,mix(1.0,w?1.25:2.2,a)*hh+tr,-mix(4.6,w?4.2:6.4,a)*hh],c:[0,hh*mix(.9,1.0,u),mix(2,10,u)],fov:mix(48,60,u),raio:mix(20,64,u),sombra:[0,0,12],sol:[-.4,.7,-.5]},a:[h(s<q?Math.PI:Math.PI+suave((s-q)/.35)*(w?0:2.7),'susto'),{m:M1,lod:M2,mini:malha('onca',{},2),longeMini:34,perto:22,lista,pm,vel:9}]}}
 // VITRINE: teste de silhueta. Rode com ferramentas/vitrine.py e responda: dá para dizer o nome de cada bicho sem legenda?
 case'vitrine':{const L=c.bichos||[],n=L.length,A=[],e=c.espaco||4.2;L.forEach((b,i)=>{const [nm,x={}]=Array.isArray(b)?b:[b];const m=malha(nm,x),q=(c.tam||2.4)/m.alt,X=(i-(n-1)/2)*-e;for(const[y,z]of[[Math.PI+.35,0],[Math.PI+1.45,-0]].slice(c.lado?1:0,c.lado?2:1))A.push({m,lista:[[X,0,z,y,q,0,0,0]],pm:pose(m,'',.4,{}),vel:0})});return{cam:{e:[0,2.4,-13],c:[0,.2,0],fov:c.fov||52,raio:26},a:A}}
 }throw'plano desconhecido: '+c.plano}
const _filhote=()=>malha(R.inimigo.bicho,{...(R.inimigo.visual||{})});
// ---------- textos na tela
const AM='#ffd335',BR='#ffffff',PT='#15121c',VM='#f0304a';
function txt(s,x,y,tam,co=BR,o={}){g.save();g.translate(x,y);g.rotate(o.rot||0);g.scale(o.e??1,o.e??1);g.globalAlpha=o.al??1;g.font=`${tam}px Bloco`;g.textAlign=o.al2||'center';g.textBaseline='middle';g.lineJoin='round';const L=g.measureText(s).width;if(o.max&&L>o.max)g.scale(o.max/L,o.max/L);g.fillStyle=PT;g.strokeStyle=PT;g.lineWidth=tam*.24;g.strokeText(s,0,tam*.06);g.strokeText(s,0,0);g.fillStyle=co;g.fillText(s,0,0);g.restore();return L}
function placa(s,x,y,tam,fundo,co,o={}){g.save();g.translate(x,y);g.rotate(o.rot||0);g.scale(o.e??1,o.e??1);g.globalAlpha=o.al??1;g.font=`${tam}px Bloco`;const w=o.w||g.measureText(s).width+tam*1.1,h=tam*1.55;g.beginPath();g.roundRect(-w/2,-h/2,w,h,tam*.32);g.fillStyle=fundo;g.fill();g.lineWidth=tam*.13;g.strokeStyle=o.borda||PT;g.stroke();g.fillStyle=co;g.textBaseline='middle';g.textAlign=o.d?'left':'center';g.fillText(s,o.d?-w/2+tam*.6:0,tam*.05);if(o.d){g.textAlign='right';g.fillStyle=o.cd||co;g.fillText(o.d,w/2-tam*.6,tam*.05)}g.restore()}
const relogio=s=>[s/3600,s/60%60,s%60].map(x=>String(Math.floor(x)).padStart(2,'0')).join(':');
function legenda(c,s){const g0=c._grupos;if(!g0||c.sem_legenda)return;const G=g0.find((q,i)=>s>=q.i-.02&&s<(g0[i+1]?g0[i+1].i:q.f+.5));if(!G)return;const vis=G.p.filter(p=>s>=p.i-.03);if(!vis.length)return;
 let tam=92;g.font=`${tam}px Bloco`;const esp=tam*.27,todo=G.p.reduce((a,p)=>a+g.measureText(p.v).width+esp,-esp);if(todo>900)tam*=900/todo;g.font=`${tam}px Bloco`;const L=vis.map(p=>g.measureText(p.v).width),tt=L.reduce((a,b)=>a+b,0)+esp*(L.length-1);let x=W/2-tt/2;vis.forEach((p,i)=>{const k=salta((s-p.i+.03)/.16);txt(p.v,x+L[i]/2,c.leg_y||1215,tam,p.d?AM:BR,{e:.6+.4*k});x+=L[i]+esp})}
function sobre(c,s,t,cam){const T=R.textos||{};
 if(c.titulo){const l=c.titulo,y0=250;l.forEach((q,i)=>{const at=q.quando!=null?quando(c,q.quando,i*.5):i*.5;if(s<at-.03&&!(R._thumb))return;const k=R._thumb?1:salta((s-at+.03)/.25);if(q.vs)placa(q.t,W/2,q.y||y0+i*140,56,VM,BR,{e:k});else txt(q.t,W/2,q.y||y0+i*140,q.tam||150,q.am?AM:BR,{e:.5+.5*k,max:960})})}
 if(c.ficha){const at=quando(c,c.ficha.quando,0);if(s>=at){const k=salta((s-at)/.3);placa(c.ficha.nome,W/2,330,84,AM,PT,{rot:-.04,e:k});txt(c.ficha.info,W/2,450,46,BR,{e:k,max:940})}}
 if(c.relogio){const at=quando(c,c.relogio.quando,0);if(s>=at){const k=salta((s-at)/.3);txt(relogio((R.prazo_h||24)*3600-1-(t-R._t0rel)),W/2,300,140,VM,{e:.6+.4*k});txt(c.relogio.sub,W/2,410,50,BR,{e:k})}}
 if(c.placar){placa(relogio((R.prazo_h||24)*3600-1-(t-R._t0rel)),220,250,44,'#4a1420',VM);const m=c._marcos||[],n=1+m.reduce((q,x)=>s>=x.i?q+Math.min(x.n,Math.floor((s-x.i)/.05)+1):q,c._bando0||0);placa(`${T.bando||'BANDO'}: ${n}`,790,250,44,PT,AM,{borda:BR})}
 if(c.regras){c.regras.forEach((q,i)=>{const at=quando(c,q.quando,i);if(s<at)return;const atual=!c.regras[i+1]||s<quando(c,c.regras[i+1].quando,99);const k=salta((s-at)/.25);placa(q.t,W/2,350+i*92,46,atual?AM:'#2b2a36',atual?PT:BR,{w:800,d:'+'+q.n,e:k,borda:atual?PT:BR});const f=(s-at)/1;if(f<1)txt(`+${q.n} ${q.n>1?(T.aliados||'ALIADOS'):(T.aliado||'ALIADO')}`,W/2,960-f*110,78,AM,{al:1-Math.max(0,f-.6)/.4,e:salta(f*4)})})}
 if(c.baloes)c.baloes.forEach((q,i)=>{const at=quando(c,q.quando,i);if(s<at)return;const k=salta((s-at)/.25),x=[340,740,400][i%3],y=430+i*150;g.save();g.translate(x-80,y+48);g.fillStyle=BR;g.strokeStyle=PT;g.lineWidth=7;g.scale(k,k);g.beginPath();g.moveTo(-20,-8);g.lineTo(-34,52);g.lineTo(30,-8);g.fill();g.stroke();g.restore();placa(q.t,x,y,52,BR,PT,{rot:[-.05,.04,-.03][i%3],e:k,w:0})});
 if(c.cartao){const k=salta((s-quando(c,c.cartao.quando,0))/.3);if(k>0){g.save();g.translate(W/2,470);g.scale(k,k);g.beginPath();g.roundRect(-440,-130,880,260,36);g.fillStyle=BR;g.fill();g.lineWidth=9;g.strokeStyle=PT;g.stroke();g.beginPath();g.arc(-370,-70,32,0,7);g.fillStyle='#e8a23a';g.fill();g.textAlign='left';g.textBaseline='middle';g.fillStyle='#6b6b76';g.font='38px Bloco';g.fillText(c.cartao.de||'@você',-320,-68);g.fillStyle=PT;g.font='58px Bloco';{const T=c.cartao.t||'O SEU PLANO AQUI',L=g.measureText(T).width;g.save();g.translate(-400,12);if(L>800)g.scale(800/L,800/L);g.fillText(T,0,0);g.restore()}g.fillStyle=VM;g.font='40px Bloco';g.fillText(c.cartao.rod||'♥ O MAIS CURTIDO',-400,84);g.restore();const a2=quando(c,c.cartao.parte,99);if(s>=a2)txt('= PARTE 2',W/2,680,100,AM,{e:.5+.5*salta((s-a2)/.25)})}}
 if(c.coracoes&&s>=quando(c,c.coracoes,0)){for(let i=0;i<7;i++){const u=(t*.45+i*.143)%1,x=W/2+Math.sin(i*2.4+t)*250,y=900-u*420,e=(.7+.5*Math.sin(i))*salta(u*5)*(1-u*.5);g.save();g.translate(x,y);g.scale(e*2.4,e*2.4);g.globalAlpha=1-u;g.beginPath();g.moveTo(0,16);g.bezierCurveTo(-34,-8,-18,-34,0,-16);g.bezierCurveTo(18,-34,34,-8,0,16);g.fillStyle=VM;g.fill();g.lineWidth=5;g.strokeStyle=PT;g.stroke();g.restore()}}
 if(c.conta){const n0=quando(c,c.conta.quando,0);if(s>=n0){const e=Math.min(1,(s-n0)/.7),v=Math.floor(c.conta.n*suave(e));txt(String(v),W/2,270,230,AM,{e:.6+.4*salta((s-n0)/.25)});txt(c.conta.sub,W/2,430,92,BR,{e:salta((s-n0)/.3),max:940})}}
 if(c.faixa){const k=salta(s/.3);placa(c.faixa,W/2,c.faixa_y||370,58,AM,PT,{e:k})}
 if(c.fato){const at=quando(c,c.fato.quando,0);if(s>=at){const k=salta((s-at)/.3);placa('É REAL!',W/2,300,64,'#19a463',BR,{rot:-.04,e:k});txt(c.fato.t,W/2,410,54,BR,{e:k,max:960})}}
}
// ---------- quadro final
function preparar(){let nb=R.bando_inicial||0,i=0;R._t0rel=(R.cenas.find(c=>c.relogio)||{inicio:0}).inicio;for(const c of R.cenas){c._bando0=nb;if(c.regras){c._marcos=c.regras.map((q,j)=>({i:quando(c,q.quando,j),n:q.n}));nb+=c._marcos.reduce((a,x)=>a+x.n,0)}
  const G=[];let A=null;const dt=new Set((c.destaque||[]).map(lim));for(const p of c.palavras||[]){const v=esc(p.t.replace(/[.,:;…"]+$/,'').replace(/^["…]+/,''));if(!v)continue;const q={v,i:p.i,f:p.f,d:dt.has(lim(p.t))||/\d/.test(p.t)};const tam=A?A.p.reduce((a,x)=>a+x.v.length+1,0)+v.length:0;if(!A||A.fim||A.p.length>=3||tam>17){A={i:p.i,p:[]};G.push(A)}A.p.push(q);A.f=p.f;if(/[.,:;!?…]["]?$/.test(p.t))A.fim=1}c._grupos=G}}
function desenhar(t,soCena=false){const c=R.cenas.find(x=>t<x.inicio+x.dur)||R.cenas.at(-1),s=t-c.inicio,k=clamp(s/c.dur);
 NOITE=0;if(c.noite!=null){const at=quando(c,c.noite,0);NOITE=s<at?0:at<=0?1:clamp((s-at)/.35)} // "noite": a cena escurece (luz ultravioleta) e o exército com brilho_uv acende
 const q=plano(c,s,k,t);
 if(c.treme){const at=quando(c,c.treme,0),f=Math.max(0,1-(s-at)/.6)*(s>=at?1:0);q.cam.e[0]+=Math.sin(t*70)*.12*f;q.cam.e[1]+=Math.cos(t*61)*.12*f}
 mundo(t,q.cam,q.a);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(tela,0,0);if(!soCena){sobre(c,s,t,q.cam);if(!R._thumb)legenda(c,s)}}
window.abrir=async r=>{const n=await iniciar(r);preparar();return n};
window.quadro=(t,q=.92)=>{desenhar(t);return saida.toDataURL('image/jpeg',q)};
