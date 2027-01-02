// O CAIXA 24 H (isca): animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: cabine de autoatendimento de rua, 3h da manhã, sem nome de banco. Frente de vidro com a porta aberta, luz fluorescente,
// chão de granito, dois caixas (o da direita desligado), lixeira de comprovantes. No caixa da esquerda: tela, teclado, câmera
// com luz vermelha, o adesivo ao lado da câmera e a boca do comprovante. Na rua: calçada, asfalto molhado, poste de sódio.
// modo 1 = a foto que a câmera do caixa tira (você de frente, no flash, e alguém em pé atrás de você). Vai impressa no comprovante.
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
static inline V vl(V a,V b,float t){return add(a,mul(sub(b,a),t));}
static inline float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return lerp(lerp(h3(i,j,1),h3(i+1,j,1),a),lerp(h3(i,j+1,1),h3(i+1,j+1,1),a),b);}
static float fbm(float x,float y){return .55f*ns(x,y)+.28f*ns(x*2.1f,y*2.1f)+.17f*ns(x*4.3f,y*4.3f);}
static inline float box(V p,V b){V d=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);float o=len(v(mx(d.x,0),mx(d.y,0),mx(d.z,0)));return o+mn(mx(d.x,mx(d.y,d.z)),0);}
static inline float rbox(V p,V b,float r){return box(p,v(b.x-r,b.y-r,b.z-r))-r;}
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float k=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,k)))-r;}
static inline float capr(V p,V a,V b,float r0,float r1){V pa=sub(p,a),ba=sub(b,a);float k=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,k)))-lerp(r0,r1,k);}
static inline float elip(V p,V r){float k0=len(v(p.x/r.x,p.y/r.y,p.z/r.z)),k1=len(v(p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)));return k0*(k0-1)/(k1+1e-6f);}
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,tela,fase,rec,flash,luz,grao,modo,tecla;}P;
#define NP 16
static P q;
enum{M_CHAO=1,M_PAREDE,M_TETO,M_LUMI,M_TUBO,M_VIDRO,M_ALU,M_CORPO,M_FASCIA,M_TELA,M_TELAB,M_LENTE,M_LED,M_ADES,M_TECLA,M_FENDA,M_PAPEL,M_LETR,M_LIXO,M_BOLA,M_CALC,M_ASF,M_PREDIO,M_POSTE,M_LAMP,M_ROUPA,M_PELE,M_SOMBRA,M_FACHADA};
#define CEL (320*240)
static unsigned char tx[7*CEL];
static float amostra(int c,float u,float w){int x=cl(u*320,0,319),y=cl(w*240,0,239);return tx[c*CEL+y*320+x]/255.f;}
static float recibo(float u,float w){int x=cl(u*160,0,159),y=cl(w*480,0,479);return tx[5*CEL+y*160+x]/255.f;}
#define AX -.40f
#define BX .50f
#define LX (AX-.03f)
static const V LEN={AX-.03f,1.70f,2.52f};     // a câmera do caixa
static const V SL={AX+.27f,1.12f,2.494f};     // a boca do comprovante
#define RK 1.1f                               // quanto o papel cai
#define RL .24f                               // comprimento do comprovante
static V O;
static float papel(V p){if(q.rec<=0)return 1e9;float s=SL.z-p.z;float yc=SL.y-RK*s*s;float sl=2*RK*mx(s,0);float dy=(fabsf(p.y-yc)-.0009f)/sqrtf(1+sl*sl);
 return mx(dy,mx(fabsf(p.x-SL.x)-.038f,mx(-s,s-q.rec)));}
