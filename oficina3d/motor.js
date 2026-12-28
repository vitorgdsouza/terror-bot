// Oficina 3D: visual "Fazenda" (claude/estilo.md, ref. 3): 3D macio, contorno marrom fino de largura fixa, cenário em corte, sem vinheta. WebGL2 puro.
"use strict";
const _q=new URLSearchParams(location.search),_o=window.OF3D||{},W=_o.w||+_q.get('w')||1080,H=_o.h||+_q.get('h')||1920,SS=_o.ss||+_q.get('ss')||1.5,RW=Math.round(W*SS),RH=Math.round(H*SS);
const mix=(a,b,k)=>a+(b-a)*k,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),suave=k=>{k=clamp(k);return k*k*(3-2*k)},salta=k=>{k=clamp(k);const c=1.9;return 1+(c+1)*(k-1)**3+c*(k-1)**2},mixv=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
const hx=h=>{const n=parseInt(h.slice(1),16);return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]};
const mul=(a,b)=>{const o=new Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o};
const TR=(x,y,z)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1],SC=(x,y,z)=>[x,0,0,0,0,y,0,0,0,0,z,0,0,0,0,1],RX=a=>{const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,0,c,s,0,0,-s,c,0,0,0,0,1]},RY=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,0,-s,0,0,1,0,0,s,0,c,0,0,0,0,1]},RZ=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,s,0,0,-s,c,0,0,0,0,1,0,0,0,0,1]};
const sub=(a,b)=>a.map((v,i)=>v-b[i]),som=(a,b)=>a.map((v,i)=>v+b[i]),esc=(a,k)=>a.map(v=>v*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cruz=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],norm=a=>esc(a,1/(Math.hypot(...a)||1));
const olhar=(e,c)=>{const z=norm(sub(e,c)),x=norm(cruz([0,1,0],z)),y=cruz(z,x);return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,e),-dot(y,e),-dot(z,e),1]};
const persp=(f,a,n,r)=>{const k=1/Math.tan(f/2);return[k/a,0,0,0,0,k,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0]},orto=(s,n,r)=>[1/s,0,0,0,0,1/s,0,0,0,0,-2/(r-n),0,0,0,-(r+n)/(r-n),1];
const tela=document.createElement('canvas');tela.width=RW;tela.height=RH;const gl=tela.getContext('webgl2',{antialias:false,preserveDrawingBuffer:true,alpha:false});
const saida=document.getElementById('saida');saida.width=W;saida.height=H;const g=saida.getContext('2d');
const V0='#version 300 es\nprecision highp float;precision highp int;\n';
const VS=V0+`layout(location=0) in vec3 p;layout(location=1) in vec3 n;uniform mat4 M,VP,LVP;uniform int modo;uniform vec4 par;out vec3 wp,wn,lp;out vec4 sp;
void main(){vec3 q=p,m=n;
 if(modo==1){float r=mix(1.,par.x,p.y);q.xz*=r;m=vec3(n.x,n.y==0.?(1.-par.x)*par.y:n.y,n.z);}
 if(modo==2){vec3 s=sign(p);q=s*(par.xyz-par.w)+n*par.w;}
 vec3 s2=vec3(dot(M[0].xyz,M[0].xyz),dot(M[1].xyz,M[1].xyz),dot(M[2].xyz,M[2].xyz));
 wn=mat3(M)*(m/max(s2,vec3(1e-6)));lp=q;vec4 w=M*vec4(q,1.);wp=w.xyz;sp=LVP*vec4(wp+normalize(wn)*.03,1.);gl_Position=VP*w;}`;
