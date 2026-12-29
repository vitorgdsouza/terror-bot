// O BANCO DE TRÁS: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: dentro de um carro de aplicativo, de madrugada, numa avenida com postes de luz laranja. Você é o motorista.
// A criatura nunca aparece: só o banco que afunda, o cinto esticado sobre o nada e o bafo no vidro.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
#define v(a,b,c) ((V){a,b,c})
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float k){return v(a.x*k,a.y*k,a.z*k);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nor(V a){return mul(a,1/(len(a)+1e-9f));}
static inline V crs(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mx(float a,float b){return a>b?a:b;} static inline float mn(float a,float b){return a<b?a:b;}
static inline float lerp(float a,float b,float t){return a+(b-a)*t;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return lerp(lerp(h3(i,j,1),h3(i+1,j,1),a),lerp(h3(i,j+1,1),h3(i+1,j+1,1),a),b);}
static float fbm(float x,float y){return .55f*ns(x,y)+.28f*ns(x*2.1f,y*2.1f)+.17f*ns(x*4.3f,y*4.3f);}
static inline float box(V p,V b){V d=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);float o=len(v(mx(d.x,0),mx(d.y,0),mx(d.z,0)));return o+mn(mx(d.x,mx(d.y,d.z)),0);}
static inline float rbox(V p,V b,float r){return box(p,v(b.x-r,b.y-r,b.z-r))-r;}
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-r;}
// parâmetros do quadro (a ordem é a mesma de K em filme.py)
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov, via,tela,luzTras,luzFrente,viseira,afundaF,cintoF,afundaT,cintoT,vapor,bafo,luzTeto,poste,grao,telaLuz;}P;
#define NP 23
static P q;
enum{M_ASFALTO=1,M_CALCADA,M_PREDIO,M_POSTE,M_LAMPADA,M_FAIXA,M_LATARIA,M_TETO,M_PAINEL,M_BANCO,M_CINTO,M_FIVELA,M_VOLANTE,M_ESPELHO,M_PLAST,M_VISEIRA,M_NOTA,M_CEL,M_TELA,M_DISPLAY,M_VIDRO,M_PISO,M_TERCO};
// cabine por dentro: x de -.78 a .78, y de .30 a 1.42, z de -1.55 a 1.05; o para-brisa inclinado na frente
static const V CC={0,.86f,-.25f},CH={.78f,.56f,1.30f};
static V WSN; // normal do para-brisa (para fora)
static const V WS0={0,.96f,1.0f};
static V MN,MU,MR; static const V M0={0,1.315f,.40f}; // o retrovisor
static float cabineDentro(V p){return mx(box(sub(p,CC),CH),dot(sub(p,WS0),WSN));}
static float casca(V p){float s=fabsf(cabineDentro(p))-.028f;
 float wf=mx(mx(fabsf(p.x)-.70f,fabsf(p.y-1.19f)-.205f),.30f-p.z);s=mx(s,-wf);                 // para-brisa
 float wl=mx(mx(fabsf(p.y-1.175f)-.195f,fabsf(p.z+.36f)-.86f),.62f-fabsf(p.x));wl=mx(wl,-(fabsf(p.z+.38f)-.055f));s=mx(s,-wl); // janelas laterais, coluna do meio
 float wr=mx(mx(fabsf(p.x)-.62f,fabsf(p.y-1.17f)-.18f),-1.35f-p.z);s=mx(s,-wr);              // vigia de trás
 return s;}
static float vidro(V p){float e=1e9;
 {float d=fabsf(dot(sub(p,WS0),WSN)+.012f)-.003f;d=mx(d,mx(fabsf(p.x)-.72f,fabsf(p.y-1.19f)-.215f));e=mn(e,d);}
 {float d=fabsf(fabsf(p.x)-.765f)-.003f;d=mx(d,mx(fabsf(p.y-1.175f)-.2f,fabsf(p.z+.36f)-.87f));e=mn(e,d);}
 {float d=fabsf(p.z+1.54f)-.003f;d=mx(d,mx(fabsf(p.x)-.63f,fabsf(p.y-1.17f)-.19f));e=mn(e,d);}
 return e;}