static float caixa(V p,float cx,int ativo,int*m){float d=1e9;V k=sub(p,v(cx,0,0));float e;
 if(box(sub(k,v(0,1.1f,2.72f)),v(.42f,1.14f,.52f))>.05f)return box(sub(k,v(0,1.1f,2.72f)),v(.42f,1.14f,.52f));
 e=rbox(sub(k,v(0,.5f,2.74f)),v(.36f,.5f,.28f),.015f);if(e<d){d=e;*m=M_CORPO;}
 e=rbox(sub(k,v(0,1.0f,2.37f)),v(.35f,.02f,.13f),.006f);if(e<d){d=e;*m=M_ALU;}
 {float f=box(sub(k,v(0,1.32f,2.62f)),v(.36f,.30f,.12f));float r=box(sub(k,v(-.03f,1.30f,2.50f)),v(.17f,.13f,.035f));f=mx(f,-r);if(f<d){d=f;*m=M_FASCIA;}}
 e=box(sub(k,v(-.03f,1.30f,2.531f)),v(.16f,.12f,.004f));if(e<d){d=e;*m=ativo?M_TELA:M_TELAB;}
 e=box(sub(k,v(0,1.82f,2.67f)),v(.36f,.2f,.15f));if(e<d){d=e;*m=M_CORPO;}
 e=box(sub(k,v(0,2.10f,2.60f)),v(.36f,.08f,.08f));if(e<d){d=e;*m=M_LETR;}
 {V l=sub(k,v(-.03f,1.70f,2.52f));e=len(l)-.016f;if(e<d){d=e;*m=M_LENTE;}
  e=mx(mx(len(v(l.x,l.y,0))-.027f,-(len(v(l.x,l.y,0))-.018f)),fabsf(l.z+.004f)-.006f);if(e<d){d=e;*m=M_FASCIA;}
  e=len(sub(l,v(.042f,0,-.003f)))-.0042f;if(e<d){d=e;*m=M_LED;}}
 if(ativo){float a=-.1f,c=cosf(a),s=sinf(a);V l=sub(k,v(.15f,1.70f,2.5188f));V r=v(c*l.x-s*l.y,s*l.x+c*l.y,l.z);e=box(r,v(.078f,.0585f,.0008f));if(e<d){d=e;*m=M_ADES;}}
 // teclado: 3x4 números e a coluna de função (vermelha, amarela, verde)
 {V t=sub(k,v(-.06f,1.026f,2.345f));float ix=cl(roundf(t.x/.04f),-1,1),iz=cl(roundf((t.z+.015f)/.03f-.5f)+.5f,-1.5f,1.5f);e=rbox(v(t.x-ix*.04f,t.y,t.z+.015f-iz*.03f),v(.015f,.006f,.011f),.003f);if(e<d){d=e;*m=M_TECLA;}
  V f=sub(k,v(.08f,1.026f,2.345f));float jz=cl(roundf(f.z/.03f),-1,1);e=rbox(v(f.x,f.y,f.z-jz*.03f),v(.026f,.006f,.011f),.003f);if(e<d){d=e;*m=M_TECLA;}}
 e=box(sub(k,v(.27f,1.12f,2.495f)),v(.055f,.016f,.006f));if(e<d){d=e;*m=M_FENDA;}
 if(ativo){e=papel(p);if(e<d){d=e;*m=M_PAPEL;}}
 return d;}
static float gente(V p,int*m){float d=1e9,e;
 // você: de moletom com capuz, de frente para o caixa, olhando para cima (para a câmera)
 {float x=AX-.05f,z=2.02f;e=capr(p,v(x,.98f,z),v(x,1.34f,z),.15f,.17f);e=smin(e,cap(p,v(x-.15f,1.37f,z),v(x+.15f,1.37f,z),.075f),.06f);
  e=mn(e,cap(p,v(x-.19f,1.33f,z+.01f),v(x-.22f,.86f,z+.06f),.05f));e=mn(e,cap(p,v(x+.19f,1.33f,z+.01f),v(x+.22f,.86f,z+.06f),.05f));
  e=mn(e,cap(p,v(x-.08f,0,z),v(x-.08f,.98f,z),.07f));e=mn(e,cap(p,v(x+.08f,0,z),v(x+.08f,.98f,z),.07f));
  float ca=elip(sub(p,v(x,1.60f,z-.015f)),v(.112f,.13f,.118f));ca=mx(ca,-(z+.055f-p.z+.6f*(p.y-1.56f)));e=smin(e,ca,.03f);if(e<d){d=e;*m=M_ROUPA;}
  e=elip(sub(p,v(x,1.61f,z+.025f)),v(.08f,.105f,.09f));e=smin(e,cap(p,v(x,1.45f,z),v(x,1.56f,z+.02f),.045f),.03f);if(e<d){d=e;*m=M_PELE;}}
 // a outra: mais alta, magra, braço comprido; sem rosto
 {float x=AX+.27f,z=1.42f;e=elip(sub(p,v(x+.025f,1.93f,z)),v(.08f,.112f,.09f));e=smin(e,cap(p,v(x,1.78f,z),v(x+.015f,1.88f,z),.035f),.03f);
  e=smin(e,cap(p,v(x-.15f,1.73f,z),v(x+.15f,1.70f,z),.055f),.05f);e=smin(e,capr(p,v(x,1.02f,z),v(x,1.68f,z),.10f,.125f),.06f);
  e=mn(e,capr(p,v(x-.17f,1.70f,z),v(x-.2f,.70f,z+.02f),.036f,.026f));e=mn(e,capr(p,v(x+.17f,1.68f,z),v(x+.19f,.72f,z+.02f),.036f,.026f));
  e=mn(e,cap(p,v(x-.065f,0,z),v(x-.06f,1.02f,z),.052f));e=mn(e,cap(p,v(x+.065f,0,z),v(x+.06f,1.02f,z),.052f));if(e<d){d=e;*m=M_SOMBRA;}}
 return d;}
