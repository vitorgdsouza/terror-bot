// O ORELHÃO (isca): animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: rua de bairro quase 4h: calçada de pedra portuguesa em ondas, asfalto molhado, muro, poste de luz de sódio.
// Na esquina, um orelhão (concha de fibra num pé de metal; aparelho com teclado, fone no gancho e fio espiral). Sem marca.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
#define v(a,b,c) ((V){a,b,c})
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float k){return v(a.x*k,a.y*k,a.z*k);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V vm(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);} static inline V crs(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nor(V a){return mul(a,1/(len(a)+1e-9f));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mx(float a,float b){return a>b?a:b;} static inline float mn(float a,float b){return a<b?a:b;}
static inline float lerp(float a,float b,float t){return a+(b-a)*t;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return lerp(lerp(h3(i,j,1),h3(i+1,j,1),a),lerp(h3(i,j+1,1),h3(i+1,j+1,1),a),b);}
static float fbm(float x,float y){return .55f*ns(x,y)+.28f*ns(x*2.1f,y*2.1f)+.17f*ns(x*4.3f,y*4.3f);}
static inline float box(V p,V b){V d=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);float o=len(v(mx(d.x,0),mx(d.y,0),mx(d.z,0)));return o+mn(mx(d.x,mx(d.y,d.z)),0);}
static inline float rbox(V p,V b,float r){return box(p,v(b.x-r,b.y-r,b.z-r))-r;}
static inline float cap(V p,V a,V b,float r,float*h){V pa=sub(p,a),ba=sub(b,a);float k=cl(dot(pa,ba)/dot(ba,ba),0,1);*h=k;return len(sub(pa,mul(ba,k)))-r;}
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,hx,hy,hz,ayx,ayy,ayz,azx,azy,azz,ring,luz,grao;}P;
#define NP 20
static P q;
enum{M_CAL=1,M_MEIO,M_ASF,M_MURO,M_POSTE,M_LAMP,M_CASCA,M_PE,M_CX,M_PAPEL,M_TECLA,M_FONE,M_CABO,M_GANCHO,M_CASA,M_JANELA};
static unsigned char tx[320*240];static float amostra(float u,float w){int x=cl(u*320,0,319),y=cl(w*240,0,239);return tx[y*320+x]/255.f;}
// o orelhão
#define SX .5f
#define SY 1.78f
#define SZ 2.2f
static const V B={SX,1.5f,2.45f};      // centro do aparelho (meia largura .1, meia altura .19, meia prof. .055)
static V HC,EY,EZ,EX,AC,CB[9];         // o fone (centro e eixos) e o fio (pontos)
static V O;                            // a câmera (para apagar detalhe fino de longe)
static float fone(V p){V d=sub(p,HC);V l=v(dot(d,EX),dot(d,EY),dot(d,EZ));
 float cv=.012f*(l.y/.09f)*(l.y/.09f);float e=rbox(v(l.x,l.y,l.z+cv-.004f),v(.021f,.085f,.015f),.011f);
 float c1=mx(len(v(l.x,l.y-.095f,0))-.04f,fabsf(l.z+.012f)-.02f)+.003f;float c2=mx(len(v(l.x,l.y+.095f,0))-.036f,fabsf(l.z+.012f)-.02f)+.003f;
 return smin(e,mn(c1,c2)-.003f,.02f);}
