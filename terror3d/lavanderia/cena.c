// A LAVANDERIA (isca): animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: a lavanderia coletiva do prédio às 3h: piso e azulejo, lâmpada fluorescente, três máquinas de abrir pela frente.
// A do meio liga sozinha; pelo vidro da porta se vê o tambor e as roupas girando (traçados aqui dentro). O aviso fica na tampa.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
#define v(a,b,c) ((V){a,b,c})
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float k){return v(a.x*k,a.y*k,a.z*k);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V vm(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nor(V a){return mul(a,1/(len(a)+1e-9f));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mx(float a,float b){return a>b?a:b;} static inline float mn(float a,float b){return a<b?a:b;}
static inline float lerp(float a,float b,float t){return a+(b-a)*t;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return lerp(lerp(h3(i,j,1),h3(i+1,j,1),a),lerp(h3(i,j+1,1),h3(i+1,j+1,1),a),b);}
static float fbm(float x,float y){return .55f*ns(x,y)+.28f*ns(x*2.1f,y*2.1f)+.17f*ns(x*4.3f,y*4.3f);}
static inline float box(V p,V b){V d=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);float o=len(v(mx(d.x,0),mx(d.y,0),mx(d.z,0)));return o+mn(mx(d.x,mx(d.y,d.z)),0);}
static inline float rbox(V p,V b,float r){return box(p,v(b.x-r,b.y-r,b.z-r))-r;}
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,giro,treme,mz,disp,luz,racha,liga,grao;}P;
#define NP 16
static P q;
enum{M_PISO=1,M_PAR,M_TETO,M_MAQ,M_ANEL,M_VIDRO,M_PAINEL,M_VISOR,M_BOTAO,M_PAPEL,M_TUBO,M_CANO};
static unsigned char tx[320*300];static float amostra(float u,float w,int x0,int y0,int ww,int hh){int x=x0+cl(u*ww,0,ww-1),y=y0+cl(w*hh,0,hh-1);return tx[y*320+x]/255.f;}
#define ZM 2.07f
static V M2;   // centro da máquina do meio (com o tremor e o andar)
static float maquina(V p,float x0,float zc,int*m){V c=sub(p,v(x0,.425f,zc));if(box(c,v(.34f,.48f,.35f))>.05f)return box(c,v(.31f,.45f,.32f));
 float d=rbox(c,v(.29f,.425f,.3f),.025f);*m=M_MAQ;
 V o=sub(c,v(0,.025f,-.3f));float rr=sqrtf(o.x*o.x+o.y*o.y);float e=sqrtf((rr-.19f)*(rr-.19f)+o.z*o.z)-.03f;if(e<d){d=e;*m=M_ANEL;}
 e=mx(rr-.19f,fabsf(o.z-.005f)-.006f);if(e<d){d=e;*m=M_VIDRO;}
 e=box(sub(c,v(.1f,.33f,-.3f)),v(.11f,.035f,.006f));if(e<d){d=e;*m=M_VISOR;}
 e=mx(sqrtf((c.x+.17f)*(c.x+.17f)+(c.y-.33f)*(c.y-.33f))-.035f,fabsf(c.z+.31f)-.012f);if(e<d){d=e;*m=M_BOTAO;}
 return d;}
static float mapa(V p,int*m){float d=p.y;*m=M_PISO;float e=2.6f-p.y;if(e<d){d=e;*m=M_TETO;}
 e=mn(mn(2.0f-p.x,2.0f+p.x),mn(2.42f-p.z,p.z+2.0f));if(e<d){d=e;*m=M_PAR;}
 e=box(sub(p,v(0,2.5f,.6f)),v(.6f,.025f,.025f));if(e<d){d=e;*m=M_TUBO;}
 e=box(sub(p,v(0,1.4f,2.38f)),v(1.6f,.02f,.02f));if(e<d){d=e;*m=M_CANO;}
 int k;e=maquina(p,-.75f,ZM,&k);if(e<d){d=e;*m=k;}e=maquina(p,.75f,ZM,&k);if(e<d){d=e;*m=k;}
 e=maquina(p,M2.x,M2.z,&k);if(e<d){d=e;*m=k==M_MAQ?M_PAINEL*0+M_MAQ:k;}
 // o aviso, na tampa da máquina do meio
 e=box(sub(p,v(M2.x,.853f,M2.z-.08f)),v(.15f,.002f,.1f));if(e<d){d=e;*m=M_PAPEL;}
 return d;}
static V normal(V p){float e=.0007f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.004f;for(int i=0;i<180;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0005f*(1+t*2)){*m=k;return t;}t+=s*.9f;if(t>mxd)break;}*m=0;return mxd;}
static V luzes(V p,V n,V d,float es){V c=v(.012f,.013f,.016f);
 // a fluorescente (comprida): soma de 3 pontos ao longo do tubo
 for(int i=-1;i<=1;i++){V L=v(i*.5f,2.45f,.6f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);V h=nor(sub(l_,d));float sp=es>0?powf(mx(dot(n,h),0),50)*es:0;c=add(c,mul(v(.85f,.95f,1),(nl+sp)*q.luz*.5f/(1+D*D*.35f)));}
 // o painel aceso da máquina do meio
 if(q.liga>0){V L=add(M2,v(.1f,.33f,-.36f));V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);c=add(c,mul(v(.3f,.9f,.6f),mx(dot(n,l_),0)*q.liga*.02f/(.01f+D*D)));}
 return c;}