static float mapa(V p,int*m){float d=p.y+.15f,e;*m=M_ASF;
 e=box(sub(p,v(0,-.5f,0)),v(30.f,.5f,3.f));if(e<d){d=e;*m=p.z>.0f?M_CHAO:M_CALC;}
 // a fachada do prédio (com o vão da cabine) e as paredes de dentro
 {float f=box(sub(p,v(0,4.f,.1f)),v(12.f,4.f,.1f));f=mx(f,-box(sub(p,v(0,1.3f,.1f)),v(1.2f,1.3f,.3f)));if(f<d){d=f;*m=M_FACHADA;}}
 e=mn(box(sub(p,v(-1.3f,1.4f,1.6f)),v(.1f,1.4f,1.6f)),box(sub(p,v(1.3f,1.4f,1.6f)),v(.1f,1.4f,1.6f)));e=mn(e,box(sub(p,v(0,1.4f,3.1f)),v(1.4f,1.4f,.08f)));if(e<d){d=e;*m=M_PAREDE;}
 e=box(sub(p,v(0,2.72f,1.6f)),v(1.4f,.06f,1.6f));if(e<d){d=e;*m=M_TETO;}
 // a luminária fluorescente
 e=box(sub(p,v(0,2.63f,1.55f)),v(.1f,.03f,.66f));if(e<d){d=e;*m=M_LUMI;}
 e=cap(p,v(0,2.588f,.95f),v(0,2.588f,2.15f),.014f);if(e<d){d=e;*m=M_TUBO;}
 // a frente de vidro: fixos dos lados, bandeira em cima, a porta aberta (correu para trás do vidro da direita)
 {float g=mn(box(sub(p,v(-.85f,1.12f,.2f)),v(.35f,1.12f,.004f)),box(sub(p,v(.85f,1.12f,.2f)),v(.35f,1.12f,.004f)));g=mn(g,box(sub(p,v(0,2.42f,.2f)),v(1.2f,.18f,.004f)));g=mn(g,box(sub(p,v(.88f,1.12f,.16f)),v(.38f,1.1f,.004f)));
  if(g<d){d=g;*m=M_VIDRO;}
  float a=mn(box(sub(p,v(-.5f,1.3f,.2f)),v(.025f,1.3f,.03f)),box(sub(p,v(.5f,1.3f,.2f)),v(.025f,1.3f,.03f)));a=mn(a,box(sub(p,v(0,2.25f,.2f)),v(1.2f,.025f,.03f)));
  a=mn(a,mn(box(sub(p,v(-.85f,.04f,.2f)),v(.35f,.04f,.03f)),box(sub(p,v(.85f,.04f,.2f)),v(.35f,.04f,.03f))));a=mn(a,box(sub(p,v(.5f,1.12f,.16f)),v(.02f,1.1f,.02f)));
  a=mn(a,box(sub(p,v(1.26f,1.12f,.16f)),v(.02f,1.1f,.02f)));if(a<d){d=a;*m=M_ALU;}}
 // os dois caixas e a lixeira
 {int k;e=caixa(p,AX,1,&k);if(e<d){d=e;*m=k;}e=caixa(p,BX,0,&k);if(e<d){d=e;*m=k;}}
 {V l=sub(p,v(1.02f,0,2.72f));float r=len(v(l.x,0,l.z));e=mx(fabsf(r-.13f)-.006f,fabsf(l.y-.3f)-.3f);if(e<d){d=e;*m=M_LIXO;}
  e=mn(len(sub(l,v(-.03f,.56f,.02f)))-.05f,mn(len(sub(l,v(.05f,.58f,-.04f)))-.045f,len(sub(l,v(.02f,.6f,.06f)))-.04f));if(e<d+.02f){e+=.012f*(ns(p.x*60,p.y*60+p.z*40)-.5f);if(e<d){d=e;*m=M_BOLA;}}
  e=len(sub(p,v(.2f,.025f,1.9f)))-.028f;if(e<d+.02f){e+=.008f*(ns(p.x*90,p.z*90)-.5f);if(e<d){d=e;*m=M_BOLA;}}}
 // a rua: prédio do outro lado, o poste
 e=box(sub(p,v(0,5.f,-13.f)),v(20.f,5.f,1.f));if(e<d){d=e;*m=M_PREDIO;}
 e=cap(p,v(2.8f,0,-3.3f),v(2.8f,5.4f,-3.3f),.07f);e=mn(e,cap(p,v(2.8f,5.3f,-3.3f),v(2.2f,5.5f,-3.3f),.03f));if(e<d){d=e;*m=M_POSTE;}
 e=rbox(sub(p,v(2.1f,5.45f,-3.3f)),v(.18f,.05f,.1f),.03f);if(e<d){d=e;*m=M_LAMP;}
 if(q.modo>.5f){int k;e=gente(p,&k);if(e<d){d=e;*m=k;}}
 return d;}