static float cabo(V p){float d=1e9;float am=.0018f*ss(1.1f,.45f,len(sub(p,O)));for(int k=0;k<8;k++){float h;float e=cap(p,CB[k],CB[k+1],.0105f,&h);float s=(k+h)*24.f;if(e<.03f)e+=am*sinf(s*6.2832f*2.f);d=mn(d,e);}return d;}
static float orelhao(V p,int*m){float d=1e9;
 // concha: elipsoide oco, aberto na frente e embaixo
 {V c=sub(p,v(SX,SY,SZ));V r=v(.40f,.52f,.40f);V a=v(c.x/r.x,c.y/r.y,c.z/r.z),b=v(c.x/(r.x*r.x),c.y/(r.y*r.y),c.z/(r.z*r.z));float k0=len(a),k1=len(b);float e=k0*(k0-1)/(k1+1e-6f);
  e=fabsf(e)-.013f;e=mx(e,-(c.z+.05f+.28f*c.y)/1.04f);e=mx(e,-(c.y+.40f));if(e<d){d=e;*m=M_CASCA;}}
 // pé de metal e a base
 {float h;float e=cap(p,v(SX,0,SZ+.36f),v(SX,1.5f,SZ+.36f),.042f,&h);e=mn(e,box(sub(p,v(SX,.02f,SZ+.36f)),v(.12f,.02f,.12f)));if(e<d){d=e;*m=M_PE;}}
 // o aparelho
 {float e=rbox(sub(p,B),v(.10f,.19f,.055f),.012f);if(e<d){d=e;*m=M_CX;}
  e=box(sub(p,v(SX,1.6125f,B.z-.056f)),v(.085f,.0625f,.0012f));if(e<d){d=e;*m=M_PAPEL;}
  // teclado: 3x4 teclas
  V k=sub(p,v(SX,1.43f,B.z-.058f));float gx=k.x/.03f,gy=k.y/.028f;float ix=cl(roundf(gx),-1,1),iy=cl(roundf(gy),-2,1)+(gy<-1.5f?0:0);iy=cl(roundf(gy+.5f)-.5f,-1.5f,1.5f);
  e=rbox(v(k.x-ix*.03f,k.y-iy*.028f,k.z),v(.011f,.009f,.004f),.003f);if(e<d){d=e;*m=M_TECLA;}
  e=box(sub(p,v(SX-.125f,1.6f,B.z-.02f)),v(.025f,.012f,.03f));if(e<d){d=e;*m=M_GANCHO;}}
 {float e=fone(p);if(e<d){d=e;*m=M_FONE;}}
 {float e=cabo(p);if(e<d){d=e;*m=M_CABO;}}
 return d;}
static float mapa(V p,int*m){float d=p.y+.15f;*m=M_ASF;float e;
 // calçada da rua (x<1.35) e da rua de cima (z>11.6)
 e=rbox(sub(p,v(-9.3f,-.5f,-17.6f)),v(10.65f,.5f,22.1f),.03f);if(e<d){d=e;*m=M_CAL;}
 e=box(sub(p,v(1.3f,-.07f,-17.6f)),v(.06f,.08f,22.1f));if(e<d){d=e;*m=M_MEIO;}
 e=box(sub(p,v(-9.3f,-.07f,4.5f)),v(10.65f,.08f,.06f));if(e<d){d=e;*m=M_MEIO;}
 e=rbox(sub(p,v(0,-.5f,15.f)),v(30.f,.5f,3.4f),.03f);if(e<d){d=e;*m=M_CAL;}
 // o muro (vira na esquina)
 e=box(sub(p,v(-1.75f,1.1f,-17.f)),v(.15f,1.1f,21.2f));e=mn(e,box(sub(p,v(-7.f,1.1f,4.05f)),v(5.4f,1.1f,.15f)));if(e<d){d=e;*m=M_MURO;}
 e=box(sub(p,v(-1.75f,2.24f,-17.f)),v(.19f,.05f,21.2f));if(e<d){d=e;*m=M_MURO;}
 // casas do outro lado da rua e lá em cima
 e=box(sub(p,v(12.f,3.f,-6.f)),v(3.f,3.f,12.f));e=mn(e,box(sub(p,v(0,3.5f,21.f)),v(25.f,3.5f,2.f)));if(e<d){d=e;*m=M_CASA;}
 // postes: o da esquina e o lá de trás
 {float h;for(int k=0;k<2;k++){float z=k?-13.f:3.9f;e=cap(p,v(1.18f,0,z),v(1.18f,6.4f,z),.08f-.0045f*p.y,&h);e=mn(e,cap(p,v(1.18f,6.3f,z),v(2.1f,6.5f,z),.035f,&h));if(e<d){d=e;*m=M_POSTE;}
  e=rbox(sub(p,v(2.2f,6.45f,z)),v(.2f,.06f,.11f),.04f);if(e<d){d=e;*m=M_LAMP;}}}
 if(box(sub(p,v(SX,1.2f,SZ+.1f)),v(.62f,1.32f,.62f))<d){int k;e=orelhao(p,&k);if(e<d){d=e;*m=k;}}
 return d;}