const FS=V0+`in vec3 wp,wn,lp;in vec4 sp;layout(location=0) out vec4 o;layout(location=1) out vec4 gb;
uniform highp sampler2DShadow SM;uniform vec3 cor,sol,olho,luz,amb,neb;uniform float id,brilho,corte,T,noite;uniform int mat;uniform bool sombra;uniform vec4 furo[4];uniform int nf;uniform vec4 tun;uniform vec2 nev;uniform vec4 lamp;
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return vn(p)*.55+vn(p*2.1+7.)*.3+vn(p*4.3+3.)*.15;}
void main(){
 if(wp.z>corte)discard;
 if(mat==1||mat==2||mat==7||mat==8){for(int i=0;i<nf;i++){vec4 f=furo[i];if(wp.x>f.x&&wp.x<f.y&&wp.y>f.z&&(mat==2||mat==7||wp.z>f.w))discard;}}
 if(sombra){o=vec4(1);return;}
 vec3 N=normalize(wn),V=normalize(olho-wp);if(dot(N,V)<0.)N=-N;vec3 b=cor;
 vec2 uv=abs(N.y)>.7?wp.xz:(abs(N.x)>.7?wp.zy:wp.xy);
 float pin=fb(uv*vec2(2.2,5.)+id*9.);b*=.93+.14*pin;
 if(mat==6)b=texture(TX,vec2(lp.x*.5+.5,.5-lp.y*.5)).rgb;
 if(mat==1){float o1=sin(wp.z*2.2+sin(wp.x*.7)*1.6+fb(wp.xz*.4)*5.);b*=.965+.05*smoothstep(-.2,.9,o1);b=mix(b,b*vec3(1.05,.97,.88),fb(wp.xz*.25));}
 if(mat==2){float y=wp.y+sin(wp.x*.55)*.14+fb(wp.xy*.7)*.22;vec3 c1=vec3(.80,.56,.31),c2=vec3(.66,.385,.227),c3=vec3(.53,.29,.18),c4=vec3(.388,.216,.141);
  b=mix(c1,c2,smoothstep(-.42,-.55,y));b=mix(b,c3,smoothstep(-2.3,-2.5,y));b=mix(b,c4,smoothstep(-5.,-5.3,y));b*=.9+.2*pin;vec2 k=floor(wp.xy*1.5),fr=fract(wp.xy*1.5)-.5;float r=h2(k);if(r>.8){vec2 c=(vec2(h2(k+3.),h2(k+8.))-.5)*.4;float d=length((fr-c)*vec2(1.,1.5));float R=.10+.12*h2(k+5.);b=mix(b,mix(vec3(.72,.58,.43),b,.25)*(1.1-(fr.y<c.y?.25:0.)),smoothstep(R,R-.03,d));}}
 if(mat==7){float y=wp.y+sin(wp.x*.55)*.10+fb(wp.xy*.7)*.18;vec3 c1=vec3(.95,.97,1.),c2=vec3(.82,.90,.97),c3=vec3(.64,.81,.94),c4=vec3(.47,.68,.88);b=mix(c1,c2,smoothstep(-.45,-.65,y));b=mix(b,c3,smoothstep(-2.,-2.3,y));b=mix(b,c4,smoothstep(-4.4,-4.8,y));b*=(.95+.08*pin)*(.975+.025*sin(y*11.));}
 if(mat==8){b*=.985+.03*fb(wp.xz*.3);}
 if(mat==3){float c=sin(wp.x*3.+T*2.+sin(wp.z*4.+T)*1.3)*sin(wp.z*5.-T*1.6);b=mix(b,vec3(.93,.98,1.),smoothstep(.72,.95,c)*.7);}
 if(mat==4){b*=.86+.14*smoothstep(.06,.14,abs(fract(lp.y*par4())-.5));}
 float d=dot(N,sol),l=1.;vec3 s=sp.xyz/sp.w*.5+.5;if(all(greaterThan(s,vec3(0.)))&&all(lessThan(s,vec3(1.)))){l=0.;for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++)l+=texture(SM,vec3(s.xy+vec2(x,y)*1.1/2560.,s.z-.0009));l/=25.;}
 float df=smoothstep(-.7,.8,d);vec3 c=b*(amb*(.72+.28*N.y)+luz*df*mix(.42,1.,l));
 c+=b*vec3(1.,.72,.42)*lamp.w*smoothstep(7.,0.,length(wp-lamp.xyz))*(.5+.5*dot(N,normalize(lamp.xyz-wp)));
 float rim=pow(1.-max(dot(N,V),0.),3.);if(mat==0)c+=mix(vec3(.16,.13,.10),vec3(.10,.14,.26),noite)*rim;
 if(brilho>0.)c+=brilho*pow(max(dot(N,normalize(sol+V)),0.),40.)*vec3(1.)*mix(.4,1.,l);
 if(mat==5)c=cor;
 float f=smoothstep(nev.x,nev.y,length(wp-olho));c=mix(c,neb,f*((mat==2||mat==7)?0.:.85));
 o=vec4(clamp(c,0.,1.),1.);gb=vec4(N*.5+.5,id);}`.replace('par4()','par.z').replace('uniform vec2 nev;','uniform vec2 nev;uniform vec4 par;uniform sampler2D TX;');
