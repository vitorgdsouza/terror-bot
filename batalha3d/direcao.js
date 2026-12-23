// Direção: transforma o roteiro (com os tempos das palavras) em câmera, atuação, legendas e placares.
let R,CEN,INI,INIL,INIM,HER,ALI,ALIL,horda=[],bando=[],FONTE_OK=false;
const esc=t=>t.toUpperCase();
async function iniciar(rot){R=rot;const f=new FontFace('Bloco',`url(${rot.fonte})`);await f.load();document.fonts.add(f);
 CEN=montarCenario(R.ambiente||'fazenda');
 const iv=R.inimigo.visual||{},hv=R.heroi.visual||{},av={...hv};delete av.chapeu;
 INI=malha(R.inimigo.bicho,iv,'multidao');INIL=malha(R.inimigo.bicho,iv,1);INIM=malha(R.inimigo.bicho,iv,2);HER=malha(R.heroi.bicho,hv);ALI=malha(R.heroi.bicho,av,'multidao');ALIL=malha(R.heroi.bicho,av,true);
 const e=INI.esp*(R.inimigo.escala||1),r=rnd(3),n=R.inimigo.na_tela||9000,larg=Math.ceil(Math.sqrt(n));
 for(let j=0;j<n/larg;j++)for(let i=0;i<larg;i++)horda.push([(i-larg/2+.5+(j%2)*.5)*e+(r()-.5)*e*.35,0,-(j*e*1.05)+(r()-.5)*e*.3,(r()-.5)*.3,(R.inimigo.escala||1)*(.9+r()*.22),r()*6.28,1,(r()-.5)*.22]);
 const b=ALI.esp*(R.heroi.escala||1);for(let k=0;k<400;k++){const fila=Math.floor((Math.sqrt(8*k+1)-1)/2),q=k-fila*(fila+1)/2;bando.push([(q-fila/2)*b*1.05+(r()-.5)*b*.3,0,b*1.1+fila*b*.95+(r()-.5)*b*.25,Math.PI+(r()-.5)*.35,(R.heroi.escala||1)*(.82+r()*.2),r()*6.28,0,(r()-.5)*.14])}
 bando.sort((a,b)=>Math.hypot(a[0],a[2])-Math.hypot(b[0],b[2]));return R.total}