static V normal(V p){float e=.0006f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int n,int*m){float t=.004f;for(int i=0;i<n;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0004f*(1+t*3)){*m=k;return t;}t+=s*.85f;if(t>mxd)break;}*m=0;return mxd;}
static const V L1={2.2f,6.35f,3.9f},L2={2.2f,6.35f,-13.f};
static V luzes(V p,V n,V d,float es){V c=v(.010f,.012f,.018f);
 V Ls[2]={L1,L2};float In[2]={14.f,5.f};
 for(int i=0;i<2;i++){V l_=sub(Ls[i],p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);V h=nor(sub(l_,d));float sp=es>0?powf(mx(dot(n,h),0),40)*es*3:0;
  float cone=ss(-.15f,.45f,l_.y);c=add(c,mul(v(1.f,.52f,.18f),(nl+sp)*q.luz*In[i]*cone/(1+D*D*.9f)));}
 // luar frio, bem fraco, vindo de trás da câmera
 {V l_=nor(v(-.3f,.7f,-.65f));float nl=mx(dot(n,l_),0);c=add(c,mul(v(.16f,.2f,.3f),nl*.09f));}
 {V L=v(SX-.35f,1.05f,1.55f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);V h=nor(sub(l_,d));c=add(c,mul(v(.45f,.5f,.65f),(mx(dot(n,l_),0)+powf(mx(dot(n,h),0),30)*es)*.035f/(.05f+D*D)));}
 // o teclado aceso do aparelho
 if(q.ring>0){V L=v(SX,1.44f,B.z-.09f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);c=add(c,mul(v(.45f,1.f,.7f),mx(dot(n,l_),0)*q.ring*.007f/(.004f+D*D)));}
 return c;}
