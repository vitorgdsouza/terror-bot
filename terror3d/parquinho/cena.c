// O PARQUINHO (isca): animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: a praça do bairro de madrugada, com neblina parada. Um caminho de cimento, a grade baixa do parquinho com a placa
// de metal (e o adendo à mão), o tanque de areia com o balanço de dois assentos em correntes, a gangorra, um banco,
// o poste de luz de sódio (laranja, com halo na neblina), árvores e casas ao longe. Os ângulos dos dois balanços vêm de fora
// (q.aL, q.aR); q.pe conta as marquinhas de pé descalço na areia; q.peso afunda o assento da direita (peso que não se vê).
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
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-r;}
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,aL,aR,pe,peso,luz,grao;}P;
#define NP 14
static P q;
enum{M_CHAO=1,M_CAMINHO,M_AREIA,M_MEIOFIO,M_GRADE,M_PLACA,M_FERRO,M_CORRENTE,M_ASSENTO,M_GANG,M_BANCO,M_POSTE,M_LAMPADA,M_TRONCO,M_COPA,M_CASA};
static unsigned char tx[320*300];static float amostra(float u,float w,int y0,int hh){int x=cl(u*320,0,319),y=y0+cl(w*hh,0,hh-1);return tx[y*320+x]/255.f;}
#define PY 2.25f
#define PZ 3.0f
#define LC 1.8f
#define XL -.55f
#define XR .55f
static V LUZ;   // a lâmpada de sódio do poste
// ---------- o balanço ----------
static V SL,SR_;static float cL,sL,cR,sR;
static float assento(V p,V S,float c,float s,float peso){V r=sub(p,S);if(len(r)>.35f)return len(r)-.3f;
 V l=v(r.x,r.y*c+r.z*s,-r.y*s+r.z*c);l.y-=-peso*.035f*(1-cl(l.x*l.x/.05f,0,1));return rbox(l,v(.23f,.022f,.095f),.012f);}
static float corrente(V p,V a,V b){V pa=sub(p,a),ba=sub(b,a);float L=len(ba);float h=cl(dot(pa,ba)/(L*L),0,1);float d=len(sub(pa,mul(ba,h)));
 float s=h*L/.032f;float f=s-floorf(s);float elo=.0035f+.0035f*powf(sinf(f*3.1416f),.5f);return (d-elo)*.8f;}
static float balanco(V p,int*m){float d=1e9;
 if(fabsf(p.z-PZ)>2.1f||p.y>2.5f||fabsf(p.x)>2.0f)return box(sub(p,v(0,1.3f,PZ)),v(1.9f,1.2f,2.0f));
 // a trave e as pernas em A
 float e=cap(p,v(-1.38f,PY+.03f,PZ),v(1.38f,PY+.03f,PZ),.045f);
 for(int s=-1;s<=1;s+=2)for(int k=-1;k<=1;k+=2)e=mn(e,cap(p,v(s*1.38f,PY+.03f,PZ),v(s*1.62f,0,PZ+k*.8f),.038f));
 if(e<d){d=e;*m=M_FERRO;}
 // os dois assentos e as correntes
 e=assento(p,SL,cL,sL,0);if(e<d){d=e;*m=M_ASSENTO;}e=assento(p,SR_,cR,sR,q.peso);if(e<d){d=e;*m=M_ASSENTO;}
 if(fabsf(p.x-XL)<.3f){e=mn(corrente(p,v(XL-.21f,PY,PZ),add(SL,v(-.21f,.02f*cL,.02f*sL))),corrente(p,v(XL+.21f,PY,PZ),add(SL,v(.21f,.02f*cL,.02f*sL))));if(e<d){d=e;*m=M_CORRENTE;}}
 if(fabsf(p.x-XR)<.3f){e=mn(corrente(p,v(XR-.21f,PY,PZ),add(SR_,v(-.21f,.02f*cR,.02f*sR))),corrente(p,v(XR+.21f,PY,PZ),add(SR_,v(.21f,.02f*cR,.02f*sR))));if(e<d){d=e;*m=M_CORRENTE;}}
 return d;}