// ---------- tempo das palavras
const lim=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
function quando(c,p,def=0){if(typeof p==='number')return p;const w=(c.palavras||[]).find(x=>lim(x.t)===lim(p));return w?w.i:def}
// ---------- atuação
function pose(m,a,t,o={}){const rot={},des={},esc={};const pis=((t+.7)%3.1)<.13?1:0;let palp=pis?-1:(o.palp??.0);
 const R0=(k,v)=>rot[k]=v;const ave=R.heroi.bicho&&m===HER;
 R0(5,[Math.sin(t*2.1)*.04+(o.cab?.[0]||0),Math.sin(t*1.1)*.06+(o.cab?.[1]||0),o.cab?.[2]||0]);R0(7,[Math.sin(t*2)*.05,Math.sin(t*2.6)*.14,0]);
 let boca=o.boca||0;R0(6,[boca,0,0]);
 if(a==='brava'){palp=pis?-1:-.26;R0(5,[.1,0,Math.sin(t*22)*.012])}
 if(a==='mastiga'){R0(6,[.1+.16*Math.abs(Math.sin(t*9)),0,0]);palp=pis?-1:-.3}
 if(a==='grita'){R0(6,[.55+.1*Math.sin(t*30),0,0]);R0(5,[-.28,Math.sin(t*20)*.03,0]);R0(8,[0,0,-.8-.4*Math.sin(t*26)]);R0(9,[0,0,.8+.4*Math.sin(t*26)])}
 if(a==='bate_asa'){R0(8,[0,0,-.7-.6*Math.sin(t*24)]);R0(9,[0,0,.7+.6*Math.sin(t*24)])}
 if(a==='esforco'){const k=.5+.5*Math.sin(t*26);des[0]=[0,-.16,0];esc[0]=[1.1+.03*k,.86-.03*k,1.06];palp=-.8;R0(5,[.15,0,Math.sin(t*40)*.03]);R0(8,[0,0,-.35]);R0(9,[0,0,.35])}
 if(a==='dorme'){des[0]=[0,-.42,0];palp=-1;R0(5,[.35+.05*Math.sin(t*2),0,.12]);des[1]=[0,0,.3];des[2]=[0,0,.3]}
 if(a==='danca'){des[0]=[Math.sin(t*9)*.12,Math.abs(Math.sin(t*9))*.12,0];R0(5,[0,Math.sin(t*9)*.4,Math.sin(t*9)*.15]);R0(8,[0,0,-.6-.5*Math.sin(t*18)]);R0(9,[0,0,.6+.5*Math.sin(t*18)])}
 if(a==='susto'){palp=.25;R0(5,[-.12,Math.sin(t*34)*.03,0]);esc[12]=[1,1,1]}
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
 gl.useProgram(P1.p);const u=P1.u;gl.uniform1f(u.T,t);gl.uniformMatrix4fv(u.VP,false,VP);gl.uniformMatrix4fv(u.LVP,false,L);gl.uniform3fv(u.sol,sol);gl.uniform3fv(u.olho,e);const cb=cor(th.ceuB).map(x=>x*1.12);gl.uniform3fv(u.ceuB,cb);
 const lz=cor(th.luz||'#fff3dc');gl.uniform3fv(u.luz,lz.map(x=>x*1.55));gl.uniform3fv(u.amb,cor('#b8d0ee').map(x=>x*.86));gl.uniform2f(u.nev,cam.nev?.[0]??110,cam.nev?.[1]??1900);gl.uniform1f(u.smRes,SMR);
 gl.enable(gl.DEPTH_TEST);gl.bindFramebuffer(gl.FRAMEBUFFER,smF);gl.viewport(0,0,SMR,SMR);gl.clear(gl.DEPTH_BUFFER_BIT);gl.uniform1i(u.sombra,1);gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(2,4);
 gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,null);gl.uniform1i(u.SM,1);
 for(const a of lotes)if(a.longe!==2||raio>=60)lote(P1,a.m,raio>=60&&a.longe?a.lista.slice(0,6000):a.lista,a.pm,a.vel);lote(P1,CEN.m,[[0,0,0,0,1,0,0,0]],IDM,0);
 gl.disable(gl.POLYGON_OFFSET_FILL);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniform1i(u.sombra,0);gl.bindTexture(gl.TEXTURE_2D,smT);
 for(const a of lotes)lote(P1,a.m,a.lista,a.pm,a.vel);lote(P1,CEN.m,[[0,0,0,0,1,0,0,0]],IDM,0);
 gl.useProgram(P2.p);gl.depthFunc(gl.LEQUAL);gl.uniform3fv(P2.u.a,cor(th.ceu));gl.uniform3fv(P2.u.b,cb);gl.uniform3fv(P2.u.sol,sol);gl.uniform3f(P2.u.X,V[0],V[4],V[8]);gl.uniform3f(P2.u.Y,V[1],V[5],V[9]);gl.uniform3f(P2.u.Z,V[2],V[6],V[10]);gl.uniform1f(P2.u.asp,W/H);gl.uniform1f(P2.u.tf,Math.tan(cam.fov*Math.PI/360));gl.drawArrays(gl.TRIANGLES,0,3);
 cam.VP=VP}