const VC=V0+`out vec2 u;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);u=p;gl_Position=vec4(p*2.-1.,0.,1.);}`;
const FP=V0+`in vec2 u;out vec4 o;uniform sampler2D C,G,D;uniform vec2 px;uniform vec3 X,Y,Z,c1,c2,sold,lin,linN;uniform float tf,asp,noite,T,borda,hor;
float L(vec2 p){float d=texture(D,p).r*2.-1.;return 2.*.5*160./(160.5-d*159.5);}
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
void main(){vec2 p=u*2.-1.;vec3 d=normalize(X*p.x*tf*asp+Y*p.y*tf-Z);float dz=texture(D,u).r;vec3 c;
 if(dz>=1.){float k=smoothstep(-.02,.55,d.y+hor);c=mix(c2,c1,k);float s=dot(d,sold);vec3 qs=noite>.5?vec3(.99,.96,.84):vec3(1.,.93,.55);float R=noite>.5?.9975:.998;c+=mix(vec3(.12,.10,.03),vec3(.10,.12,.2),noite)*pow(max(s,0.),mix(40.,90.,noite));c=mix(c,qs,smoothstep(R,R+.0004,s));
  if(noite>.5&&s<R){vec2 q=vec2(atan(d.x,-d.z),d.y)*46.;vec2 i=floor(q);float r=h2(i);vec2 f=fract(q)-.5-(vec2(h2(i+2.),h2(i+5.))-.5)*.7;if(r>.80)c+=smoothstep(.09,.0,length(f))*(.55+.45*sin(T*3.+r*90.))*noite;}}
 else c=texture(C,u).rgb;
 float z0=min(L(u),150.);vec4 g0=texture(G,u);float e=0.;vec2 of[4]=vec2[4](vec2(1,0),vec2(0,1),vec2(.7,.7),vec2(.7,-.7));
 for(int i=0;i<4;i++){vec2 a=of[i]*px*borda;float za=min(L(u+a),150.),zb=min(L(u-a),150.);vec4 ga=texture(G,u+a),gb=texture(G,u-a);float zm=min(z0,min(za,zb));
  e=max(e,smoothstep(.018,.045,abs(za+zb-2.*z0)/zm));if(abs(ga.a-gb.a)>.004)e=max(e,1.);e=max(e,smoothstep(.75,1.1,length(ga.xyz-gb.xyz))*.8);}
 float lon=min(z0,1e3);e*=1.-smoothstep(45.,110.,lon)*.85;c=mix(c,mix(lin,linN,noite),e*.88);
 o=vec4(c,1.);}`;