static float banco(V p,float x0,float z0,float afunda,float lx){ // assento + encosto + apoio de cabeça (lx: largura)
 V c=sub(p,v(x0,.50f,z0));float d=rbox(c,v(lx,.075f,.25f),.05f);
 if(afunda>0){float g=expf(-((c.x)*(c.x)+(c.z+.02f)*(c.z+.02f))/.025f);d+=afunda*.15f*g*ss(-.02f,.07f,c.y);}
 V e=sub(p,v(x0,.90f,z0-.30f));float ca=cosf(.16f),sa=sinf(.16f);e=v(e.x,e.y*ca-e.z*sa,e.y*sa+e.z*ca);float b=rbox(e,v(lx,.34f,.07f),.05f);
 if(afunda>0){float g=expf(-((e.x)*(e.x)+(e.y+.02f)*(e.y+.02f))/.035f);b+=afunda*.10f*g*ss(-.06f,.07f,-e.z);}
 d=mn(d,b);
 return d;}
static float cabeca(V p,float x0,float z0){return rbox(sub(p,v(x0,1.33f,z0-.43f)),v(.12f,.09f,.055f),.045f);}
// o cinto: do pino na coluna até a fivela, passando pelo peito de quem está sentado (ou pelo nada)
static float fita(V p,V a,V b,V nf){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);V c=sub(pa,mul(ba,h));V t=nor(ba);V n=nor(sub(nf,mul(t,dot(nf,t))));float cn=dot(c,n);float cw=len(sub(c,mul(n,cn)));float x=fabsf(cn)-.004f,y=cw-.021f;return len(v(mx(x,0),mx(y,0),0))+mn(mx(x,y),0)-.002f;}
static float cinto(V p,V A,V B,V solto,float k,float corpo,float*fiv){
 V E=v(lerp(solto.x,B.x,k),lerp(solto.y,B.y,k),lerp(solto.z,B.z,k));
 V C=mul(add(A,E),.5f);C.z+=corpo*.26f*k;C.y+=corpo*.08f*k;C.x+=corpo*.02f*k; // contorna um tronco que não está lá
 float d=1e9;V a=A;for(int i=1;i<=7;i++){float u=i/7.f;V b=add(add(mul(A,(1-u)*(1-u)),mul(C,2*u*(1-u))),mul(E,u*u));d=mn(d,fita(p,a,b,v(-.3f,.2f,1)));a=b;}
 *fiv=mn(rbox(sub(p,E),v(.025f,.035f,.012f),.006f),rbox(sub(p,v(B.x,B.y-.06f,B.z)),v(.022f,.06f,.02f),.008f));
 return d;}
static float cintos(V p,float*fiv){float d,f1,f2;
 d=cinto(p,v(.71f,1.22f,-.40f),v(.13f,.62f,-.10f),v(.72f,.62f,-.40f),q.cintoF,q.afundaF,&f1);
 {V A=v(.13f,.62f,-.10f),B=v(.70f,.56f,-.08f);V C=mul(add(A,B),.5f);C.y+=.24f*q.afundaF*ss(.5f,1,q.cintoF);C.z+=.04f*q.afundaF;float c2=1e9;V a=A;for(int i=1;i<=5;i++){float u=i/5.f;V b=add(add(mul(A,(1-u)*(1-u)),mul(C,2*u*(1-u))),mul(B,u*u));c2=mn(c2,fita(p,a,b,v(0,1,.3f)));a=b;}if(q.cintoF>.5f)d=mn(d,c2);}
 d=mn(d,cinto(p,v(-.73f,1.20f,-1.27f),v(-.08f,.64f,-.95f),v(-.74f,.64f,-1.27f),q.cintoT,q.afundaT,&f2));
 *fiv=mn(f1,f2);return d;}
static float viseira(V p,int*nota){ // gira em torno do eixo x, no alto do para-brisa
 V pv=v(-.37f,1.395f,.33f);float a=q.viseira*1.52f;V q_=sub(p,pv);V e1=v(0,-sinf(a),-cosf(a)),e2=v(0,-cosf(a),sinf(a));V l=v(q_.x,dot(q_,e1),dot(q_,e2));
 float d=rbox(sub(l,v(0,.088f,0)),v(.165f,.088f,.009f),.006f);*nota=(l.z<-.0075f&&fabsf(l.x)<.11f&&l.y>.012f&&l.y<.164f);return d;}