// ---------- as marquinhas de pé descalço na areia: saem de baixo do balanço da direita e vêm na sua direção ----------
#define NPE 6
static V pePos(int k){float u=k/(float)(NPE-1);return v(XR+(k&1?.055f:-.055f),0,lerp(PZ-.15f,1.45f,u));}
static float pegada(V p){float w=0;for(int k=0;k<NPE;k++){float on=cl(q.pe-k,0,1);if(on<=0)break;V c=pePos(k);float u=(c.z-p.z),s=p.x-c.x;   // u: para a frente (z negativo)
  if(fabsf(u)>.11f||fabsf(s)>.06f)continue;
  float f=mn(len(v((u+.035f)/.028f,0,s/.024f)),len(v((u-.02f)/.036f,0,s/.03f)));f=mn(f,len(v((u+.0f)/.05f,0,(s+.008f*(k&1?-1:1))/.018f)));
  float tw=1e9;for(int j=0;j<5;j++){float ts=(j-2)*.0125f;tw=mn(tw,len(v((u-.062f+.005f*abs(j-2))/.011f,0,(s-ts)/.0065f)));}   // dedinhos
  float g=mn(f,tw);w=mx(w,ss(1.15f,.8f,g)*on);}
 return w;}
static float cena_sdf(V p,int*m){
 float d=p.y;*m=M_CHAO;
 // o tanque de areia (um pouco abaixo do meio-fio) e o meio-fio de concreto
 if(p.x>-1.75f&&p.x<1.75f&&p.z>.95f&&p.z<5.05f){float ar=p.y-.03f;if(p.x>-1.65f&&p.x<1.65f&&p.z>1.05f&&p.z<4.95f){d=ar;*m=M_AREIA;}
  float e=mx(box(sub(p,v(0,.06f,3)),v(1.75f,.06f,2.05f)),-box(sub(p,v(0,.06f,3)),v(1.65f,.2f,1.95f)));if(e<d){d=e;*m=M_MEIOFIO;}}
 int k=0;float e=balanco(p,&k);if(e<d){d=e;*m=k;}
 // a grade baixa do parquinho (z=.5), com a abertura da entrada e a placa
 if(fabsf(p.z-.5f)<.25f&&p.y<1.2f){float xx=p.x-roundf(p.x/.13f)*.13f;float g=box(v(xx,p.y-.45f,p.z-.5f),v(.009f,.45f,.009f));
  g=mn(g,box(sub(p,v(0,.1f,.5f)),v(3.4f,.018f,.018f)));g=mn(g,box(sub(p,v(0,.88f,.5f)),v(3.4f,.022f,.022f)));g=mx(g,fabsf(p.x)-3.4f);g=mx(g,-box(sub(p,v(.6f,.5f,.5f)),v(.42f,.7f,.1f)));   // a entrada: sem grade
  static const float PX_[7]={-3.4f,-2.15f,-.5f,.15f,1.05f,2.2f,3.4f};for(int s=0;s<7;s++)g=mn(g,box(sub(p,v(PX_[s],.5f,.5f)),v(.03f,.5f,.03f)));
  if(g<d){d=g;*m=M_GRADE;}
  g=box(sub(p,v(-1.0f,.62f,.485f)),v(.26f,.18f,.006f));if(g<d){d=g;*m=M_PLACA;}}
 else d=mn(d,mx(fabsf(p.z-.5f)-.2f,p.y-1.15f));
 // a gangorra (parada) e o banco
 if(fabsf(p.x-3.1f)<1.5f&&fabsf(p.z-2.0f)<.5f){float a=-.19f,c=cosf(a),s=sinf(a);V r0=sub(p,v(3.1f,.42f,2.0f));V r=v(r0.z,r0.y,r0.x);V l=v(r.x,r.y*c-r.z*s,r.y*s+r.z*c);   // ao longo de x
  float g=box(l,v(.12f,.025f,1.25f));for(int j=-1;j<=1;j+=2)g=mn(g,cap(l,v(-.1f,.04f,j*1.0f),v(-.1f,.2f,j*1.0f),.015f)),g=mn(g,cap(l,v(.1f,.04f,j*1.0f),v(.1f,.2f,j*1.0f),.015f)),g=mn(g,cap(l,v(-.1f,.2f,j*1.0f),v(.1f,.2f,j*1.0f),.015f));
  g=mn(g,box(sub(p,v(3.1f,.2f,2.0f)),v(.1f,.2f,.08f)));if(g<d){d=g;*m=M_GANG;}}
 else d=mn(d,box(sub(p,v(3.1f,.5f,2.0f)),v(1.45f,.5f,.45f)));
 if(fabsf(p.x+2.85f)<.4f&&fabsf(p.z-2.4f)<1.0f&&p.y<1.0f){float g=box(sub(p,v(-2.85f,.44f,2.4f)),v(.2f,.025f,.85f));g=mn(g,box(sub(p,v(-3.02f,.68f,2.4f)),v(.02f,.12f,.85f)));
  for(int j=-1;j<=1;j+=2)g=mn(g,box(sub(p,v(-2.9f,.22f,2.4f+j*.7f)),v(.17f,.22f,.03f)));if(g<d){d=g;*m=M_BANCO;}}
 else d=mn(d,box(sub(p,v(-2.85f,.5f,2.4f)),v(.35f,.5f,.95f)));
 // o poste de luz
 {float g=cap(p,v(2.3f,0,-.6f),v(2.3f,3.85f,-.6f),.06f);g=mn(g,cap(p,v(2.3f,3.85f,-.6f),v(1.75f,3.95f,-.6f),.035f));if(g<d){d=g;*m=M_POSTE;}
  g=rbox(sub(p,v(1.65f,3.9f,-.6f)),v(.18f,.06f,.11f),.03f);if(g<d){d=g;*m=M_LAMPADA;}}
 // árvores e casas ao longe
 {static const float T[5][3]={{-4.3f,6.2f,1.2f},{4.1f,6.8f,1.1f},{-4.6f,-1.8f,1.0f},{5.0f,1.8f,1.3f},{-1.0f,9.5f,1.4f}};
  for(int i=0;i<5;i++){V b=v(T[i][0],0,T[i][1]);float r=T[i][2];V w=sub(p,b);if(w.x*w.x+w.z*w.z>(r+.6f)*(r+.6f)){float g=sqrtf(w.x*w.x+w.z*w.z)-r-.4f;d=mn(d,g);continue;}
   float g=cap(p,b,add(b,v(0,2.6f,0)),.12f);if(g<d){d=g;*m=M_TRONCO;}
   V cc=add(b,v(0,3.2f,0));float c=len(v(w.x,(p.y-cc.y)*1.25f,w.z))-r-.25f*(fbm(p.x*2.5f+p.y,p.z*2.5f+p.y*1.3f)-.5f);c*=.7f;if(c<d){d=c;*m=M_COPA;}}}
 {float g=15.f-p.z;float hh=1.8f+1.6f*h3((int)floorf(p.x/3.2f),2,2);g=mx(g,p.y-hh);if(g<d){d=g;*m=M_CASA;}}
 return d;}
