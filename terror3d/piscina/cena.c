// A PISCINA: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: a piscina do condomínio às 2h: deck de pedra, borda branca, espreguiçadeiras, grade com portão e placa,
// a caixa do interruptor da luz da piscina, a cerca viva e o prédio ao fundo. A água é um plano com ondas (anéis),
// reflexo e refração calculados; a luz de dentro da piscina acende com q.luz. As pegadas molhadas saem da água (q.pe).
// Motor leve: nenhuma sombra marchada; o fundo da piscina é uma caixa analítica.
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
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-r;}
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,luz,onda,ox,oz,ot,pe,cel,grao,sw;}P;
#define NP 17
static P q;
enum{M_DECK=1,M_BORDA,M_GRADE,M_PLACA,M_CAIXA,M_ALAV,M_CADEIRA,M_CEL,M_TELA,M_PREDIO,M_CERCA,M_LAMPADA};
#define PX 2.0f
#define Z0 1.5f
#define Z1 9.5f
#define PD 1.4f
#define WY -.12f
static unsigned char tx[320*300];static float amostra(float u,float w,int y0,int hh){int x=cl(u*320,0,319),y=y0+cl(w*hh,0,hh-1);return tx[y*320+x]/255.f;}
static float cadeira(V p,float x0){V c=sub(p,v(x0,0,-.7f));if(box(c,v(.45f,.8f,1.1f))>.1f)return box(c,v(.4f,.7f,1.0f));
 float d=box(sub(c,v(0,.32f,.15f)),v(.33f,.035f,.72f));
 float a=.95f,ca=cosf(a),sa=sinf(a);V b=sub(c,v(0,.32f,-.57f));V r=v(b.x,b.y*ca+b.z*sa,-b.y*sa+b.z*ca);d=mn(d,box(sub(r,v(0,.03f,-.34f)),v(.33f,.03f,.34f)));
 for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2)d=mn(d,box(sub(c,v(i*.3f,.15f,.15f+j*.6f)),v(.025f,.16f,.025f)));return d;}
static float mapa(V p,int*m){
 // o deck (sólido abaixo de y=0) com a piscina escavada
 float d=mx(p.y,-box(sub(p,v(0,-PD,(Z0+Z1)*.5f)),v(PX,PD+.5f,(Z1-Z0)*.5f)));*m=M_DECK;
 float e=mx(box(sub(p,v(0,.015f,(Z0+Z1)*.5f)),v(PX+.28f,.03f,(Z1-Z0)*.5f+.28f)),-box(sub(p,v(0,0,(Z0+Z1)*.5f)),v(PX,.2f,(Z1-Z0)*.5f)));if(e<d){d=e;*m=M_BORDA;}
 // a grade com o portão (z=-4), a placa e a caixa do interruptor
 if(fabsf(p.z+4)<.3f){float xx=p.x-roundf(p.x/.12f)*.12f;e=box(v(xx,p.y-.8f,p.z+4),v(.011f,.8f,.011f));
  e=mn(e,box(sub(p,v(0,.1f,-4)),v(7,.02f,.02f)));e=mn(e,box(sub(p,v(0,1.58f,-4)),v(7,.025f,.025f)));
  for(int s=-1;s<=1;s+=2)e=mn(e,box(sub(p,v(s*.62f,.85f,-4)),v(.03f,.85f,.03f)));if(e<d){d=e;*m=M_GRADE;}
  e=box(sub(p,v(0,1.17f,-4.03f)),v(.26f,.18f,.008f));if(e<d){d=e;*m=M_PLACA;}
  e=box(sub(p,v(1.2f,1.2f,-3.95f)),v(.11f,.15f,.04f));if(e<d){d=e;*m=M_CAIXA;}
  {float a=-.7f+1.4f*q.sw;V b=v(1.2f,1.2f,-3.9f);e=cap(p,b,add(b,v(0,.09f*cosf(a)*(a>0?1:-1)*0+.09f*sinf(a),.0f)),.0f);
   e=cap(p,b,add(b,v(0,.09f*sinf(a),.035f)),.012f);if(e<d){d=e;*m=M_ALAV;}}}
 else d=mn(d,fabsf(p.z+4)-.25f);
 // espreguiçadeiras e o celular
 e=mn(cadeira(p,-3.0f),cadeira(p,-4.1f));if(e<d){d=e;*m=M_CADEIRA;}
 e=box(sub(p,v(-2.92f,.362f,-.35f)),v(.036f,.005f,.075f));if(e<d){d=e;*m=M_CEL;}
 // cerca viva dos lados e o prédio ao fundo
 e=mn(6.5f-p.x,6.5f+p.x)-.0f;e=mx(e,p.y-2.3f);if(p.z<-4.2f)e=1e9;if(e<d){d=e;*m=M_CERCA;}
 e=16.f-p.z;if(e<d){d=e;*m=M_PREDIO;}
 e=box(sub(p,v(0,2.32f,-4.08f)),v(.09f,.05f,.05f));if(e<d){d=e;*m=M_LAMPADA;}
 return d;}