static float mapa(V p,int*m){float d=casca(p),e;*m=M_LATARIA;
 e=vidro(p);if(e<d){d=e;*m=M_VIDRO;}
 if(box(sub(p,CC),add(CH,v(.06f,.06f,.06f)))<0){ // dentro do carro
  e=p.y-.31f;if(e<d){d=e;*m=M_PISO;}
  e=1.405f-p.y;if(e<d&&p.z<.42f){d=e;*m=M_TETO;}
  // painel
  {V c=sub(p,v(0,.78f,.88f));e=rbox(c,v(.80f,.18f,.24f),.04f);e=mn(e,rbox(sub(p,v(-.37f,.94f,.70f)),v(.22f,.04f,.08f),.03f));e=mn(e,rbox(sub(p,v(0,.62f,.40f)),v(.12f,.10f,.30f),.03f));if(e<d){d=e;*m=M_PAINEL;}}
  // volante
  {V W=v(-.37f,.87f,.47f),n=nor(v(0,.42f,-.91f));V c=sub(p,W);float h=dot(c,n);float r=len(sub(c,mul(n,h)));e=sqrtf((r-.17f)*(r-.17f)+h*h)-.018f;
   e=mn(e,len(sub(p,W))-.035f);for(int k=0;k<3;k++){float an=-1.5708f+k*2.0944f;V dir=add(mul(v(1,0,0),cosf(an)),mul(nor(crs(n,v(1,0,0))),sinf(an)));if(k==0)continue;e=mn(e,cap(p,W,add(W,mul(dir,.16f)),.016f));}
   e=mn(e,cap(p,W,v(-.37f,.83f,.66f),.03f));if(e<d){d=e;*m=M_VOLANTE;}}
  // bancos
  e=banco(p,-.37f,-.15f,0,.22f);if(e<d){d=e;*m=M_BANCO;} e=banco(p,.37f,-.15f,q.afundaF,.22f);if(e<d){d=e;*m=M_BANCO;}
  {V c=sub(p,v(0,.52f,-.95f));e=rbox(c,v(.72f,.08f,.25f),.05f);if(q.afundaT>0){float g=expf(-((c.x+.40f)*(c.x+.40f)+(c.z+.02f)*(c.z+.02f))/.025f);e+=q.afundaT*.045f*g*ss(-.02f,.07f,c.y);}
   V b=sub(p,v(0,.93f,-1.27f));float ca=cosf(.2f),sa=sinf(.2f);b=v(b.x,b.y*ca-b.z*sa,b.y*sa+b.z*ca);e=mn(e,rbox(b,v(.72f,.35f,.07f),.05f));if(e<d){d=e;*m=M_BANCO;}}
  e=mn(mn(cabeca(p,-.37f,-.15f),cabeca(p,.37f,-.15f)),mn(cabeca(p,-.40f,-.92f),cabeca(p,.40f,-.92f)));if(e<d){d=e;*m=M_BANCO;}
  {float f;e=cintos(p,&f);if(e<d){d=e;*m=M_CINTO;}if(f<d){d=f;*m=M_FIVELA;}}
  // retrovisor e o terço pendurado nele
  {V c=sub(p,M0);V l=v(dot(c,MR),dot(c,MU),dot(c,MN));e=rbox(l,v(.125f,.036f,.014f),.008f);int esp=l.z>.009f&&fabsf(l.x)<.115f&&fabsf(l.y)<.028f;if(e<d){d=e;*m=esp?M_ESPELHO:M_PLAST;}
   e=cap(p,add(M0,v(0,.02f,.02f)),v(0,1.40f,.42f),.008f);if(e<d){d=e;*m=M_PLAST;}
   float sw=.02f*sinf(q.t*1.7f)+.012f*sinf(q.t*4.1f)*(q.via>0);V T0=v(-.01f,1.29f,.40f),T1=v(.01f+sw,1.17f,.405f);e=cap(p,T0,T1,.0025f);e=mn(e,cap(p,sub(T1,v(0,.012f,0)),add(T1,v(0,.022f,0)),.0028f));e=mn(e,cap(p,sub(T1,v(.012f,-.008f,0)),add(T1,v(.012f,.008f,0)),.0028f));for(int k=1;k<9;k++)e=mn(e,len(sub(p,add(T0,mul(sub(T1,T0),k/9.f))))-.0042f);if(e<d){d=e;*m=M_TERCO;}}
  {int nt;e=viseira(p,&nt);if(e<d){d=e;*m=nt?M_NOTA:M_VISEIRA;}}
  e=rbox(sub(p,v(.37f,1.387f,.25f)),v(.165f,.009f,.088f),.006f);if(e<d){d=e;*m=M_VISEIRA;} // a do passageiro, sempre levantada
  // celular no suporte e o painel dos cintos
  {V c=sub(p,v(-.19f,1.035f,.655f));float a=.35f;V l=v(c.x,c.y*cosf(a)-c.z*sinf(a),c.y*sinf(a)+c.z*cosf(a));e=rbox(l,v(.040f,.076f,.005f),.004f);if(e<d){d=e;*m=(l.z<-.0035f&&fabsf(l.x)<.035f&&fabsf(l.y)<.07f)?M_TELA:M_CEL;}
   e=cap(p,v(-.19f,.955f,.675f),v(-.19f,.93f,.705f),.01f);if(e<d){d=e;*m=M_PLAST;}}
  {V c=sub(p,v(.10f,.855f,.626f));float a=.12f;V l=v(c.x,c.y*cosf(a)-c.z*sinf(a),c.y*sinf(a)+c.z*cosf(a));e=box(l,v(.085f,.055f,.004f));if(e<d){d=e;*m=M_DISPLAY;}}
 }else{ // a rua
  float zz=p.z+q.via;
  e=p.y;if(e<d){d=e;*m=M_ASFALTO;}
  e=mx(p.y-.14f,5.6f-fabsf(p.x));if(e<d){d=e;*m=M_CALCADA;}
  {float bz=zz-floorf(zz/14.f)*14.f-7;int bi=(int)floorf(zz/14.f);int lado=p.x>0;float ht=4+9*h3(bi,lado,3);float rec=h3(bi,lado,5)*1.5f;e=box(v(fabsf(p.x)-(9.f+rec),p.y-ht,bz),v(2.f,ht,6.6f));if(e<d){d=e;*m=M_PREDIO;}}
  {float pz=zz-floorf(zz/25.f)*25.f-12.5f;V c=v(p.x-4.4f,p.y,pz);e=cap(c,v(0,0,0),v(0,6.0f,0),.09f);e=mn(e,cap(c,v(0,6.0f,0),v(-1.1f,6.25f,0),.06f));if(e<d){d=e;*m=M_POSTE;}
   e=rbox(sub(c,v(-1.15f,6.15f,0)),v(.28f,.08f,.14f),.04f);if(e<d){d=e;*m=M_LAMPADA;}}
 }
 return d;}