static V normal(V p){float e=.0005f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int n,int*m){float t=.003f;for(int i=0;i<n;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.00025f*(1+t*4)){*m=k;return t;}t+=s*.9f;if(t>mxd)break;}*m=0;return mxd;}
static V pl(V c,V p,V n,V d,float es,V L,V cor,float I,float k){V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);V h=nor(sub(l_,d));float sp=es>0?powf(mx(dot(n,h),0),50)*es*2.f:0;return add(c,mul(cor,(nl+sp)*I/(k+D*D)));}
static V luzes(V p,V n,V d,float es){V c=v(.006f,.007f,.01f);
 if(p.z>-.1f&&p.y<2.7f){for(int i=0;i<3;i++)c=pl(c,p,n,d,es,v(0,2.5f,1.0f+.55f*i),v(.82f,.93f,1.f),.11f*q.luz,.35f);}
 else c=pl(c,p,n,d,es,v(0,2.4f,1.5f),v(.82f,.93f,1.f),1.1f*q.luz,.5f);
 {float dentro=p.z>.25f?.12f:1.f;c=pl(c,p,n,d,es,v(2.1f,5.3f,-3.3f),v(1.f,.5f,.16f),7.f*dentro,1.f);}
 c=pl(c,p,n,d,es,v(2.1f,5.3f,-15.f),v(1.f,.5f,.16f),5.f,1.f);
 if(q.tela>.5f)c=pl(c,p,n,d,es*.5f,v(LX,1.30f,2.44f),v(.45f,.65f,1.f),.012f,.03f);
 c=pl(c,p,n,d,0,v(AX,2.1f,2.45f),v(.8f,.85f,1.f),.006f,.03f);c=pl(c,p,n,d,0,v(BX,2.1f,2.45f),v(.8f,.85f,1.f),.006f,.03f);
 if(q.flash>0)c=pl(c,p,n,d,es,v(LX,1.70f,2.49f),v(1.f,.98f,.95f),q.flash*.35f,.02f);
 if(q.tecla>0)c=pl(c,p,n,d,0,v(AX+.08f,1.05f,2.315f),v(1.f,.1f,.05f),q.tecla*.0006f,.002f);
 return c;}