static V normal(V p){float e=.0007f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.004f;for(int i=0;i<200;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0006f*(1+t*2)){*m=k;return t;}t+=s*.9f;if(t>mxd)break;}*m=0;return mxd;}
// ---------- as pegadas molhadas: saem da borda e vêm até você ----------
#define NPE 12
static V pePos(int k,V*dir){V a=v(-.55f,0,1.2f),b=v(-1.88f,0,-1.95f);V D=nor(sub(b,a));*dir=D;V s=v(-D.z,0,D.x);float u=k/(float)(NPE-1);V c=add(a,mul(sub(b,a),u));return add(c,mul(s,(k&1?1:-1)*.1f));}
static float pegada(V p){float w=0;for(int k=0;k<NPE;k++){float on=cl(q.pe-k,0,1);if(on<=0)break;V D;V c=pePos(k,&D);V r=sub(p,c);float u=dot(r,D),s=r.x*-D.z+r.z*D.x;if(fabsf(u)>.25f||fabsf(s)>.12f)continue;
  float f=1e9;f=mn(f,len(v((u+.09f)/.05f,0,s/.042f)));f=mn(f,len(v((u-.05f)/.065f,0,s/.05f)));f=mn(f,len(v((u+.02f)/.08f,0,(s+.02f*(k&1?-1:1))/.028f)));
  float tw=1e9;for(int j=0;j<5;j++){float ts=(j-2)*.022f;tw=mn(tw,len(v((u-.125f-.01f*(2-abs(j-2)))/.038f,0,(s-ts)/.012f)));}   // dedos compridos
  float g=mn(f,tw);float wet=ss(1.15f,.85f,g)*(.75f+.25f*ns(p.x*60,p.z*60));w=mx(w,wet*on);}
 // a água que escorreu pela borda
 {float dd=len(v((p.x+.55f)/.25f,0,(p.z-1.48f)/.12f));w=mx(w,ss(1.2f,.6f,dd)*cl(q.pe*2,0,1)*(.6f+.4f*ns(p.x*40,p.z*40)));}
 return w;}
// ---------- luzes ----------
static float caust(float x,float z,float t){return .5f+.5f*sinf(x*7+sinf(z*5+t*1.3f)*1.7f+t)*sinf(z*6.3f+sinf(x*4.1f-t)*1.5f-t*.8f);}
static V ceu(V d){float g=cl(d.y,0,1);V c=add(v(.012f,.018f,.04f),mul(v(.02f,.03f,.06f),1-g));
 V M=nor(v(-.35f,.5f,.8f));float mo=dot(d,M);if(mo>.9993f)c=add(c,v(.9f,.9f,.85f));c=add(c,mul(v(.05f,.06f,.1f),powf(mx(mo,0),40)));return c;}