static V normal(V p){float e=.0006f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.003f;for(int i=0;i<190;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0004f*(1+t*1.5f)){*m=k;return t;}t+=s*.85f;if(t>mxd)break;}*m=0;return mxd;}
static float sombra(V p,V l){V d=sub(l,p);float L=len(d);d=mul(d,1/L);float r=1,t=.02f;for(int i=0;i<56&&t<L-.3f;i++){int k;float h=mapa(add(p,mul(d,t)),&k);if(k==M_VIDRO||k==M_LAMPADA||k==M_TERCO){t+=mx(h,.01f)+.006f;continue;}if(h<.0015f)return 0;r=mn(r,12*h/t);t+=cl(h,.01f,.6f);}return r;}
#define NTX 5
static unsigned char tx[NTX][320*440];static float amostra(int s,float u,float w){int x=cl(u*320,0,319),y=cl(w*440,0,439);return tx[s][y*320+x]/255.f;}
static V poste(int k){float base=floorf(q.via/25.f)*25.f;return v(3.25f,6.1f,base+12.5f+25.f*k-q.via);} // luz k (rua)
static V cor(V p,V n,int m,V*emi,float*esp){*emi=v(0,0,0);*esp=0;float zz=p.z+q.via;switch(m){
 case M_ASFALTO:{float s=.6f+.5f*fbm(p.x*3,zz*3)+.15f*(ns(p.x*40,zz*40)-.5f);float f=0;if(fabsf(p.x+.0f)<.07f&&fmodf(zz+1000,6.f)<3.f)f=1;if(fabsf(fabsf(p.x)-5.2f)<.06f)f=.8f;*esp=.4f;V c=v(.07f*s,.07f*s,.075f*s);return f>0?v(.55f*f,.5f*f,.3f*f):c;}
 case M_CALCADA:{float s=.7f+.3f*fbm(p.x*4,zz*4);float j=(fmodf(zz+1000,.8f)<.03f)?.6f:1;return v(.22f*s*j,.21f*s*j,.2f*s*j);}
 case M_PREDIO:{float s=.7f+.3f*fbm(zz*.5f,p.y*.5f);int lado=p.x>0;int wx=(int)floorf(zz/1.6f),wy=(int)floorf(p.y/2.2f);float fx=fmodf(zz+1000,1.6f),fy=fmodf(p.y,2.2f);if(fabsf(fabsf(p.x)-7.f)<1.2f||1){if(fx>.4f&&fx<1.2f&&fy>.7f&&fy<1.7f&&wy>0){float ac=h3(wx,wy,lado*7)>.9f?1:0;*emi=v(.9f*ac,.6f*ac,.3f*ac);return v(.03f,.035f,.05f);}}return v(.13f*s,.12f*s,.13f*s);}
 case M_POSTE:return v(.18f,.18f,.19f);
 case M_LAMPADA:{float on=q.poste;if(n.y<-.5f){*emi=v(9*on,5.2f*on,1.6f*on);}return v(.2f,.2f,.2f);}
 case M_LATARIA:return v(.05f,.05f,.055f);
 case M_TETO:{float s=.8f+.2f*fbm(p.x*20,p.z*20);return v(.36f*s,.34f*s,.31f*s);}
 case M_PISO:return v(.04f,.04f,.04f);
 case M_PAINEL:{float s=.85f+.15f*fbm(p.x*60,p.z*60);float dial=0;{float dx=p.x+.37f,dy=p.y-.86f;for(int k=-1;k<=1;k+=2){float ex=dx-k*.085f;float r=sqrtf(ex*ex+dy*dy);float an=atan2f(ex,-dy);if(p.z<.66f&&r<.048f&&r>.042f&&fabsf(an)>.8f)dial=1;float pa=k<0?2.2f:1.4f;V pd=v(sinf(pa),-cosf(pa),0);float al=ex*pd.x+dy*pd.y,pe=fabsf(ex*pd.y-dy*pd.x);if(p.z<.66f&&al>0&&al<.038f&&pe<.0025f)dial=1;}}*emi=v(.30f*dial,.16f*dial,.04f*dial);*esp=.15f;return v(.06f*s,.06f*s,.065f*s);}
 case M_BANCO:{float s=.8f+.2f*fbm(p.x*30+p.y*10,p.z*30+p.y*10);if(q.afundaF>0&&p.x>0&&p.z>-.6f){float g=expf(-((p.x-.37f)*(p.x-.37f)+(p.z+.17f)*(p.z+.17f))/.03f)*(p.y<.62f);float g2=expf(-((p.x-.37f)*(p.x-.37f)+(p.y-.88f)*(p.y-.88f))/.04f)*(p.y>.62f);s*=1-.55f*q.afundaF*(g+g2);}float cos_=(fabsf(fmodf(p.x+10,.11f)-.055f)<.004f)?.7f:1;return v(.20f*s*cos_,.19f*s*cos_,.20f*s*cos_);}
 case M_CINTO:{float s=.8f+.3f*ns(p.y*200,p.x*200+p.z*200);*esp=.2f;return v(.15f*s,.15f*s,.16f*s);}
 case M_FIVELA:*esp=1.4f;return v(.4f,.4f,.42f);
 case M_VOLANTE:*esp=.3f;return v(.05f,.05f,.05f);
 case M_PLAST:return v(.08f,.08f,.085f);
 case M_TERCO:*esp=.5f;return v(.35f,.28f,.2f);
 case M_VISEIRA:{float s=.85f+.15f*fbm(p.x*30,p.y*30+p.z*30);return v(.30f*s,.29f*s,.26f*s);}
 case M_NOTA:{V pv=v(-.37f,1.395f,.33f);float a=q.viseira*1.52f;V q_=sub(p,pv);V e1=v(0,-sinf(a),-cosf(a));float u=(q_.x+.11f)/.22f,w=(dot(q_,e1)-.012f)/.152f;float k=amostra(0,u,w);return v(.84f*k,.79f*k,.62f*k);}
 case M_CEL:*esp=.6f;return v(.02f,.02f,.025f);
 case M_TELA:{V c=sub(p,v(-.19f,1.035f,.655f));float a=.35f;float ly=c.y*cosf(a)-c.z*sinf(a);float u=(c.x+.035f)/.07f,w=1-(ly+.07f)/.14f;int s=2+(int)cl(q.tela,0,2);float k=amostra(s,u,w);float L=q.telaLuz;*emi=v(.55f*k*L,.62f*k*L,.70f*k*L);*esp=1.2f;return v(0,0,0);}
 case M_DISPLAY:{V c=sub(p,v(.10f,.855f,.626f));float u=(c.x+.085f)/.17f,w=1-(c.y+.055f)/.11f;float k=amostra(1,u,w)*255;V E=v(0,0,0);
  if(k>245)E=v(.30f,.38f,.48f);else if(k>200)E=q.luzTras>.5f?v(2.2f,.15f,.1f):v(.05f,.05f,.06f);else if(k>160)E=v(.05f,.05f,.06f);else if(k>120)E=q.luzFrente>.5f?v(2.2f,.15f,.1f):v(.05f,.05f,.06f);else if(k>80)E=v(.15f,.6f,.25f);
  *emi=mul(E,.55f);*esp=1;return v(0,0,0);}
 }return v(.2f,.2f,.2f);}