function prog(v,f){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(x));gl.attachShader(p,x)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(p));const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i).name;u[a.replace('[0]','')]=gl.getUniformLocation(p,a)}return{p,u}}
const P1=prog(VS,FS),P2=prog(VC,FP),SMR=2560;
const tex=(w,h,a,b,c,f,cmp)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,a,w,h,0,b,c,null);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,f],[gl.TEXTURE_MAG_FILTER,f],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);if(cmp)gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE);return t};
const tS=tex(SMR,SMR,gl.DEPTH_COMPONENT24,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,gl.LINEAR,1),tC=tex(RW,RH,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,gl.NEAREST),tG=tex(RW,RH,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,gl.NEAREST),tD=tex(RW,RH,gl.DEPTH_COMPONENT24,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,gl.NEAREST);
const fS=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fS);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,tS,0);gl.drawBuffers([gl.NONE]);
const fC=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fC);[[gl.COLOR_ATTACHMENT0,tC],[gl.COLOR_ATTACHMENT1,tG],[gl.DEPTH_ATTACHMENT,tD]].forEach(([a,t])=>gl.framebufferTexture2D(gl.FRAMEBUFFER,a,gl.TEXTURE_2D,t,0));gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1]);
function malha(v){const a=new Float32Array(v),vao=gl.createVertexArray();gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW);for(const[l,o]of[[0,0],[1,12]]){gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,3,gl.FLOAT,false,24,o)}return{vao,n:a.length/6}}
const quad=(v,q)=>{for(const i of[0,1,2,0,2,3])v.push(...q[i][0],...q[i][1])};
// perfil [[raio,y],...] girado em volta de y
function torno(pf,N=40){const v=[],nr=pf.map((p,i)=>{const a=pf[Math.max(0,i-1)],b=pf[Math.min(pf.length-1,i+1)];const l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[(b[1]-a[1])/l,-(b[0]-a[0])/l]});const f=(i,j)=>{const a=j/N*2*Math.PI,c=Math.cos(a),s=Math.sin(a);return[[pf[i][0]*c,pf[i][1],pf[i][0]*s],[nr[i][0]*c,nr[i][1],nr[i][0]*s]]};for(let i=0;i<pf.length-1;i++)for(let j=0;j<N;j++)quad(v,[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)]);return malha(v)}
const G={esf:(()=>{const v=[],N=22,Q=30,f=(i,j)=>{const a=i/N*Math.PI,b=j/Q*2*Math.PI,p=[Math.sin(a)*Math.cos(b),Math.cos(a),Math.sin(a)*Math.sin(b)];return[p,p]};for(let i=0;i<N;i++)for(let j=0;j<Q;j++)quad(v,[f(i,j),f(i,j+1),f(i+1,j+1),f(i+1,j)]);return malha(v)})(),
 cil:(()=>{const v=[],N=28,c=(j,y)=>{const a=j/N*2*Math.PI,x=Math.cos(a),z=Math.sin(a);return[[x,y,z],[x,0,z]]};for(let j=0;j<N;j++){quad(v,[c(j,0),c(j,1),c(j+1,1),c(j+1,0)]);for(const y of[0,1])for(const p of[[0,y,0],c(j,y)[0],c(j+1,y)[0]])v.push(...p,0,y?1:-1,0)}return malha(v)})(),
 cx:(()=>{const v=[],N=7,m=[];for(let i=0;i<=N;i++)m.push(i/N*2-1);const ex=x=>{const s=Math.sign(x),a=Math.abs(x);return s*Math.max(.0001,(a*N-1)/(N-1))};for(let A=0;A<3;A++)for(const sg of[-1,1])for(let i=0;i<N;i++)for(let j=0;j<N;j++){const f=(a,b)=>{const p=[0,0,0];p[A]=sg;p[(A+1)%3]=ex(m[a]);p[(A+2)%3]=ex(m[b]);return[p.map(x=>x),norm(p)]};quad(v,[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)])}return malha(v)})(),
 pl:malha((()=>{const v=[],N=[0,1,0];quad(v,[[[-1,0,-1],N],[[-1,0,1],N],[[1,0,1],N],[[1,0,-1],N]]);return v})()),pv:malha((()=>{const v=[],N=[0,0,1];quad(v,[[[-1,-1,0],N],[[1,-1,0],N],[[1,1,0],N],[[-1,1,0],N]]);return v})())};