static V ceu(V d){float y=mx(d.y,0);return add(mul(v(.03f,.03f,.045f),1-y),mul(v(.1f,.05f,.025f),powf(1-y,6)*.6f));}
static V base(V o,V d,float t,int m,V p,V n,int refl,int vid);
static V cena(V o,V d,int refl,int vid){int m;float t=marcha(o,d,40.f,refl?90:220,&m);if(!m)return ceu(d);V p=add(o,mul(d,t));V n=normal(p);return base(o,d,t,m,p,n,refl,vid);}
static V base(V o,V d,float t,int m,V p,V n,int refl,int vid){
 V a=v(.3f,.3f,.3f),e=v(0,0,0);float es=0,mol=0;
 switch(m){
  case M_CHAO:{float gx=p.x/.4f,gz=p.z/.4f;int ix=floorf(gx),iz=floorf(gz);float fx=gx-ix,fz=gz-iz;float jun=ss(.0f,.025f,mn(mn(fx,1-fx),mn(fz,1-fz)));
   float sal=h3((int)(p.x*260),(int)(p.z*260),4);float s=.55f+.3f*fbm(p.x*5+ix*3,p.z*5)+.25f*(sal>.86f)-.15f*(sal<.12f);float ton=.26f*s*(.85f+.3f*h3(ix,iz,3));
   a=v(ton,ton*.99f,ton*.97f);a=mul(a,.45f+.55f*jun);es=.6f;mol=.22f*jun;float suj=ss(.5f,.8f,fbm(p.x*1.5f,p.z*1.5f))*ss(.6f,.1f,fabsf(p.z-1.2f)*.6f);a=mul(a,1-.35f*suj);break;}
  case M_CALC:{float gx=p.x/.5f,gz=p.z/.5f;float fx=gx-floorf(gx),fz=gz-floorf(gz);float jun=ss(0,.03f,mn(mn(fx,1-fx),mn(fz,1-fz)));float s=.6f+.4f*fbm(p.x*3,p.z*3);a=mul(v(.3f,.3f,.29f),s*(.5f+.5f*jun));
   mol=.35f*ss(.45f,.7f,fbm(p.x*.8f+2,p.z*.8f));if(p.z<-2.9f)a=v(.35f,.35f,.33f);break;}
  case M_ASF:{float s=.6f+.4f*fbm(p.x*3,p.z*3);a=v(.06f*s,.06f*s,.065f*s);mol=.6f+.3f*ss(.4f,.7f,fbm(p.x*.6f,p.z*.5f));break;}
  case M_FACHADA:{float s=.7f+.3f*fbm(p.x*2,p.y*2);a=mul(v(.32f,.3f,.28f),s);if(p.z<.02f&&p.y<2.9f&&p.y>2.6f)a=v(.1f,.1f,.11f);break;}
  case M_PAREDE:{float s=.8f+.2f*fbm(p.z*3+p.x*3,p.y*3);float rod=p.y<.12f;a=rod?v(.25f,.25f,.26f):mul(v(.62f,.6f,.55f),s*(1-.3f*ss(.9f,.1f,p.y)*fbm(p.z*6+p.x*6,p.y*9)));es=rod?.8f:.1f;
   float cart=(p.x>1.19f&&fabsf(p.z-1.6f)<.2f&&fabsf(p.y-1.5f)<.28f);if(cart)a=v(.5f,.48f,.42f);   // um cartaz velho e branco na parede da direita
   break;}
  case M_TETO:{float gx=p.x/.6f,gz=p.z/.6f;float fx=gx-floorf(gx),fz=gz-floorf(gz);float jun=ss(0,.02f,mn(mn(fx,1-fx),mn(fz,1-fz)));a=mul(v(.5f,.5f,.48f),.6f+.4f*jun);break;}
  case M_LUMI:a=v(.55f,.55f,.55f);if(p.y<2.605f)a=v(.8f,.8f,.8f);break;
  case M_TUBO:{float fl=q.luz;e=mul(v(2.4f,2.7f,2.9f),fl);if(fabsf(p.z-.97f)<.03f||fabsf(p.z-2.13f)<.03f)e=mul(e,.35f);break;}   // pontas queimadas
  case M_ALU:{float s=.75f+.25f*ns(p.x*80,p.y*4);a=v(.42f*s,.43f*s,.45f*s);es=1.2f;break;}
  case M_CORPO:{float s=.8f+.2f*fbm(p.x*20,p.y*20);a=v(.27f*s,.29f*s,.32f*s);es=.7f;if(p.y>1.64f&&p.y<1.66f)a=mul(a,.5f);
   float ri=ss(.7f,.9f,ns(p.x*40+p.z*40,p.y*5));a=add(a,mul(v(.1f,.1f,.1f),ri*.5f));break;}
  case M_FASCIA:a=v(.035f,.035f,.04f);es=1.f;break;
  case M_TELA:{float u=(p.x-(LX-.16f))/.32f,w=(1.42f-p.y)/.24f;int st=(int)(q.tela+.5f);
   if(st>=1&&st<=4){float k=ss(.3f,.7f,amostra(st,u,w));float lin=.9f+.1f*sinf(w*240*3.1416f);float br=1;
    if(st==3){br=.55f+.45f*(fmodf(q.fase*2.2f,1.f)<.6f);}
    if(st==2){float b=ss(.75f,.8f,w)*ss(.82f,.78f,w)*(u>.2f&&u<.2f+.6f*fmodf(q.fase*.7f,1.f));if(b>0)k=1;}
    V bg=v(.008f,.035f,.15f),fg=v(.95f,.97f,1.f);e=mul(add(mul(bg,1-k),mul(fg,k)),lin*(k>.5f?br:1)*.62f);a=v(.01f,.01f,.01f);es=1.2f;}
   else{a=v(.01f,.012f,.015f);es=1.5f;}break;}
  case M_TELAB:a=v(.01f,.012f,.015f);es=1.5f;e=v(.0f,.004f,.006f);break;
  case M_LENTE:{V l=sub(p,LEN);float r=len(v(l.x,l.y,0));a=v(.008f,.008f,.01f);es=3.f;if(r<.006f)a=v(.002f,.002f,.004f);e=add(e,mul(v(.1f,.02f,.15f),ss(.012f,.006f,fabsf(r-.009f))*.15f));
   if(q.flash>0)e=add(e,mul(v(1,1,1),q.flash*14.f*ss(.016f,.0f,r)));break;}
  case M_LED:{float on=1;if((int)(q.tela+.5f)==3)on=.25f+.75f*(fmodf(q.fase*4.f,1.f)<.5f);e=mul(v(1.6f,.08f,.04f),on);a=v(.2f,.02f,.02f);break;}
  case M_ADES:{float a_=-.1f,c=cosf(a_),s=sinf(a_);V l=sub(p,v(AX+.15f,1.70f,2.5188f));float rx=c*l.x-s*l.y,ry=s*l.x+c*l.y;float u=(rx+.078f)/.156f,w=(.0585f-ry)/.117f;float k=amostra(0,u,w);
   int red=w>.70f&&w<.95f&&k<.5f;a=red?v(.75f,.05f,.03f):(k>.5f?mul(v(.9f,.72f,.1f),k):v(.03f,.03f,.03f));if(w<.19f&&k>.5f)a=mul(v(.9f,.72f,.1f),k);es=.5f;
   float ponta=ss(.88f,1.f,u)*ss(.75f,1.f,w);a=add(mul(a,1-ponta*.6f),mul(v(.5f,.45f,.3f),ponta*.6f));break;}   // a ponta descolando
  case M_TECLA:{float dx=p.x-(AX+.08f);a=v(.5f,.5f,.5f);es=.8f;if(dx>-.03f&&dx<.03f){float dz=p.z-2.345f;if(dz<-.015f){a=v(.6f,.04f,.03f);if(q.tecla>0)e=mul(v(1.2f,.08f,.04f),q.tecla*.55f);}else if(dz<.015f)a=v(.65f,.55f,.05f);else a=v(.05f,.45f,.12f);}
   if(p.y<1.028f)a=mul(a,.7f);break;}
  case M_FENDA:{a=v(.03f,.03f,.035f);es=.8f;if(fabsf(p.y-1.12f)<.0035f&&fabsf(p.x-SL.x)<.045f&&p.z<2.4905f)a=v(0,0,0);if(p.z<2.4895f&&fabsf(p.y-1.12f)<.013f)e=mul(v(.2f,.6f,.3f),.15f*(q.rec>0));break;}
  case M_PAPEL:{float s=SL.z-p.z;float u=(p.x-(SL.x-.038f))/.076f,w=(RL-q.rec+s)/RL;float k=recibo(u,w);a=mul(v(.86f,.86f,.82f),k);es=.35f;
   float fresc=ss(.012f,0,s);a=mul(a,1-.3f*fresc);break;}
  case M_LETR:{float u=(p.x-(p.x<0?AX:BX)+.36f)/.72f,w=(2.18f-p.y)/.16f;float k=amostra(6,u,w*80/240.f);if(p.z>2.521f){a=v(.2f,.2f,.2f);break;}e=mul(add(mul(v(.04f,.07f,.16f),1-k),mul(v(1.f,1.f,1.f),k)),.9f);a=v(.02f,.02f,.02f);break;}
  case M_LIXO:a=v(.12f,.13f,.12f);es=.6f;break;
  case M_BOLA:a=v(.7f,.7f,.66f);break;
  case M_PREDIO:{a=v(.1f,.1f,.1f);float wx=fmodf(fabsf(p.x)+50,3.f),wy=fmodf(p.y+50,3.f);if(wx>1.&&wx<2.&&wy>1.1f&&wy<2.2f){a=v(.02f,.02f,.025f);if(h3((int)((p.x+50)/3.f),(int)((p.y+50)/3.f),9)>.9f)e=v(.2f,.13f,.05f);}break;}
  case M_POSTE:a=v(.3f,.3f,.3f);break;
  case M_LAMP:a=v(.3f,.3f,.3f);if(p.y<5.42f)e=v(4.f,2.1f,.7f);break;
  case M_ROUPA:a=v(.16f,.17f,.2f);es=.1f;break;
  case M_PELE:{float x=p.x-(AX-.05f),y=p.y-1.61f;a=v(.30f,.23f,.19f);es=.12f;   // olhos fundos, sobrancelha, nariz e boca: um rosto comum (escuro o bastante para sobreviver ao flash e à impressão)
   float ol=mn(len(v((fabsf(x)-.03f)/1.5f,(y-.012f)*1.1f,0)),1.f);a=mul(a,.2f+.8f*ss(.007f,.019f,ol));float sb=len(v((fabsf(x)-.032f)/2.6f,y-.038f,0));a=mul(a,.3f+.7f*ss(.004f,.010f,sb));
   float na=len(v(x/.7f,(y+.018f)/1.6f,0));a=mul(a,.45f+.55f*ss(.004f,.012f,na));float bo=len(v(x/3.f,(y+.052f)*1.2f,0));a=mul(a,.25f+.75f*ss(.003f,.009f,bo));
   float bo2=len(v((fabsf(x)-.02f)/1.6f,(y-.012f+.006f)*1.f,0));a=mul(a,.6f+.4f*ss(.0f,.03f,bo2));if(y>.07f-.25f*x*x*40)a=v(.05f,.04f,.03f);break;}
  case M_SOMBRA:a=v(.004f,.004f,.005f);es=.05f;break;
  case M_VIDRO:{V r=sub(d,mul(n,2*dot(d,n)));float F=.06f+.6f*powf(1-fabsf(dot(d,n)),4);V tr=vid<2?cena(add(p,mul(d,.012f)),d,1,vid+1):v(.01f,.01f,.012f);
   float man=ss(.55f,.8f,fbm(p.x*4,p.y*4))*.5f;V rf=refl?v(.02f,.02f,.03f):cena(add(p,mul(r,.01f)),r,1,2);V c=luzes(p,n,d,1.5f);
   return add(add(mul(tr,.86f-.2f*man),mul(rf,F*.6f)),add(mul(c,.03f+man*.04f),mul(v(.6f,.7f,.8f),man*.01f)));}
 }
 V c=luzes(p,n,d,es+mol*2.f);float ao;{int k;ao=.35f+.65f*cl(mapa(add(p,mul(n,.06f)),&k)/.06f,0,1);}
 V col=add(mul(vm(c,a),ao),e);
 if(mol>.05f&&!refl&&t<25.f){V nn=n;float rz=ns(p.x*9,p.z*9)-.5f,rx=ns(p.x*9+7,p.z*9+3)-.5f;nn=nor(add(nn,v(rx*.04f,0,rz*.04f)));V r=sub(d,mul(nn,2*dot(d,nn)));
  float F=.04f+.96f*powf(1-cl(-dot(d,nn),0,1),5);V rc=cena(add(p,mul(nn,.01f)),r,1,vid);col=add(mul(col,1-mol*.4f),mul(rc,mol*(.25f+.75f*F)));}
 return col;}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);int foto=q.modo>.5f;
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;if(foto){float r2=u*u+w*w;u*=1+.35f*r2;w*=1+.35f*r2;}   // a lente do caixa: olho de peixe
   V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,0,0);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