static V luz(V p,V n,V vd,V al,float esp,int sombras){V r=v(0,0,0);
 #define ADD(L,C,I,S) {V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);if(nl>0&&(I)>.002f){float at=(I)/(1+D*D);if(at>.0008f){float sh=(S)&&sombras?sombra(add(p,mul(n,.01f)),L):1;V h=nor(sub(l_,vd));float sp=esp>0?powf(mx(dot(n,h),0),28)*esp*.9f:0;float k=at*sh;r=add(r,v((al.x*nl+sp)*k*(C).x,(al.y*nl+sp)*k*(C).y,(al.z*nl+sp)*k*(C).z));}}}
 V sod=v(1,.58f,.22f);int dentro=box(sub(p,CC),CH)<.04f;
 for(int k=-1;k<=2;k++){V L=poste(k);float I=q.poste*(dentro?26.f:60.f);ADD(L,sod,I,dentro)}
 ADD(v(0,40,-30),v(.35f,.45f,.8f),dentro?60.f:180.f,0) // céu da cidade, bem fraco
 if(dentro){ADD(v(-.19f,1.02f,.60f),v(.6f,.72f,1),.020f*q.telaLuz,0)
  if(q.luzTras>.5f||q.luzFrente>.5f){ADD(v(.10f,.86f,.60f),v(1,.1f,.06f),.010f,0)}
  ADD(v(-.37f,.86f,.62f),v(.2f,.6f,.9f),.006f,0)
  ADD(v(-.1f,1.30f,-1.15f),v(.5f,.58f,.8f),.26f*q.poste+.04f,0) // a vigia de trás
  ADD(v(.15f,1.36f,-.55f),v(.45f,.55f,.8f),.22f*q.poste+.04f,0) // brilho da cidade entrando pelos vidros
  if(q.luzTeto>0){ADD(v(0,1.37f,-.35f),v(1,.85f,.62f),.75f*q.luzTeto,1)}}
 return r;}