// lista de desenho com pilha de matrizes
let L_=[],P_=[TR(0,0,0)];const topo=()=>P_[P_.length-1];
function no(m,f){P_.push(m.reduce((a,b)=>mul(a,b),topo()));f();P_.pop()}
const IDS={};const idc=c=>IDS[c]??=((Object.keys(IDS).length*37)%240+8)/255;
function put(geo,m,c,o={},modo=0,par=[1,0,1,0]){L_.push({geo,m:mul(topo(),m),c:typeof c==='string'?hx(c):c,id:o.id!=null?idc(o.id):idc(String(c)),modo,par,mat:o.mat||0,br:o.br||0,corte:o.corte??1e3,ss:o.semSombra})}
const esf=(x,y,z,a,b,d,c,o)=>put(G.esf,mul(TR(x,y,z),o&&o.r?mul(o.r,SC(a,b,d)):SC(a,b,d)),c,o);
const bx=(x,y,z,w,h,d,c,o={})=>put(G.cx,o.r?mul(TR(x,y,z),o.r):TR(x,y,z),c,o,2,[w/2,h/2,d/2,Math.min(o.q??.08,w/2.01,h/2.01,d/2.01)]);
const entreM=(a,b)=>{const y=sub(b,a),l=Math.hypot(...y)||1e-4,Y=esc(y,1/l),x=norm(cruz(Math.abs(Y[2])>.95?[1,0,0]:[0,0,1],Y)),z=cruz(x,Y);return{l,m:[...x,0,...Y,0,...z,0,...a,1]}};
const tubo=(a,b,r1,r2,c,o)=>{const e=entreM(a,b);put(G.cil,mul(e.m,SC(r1,e.l,r1)),c,o,1,[r2/r1,r1/e.l,1,0])};
const cap=(a,b,r1,r2,c,o)=>{tubo(a,b,r1,r2,c,o);esf(...a,r1,r1,r1,c,o);esf(...b,r2,r2,r2,c,o)};
const cobra=(ps,r,c,o)=>{for(let i=0;i<ps.length-1;i++){const f=typeof r==='function'?r:()=>r;cap(ps[i],ps[i+1],f(i/(ps.length-1)),f((i+1)/(ps.length-1)),c,o)}};
const bez=(a,b,c,d,n=10)=>{const o=[];for(let i=0;i<=n;i++){const t=i/n,u=1-t;o.push(a.map((_,k)=>u*u*u*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t*t*t*d[k]))}return o};
// joelho/cotovelo: ponto do meio, dado o alvo
const junta=(a,b,l1,l2,dir)=>{let d=sub(b,a),l=Math.hypot(...d);const mx=(l1+l2)*.999;if(l>mx){b=som(a,esc(d,mx/l));d=sub(b,a);l=mx}const u=esc(d,1/l),k=(l1*l1-l2*l2+l*l)/(2*l),h=Math.sqrt(Math.max(0,l1*l1-k*k));let p=sub(dir,esc(u,dot(dir,u)));return{m:som(a,som(esc(u,k),esc(norm(p),h))),b}};
function pintar(A){ // A: cam{e,c,fov}, noite, furos, lamp, T
 const n=A.noite,sol=norm(mixv([-.45,.80,.62],[.42,.75,.6],n)),LV=mul(orto(17,1,90),olhar(som([A.cam.c[0],Math.max(-1,A.cam.c[1]*.3),-3],esc(sol,45)),[A.cam.c[0],Math.max(-1,A.cam.c[1]*.3),-3])),V=olhar(A.cam.e,A.cam.c),VP=mul(persp(A.cam.fov,W/H,.5,160),V);
 gl.useProgram(P1.p);const u=P1.u,U3=(k,v)=>gl.uniform3fv(u[k],v);gl.uniformMatrix4fv(u.LVP,false,LV);U3('sol',sol);U3('olho',A.cam.e);U3('luz',mixv([.70,.63,.50],[.24,.30,.50],n));U3('amb',mixv([.56,.54,.55],[.42,.48,.76],n));const c1=mixv(hx('#7fbdf0'),hx('#262c5b'),n),c2=mixv(hx('#d8edf5'),hx('#5a68b0'),n);U3('neb',A.neb||mixv([.93,.88,.76],[.30,.35,.62],n));
 gl.uniform1f(u.T,A.T);gl.uniform1f(u.noite,n);gl.uniform2f(u.nev,48,150);gl.uniform4fv(u.lamp,A.lamp||[0,0,0,0]);const fu=A.furos||[];gl.uniform1i(u.nf,fu.length);if(fu.length)gl.uniform4fv(u.furo,new Float32Array(fu.flat()));gl.uniform1i(u.SM,0);gl.uniform1i(u.TX,3);
 gl.enable(gl.DEPTH_TEST);const des=(sb)=>{gl.uniform1i(u.sombra,sb?1:0);gl.uniformMatrix4fv(u.VP,false,sb?LV:VP);for(const d of L_){if(sb&&(d.ss||d.mat===2||d.mat===7))continue;gl.uniformMatrix4fv(u.M,false,d.m);U3('cor',d.c);gl.uniform1f(u.id,d.id);gl.uniform1i(u.modo,d.modo);gl.uniform4fv(u.par,d.par);gl.uniform1i(u.mat,d.mat);gl.uniform1f(u.brilho,d.br);gl.uniform1f(u.corte,d.corte);if(d.tx){gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,d.tx);gl.activeTexture(gl.TEXTURE0)}gl.bindVertexArray(d.geo.vao);gl.drawArrays(gl.TRIANGLES,0,d.geo.n)}};
 gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,null);gl.bindFramebuffer(gl.FRAMEBUFFER,fS);gl.viewport(0,0,SMR,SMR);gl.clear(gl.DEPTH_BUFFER_BIT);des(true);
 gl.bindTexture(gl.TEXTURE_2D,tS);gl.bindFramebuffer(gl.FRAMEBUFFER,fC);gl.viewport(0,0,RW,RH);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);des(false);
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,RW,RH);gl.disable(gl.DEPTH_TEST);gl.useProgram(P2.p);const w=P2.u;[[tC,'C'],[tG,'G'],[tD,'D']].forEach(([t,k],i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform1i(w[k],i)});
 gl.uniform2f(w.px,1/RW,1/RH);gl.uniform1f(w.borda,1.25*RW/1080);gl.uniform1f(w.hor,0);gl.uniform3f(w.X,V[0],V[4],V[8]);gl.uniform3f(w.Y,V[1],V[5],V[9]);gl.uniform3f(w.Z,V[2],V[6],V[10]);gl.uniform1f(w.tf,Math.tan(A.cam.fov/2));gl.uniform1f(w.asp,W/H);gl.uniform1f(w.noite,n);gl.uniform1f(w.T,A.T);
 gl.uniform3fv(w.c1,c1);gl.uniform3fv(w.c2,c2);gl.uniform3fv(w.sold,norm(A.astro||[.10,.36,-1]));gl.uniform3fv(w.lin,hx('#3b2114'));gl.uniform3fv(w.linN,hx('#14132e'));gl.bindVertexArray(G.pl.vao);gl.drawArrays(gl.TRIANGLES,0,3);
 g.imageSmoothingQuality='high';g.drawImage(tela,0,0,W,H);L_=[]}