static V ceu(V d){float y=mx(d.y,0);return add(mul(v(.05f,.045f,.06f),1-y),mul(v(.12f,.06f,.03f),powf(1-y,6)*.6f));}
static V base(V o,V d,float t,int m,V p,V n,int refl);
static V cena(V o,V d,int refl){int m;float t=marcha(o,d,60.f,refl?70:200,&m);if(!m)return ceu(d);V p=add(o,mul(d,t));V n=normal(p);return base(o,d,t,m,p,n,refl);}
static V base(V o,V d,float t,int m,V p,V n,int refl){
 V a=v(.3f,.3f,.3f),e=v(0,0,0);float es=0,mol=0;
 switch(m){
  case M_CAL:{float far=ss(4.5f,1.2f,t);float sz=.055f;float gx=p.x/sz,gz=p.z/sz;int ix=floorf(gx),iz=floorf(gz+.5f*(ix&1));float fx=gx-ix,fz=gz+.5f*(ix&1)-iz;
   float cx=(ix+.5f)*sz,cz=(iz+.5f-.5f*(ix&1))*sz;float onda=sinf((cx*2.6f+.55f*sinf(cz*2.2f))*3.1416f);
   if(p.z>11.5f)onda=sinf((cz*2.6f+.55f*sinf(cx*2.2f))*3.1416f);
   float bw=ss(-.08f-.5f*(1-far),.08f+.5f*(1-far),onda);float ton=lerp(.13f,.5f,bw);ton*=lerp(1,.75f+.5f*h3(ix,iz,7),far);
   float gr=mn(mn(fx,1-fx),mn(fz,1-fz));ton*=lerp(1,.55f+.45f*ss(.03f,.12f,gr),far);
   float suj=.75f+.3f*fbm(p.x*1.3f,p.z*1.3f);a=v(ton*suj,ton*suj*.98f,ton*suj*.95f);es=.35f;mol=.25f*ss(.45f,.75f,fbm(p.x*.7f+3,p.z*.7f));
   if(p.y<-.02f)a=v(.2f,.2f,.2f);break;}
  case M_MEIO:{float s=.7f+.3f*fbm(p.x*6,p.z*2);a=v(.42f*s,.41f*s,.39f*s);es=.3f;break;}
  case M_ASF:{float s=.6f+.4f*fbm(p.x*3,p.z*3);float gr=h3((int)(p.x*300),(int)(p.z*300),2)*ss(2.5f,.8f,t);a=v(.07f*s+.03f*gr,.07f*s+.03f*gr,.075f*s+.03f*gr);
   mol=.55f+.4f*ss(.4f,.7f,fbm(p.x*.6f,p.z*.5f));float fa=fabsf(p.x-3.6f);if(fa<.06f&&fmodf(fabsf(p.z)+100,3.f)<1.6f&&p.z<4.f){a=v(.45f,.42f,.3f);mol*=.5f;}   // faixa do meio, gasta
   break;}
  case M_MURO:{float s=.7f+.35f*fbm(p.z*2.5f+p.x*2.5f,p.y*3);float bol=ss(.55f,.2f,p.y)*ss(.3f,.7f,fbm(p.z*4+p.x*4,p.y*8));float esc=ss(.5f,.8f,fbm(p.z*1.2f+p.x,p.y*.4f))*ss(2.2f,1.4f,p.y);
   a=mul(v(.55f,.52f,.46f),s*(1-.5f*esc));a=lerp(0,1,1)?add(mul(a,1-bol),mul(v(.1f,.14f,.07f),bol)):a;es=.1f;break;}
  case M_CASA:{a=v(.18f,.17f,.16f);float wx=fmodf(fabsf(p.z+p.x)+50,3.5f),wy=fmodf(p.y+50,3.2f);if(wx>1.2f&&wx<2.3f&&wy>1.2f&&wy<2.4f){a=v(.03f,.03f,.035f);es=1;if(h3((int)((p.z+p.x+50)/3.5f),(int)((p.y+50)/3.2f),9)>.93f)e=v(.25f,.16f,.06f);}break;}
  case M_POSTE:{float s=.75f+.25f*fbm(p.y*4,p.z*4+p.x*4);a=v(.4f*s,.4f*s,.38f*s);break;}
  case M_LAMP:{a=v(.3f,.3f,.3f);if(p.y<6.41f)e=mul(v(4.f,2.1f,.7f),q.luz);break;}
  case M_CASCA:{V c=sub(p,v(SX,SY,SZ));float r=len(v(c.x/.4f,c.y/.52f,c.z/.4f));float den=r<1.f-.01f?1:0;   // por dentro ou por fora
   float suj=.7f+.35f*fbm(p.x*7+p.z*7,p.y*7);float pix=ss(.6f,.8f,fbm(p.x*3+p.z*3+9,p.y*3))*(1-den);
   a=mul(v(.62f,.36f,.09f),suj*(den?.8f:1));a=add(mul(a,1-pix*.6f),mul(v(.5f,.48f,.44f),pix*.6f));   // restos de papel colado por fora
   es=.5f;break;}
  case M_PE:{float s=.7f+.3f*fbm(p.y*8,p.x*8);a=v(.3f*s,.31f*s,.32f*s);es=.9f;break;}
  case M_CX:{float s=.75f+.25f*fbm(p.x*30,p.y*30);float ri=ss(.7f,.9f,ns(p.x*90,p.y*9));a=v(.26f*s,.27f*s,.29f*s);a=add(a,mul(v(.12f,.12f,.12f),ri*.6f));es=.9f;break;}
  case M_PAPEL:{float u=(p.x-(SX-.085f))/.17f,w=(1.675f-p.y)/.125f;float k=amostra(u,w);int red=w>.27f&&w<.47f&&k<.5f;if(red)a=v(.72f,.05f,.04f);else a=v(.8f*k,.77f*k,.68f*k);es=.15f;break;}
  case M_TECLA:{a=v(.55f,.55f,.53f);es=.6f;if(q.ring>0)e=mul(v(.35f,.95f,.6f),q.ring*.32f);break;}
  case M_GANCHO:a=v(.2f,.2f,.21f);es=1.f;break;
  case M_FONE:{V dd=sub(p,HC);V l=v(dot(dd,EX),dot(dd,EY),dot(dd,EZ));float gr=fbm(l.x*260+3,l.y*260);a=mul(v(.1f,.1f,.108f),.8f+.35f*gr);es=1.1f;
   // a concha da orelha: aba com chanfro, grade de furos com fundo, gordura e desgaste
   if(l.y>.05f&&l.z<-.024f){float rx=l.x,ry=l.y-.095f;float r=sqrtf(rx*rx+ry*ry);V rd=add(mul(EX,rx/(r+1e-6f)),mul(EY,ry/(r+1e-6f)));
    if(r<.043f){float gz=ss(.3f,.75f,fbm(rx*220,ry*220));a=mul(v(.095f,.094f,.1f),.75f+.3f*gz);es=.9f+.8f*ss(.02f,0,r)*gz;   // gasto no meio, onde encosta a orelha
     if(r>.031f){float b=ss(.031f,.036f,r)-ss(.038f,.043f,r);n=nor(add(n,mul(rd,.9f*b-.6f*ss(.038f,.043f,r))));a=mul(v(.12f,.12f,.125f),.9f+.2f*gr);es=1.5f;}   // a aba
     else{float an=atan2f(ry,rx);float best=1,rh=.003f;float bx=0,by=0;
      for(int k=0;k<4;k++){float R0=k*.0093f;int nk=k?6*k:1;float step=6.2832f/nk;int jj=(int)roundf(an/step);float ak=jj*step+(k?.05f*(h3(k,jj,11)-.5f):0);float rk=R0+.0007f*(h3(k,jj,13)-.5f);
       float hx=rx-rk*cosf(ak),hy=ry-rk*sinf(ak);float dh=sqrtf(hx*hx+hy*hy);float rr=.0029f+.0006f*h3(k,jj,12);if(dh/rr<best){best=dh/rr;rh=rr;bx=hx;by=hy;}}
      V hd=nor(add(mul(EX,bx),mul(EY,by)));
      if(best<1){float dep=1-best*best;n=nor(add(mul(n,.35f+.65f*dep),mul(hd,-(1-dep)*1.3f)));a=mul(a,.08f+.9f*powf(best,3));es*=powf(best,4)*1.5f;}   // a parede do furo e o fundo escuro
      else if(best<1.45f){float bv=ss(1.45f,1.f,best);n=nor(add(n,mul(hd,.5f*bv)));es+=bv*.9f;a=mul(a,1-.25f*bv*gz);}}}}   // chanfro da borda, com sujeira
   break;}
  case M_CABO:a=v(.07f,.07f,.075f);es=.6f;break;
 }
 V c=luzes(p,n,d,es+mol*2.f);float ao;{int k;ao=.4f+.6f*cl(mapa(add(p,mul(n,.08f)),&k)/.08f,0,1);}
 V col=add(mul(vm(c,a),ao),e);
 // chão molhado: reflexo (asfalto e poças)
 if(mol>.05f&&!refl&&t<30.f){V nn=n;float rz=ns(p.x*9,p.z*9)-.5f,rx=ns(p.x*9+7,p.z*9+3)-.5f;nn=nor(add(nn,v(rx*.09f,0,rz*.09f)));V r=sub(d,mul(nn,2*dot(d,nn)));
  float F=.04f+.96f*powf(1-cl(-dot(d,nn),0,1),5);V rc=cena(add(p,mul(nn,.01f)),r,1);col=add(mul(col,1-mol*.4f),mul(rc,mol*(.25f+.75f*F)));}
 return col;}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  HC=v(q.hx,q.hy,q.hz);EY=nor(v(q.ayx,q.ayy,q.ayz));EZ=nor(v(q.azx,q.azy,q.azz));EX=crs(EY,EZ);
  // o fio: sai de baixo do aparelho e vai até a ponta do bocal; a folga cai em barriga
  AC=v(SX-.085f,1.31f,B.z-.02f);V Mw=sub(HC,mul(EY,.115f));float dl=len(sub(Mw,AC));float sag=mx(0,.5f-dl)*.62f;V mid=add(mul(add(AC,Mw),.5f),v(-.02f,-sag,-.01f));
  for(int k=0;k<=8;k++){float u=k/8.f;CB[k]=add(add(mul(AC,(1-u)*(1-u)),mul(mid,2*u*(1-u))),mul(Mw,u*u));}
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,0);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
