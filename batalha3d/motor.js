// Motor 3D de blocos do "E Se Fosse Real?" (batalhas). WebGL2 puro, sem bibliotecas. window.quadro(t) desenha 1 quadro.
"use strict";
const _q=new URLSearchParams(location.search),W=+_q.get("w")||1080,H=+_q.get("h")||1920;
// ---------- matemática
const M={
 id:()=>[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],
 mul(a,b){const o=new Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o},
 tr:(x,y,z)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1],
 sc:(x,y,z)=>[x,0,0,0,0,y,0,0,0,0,z,0,0,0,0,1],
 rx(a){const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,0,c,s,0,0,-s,c,0,0,0,0,1]},
 ry(a){const c=Math.cos(a),s=Math.sin(a);return[c,0,-s,0,0,1,0,0,s,0,c,0,0,0,0,1]},
 rz(a){const c=Math.cos(a),s=Math.sin(a);return[c,s,0,0,-s,c,0,0,0,0,1,0,0,0,0,1]},
 persp(f,a,n,r){const k=1/Math.tan(f/2);return[k/a,0,0,0,0,k,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0]},
 orto(s,n,r){return[1/s,0,0,0,0,1/s,0,0,0,0,-2/(r-n),0,0,0,-(r+n)/(r-n),1]},
 olhar(e,c,up=[0,1,0]){const n=(v)=>{const l=Math.hypot(...v);return v.map(x=>x/l)},x=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  const z=n([e[0]-c[0],e[1]-c[1],e[2]-c[2]]),X=n(x(up,z)),Y=x(z,X);return[X[0],Y[0],z[0],0,X[1],Y[1],z[1],0,X[2],Y[2],z[2],0,-d(X,e),-d(Y,e),-d(z,e),1]}
};
const mix=(a,b,k)=>a+(b-a)*k, mixv=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k)), clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const suave=k=>{k=clamp(k);return k*k*(3-2*k)}, salta=k=>{k=clamp(k);const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const rnd=s=>{let a=s*1103515245+12345|0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const cor=h=>{if(h.length===4)h='#'+[...h.slice(1)].map(x=>x+x).join(''); /* 26/12: '#fff' virava azul */const n=parseInt(h.slice(1),16);return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255].map(v=>Math.pow(v,2.2))};

// ---------- contexto
const tela=document.createElement('canvas');tela.width=W;tela.height=H;
const gl=tela.getContext('webgl2',{antialias:true,preserveDrawingBuffer:true,alpha:false});
const saida=document.getElementById('saida');saida.width=W;saida.height=H;const g=saida.getContext('2d');
const COMUM=`#version 300 es
precision highp float;precision highp int;`;
const VS=COMUM+`
layout(location=0) in vec3 p;layout(location=1) in vec3 n;layout(location=2) in vec4 c; // c.a: 1 = com textura de bloco, 0 = liso
layout(location=3) in vec4 pv; // pivô xyz, índice da parte
layout(location=4) in vec4 i0; // x,y,z,yaw
layout(location=5) in vec4 i1; // escala, fase, passo(0..1), tinta
uniform mat4 VP,LVP;uniform mat4 P[16];uniform float T,vel;uniform bool sombra;
out vec3 wp,wn,lp;out vec4 vc;out vec4 sp;
void main(){
 int k=int(pv.w+.5);vec3 q=p,m=n;float w=T*vel+i1.y;
 if(i1.z>0.&&k>=1&&k<=4){float s=(k==1||k==4)?0.:3.14159;float a=sin(w+s)*.62*i1.z;float ca=cos(a),sa=sin(a);
   q-=pv.xyz;q=vec3(q.x,ca*q.y-sa*q.z,sa*q.y+ca*q.z)+pv.xyz;m=vec3(m.x,ca*m.y-sa*m.z,sa*m.y+ca*m.z);}
 if(i1.z>0.&&k==7){float a=sin(w*.5)*.16;q-=pv.xyz;q=vec3(cos(a)*q.x+sin(a)*q.z,q.y,-sin(a)*q.x+cos(a)*q.z)+pv.xyz;}
 q=(P[k]*vec4(q,1.)).xyz;m=mat3(P[k])*m;
 lp=p;q*=i1.x;q.y+=abs(sin(w))*.07*i1.z*i1.x;
 float cy=cos(i0.w),sy=sin(i0.w);
 q=vec3(cy*q.x+sy*q.z,q.y,-sy*q.x+cy*q.z)+i0.xyz;m=vec3(cy*m.x+sy*m.z,m.y,-sy*m.x+cy*m.z);
 wp=q;wn=m;vc=vec4(c.rgb*(1.+i1.w),c.a);sp=LVP*vec4(q+normalize(m)*.02,1.);
 gl_Position=(sombra?LVP:VP)*vec4(q,1.);}`;
const FS=COMUM+`
in vec3 wp,wn,lp;in vec4 vc;in vec4 sp;out vec4 o;
uniform highp sampler2DShadow SM;uniform vec3 sol,olho,ceuB,luz,amb;uniform bool sombra;uniform vec2 nev;uniform float smRes;
float h(vec3 q){q=fract(q*.3183099+vec3(.1,.7,.3));q*=17.;return fract(q.x*q.y*q.z*(q.x+q.y+q.z));}
void main(){ if(sombra){o=vec4(1);return;}
 vec3 N=normalize(wn),b=vc.rgb;
 if(vc.a>.5){float r=vc.a>.95?5.:.5;vec3 q=floor((vc.a>.95?lp:wp)*r+.01);b*=.90+.2*h(q);}
 float d=max(dot(N,sol),0.);vec3 s=sp.xyz/sp.w*.5+.5;float l=1.;
 if(all(greaterThan(s,vec3(0.)))&&all(lessThan(s,vec3(1.)))){l=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)l+=texture(SM,vec3(s.xy+vec2(x,y)/smRes,s.z-.0012));l/=9.;}
 vec3 c=b*(luz*d*l+amb*(.62+.38*N.y)+b*.05);
 if(vc.a<.05){vec3 V=normalize(olho-wp);c+=pow(max(dot(N,normalize(sol+V)),0.),60.)*.8*l;}
 if(vc.a>1.5)c=b*(.95+.35*max(dot(N,normalize(olho-wp)),0.)); // brilho próprio (escorpião na luz ultravioleta)
 float f=clamp((length(wp-olho)-nev.x)/(nev.y-nev.x),0.,1.);c=mix(c,ceuB,f*f*(3.-2.*f));
 c=c*(1.+c*.12)/(1.+c*.35)*1.22;o=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}`;
const VC=COMUM+`
out vec2 u;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);u=p;gl_Position=vec4(p*2.-1.,.99999,1.);}`;
const FC=COMUM+`
in vec2 u;out vec4 o;uniform vec3 a,b,sol;uniform vec4 cam;uniform vec3 X,Y,Z;uniform float tf,asp;
void main(){vec2 p=(u*2.-1.);vec3 d=normalize(X*p.x*tf*asp+Y*p.y*tf-Z);float k=pow(clamp(d.y*1.7,0.,1.),.7);
 vec3 c=mix(b,a,k);float s=max(dot(d,sol),0.);c+=vec3(1.,.85,.5)*(pow(s,900.)*4.+pow(s,12.)*.12);
 c=c*(1.+c*.12)/(1.+c*.35)*1.22;o=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}`;
function prog(v,f){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(x);gl.attachShader(p,x)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw gl.getProgramInfoLog(p);
 const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i).name;u[a.replace('[0]','')]=gl.getUniformLocation(p,a)}return{p,u}}