// letreiro: letras entram uma a uma
function letreiro(tx,y,tam,cor,q,sai=0){if(q<=0||sai>=1)return;g.save();g.scale(W/1080,W/1080);g.globalAlpha=1-sai;let z=tam;g.font=`${z}px AB`;while(g.measureText(tx).width>960){z-=2;g.font=`${z}px AB`}g.textBaseline='middle';g.lineJoin='round';let x=540-g.measureText(tx).width/2;[...tx].forEach((c,i)=>{const k=clamp(q*tx.length*1.15-i*.9),w=g.measureText(c).width;if(k>0){g.save();g.translate(x+w/2,y+(1-salta(k))*60);g.scale(salta(k),salta(k));g.textAlign='center';g.lineWidth=z*.2;g.strokeStyle='#2c1a12';g.strokeText(c,0,0);g.fillStyle=cor;g.fillText(c,0,0);g.restore()}x+=w});g.restore()}

const _TX={};let _TXn=[];
function texDe(k,w,h,des){if(!_TX[k]){const c=document.createElement('canvas');c.width=w;c.height=h;des(c.getContext('2d'));const t=gl.createTexture();gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.activeTexture(gl.TEXTURE0);_TX[k]=t;_TXn.push(k);if(_TXn.length>60){const v=_TXn.shift();gl.deleteTexture(_TX[v]);delete _TX[v]}}return _TX[k]}