static V normal(V p){float e=.0008f;int m;float d=cena_sdf(p,&m);return nor(v(cena_sdf(v(p.x+e,p.y,p.z),&m)-d,cena_sdf(v(p.x,p.y+e,p.z),&m)-d,cena_sdf(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.004f;for(int i=0;i<200;i++){V p=add(o,mul(d,t));int k;float s=cena_sdf(p,&k);if(s<.0005f*(1+t*2)){*m=k;return t;}t+=s*.9f;if(t>mxd)break;}*m=0;return mxd;}
static float sombra(V p,V L){V d=sub(L,p);float D=len(d);d=mul(d,1/D);float t=.06f,r=1;for(int i=0;i<64&&t<D-.3f;i++){int k;float h=cena_sdf(add(p,mul(d,t)),&k);if(h<.001f)return 0;t+=cl(h,.01f,.35f);}return cl(r,0,1);}
// ---------- luz e neblina ----------
static V ceu(V d){float g=cl(d.y,0,1);return add(v(.012f,.013f,.018f),mul(v(.015f,.015f,.02f),1-g));}
static V neblina(V o,V d,float t,V c){   // neblina parada: escurece com a distância e espalha a luz do poste (halo)
 float k=1-expf(-t*.13f);V f=v(.012f,.012f,.016f);c=add(mul(c,1-k),mul(f,k));
 V w=sub(LUZ,o);float b=dot(w,d);float h=len(sub(w,mul(d,b)))+.05f;float I=(atanf((t-b)/h)+atanf(b/h))/h;c=add(c,mul(v(1.f,.58f,.26f),I*.07f*q.luz));
 return c;}
static V shade(V o,V d,float t,int m){V p=add(o,mul(d,t));V n=normal(p);V a=v(.3f,.3f,.3f);V e=v(0,0,0);float es=0;
 switch(m){
  case M_CHAO:{float s=.6f+.5f*fbm(p.x*2.2f,p.z*2.2f);float gr=1-.3f*cl(1-t/5,0,1)*ns(p.x*40,p.z*40);a=v(.09f*s*gr,.13f*s*gr,.07f*s*gr);
   if(fabsf(p.x+.2f)<.8f&&p.z<.3f){float tl=(fabsf(fmodf(p.x+40,.4f)-.2f)<.008f||fabsf(fmodf(p.z+40,.4f)-.2f)<.008f)?.55f:1;float s2=.75f+.3f*fbm(p.x*5,p.z*5);a=v(.36f*s2*tl,.35f*s2*tl,.33f*s2*tl);es=.5f;}   // o caminho de cimento (molhado de sereno)
   break;}
  case M_AREIA:{float s=.85f+.15f*fbm(p.x*3,p.z*3)+.16f*cl(1-t/2.2f,0,1)*(ns(p.x*150,p.z*150)-.5f);a=v(.52f*s,.44f*s,.32f*s);
   // o sulco embaixo de cada balanço, de tanto pé arrastar
   for(int i=-1;i<=1;i+=2){float sx=i<0?XL:XR;float g=ss(.22f,.05f,fabsf(p.x-sx))*ss(1.0f,.3f,fabsf(p.z-PZ));a=mul(a,1-.28f*g);}
   float w=pegada(p);if(w>0){float ww=pegada(add(p,v(.01f,0,.01f)));float rim=cl((w-ww)*4,-1,1);a=mul(a,1-.8f*w);a=add(a,mul(v(.14f,.12f,.09f),mx(rim,0)));}
   break;}
  case M_MEIOFIO:{float s=.8f+.2f*fbm(p.x*8+p.y*5,p.z*8);a=v(.42f*s,.41f*s,.39f*s);es=.2f;break;}
  case M_GRADE:{float r=ns(p.x*30,p.y*30);a=r>.72f?v(.2f,.1f,.05f):v(.1f,.18f,.12f);es=.7f;break;}   // verde, com ferrugem
  case M_PLACA:{if(n.z<-.5f){float u=(p.x+1.26f)/.52f,w=1-(p.y-.44f)/.36f;float k=amostra(u,w,0,220);if(w>.67f&&w<.95f&&k<.5f)a=v(.75f,.07f,.05f);else if(w>.5f&&k<.5f)a=v(.05f,.07f,.2f);else a=v(.78f*k,.78f*k,.74f*k);es=.5f;}else a=v(.2f,.2f,.2f);break;}
  case M_FERRO:{float r=ns(p.x*12+p.z*9,p.y*12);a=r>.7f?v(.22f,.1f,.05f):v(.08f,.2f,.35f);es=.8f;break;}   // azul desbotado, com ferrugem
  case M_CORRENTE:{float r=ns(p.y*60,p.x*60+p.z*60);a=v(.11f+.06f*r,.105f+.02f*r,.1f);es=1.3f;break;}
  case M_ASSENTO:{float gr=.8f+.2f*sinf(p.x*140+6*ns(p.x*8,p.y*30+p.z*30));float lasca=ns(p.x*22,p.y*22+p.z*22);a=lasca>.66f?v(.3f*gr,.22f*gr,.14f*gr):v(.5f*gr,.11f*gr,.07f*gr);es=.3f;break;}   // madeira pintada de vermelho, descascando
  case M_GANG:{float r=ns(p.x*10,p.z*10+p.y*10);a=r>.7f?v(.25f,.16f,.08f):v(.55f,.42f,.08f);es=.4f;break;}   // amarela desbotada
  case M_BANCO:{float gr=.8f+.2f*sinf(p.z*90);a=v(.2f*gr,.14f*gr,.09f*gr);es=.2f;break;}
  case M_POSTE:a=v(.25f,.25f,.26f);es=.6f;break;
  case M_LAMPADA:{a=v(.3f,.3f,.3f);if(n.y<-.5f)e=mul(v(2.2f,1.3f,.6f),q.luz);break;}
  case M_TRONCO:a=v(.08f,.06f,.05f);break;
  case M_COPA:{float s=.5f+.7f*fbm(p.x*5+p.y*3,p.z*5);a=v(.04f*s,.08f*s,.04f*s);break;}
  case M_CASA:{a=v(.06f,.06f,.065f);float fx=fmodf(p.x+320,3.2f),fy=p.y;if(fx>1.0f&&fx<1.6f&&fy>.7f&&fy<1.3f){int c=(int)floorf(p.x/3.2f);if(h3(c,7,1)>.75f)e=v(.0f,.0f,.0f);}break;}
 }
 V c=v(.014f,.016f,.022f);   // ambiente
 V M=nor(v(.4f,.6f,.7f));float nl=mx(dot(n,M),0);c=add(c,mul(v(.05f,.06f,.09f),nl));   // o luar, fraco na neblina
 {V l_=sub(LUZ,p);float D=len(l_);l_=mul(l_,1/D);float nl2=mx(dot(n,l_),0);if(m==M_CORRENTE)nl2=.4f+.6f*nl2;V h2=nor(sub(l_,d));float sp2=es>0?powf(mx(dot(n,h2),0),40)*es:0;
  float sh=(nl2>0&&t<16&&m!=M_COPA&&m!=M_LAMPADA)?sombra(add(p,mul(n,.015f)),LUZ):1;c=add(c,mul(v(1.f,.6f,.3f),(nl2+sp2)*sh*2.6f*q.luz/(1+D*D*.3f)));}
 {int k;float ao=.5f+.5f*cl(cena_sdf(add(p,mul(n,.08f)),&k)/.08f,0,1);c=mul(c,ao);}
 return add(vm(c,a),e);}
static V cena(V o,V d){int m;float t=marcha(o,d,40.f,&m);V c=m?shade(o,d,t,m):ceu(d);return neblina(o,d,m?t:40.f,c);}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 LUZ=v(1.65f,3.82f,-.6f);
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  cL=cosf(q.aL);sL=sinf(q.aL);cR=cosf(q.aR);sR=sinf(q.aR);SL=v(XL,PY-LC*cL,PZ-LC*sL);SR_=v(XR,PY-LC*cR,PZ-LC*sR);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