const P1=prog(VS,FS),P2=prog(VC,FC);
const SMR=3072,smT=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,smT);gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,SMR,SMR,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);
for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);
const smF=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,smF);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,smT,0);gl.drawBuffers([gl.NONE]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);

// ---------- malhas. Partes: 0 corpo · 1-4 pernas · 5 cabeça · 6 mandíbula/bico · 7 cauda · 8,9 braços/asas · 10 chapéu · 11 pálpebra · 12 pupila · 13 extra
const FACES=[[0,1,2,1],[0,1,2,-1],[1,2,0,1],[1,2,0,-1],[2,0,1,1],[2,0,1,-1]];
class Malha{
 constructor(){this.v=[];this.pai={6:5,10:5,11:5,12:5};this.piv={}}
 pivo(k,x,y,z){this.piv[k]=[x,y,z];return this}
 tri(ps,ns,c,a,k){const pv=this.piv[k]||[0,0,0];ps.forEach((p,i)=>this.v.push(...p,...ns[i],...c,a,...pv,k))}
 cx(x,y,z,w,h,d,co,k=0,rot=null,a=1){const c=cor(co),R=rot?M.mul(M.ry(rot[1]||0),M.mul(M.rx(rot[0]||0),M.rz(rot[2]||0))):null;
  const T=p=>{if(R)p=[0,1,2].map(i=>R[i]*p[0]+R[4+i]*p[1]+R[8+i]*p[2]);return p},s=[w/2,h/2,d/2];
  for(const[A,B,C,sg]of FACES){const n=[0,0,0];n[A]=sg;const q=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([u,v])=>{const p=[0,0,0];p[A]=sg*s[A];p[B]=u*s[B];p[C]=v*s[C];const r=T(p);return[r[0]+x,r[1]+y,r[2]+z]});const m=T(n);const o=sg>0?[0,1,2,0,2,3]:[0,2,1,0,3,2];this.tri(o.map(i=>q[i]),o.map(()=>m),c,a,k)}return this}
 esf(x,y,z,rx,ry,rz,co,k=0,N=this.Nesf||16){const c=cor(co),f=(i,j)=>{const a=i/N*Math.PI,b=j/N*2*Math.PI;return[Math.sin(a)*Math.cos(b),Math.cos(a),Math.sin(a)*Math.sin(b)]};
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){const q=[f(i,j),f(i,j+1),f(i+1,j+1),f(i+1,j)],o=[0,1,2,0,2,3];this.tri(o.map(e=>[q[e][0]*rx+x,q[e][1]*ry+y,q[e][2]*rz+z]),o.map(e=>q[e]),c,0,k)}return this}
 olhos(x,y,z,r,pal,frente=1){this.piv[11]=[0,y+r*1.3,z]; // par de olhões com pupila, brilho e pálpebra
  for(const s of[-1,1]){this.esf(s*x,y,z,r,r,r*.9,'#ffffff',5);this.esf(s*x*.93,y,z+r*.55*frente,r*.6,r*.6,r*.45,'#15121c',12);this.esf(s*x*.93-r*.2,y+r*.24,z+r*.95*frente,r*.17,r*.17,r*.08,'#ffffff',12,6);
   this.cx(s*x,y+r*1.02,z+r*.05,r*2.12,r*.55,r*2.1,pal,11,null,.0+1)}return this}
 fim(){const a=new Float32Array(this.v),vao=gl.createVertexArray();gl.bindVertexArray(vao);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW);
  [[0,3,0],[1,3,12],[2,4,24],[3,4,40]].forEach(([l,n,o])=>{gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,n,gl.FLOAT,false,56,o)});
  this.ib=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,this.ib);[[4,0],[5,16]].forEach(([l,o])=>{gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,4,gl.FLOAT,false,32,o);gl.vertexAttribDivisor(l,1)});
  this.vao=vao;this.n=a.length/14;this.v=null;return this}
}
function matrizes(m,rot={},des={},esc={}){const o=[],c={};const f=k=>{if(c[k])return c[k];const p=m.piv[k]||[0,0,0],r=rot[k]||[0,0,0],d=des[k]||[0,0,0],e=esc[k]||[1,1,1];
  let x=M.mul(M.tr(p[0]+d[0],p[1]+d[1],p[2]+d[2]),M.mul(M.ry(r[1]),M.mul(M.rx(r[0]),M.mul(M.rz(r[2]),M.mul(M.sc(...e),M.tr(-p[0],-p[1],-p[2]))))));
  if(k!==0){const pai=m.pai[k]??(k<=4&&!m.pernasNoCorpo?-1:0);if(pai>=0)x=M.mul(f(pai),x)}return c[k]=x};for(let k=0;k<16;k++)o.push(...f(k));return new Float32Array(o)}