// por dentro do tambor: um cilindro furado e as roupas girando
static float dentro(V c,int*m){float r=sqrtf(c.x*c.x+c.y*c.y);float d=.2f-r;*m=1;float e=.47f-c.z;if(e<d){d=e;*m=1;}
 float ca=cosf(q.giro),sa=sinf(q.giro);
 {V a1=v(.13f*cosf(.7f),.13f*sinf(.7f),.12f),a2=v(-.02f,.15f,.3f),a3=v(-.13f,.02f,.2f);V A1=v(a1.x*ca-a1.y*sa,a1.x*sa+a1.y*ca,a1.z),A2=v(a2.x*ca-a2.y*sa,a2.x*sa+a2.y*ca,a2.z),A3=v(a3.x*ca-a3.y*sa,a3.x*sa+a3.y*ca,a3.z);
  V pa=sub(c,A1),ba=sub(A2,A1);float hh=cl(dot(pa,ba)/dot(ba,ba),0,1);float f=len(sub(pa,mul(ba,hh)))-.032f+.004f*sinf(hh*40);
  pa=sub(c,A2);ba=sub(A3,A2);hh=cl(dot(pa,ba)/dot(ba,ba),0,1);f=mn(f,len(sub(pa,mul(ba,hh)))-.03f+.004f*sinf(hh*40));if(f<d){d=f;*m=3;}   // a manga de um moletom
  V b1=v(-.1f*cosf(2.5f),-.12f,.35f),b2=v(-.02f,-.16f,.38f),b3=v(.03f,-.13f,.42f);V B1=v(b1.x*ca-b1.y*sa,b1.x*sa+b1.y*ca,b1.z),B2=v(b2.x*ca-b2.y*sa,b2.x*sa+b2.y*ca,b2.z),B3=v(b3.x*ca-b3.y*sa,b3.x*sa+b3.y*ca,b3.z);
  pa=sub(c,B1);ba=sub(B2,B1);hh=cl(dot(pa,ba)/dot(ba,ba),0,1);f=len(sub(pa,mul(ba,hh)))-.022f;pa=sub(c,B2);ba=sub(B3,B2);hh=cl(dot(pa,ba)/dot(ba,ba),0,1);f=mn(f,len(sub(pa,mul(ba,hh)))-.024f);if(f<d){d=f;*m=4;}}   // uma meia
 for(int k=0;k<6;k++){float a=k*.628f+h3(k,3,3);float rr=.11f+.05f*h3(k,4,4);V b=v(rr*cosf(a),rr*sinf(a),.08f+.035f*k);
  float cai=1-cl(fabsf(sinf(q.giro*.5f))*3,0,1)*0;V bb=v(b.x*ca-b.y*sa,b.x*sa+b.y*ca,b.z);
  V w=sub(c,bb);float f=len(v(w.x,w.y*1.4f,w.z*.8f))-(.05f+.02f*h3(k,5,5))+.008f*sinf(w.x*70+k)*sinf(w.y*60+w.z*50);if(f*.7f<d){d=f*.7f;*m=2+k%3;}}
 return d;}