static float vapor(V p){ // o bafo no vidro do passageiro, de quem está sentado ali
 if(q.vapor<=0||p.x<.7f)return 0;
 float dy=p.y-1.215f,dz=p.z+.08f;float r=sqrtf(dy*dy*1.6f+dz*dz);float f=ss(.15f,.02f,r+.04f*(fbm(p.y*30,p.z*30)-.5f));return cl(f*q.vapor,0,1);}
static V cena(V o,V d,unsigned sx,unsigned sy){V acc=v(0,0,0),thr=v(1,1,1);
 for(int b=0;b<4;b++){int m;float t=marcha(o,d,90.f,&m);
  if(!m){float y=d.y;V c=v(.006f+.008f*(1-y),.008f+.010f*(1-y),.016f+.014f*(1-y));acc=add(acc,v(thr.x*c.x,thr.y*c.y,thr.z*c.z));break;}
  V p=add(o,mul(d,t));V n=normal(p);
  if(m==M_VIDRO){float fz=vapor(p);float suj=.06f+.05f*fbm(p.y*8+p.x*8,p.z*8);V e;float es;(void)e;(void)es;
   V lc=luz(p,n,d,v(1,1,1),0,0);V cv=add(mul(lc,.06f),mul(v(.55f,.5f,.44f),fz*(.05f+.10f*q.poste+.3f*q.luzTeto)));acc=add(acc,v(thr.x*cv.x,thr.y*cv.y,thr.z*cv.z));float k=(1-suj)*(1-.85f*fz);thr=mul(thr,k);thr.z*=.97f;o=add(p,mul(d,.01f));continue;}
  if(m==M_ESPELHO){V r=sub(d,mul(n,2*dot(d,n)));thr=mul(thr,1.15f);o=add(p,mul(n,.004f));d=r;continue;}
  V e;float es;V a=cor(p,n,m,&e,&es);int k;float ao=cl(mapa(add(p,mul(n,.05f)),&k)/.05f,0,1);ao=.35f+.65f*ao;
  V c=luz(p,n,d,a,es,1);c=add(c,mul(a,.004f));c=add(mul(c,ao),e);
  if(m==M_ASFALTO){V r=sub(d,mul(n,2*dot(d,n)));int mm;float tt=marcha(add(p,mul(n,.02f)),r,60,&mm);if(mm==M_LAMPADA){V e2;float s2;cor(add(p,mul(r,tt)),v(0,-1,0),mm,&e2,&s2);c=add(c,mul(e2,.06f+.25f*powf(1-mx(-dot(d,n),0),5)));}}
  float f=expf(-mx(t-4.f,0)*.025f);c=mul(c,f);acc=add(acc,v(thr.x*c.x,thr.y*c.y,thr.z*c.z));break;}
 return acc;}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){for(int i=0;i<NTX;i++)if(fread(tx[i],1,320*440,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 WSN=nor(v(0,.62f,.46f));
 {V eye=v(-.37f,1.13f,-.12f),alvo=v(-.25f,1.12f,-1.45f);V in=nor(sub(M0,eye)),out=nor(sub(alvo,M0));MN=nor(sub(out,in));MR=nor(crs(v(0,1,0),MN));MU=crs(MN,MR);}
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=crs(R,F);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V R2=add(mul(R,cr),mul(U,sr)),U2=sub(mul(U,cr),mul(R,sr));V o=v(q.cx,q.cy,q.cz);float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(R2,u),mul(U2,w))));V s=cena(o,d,i,j);float vg=1-.55f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   if(q.bafo>0){float uu=(i+.5f)/W-.5f,ww=(j+.5f)/H-.55f;float r=sqrtf(uu*uu*2.2f+ww*ww);float nz=fbm(i*.035f+q.t*3,j*.035f)*.6f+fbm(i*.11f,j*.11f-q.t*2)*.4f;float fz=cl(q.bafo*(1.15f-r*1.2f)*(.55f+.9f*nz)-.1f,0,.88f);V fog=v(.20f,.17f,.14f);s=add(mul(s,1-.85f*fz),mul(fog,fz*(.6f+.4f*q.poste)));}
   float g=(h3(i,j,(int)(q.t*24))-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.6f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