static V shade(V o,V d,float t,int m){V p=add(o,mul(d,t));V n=normal(p);V a=v(.3f,.3f,.3f);V e=v(0,0,0);float es=0;
 switch(m){
  case M_DECK:{float s=.75f+.3f*fbm(p.x*3,p.z*3);float tl=(fabsf(fmodf(p.x+40,.5f)-.25f)<.006f||fabsf(fmodf(p.z+40,.5f)-.25f)<.006f)?.6f:1;a=v(.42f*s*tl,.40f*s*tl,.36f*s*tl);es=.1f;
   if(n.y>.9f){float w=pegada(p);if(w>0){a=mul(a,1-.55f*w);es=lerp(es,2.5f,w);}}
   if(p.y<-.02f){float tt=(fabsf(fmodf(p.x+40,.12f)-.06f)<.005f||fabsf(fmodf(p.z+40,.12f)-.06f)<.005f||fabsf(fmodf(p.y+40,.12f)-.06f)<.005f)?.55f:1;a=v(.22f*tt,.45f*tt,.55f*tt);}
   break;}
  case M_BORDA:{float s=.85f+.15f*fbm(p.x*9,p.z*9);a=v(.62f*s,.61f*s,.58f*s);es=.2f;if(n.y>.9f){float w=pegada(p);if(w>0){a=mul(a,1-.5f*w);es=lerp(es,2.5f,w);}}break;}
  case M_GRADE:a=v(.08f,.085f,.09f);es=.8f;break;
  case M_PLACA:{if(n.z<-.5f){float u=(p.x+.26f)/.52f,w=1-(p.y-.99f)/.36f;float k=amostra(u,w,0,220);if(w>.6f&&w<.82f&&k<.5f)a=v(.9f,.07f,.05f);else a=v(.75f*k,.74f*k,.7f*k);}else a=v(.2f,.2f,.2f);break;}
  case M_CAIXA:{if(n.z>.5f&&p.y>1.26f){float u=(1.31f-p.x)/.22f,w=1-(p.y-1.26f)/.09f;float k=amostra(u,w,220,80);a=v(.7f*k,.7f*k,.66f*k);}else a=v(.35f,.36f,.36f);es=.4f;break;}
  case M_ALAV:a=v(.7f,.1f,.08f);es=.6f;break;
  case M_CADEIRA:{float s=.9f+.1f*ns(p.x*20,p.z*20);float lt=fabsf(fmodf(p.z*1.0f+40,.08f)-.04f)<.012f?.75f:1;a=v(.62f*s*lt,.62f*s*lt,.6f*s*lt);es=.3f;break;}
  case M_CEL:{a=v(.02f,.02f,.025f);es=1.2f;if(n.y>.5f){float u=(p.x+2.92f)/.036f,w=(p.z+.35f)/.075f;if(fabsf(u)<.86f&&fabsf(w)<.92f){float b=q.cel;float bar=(fabsf(w+.35f)<.08f&&fabsf(u)<.6f)?1.8f:(fabsf(w-.1f)<.15f&&fabsf(u)<.7f?.9f:.35f);e=mul(v(.55f,.7f,1),b*bar);}}break;}
  case M_PREDIO:{float cx=floorf(p.x/1.6f),cy=floorf(p.y/1.5f);float fx=fmodf(p.x+160,1.6f),fy=fmodf(p.y+150,1.5f);a=v(.16f,.15f,.15f);
   if(fx>.35f&&fx<1.25f&&fy>.45f&&fy<1.2f&&p.y>1.3f){a=v(.03f,.035f,.05f);es=1.5f;if(h3((int)cx,(int)cy,3)>.9f){float g=.25f+.1f*h3((int)cx,(int)cy,4);e=v(g,g*.7f,g*.4f);}}break;}
  case M_CERCA:{float s=.5f+.6f*fbm(p.y*6+p.x,p.z*6);a=v(.05f*s,.11f*s,.06f*s);break;}
  case M_LAMPADA:e=v(1.6f,1.2f,.7f);a=v(.8f,.8f,.7f);break;
 }
 V c=v(.018f,.022f,.035f);   // ambiente
 V M=nor(v(-.35f,.5f,.8f));float nl=mx(dot(n,M),0);V h=nor(sub(M,d));float sp=es>0?powf(mx(dot(n,h),0),60)*es:0;c=add(c,mul(v(.18f,.22f,.36f),nl+sp));   // a lua
 {V L=v(0,2.25f,-3.9f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl2=mx(dot(n,l_),0);V h2=nor(sub(l_,d));float sp2=es>0?powf(mx(dot(n,h2),0),40)*es:0;c=add(c,mul(v(1,.7f,.4f),(nl2+sp2)*.55f/(1+D*D*.35f)));}   // a luz do portão
 if(q.luz>0){ // a piscina acesa joga luz azul (com cáustica) no que está perto
  float dx=mx(fabsf(p.x)-PX,0),dz=mx(mx(Z0-p.z,p.z-Z1),0);float D=sqrtf(dx*dx+dz*dz+(p.y+.2f)*(p.y+.2f));float k=q.luz*.75f/(1+D*D*2.2f);if(p.y<-.02f)k=q.luz*1.6f;
  V L=v(cl(p.x,-PX,PX),-.4f,cl(p.z,Z0,Z1));V l_=nor(sub(L,p));float n3=mx(dot(n,l_),0)*.7f+.3f;c=add(c,mul(v(.25f,.75f,.95f),k*n3*(.6f+.8f*caust(p.x,p.z,q.t))));}
 if(q.cel>0){V S=v(-2.92f,.4f,-.35f);V l_=sub(S,p);float D=len(l_);float at=q.cel*.006f/(.003f+D*D);c=add(c,mul(v(.5f,.65f,1),at*(mx(dot(n,mul(l_,1/D)),0)*.8f+.2f)));}
 return add(vm(c,a),e);}
// ---------- a água ----------
static float onda(float x,float z,float t){float h=.004f*sinf(x*3.1f+t*.9f)*sinf(z*2.3f+t*.7f);
 if(q.onda>0){float r=sqrtf((x-q.ox)*(x-q.ox)+(z-q.oz)*(z-q.oz));float a=t-q.ot;float fr=a*.9f;if(r<fr+.3f){h+=q.onda*.035f*sinf(10*r-9*a)*expf(-r*.3f)*ss(fr+.3f,fr-.3f,r)/(1+a*.25f);}}
 return h;}
static V agua(V o,V d,float tw,unsigned sx,unsigned sy){V p=add(o,mul(d,tw));float e=.01f,t=q.t;float h0=onda(p.x,p.z,t);V n=nor(v(-(onda(p.x+e,p.z,t)-h0)/e,1,-(onda(p.x,p.z+e,t)-h0)/e));
 float ci=-dot(d,n);float F=.02f+.98f*powf(1-cl(ci,0,1),5);
 V r=sub(d,mul(n,2*dot(d,n)));int m;float tr=marcha(add(p,mul(r,.01f)),r,40,&m);V cr=m?shade(add(p,mul(r,.01f)),r,tr,m):ceu(r);
 // refração: a caixa da piscina por dentro (analítica)
 float eta=1/1.33f;float k=1-eta*eta*(1-ci*ci);V rd=k>0?nor(add(mul(d,eta),mul(n,eta*ci-sqrtf(k)))):r;
 float best=1e9;int face=0;
 if(rd.x>0){float s=(PX-p.x)/rd.x;if(s<best){best=s;face=1;}}else if(rd.x<0){float s=(-PX-p.x)/rd.x;if(s<best){best=s;face=1;}}
 if(rd.z>0){float s=(Z1-p.z)/rd.z;if(s<best){best=s;face=2;}}else if(rd.z<0){float s=(Z0-p.z)/rd.z;if(s<best){best=s;face=2;}}
 if(rd.y<0){float s=(-PD-p.y)/rd.y;if(s<best){best=s;face=3;}}
 V b=add(p,mul(rd,best));float tl=(fabsf(fmodf(b.x+40,.12f)-.06f)<.006f||fabsf(fmodf(b.z+40,.12f)-.06f)<.006f||(face!=3&&fabsf(fmodf(b.y+40,.12f)-.06f)<.006f))?.6f:1;
 V al=v(.22f*tl,.5f*tl,.6f*tl);if(face==3&&fabsf(b.x)<.12f)al=v(.05f,.1f,.25f);   // a faixa escura no fundo
 float lu=.03f+q.luz*(1.1f+.9f*caust(b.x,b.z,t))*(face==3?1:.8f);
 // as lâmpadas da parede, acesas
 if(q.luz>0&&face==1&&fabsf(b.y+.6f)<.09f){float zz=fmodf(b.z-Z0+40,2.f)-1;if(fabsf(zz)<.12f)lu+=q.luz*8;}
 V cf=mul(al,lu);V ab=v(expf(-best*.5f),expf(-best*.12f),expf(-best*.08f));cf=vm(cf,ab);cf=add(cf,mul(v(.05f,.4f,.5f),q.luz*.35f*(1-expf(-best*.8f))));
 if(q.luz<=0)cf=mul(cf,.6f);
 return add(mul(cr,F),mul(cf,1-F));}
static V cena(V o,V d,unsigned sx,unsigned sy){int m;float t=marcha(o,d,45.f,&m);
 // a superfície da água: plano y=WY dentro da piscina
 if(d.y<0){float tw=(WY-o.y)/d.y;if(tw>0&&tw<t){V p=add(o,mul(d,tw));if(fabsf(p.x)<PX&&p.z>Z0&&p.z<Z1)return agua(o,d,tw,sx,sy);}}
 if(!m)return ceu(d);return shade(o,d,t,m);}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,i,j);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