static V vidro(V o,V d,V p,V n){V c=sub(p,v(M2.x,.45f,M2.z-.3f));
 V e_;float F=.08f+.6f*powf(1-cl(-dot(d,n),0,1),4);V r=sub(d,mul(n,2*dot(d,n)));V refl=mul(v(.7f,.75f,.8f),q.luz*.25f*powf(mx(r.y,0),2));
 // marcha dentro do tambor (coordenadas locais da máquina)
 V oc=c,dc=d;float t=.01f;int m=0;for(int i=0;i<60;i++){V x=add(oc,mul(dc,t));int k;float s=dentro(x,&k);if(s<.001f){m=k;break;}t+=s*.8f;if(t>.8f)break;}
 V in=v(.01f,.01f,.012f);if(m){V x=add(oc,mul(dc,t));float lu=.08f*q.luz+.25f*q.liga;
  if(m==1){float aa=atan2f(x.y,x.x)*.2f*16,zz=x.z*16;float hx=aa-roundf(aa),hz=zz-roundf(zz);float fu=(hx*hx+hz*hz<.06f&&x.z<.44f)?.35f:1;in=mul(v(.5f,.52f,.55f),lu*fu*(.5f+x.z));}
  else{V co=m==2?v(.22f,.22f,.24f):m==3?v(.38f,.08f,.07f):v(.55f,.53f,.5f);float dob=.55f+.45f*ns(x.x*55+x.z*30,x.y*55);float rib=m==3?.8f+.2f*sinf((x.x+x.y)*300):1;dob*=rib;in=mul(co,lu*dob);}}
 V col=add(mul(refl,F),mul(in,1-F));
 // a palma batendo por dentro (escura, apertada contra o vidro, escorrega um pouco)
 if(q.racha>0){float sl=.03f*cl(q.racha-1,0,1);float hx=c.x+.02f,hy=c.y+.02f+sl;float pm=len(v(hx/.055f,hy/.065f,0));float fi=1e9;
  for(int k=0;k<4;k++){float fx=-.045f+k*.03f,fy=.06f,ly=k==0||k==3?.065f:.085f;float ax=fx-.01f*(k-1.5f),ay=fy+ly;float px=hx-fx,py=hy-fy,bx=ax-fx,by=ay-fy;float hh=cl((px*bx+py*by)/(bx*bx+by*by),0,1);fi=mn(fi,sqrtf((px-bx*hh)*(px-bx*hh)+(py-by*hh)*(py-by*hh))/.012f);}
  {float px=hx+.06f,py=hy+.0f,bx=-.04f,by=.05f;float hh=cl((px*bx+py*by)/(bx*bx+by*by),0,1);fi=mn(fi,sqrtf((px-bx*hh)*(px-bx*hh)+(py-by*hh)*(py-by*hh))/.014f);}
  float g_=mn(pm,fi);float pal=ss(1.1f,.85f,g_)*cl(q.racha*1.5f,0,1);float bor=ss(.8f,1.f,g_)*pal;float bl=.75f+.25f*ns(c.x*150,c.y*150);col=add(mul(col,1-.95f*pal),mul(v(.62f*bl,.58f*bl,.52f*bl),(pal-bor*.8f)*(.55f+q.luz)));
  // a trinca: raios retos e quebrados saindo do ponto da pancada, e anéis em polígono
  V cr=v(c.x-.06f,c.y-.07f,0);float a=atan2f(cr.y,cr.x),rr=len(cr);float li=0;
  for(int k=0;k<9;k++){float ak=k*.698f+h3(k,1,1)*.45f;float seg=floorf(rr/.035f);ak+=.12f*(h3(k,(int)seg,3)-.5f);float da=fabsf(fmodf(a-ak+31.4159f,6.2832f)-3.1416f);
   if(da*rr<.0012f&&rr<(.12f+.12f*h3(k,2,2))*cl(q.racha,0,1))li=1;}
  for(int k=1;k<4;k++){float R0=k*.04f;float sec=floorf(a/.6f);float rk=R0*(1+.15f*(h3(k,(int)sec+9,4)-.5f));if(fabsf(rr-rk)<.0011f&&h3(k,(int)sec+20,5)>.35f&&q.racha>.4f)li=1;}
  col=add(mul(col,1-li*.4f),mul(v(.85f,.9f,.95f),li*.6f*(.4f+q.luz)));}
 return col;}