function naTela(cam,p){const v=cam.VP,w=v[3]*p[0]+v[7]*p[1]+v[11]*p[2]+v[15];return[(1+(v[0]*p[0]+v[4]*p[1]+v[8]*p[2]+v[12])/w)*W/2,(1-(v[1]*p[0]+v[5]*p[1]+v[9]*p[2]+v[13])/w)*H/2]}
// ---------- planos de câmera. k = 0..1 dentro da cena, s = segundos
const uma=(y,o={})=>[[o.x||0,o.y||0,o.z||0,y,(R.heroi.escala||1)*(o.e||1),0,0,0]];
function exercito(t,dist,anda=1){const z0=-dist,v=INI.esp*.32*(R.inimigo.escala||1);return{m:INI,lod:INIL,mini:INIM,longeMini:INI.esp*10*(R.inimigo.escala||1),lista:horda.map(i=>[i[0],0,i[2]+z0,i[3],i[4],i[5],anda,i[7]]),pm:pose(INI,'',t,{boca:.18+.14*Math.sin(t*3),palp:-.35}),vel:INI.passo}}
function aliados(t,n,s=1,entra=null){return{m:ALI,lod:ALIL,perto:22,lista:bando.slice(0,Math.floor(n)).map((i,q)=>{let y=0,e=i[4];if(entra){const k=salta((t-entra(q))/.45);e*=Math.max(.01,k);y=Math.max(0,1-k)*2.5}return[i[0],y+Math.abs(Math.sin(t*6+i[5]))*.05,i[2],i[3],e,i[5],0,i[7]]}),pm:pose(ALI,'',t+.4,{palp:-.2}),vel:9}}
function plano(c,s,k,t){const hh=Math.max(HER.alt,HER.esp*.75)*(R.heroi.escala||1),ih=Math.max(INI.alt,INI.esp*.72)*(R.inimigo.escala||1),ie=INI.esp*(R.inimigo.escala||1),nb=c._bando0??0;const h=(y,a,o)=>({m:HER,lista:uma(y,o),pm:pose(HER,a||'',t,o),vel:0});
 switch(c.plano){
 case'enxame':{const a=suave(k);return{cam:{e:[mix(-4,3,k),mix(ih*9,ih*4.2,a),mix(ie*1.5,-ie*2.5,k)],c:[0,0,mix(-ie*10,-ie*9,k)],fov:52,raio:110,sombra:[0,0,-ie*6],perto:60},a:[{...exercito(t,ie*1.5),perto:ie*3.2}]}}
 case'horizonte':{return{cam:{e:[mix(-ie*.5,ie*.25,k),ih*.34,mix(2,-ie*.2,k)],c:[mix(ie*.2,0,k),ih*.62,-ie*3],fov:58,raio:55,sombra:[0,0,-ie*2]},a:[{...exercito(t,ie*1.2),perto:ie*3}]}}
 case'boca':{const i=horda.reduce((a,b)=>Math.abs(b[0])+Math.abs(b[2])<Math.abs(a[0])+Math.abs(a[2])?b:a),z=-ie*1.2+i[2],y=ih*.76;const x=exercito(t,ie*1.2,0);x.pm=pose(INI,'',t,{boca:.12+.5*suave((k-.35)*3),palp:-.45,cab:[-.05,0,0]});x.perto=ie*2.4;return{cam:{e:[i[0]+mix(ih*.42,ih*.2,suave(k)),y+ih*.06,z+mix(ih*1.9,ih*1.28,suave(k))],c:[i[0],y,z+ih*.4],fov:50,raio:22},a:[x]}}
 case'heroi_frente':{const z=suave(k);return{cam:{e:[mix(.5,.15,z)*hh,mix(.62,.86,z)*hh,-mix(2.7,1.75,z)*hh],c:[0,hh*.8,0],fov:44,raio:14},a:[h(Math.PI,c.atua,{olhar:[0,0]}),aliados(t,nb)]}}
 case'heroi_lado':{return{cam:{e:[mix(-2.9,-2.4,k)*hh,hh*.75,mix(-1.3,-1.7,k)*hh],c:[0,hh*.62,-hh*.12],fov:40,raio:14},a:[h(Math.PI-.25,c.atua),aliados(t,nb)]}}
 case'heroi_lar':{const a=suave(k);return{cam:{e:[mix(1.2,-1.6,a)*hh,mix(1.6,2.6,a)*hh,mix(-3.4,-5.4,a)*hh],c:[hh*.5,hh*.9,mix(2,4,a)*hh],fov:52,raio:34},a:[h(Math.PI+.3,c.atua),aliados(t,nb)]}}
 case'cerco':{const a=suave(k),z=mix(ie*2.6,ie*1.3,k);return{cam:{e:nb?[mix(.9,.3,a)*hh,mix(3.7,3.1,a)*hh,mix(6.4,5.4,a)*hh]:[mix(1.3,.7,a)*hh,mix(1.2,1,a)*hh,mix(3.6,2.7,a)*hh],c:[0,nb?hh*1.2:hh*1.15,-ie*.8],fov:55,raio:70,sombra:[0,0,-ie*1.2]},a:[h(Math.PI,c.atua),{...exercito(t,z),perto:ie*3.5},aliados(t,nb)].slice(0,nb?3:2)}}
 case'orbita':{const a=mix(c.de??1.9,c.ate??.9,suave(k)),r=hh*2.5;return{cam:{e:[Math.sin(a)*r,hh*.85,Math.cos(a)*r],c:[0,hh*.62,-hh*.2],fov:46,raio:40,sombra:[0,0,-ie]},a:[h(Math.PI,c.atua),{...exercito(t,ie*2.4),perto:ie*3},aliados(t,nb)]}}
 case'poster':{return{cam:{e:[.35*hh,mix(.72,.66,k)*hh,mix(2.75,2.5,k)*hh],c:[0,hh*1.22,-hh*.5],fov:58,raio:60,sol:[.45,.75,.6],sombra:[0,0,-ie*.8]},a:[h(.08,c.atua||'susto'),{...exercito(t,ie*.95),perto:ie*3}]}}
 case'marcha':{return{cam:{e:[mix(-ie,ie*.4,k),ih*2.3,mix(ie*1.4,ie*.6,k)],c:[0,0,-ie*5],fov:55,raio:85,sombra:[0,0,-ie*4]},a:[{...exercito(t,ie*.3-0*k),perto:ie*3}]}}
 case'recruta':{const m=c._marcos||[];const n=m.reduce((q,x)=>s>=x.i?q+x.n:q,nb);const ent=q=>{let ac=nb;for(const x of m){if(q<ac+x.n)return c.inicio+x.i+(q-ac)*Math.min(.08,.9/x.n);ac+=x.n}return 0};const a=suave(s/ c.dur);
   return{cam:{e:[mix(1,-.8,a)*hh,mix(1.5,2.9,a)*hh,-mix(4.2,6.2,a)*hh],c:[0,mix(.95,.5,a)*hh,mix(0,2.2,a)*hh],fov:52,raio:30},a:[h(Math.PI,c.atua||(m.some(x=>s>x.i&&s<x.i+.6)?'bate_asa':'')),aliados(t,n,1,ent)]}}
 case'planos':{return{cam:{e:[mix(-2,2,k)*hh,hh*6.6,mix(-1.2,-.2,k)*hh],c:[0,0,hh*2.3],fov:50,raio:22,rol:mix(-.1,.12,k)},a:[h(Math.PI,c.atua),aliados(t,nb)]}}
 case'frente_a_frente':{return{cam:{e:[mix(-3,2,k),mix(9,12,k),mix(9,12,k)],c:[0,4.2,-ie*1.6],fov:58,raio:75,sombra:[0,0,-ie]},a:[h(Math.PI),aliados(t,nb),{...exercito(t,ie*1.9,.6),perto:ie*3}]}}
 case'surpresa':{ // o herói faz força, sai de lado e revela o ovo (ou outro objeto) que se mexe
   const q=quando(c,c.revela,c.dur*.45),k2=suave((s-q+.15)/.5),ov=malha(c.objeto||'ovo'),e=(c.objeto_escala||1.05)*Math.max(.01,salta((s-q+.05)/.4)),tr=s>q+.9?Math.sin(t*38)*.05*((Math.sin(t*5)>-.2)?1:0):0,ab=c.abre?suave((s-quando(c,c.abre,c.dur*.8))/.35):0;
   const qr=c.rola?quando(c,c.rola,c.dur*.7):1e9,dz=s>qr?Math.pow(s-qr,1.6)*(c.rola_vel||2.2):0; // "rola": o objeto sai rolando para trás do herói (+z)
   const pm=matrizes(ov,{0:[0,0,tr],5:[dz/((c.objeto_escala||1.05)*.5),0,0],10:[-.5*ab,0,.12*ab]},{10:[0,.42*ab,0]});const a=[h(Math.PI-.35*k2,s<q?'esforco':'susto',{x:-.72*hh*k2,z:-.1,cab:[.1,s>q?-.45:0,0]}),{m:ov,lista:[[.4,0,-.1+dz,Math.PI,e,0,0,0]],pm,vel:0},aliados(t,nb)];
   if(ab>0.02)a.push({m:_filhote(),lista:[[.4,.5*e+.14*ab,-.1,Math.PI,.155*e,0,0,0]],pm:pose(INI,'',t,{palp:-.1,boca:.1}),vel:0});
   if(c.rola)return{cam:{e:[mix(.3,1.6,k2)*hh,hh*mix(1.05,1.9,k2),-mix(3,4.2,k2)*hh],c:[-.12*hh*k2,hh*.5,dz*.55],fov:mix(46,60,k2),raio:30},a};
   return{cam:{e:[mix(.3,.1,k2)*hh,hh*1.05,-mix(3,3.5,k2)*hh+ab*hh*.75],c:[-.12*hh*k2,hh*mix(.62,.5,Math.max(k2*.5,ab)),0],fov:mix(46,56,k2),raio:15},a}}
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
 if(c.cartao){const k=salta((s-quando(c,c.cartao.quando,0))/.3);if(k>0){g.save();g.translate(W/2,470);g.scale(k,k);g.beginPath();g.roundRect(-440,-130,880,260,36);g.fillStyle=BR;g.fill();g.lineWidth=9;g.strokeStyle=PT;g.stroke();g.beginPath();g.arc(-370,-70,32,0,7);g.fillStyle='#e8a23a';g.fill();g.textAlign='left';g.textBaseline='middle';g.fillStyle='#6b6b76';g.font='38px Bloco';g.fillText('@você',-320,-68);g.fillStyle=PT;g.font='58px Bloco';g.fillText(c.cartao.t||'O SEU PLANO AQUI',-400,12);g.fillStyle=VM;g.font='40px Bloco';g.fillText('♥ O MAIS CURTIDO',-400,84);g.restore();const a2=quando(c,c.cartao.parte,99);if(s>=a2)txt('= PARTE 2',W/2,680,100,AM,{e:.5+.5*salta((s-a2)/.25)})}}
 if(c.faixa){const k=salta(s/.3);placa(c.faixa,W/2,370,58,AM,PT,{e:k})}
 if(c.fato){const at=quando(c,c.fato.quando,0);if(s>=at){const k=salta((s-at)/.3);placa('É REAL!',W/2,300,64,'#19a463',BR,{rot:-.04,e:k});txt(c.fato.t,W/2,410,54,BR,{e:k,max:960})}}
}
// ---------- quadro final
function preparar(){let nb=0,i=0;R._t0rel=(R.cenas.find(c=>c.relogio)||{inicio:0}).inicio;for(const c of R.cenas){c._bando0=nb;if(c.regras){c._marcos=c.regras.map((q,j)=>({i:quando(c,q.quando,j),n:q.n}));nb+=c._marcos.reduce((a,x)=>a+x.n,0)}
  const G=[];let A=null;const dt=new Set((c.destaque||[]).map(lim));for(const p of c.palavras||[]){const v=esc(p.t.replace(/[.,:;…"]+$/,'').replace(/^["…]+/,''));if(!v)continue;const q={v,i:p.i,f:p.f,d:dt.has(lim(p.t))||/\d/.test(p.t)};const tam=A?A.p.reduce((a,x)=>a+x.v.length+1,0)+v.length:0;if(!A||A.fim||A.p.length>=3||tam>17){A={i:p.i,p:[]};G.push(A)}A.p.push(q);A.f=p.f;if(/[.,:;!?…]["]?$/.test(p.t))A.fim=1}c._grupos=G}}
function desenhar(t,soCena=false){const c=R.cenas.find(x=>t<x.inicio+x.dur)||R.cenas.at(-1),s=t-c.inicio,k=clamp(s/c.dur),q=plano(c,s,k,t);
 if(c.treme){const at=quando(c,c.treme,0),f=Math.max(0,1-(s-at)/.6)*(s>=at?1:0);q.cam.e[0]+=Math.sin(t*70)*.12*f;q.cam.e[1]+=Math.cos(t*61)*.12*f}
 mundo(t,q.cam,q.a);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(tela,0,0);if(!soCena){sobre(c,s,t,q.cam);if(!R._thumb)legenda(c,s)}}
window.abrir=async r=>{const n=await iniciar(r);preparar();return n};
window.quadro=(t,q=.92)=>{desenhar(t);return saida.toDataURL('image/jpeg',q)};