static V cena(V o,V d,unsigned sx,unsigned sy){int m;float t=marcha(o,d,12.f,&m);if(!m)return v(0,0,0);V p=add(o,mul(d,t));V n=normal(p);
 V a=v(.3f,.3f,.3f),e=v(0,0,0);float es=0;
 switch(m){
  case M_PISO:{float s=.8f+.25f*fbm(p.x*4,p.z*4);float tl=(fabsf(fmodf(p.x+40,.4f)-.2f)<.006f||fabsf(fmodf(p.z+40,.4f)-.2f)<.006f)?.55f:1;a=v(.32f*s*tl,.33f*s*tl,.33f*s*tl);es=.25f;
   float um=ss(.5f,.2f,len(v(p.x-M2.x,0,p.z-(M2.z-.45f))))*.6f;a=mul(a,1-um*.3f);es+=um*1.5f;break;}   // poça de água na frente da máquina
  case M_PAR:{float s=.85f+.2f*fbm(p.x*3+p.z*3,p.y*3);if(p.y<1.5f){float tl=(fabsf(fmodf(p.x+p.z+40,.15f)-.075f)<.004f||fabsf(fmodf(p.y+40,.15f)-.075f)<.004f)?.6f:1;a=v(.62f*s*tl,.64f*s*tl,.63f*s*tl);es=.6f;}else a=v(.45f*s,.47f*s,.42f*s);break;}
  case M_TETO:a=v(.4f,.4f,.4f);break;
  case M_TUBO:{e=mul(v(1.6f,1.8f,1.9f),q.luz);a=v(.8f,.8f,.8f);break;}
  case M_CANO:a=v(.3f,.3f,.3f);es=.8f;break;
  case M_MAQ:{float s=.9f+.1f*ns(p.x*20,p.y*20);a=v(.78f*s,.78f*s,.76f*s);es=.6f;break;}
  case M_ANEL:a=v(.5f,.5f,.52f);es=1.2f;break;
  case M_BOTAO:a=v(.25f,.25f,.27f);es=.8f;break;
  case M_VISOR:{a=v(.02f,.03f,.03f);es=1.0f;if(fabsf(p.x-M2.x-.1f)<.12f&&q.liga>0){float u=(p.x-(M2.x-.01f))/.22f,w=1-(p.y-(.425f+.33f-.035f))/.07f;int k=(int)q.disp;float g=amostra(u,w,(k%2)*160,220+(k/2)*40,160,40);e=mul(v(.3f,1,.6f),g*1.4f*q.liga);}break;}
  case M_PAPEL:{float u=(p.x-(M2.x-.15f))/.3f,w=(M2.z+.02f-p.z)/.2f;float k=amostra(u,w,0,0,320,220);if(w>.5f&&k<.5f)a=v(.75f,.06f,.05f);else a=v(.8f*k,.78f*k,.72f*k);break;}
  case M_VIDRO:{V c=vidro(o,d,p,n);return add(c,mul(luzes(p,n,d,1.f),.0f));}
 }
 V c=luzes(p,n,d,es);float ao;{int k;ao=.45f+.55f*cl(mapa(add(p,mul(n,.06f)),&k)/.06f,0,1);}
 return add(mul(vm(c,a),ao),e);}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  M2=v(.03f*q.treme*sinf(q.t*41),0,ZM+q.mz+.02f*q.treme*sinf(q.t*37+1));
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,i,j);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
