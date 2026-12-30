// A BABÁ ELETRÔNICA: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: o seu quarto (porta, guarda-roupa, cama, luar pela janela), o corredor (luz de tomada) e, do outro lado,
// o quarto de criança vazio (berço, móbile, cômoda, a câmera da babá na prateleira).
// Dois olhares: modo 0 = os seus olhos (o receptor na mão; a telinha mostra a câmera ao vivo, traçada aqui mesmo);
// modo 1 = a imagem da câmera em tela cheia (visão noturna: só a luz infravermelha da própria câmera).
// Motor leve: nenhuma sombra marchada. O luar passa pela janela e a luz do corredor pela porta por conta (abertura analítica).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
#define v(a,b,c) ((V){a,b,c})
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float k){return v(a.x*k,a.y*k,a.z*k);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nor(V a){return mul(a,1/(len(a)+1e-9f));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mx(float a,float b){return a>b?a:b;} static inline float mn(float a,float b){return a<b?a:b;}
static inline float lerp(float a,float b,float t){return a+(b-a)*t;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return lerp(lerp(h3(i,j,1),h3(i+1,j,1),a),lerp(h3(i,j+1,1),h3(i+1,j+1,1),a),b);}
static float fbm(float x,float y){return .55f*ns(x,y)+.28f*ns(x*2.1f,y*2.1f)+.17f*ns(x*4.3f,y*4.3f);}
static inline float box(V p,V b){V d=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);float o=len(v(mx(d.x,0),mx(d.y,0),mx(d.z,0)));return o+mn(mx(d.x,mx(d.y,d.z)),0);}
static inline float rbox(V p,V b,float r){return box(p,v(b.x-r,b.y-r,b.z-r))-r;}
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-r;}
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
// parâmetros do quadro (a ordem é a mesma de K em filme.py)
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov, modo,bYaw,bPitch,bFov, movel,balanco,maca,abre,tela,estat,leds,botao,vira,rx,ry,rz,rinc,mao,lua,ir,grao,luzCor;}P;
#define NP 30
static P q;
enum{M_PISO=1,M_PAR,M_TETO,M_PORTA,M_METAL,M_BATENTE,M_COLCHA,M_MOVEL,M_QUADRO,M_JAN,M_BERCO,M_COLCHAO,M_MOB,M_PLAST,M_TELA,M_LED,M_BOTAO,M_FITA,M_PELE,M_LUZINHA,M_CAM,M_TAPETE,M_CORT,M_MANTA,M_FIO};
static V O,RR,UU,FF; static __thread int comMao; // a câmera dos seus olhos (o receptor vive no espaço dela)
static V BO,BR,BU,BF;                     // a câmera da babá
#define HX -.42f
#define HZ .06f
// ---------- o receptor e a mão (no espaço do receptor: x direita, y cima, z para longe de você) ----------
static inline V para_rec(V p){V c=sub(p,O);c=v(dot(c,RR)-q.rx,dot(c,UU)-q.ry,dot(c,FF)-q.rz);
 float ci=cosf(q.rinc),si=sinf(q.rinc);c=v(c.x,c.y*ci-c.z*si,c.y*si+c.z*ci);float cv=cosf(q.vira),sv=sinf(q.vira);return v(c.x*cv-c.z*sv,c.y,c.x*sv+c.z*cv);}
static float receptor(V c,int*m){
 float d=rbox(c,v(.036f,.058f,.013f),.009f);*m=M_PLAST;
 float tl=box(sub(c,v(0,.018f,-.0135f)),v(.027f,.034f,.0012f));if(tl<d){d=tl;*m=M_TELA;}
 float e=cap(c,v(.024f,.05f,.004f),v(.024f,.095f,.004f),.0045f);if(e<d){d=e;*m=M_PLAST;}
 for(int k=0;k<5;k++){e=len(sub(c,v(-.02f+k*.01f,-.029f,-.0128f)))-.0032f;if(e<d){d=e;*m=M_LED;}}
 e=len(sub(c,v(.025f,-.046f,-.0128f)))-.0024f;if(e<d){d=e;*m=M_LED;}
 {float pz=-.0135f-.003f*(1-q.botao);e=mx(len(v(c.x,c.y+.046f,0))-.0085f,fabsf(c.z-pz)-.0035f);e-=.001f;if(e<d){d=e;*m=M_BOTAO;}}
 e=box(sub(c,v(0,.006f,.0132f)),v(.032f,.022f,.0009f));if(e<d){d=e;*m=M_FITA;}
 return d;}
static float mao(V c){ // a mão esquerda segura por baixo; o polegar vai até o botão quando você aperta
 float d=rbox(sub(c,v(-.004f,-.083f,.03f)),v(.048f,.032f,.022f),.016f);
 d=smin(d,cap(c,v(-.01f,-.11f,.04f),v(-.03f,-.30f,.08f),.032f),.02f);
 for(int k=0;k<3;k++){float y=-.012f-k*.021f;float f=cap(c,v(.04f,y-.006f,.03f),v(.05f,y,.0f),.0085f);f=mn(f,cap(c,v(.05f,y,.0f),v(.043f,y+.004f,-.017f),.0078f));d=smin(d,f,.006f);}
 V pt=v(lerp(-.046f,-.004f,q.botao),lerp(-.036f,-.044f,q.botao),lerp(-.012f,-.021f,q.botao));
 float po=cap(c,v(-.05f,-.085f,.01f),v(-.054f,-.055f,-.008f),.0115f);po=mn(po,cap(c,v(-.054f,-.055f,-.008f),pt,.0098f));d=smin(d,po,.008f);
 return d;}
// ---------- a casa ----------
static float porta(V p,int*m,float ang,V H,float sg){ // folha da porta com a maçaneta de alavanca dos dois lados; gira em volta da dobradiça H
 V h=sub(p,H);float ca=cosf(ang),sa=sinf(ang);V l=v(h.x*ca-h.z*sa,h.y,h.x*sa+h.z*ca);
 float d=box(sub(l,v(.42f,1.027f,0)),v(.414f,1.012f,.02f));*m=M_PORTA;if(sg==0)return d;
 float b=q.maca*.78f;float e=1e9;
 for(int s=-1;s<=1;s+=2){float z0=s*.021f,z1=s*.05f;e=mn(e,mx(len(v(l.x-.76f,l.y-1.0f,0))-.024f,fabsf(l.z-s*.024f)-.004f));
  e=mn(e,cap(l,v(.76f,1.0f,z0),v(.76f,1.0f,z1),.009f));e=mn(e,cap(l,v(.76f,1.0f,z1),v(.76f-.115f*cosf(b),1.0f-.115f*sinf(b),z1),.0085f));
  e=mn(e,mx(len(v(l.x-.76f,l.y-.88f,0))-.012f,fabsf(l.z-s*.022f)-.003f));}
 if(e<d){d=e;*m=M_METAL;}return d;}
static float casa(V p,int*m){float d=p.y,e;*m=M_PISO;
 e=2.5f-p.y;if(e<d){d=e;*m=M_TETO;}e=2.2f-p.x;if(e<d){d=e;*m=M_PAR;}
 if(p.z<0){
  e=mx(box(sub(p,v(-2.26f,1.25f,-2.1f)),v(.06f,1.3f,2.12f)),-box(sub(p,v(-2.26f,1.45f,-1.075f)),v(.2f,.55f,.525f)));if(e<d){d=e;*m=M_PAR;}
  e=mn(box(sub(p,v(-2.24f,1.45f,-1.075f)),v(.03f,.55f,.018f)),box(sub(p,v(-2.24f,1.45f,-1.075f)),v(.03f,.018f,.525f)));
  e=mn(e,mx(box(sub(p,v(-2.21f,1.45f,-1.075f)),v(.02f,.59f,.565f)),-box(sub(p,v(-2.21f,1.45f,-1.075f)),v(.1f,.55f,.525f))));if(e<d){d=e;*m=M_JAN;}
  e=p.z+4.2f;if(e<d){d=e;*m=M_PAR;}
  e=rbox(sub(p,v(.85f,.24f,-3.3f)),v(.8f,.24f,1.0f),.06f);if(e<d){d=e;*m=M_COLCHA;}
  e=box(sub(p,v(1.86f,1.05f,-1.05f)),v(.33f,1.05f,.56f));if(e<d){d=e;*m=M_MOVEL;}
  e=box(sub(p,v(-1.25f,1.55f,-.012f)),v(.30f,.22f,.012f));if(e<d){d=e;*m=M_QUADRO;}
  e=box(sub(p,v(.62f,1.18f,-.006f)),v(.035f,.055f,.006f));if(e<d){d=e;*m=M_PLAST;}
  e=mx(fabsf(p.y-.004f)-.004f,len(v(p.x-.2f,0,p.z+1.5f))-1.1f);if(e<d){d=e;*m=M_TAPETE;}
 }else{e=p.x+2.2f;if(e<d){d=e;*m=M_PAR;}}
 // parede A (seu quarto | corredor) e parede B (corredor | quarto da criança), as duas com o vão da porta
 for(int w=0;w<2;w++){float zc=w?1.38f:.06f;if(fabsf(p.z-zc)>.4f){d=mn(d,fabsf(p.z-zc)-.14f);continue;}
  e=mx(box(sub(p,v(0,1.25f,zc)),v(2.3f,1.3f,.06f)),-box(sub(p,v(0,1.025f,zc)),v(.42f,1.025f,.2f)));if(e<d){d=e;*m=M_PAR;}
  e=mx(box(sub(p,v(0,1.06f,zc)),v(.48f,1.06f,.075f)),-box(sub(p,v(0,1.025f,zc)),v(.42f,1.025f,.3f)));if(e<d){d=e;*m=M_BATENTE;}}
 {float bd=len(sub(p,v(0,1.0f,HZ)))-1.2f;if(bd<.1f){int k;e=porta(p,&k,q.abre,v(HX,0,HZ),1);if(e<d){d=e;*m=k;}}else d=mn(d,bd);}
 {float bd=box(sub(p,v(-.44f,1.02f,1.86f)),v(.08f,1.06f,.46f));if(bd<.1f){int k;e=porta(p,&k,-1.52f,v(HX,0,1.38f),0);if(e<d){d=e;*m=k;}}else d=mn(d,bd);}
 {
  e=box(sub(p,v(.95f,.26f,1.305f)),v(.035f,.045f,.012f));if(e<d){d=e;*m=M_LUZINHA;}
  e=box(sub(p,v(-1.3f,1.5f,.135f)),v(.26f,.2f,.012f));if(e<d){d=e;*m=M_QUADRO;}
  e=mx(fabsf(p.y-.004f)-.004f,box(v(p.x,0,p.z-.72f),v(1.8f,1,.34f)));if(e<d){d=e;*m=M_TAPETE;}}
 if(p.z>1.44f){e=4.6f-p.z;if(e<d){d=e;*m=M_PAR;}}
 if(p.z<=2.0f)d=mn(d,2.05f-p.z);else{
  // o berço, encostado na parede da direita
  V b=sub(p,v(1.15f,0,3.32f));
  if(box(sub(b,v(0,.55f,0)),v(.62f,.6f,.38f))<d){
   float s=1e9;for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2)s=mn(s,box(sub(b,v(i*.55f,.48f,j*.32f)),v(.022f,.48f,.022f)));
   for(int j=-1;j<=1;j+=2){s=mn(s,box(sub(b,v(0,.93f,j*.32f)),v(.55f,.02f,.018f)));s=mn(s,box(sub(b,v(0,.30f,j*.32f)),v(.55f,.022f,.016f)));
    float xx=b.x-roundf(cl(b.x/.075f,-6,6))*.075f;s=mn(s,box(v(xx,b.y-.615f,b.z-j*.32f),v(.009f,.31f,.009f)));}
   for(int i=-1;i<=1;i+=2){s=mn(s,box(sub(b,v(i*.55f,.93f,0)),v(.018f,.02f,.32f)));float zz=b.z-roundf(cl(b.z/.075f,-3,3))*.075f;s=mn(s,box(v(b.x-i*.55f,b.y-.615f,zz),v(.009f,.31f,.009f)));}
   if(s<d){d=s;*m=M_BERCO;}
   e=rbox(sub(b,v(0,.39f,0)),v(.52f,.07f,.29f),.03f);if(e<d){d=e;*m=M_COLCHAO;}
   e=rbox(sub(b,v(-.22f,.48f,.05f)),v(.2f,.03f,.22f),.025f);if(e<d){d=e;*m=M_MANTA;}}
  // o móbile: haste presa na grade de trás, braço por cima, quatro peças penduradas
  V mb=sub(p,v(1.15f,1.5f,3.32f));
  if(len(mb)>.8f)d=mn(d,len(mb)-.72f);else{
   e=cap(p,v(1.15f,.93f,3.64f),v(1.15f,1.58f,3.64f),.012f);e=mn(e,cap(p,v(1.15f,1.58f,3.64f),v(1.15f,1.58f,3.32f),.01f));e=mn(e,cap(p,v(1.15f,1.58f,3.32f),v(1.15f,1.52f,3.32f),.006f));if(e<d){d=e;*m=M_BERCO;}
   float sw=q.balanco;V c=v(mb.x-.02f*sw*sinf(q.t*2.1f),mb.y,mb.z-.02f*sw*cosf(q.t*1.7f));
   float ca=cosf(q.movel),sa=sinf(q.movel);V r=v(c.x*ca-c.z*sa,c.y,c.x*sa+c.z*ca);
   e=mn(cap(r,v(-.16f,.02f,0),v(.16f,.02f,0),.005f),cap(r,v(0,.02f,-.16f),v(0,.02f,.16f),.005f));if(e<d){d=e;*m=M_BERCO;}
   for(int k=0;k<4;k++){float a=k*1.5708f;V pk=v(.15f*cosf(a),-.17f-.03f*(k&1),.15f*sinf(a));
    e=cap(r,v(pk.x,.02f,pk.z),pk,.0018f);if(e<d){d=e;*m=M_FIO;}
    V o=sub(r,pk);if(k&1)e=rbox(o,v(.03f,.03f,.03f),.008f);else e=len(o)-.032f;   // cubinhos e bolinhas
    if(e<d){d=e;*m=M_MOB;}}}
  e=box(sub(p,v(-1.45f,.45f,4.3f)),v(.55f,.45f,.28f));if(e<d){d=e;*m=M_MOVEL;}
  e=box(sub(p,v(0,1.43f,4.5f)),v(.16f,.015f,.1f));if(e<d){d=e;*m=M_MOVEL;}
  if(comMao){e=rbox(sub(p,v(0,1.5f,4.47f)),v(.045f,.055f,.045f),.015f);if(e<d){d=e;*m=M_CAM;}}
  e=mx(fabsf(p.y-.004f)-.004f,len(v(p.x+.1f,0,p.z-2.8f))-.75f);if(e<d){d=e;*m=M_TAPETE;}
  e=box(sub(p,v(-2.18f,1.4f,3.1f)),v(.03f,.95f,.55f));if(e<d){d=e;*m=M_CORT;}
 }
 return d;}
static float mapa(V p,int*m){float d=casa(p,m);
 if(comMao&&q.mao>.5f){V c=para_rec(p);if(len(c)>.45f)d=mn(d,len(c)-.36f);else{int k;float e=receptor(c,&k);if(e<d){d=e;*m=k;}e=mao(c);if(e<d){d=e;*m=M_PELE;}}}
 return d;}
static V normal(V p){float e=.0006f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.003f;for(int i=0;i<160;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0004f*(1+t*3)){*m=k;return t;}t+=s*.9f;if(t>mxd)break;}*m=0;return mxd;}
static unsigned char tx[320*220];static float amostra(float u,float w){int x=cl(u*320,0,319),y=cl(w*220,0,219);return tx[y*320+x]/255.f;}
static V cor(V p,V n,int m,V*emi,float*esp){*emi=v(0,0,0);*esp=0;switch(m){
 case M_PISO:{if(p.z<0||p.z>1.44f){float s=.75f+.35f*fbm(p.x*1.5f,p.z*12);float tab=fabsf(fmodf(p.x+20,.16f)-.08f)<.003f?.5f:1;*esp=.25f;
   if(p.z>1.44f)return v(.42f*s*tab,.34f*s*tab,.25f*s*tab);
   if(q.abre<.02f&&p.z>-.8f&&fabsf(p.x)<.5f){float g=expf(p.z*9)*ss(.5f,.28f,fabsf(p.x))*.22f*q.luzCor;*emi=v(g,g*.62f,g*.3f);}
   return v(.24f*s*tab,.15f*s*tab,.09f*s*tab);}
  float s=.8f+.3f*fbm(p.x*6,p.z*6);return v(.30f*s,.26f*s,.22f*s);}
 case M_PAR:{float s=.8f+.25f*fbm(p.x*2.5f+p.z*2.5f,p.y*2.5f);
  if(p.z>1.44f){float st=fabsf(fmodf(p.x+p.z+20,.18f)-.09f)<.035f?.86f:1;if(p.y<.9f&&p.y>.86f)st=.7f;return v(.56f*s*st,.52f*s*st,.46f*s*st);}
  if(p.z>.12f)return v(.46f*s,.40f*s,.31f*s);
  return v(.30f*s,.33f*s,.38f*s);}
 case M_TETO:return v(.33f,.33f,.34f);
 case M_PORTA:{float s=.85f+.2f*fbm(p.x*3+p.z*3,p.y*20);V h=sub(p,v(HX,0,HZ));float ca=cosf(q.abre),sa=sinf(q.abre);float X=h.x*ca-h.z*sa,Y=p.y;if(p.z>.6f){X=p.z-1.38f;}
  int pa=(X>.14f&&X<.70f)&&((Y>1.18f&&Y<1.88f)||(Y>.24f&&Y<.92f));float b=pa?.84f:1;if(pa&&(fabsf(X-.14f)<.012f||fabsf(X-.70f)<.012f||fabsf(Y-1.18f)<.012f||fabsf(Y-1.88f)<.012f||fabsf(Y-.24f)<.012f||fabsf(Y-.92f)<.012f))b=.62f;
  *esp=.2f;return v(.52f*s*b,.48f*s*b,.42f*s*b);}
 case M_METAL:*esp=1.4f;return v(.46f,.45f,.43f);
 case M_BATENTE:*esp=.2f;return v(.50f,.47f,.42f);
 case M_COLCHA:{float s=.8f+.3f*fbm(p.x*5,p.z*5);float lo=(fabsf(fmodf(p.x+p.z*.3f+20,.22f)-.11f)<.02f)?.75f:1;return v(.18f*s*lo,.20f*s*lo,.30f*s*lo);}
 case M_MOVEL:{float s=.8f+.3f*fbm(p.y*18,p.x*2+p.z*2);*esp=.2f;if(p.z<0&&fabsf(p.z+1.05f)<.008f)return v(.03f,.02f,.01f);return v(.30f*s,.19f*s,.11f*s);}
 case M_QUADRO:{float bo=mx(fabsf(p.x-(p.z<.1f?-1.25f:-1.3f))-(p.z<.1f?.26f:.22f),fabsf(p.y-(p.z<.1f?1.55f:1.5f))-.16f);if(bo>0)return v(.08f,.06f,.04f);float s=fbm(p.x*6,p.y*6);return v(.22f*s+.05f,.25f*s+.05f,.22f*s+.06f);}
 case M_JAN:return v(.45f,.45f,.44f);
 case M_BERCO:*esp=.3f;return v(.70f,.68f,.62f);
 case M_COLCHAO:{float s=.85f+.15f*ns(p.x*30,p.z*30);return v(.62f*s,.62f*s,.58f*s);}
 case M_MANTA:{float qd=(fmodf(p.x*20+40,2)<1)^(fmodf(p.z*20+40,2)<1)?.8f:1;return v(.55f*qd,.42f*qd,.40f*qd);}
 case M_MOB:return v(.78f,.76f,.70f);
 case M_FIO:return v(.5f,.5f,.5f);
 case M_PLAST:*esp=.5f;return v(.11f,.11f,.12f);
 case M_TELA:*esp=1.5f;return v(.01f,.012f,.01f);
 case M_LED:return v(.05f,.05f,.05f);
 case M_BOTAO:*esp=.4f;return v(.16f,.16f,.17f);
 case M_FITA:{V c=para_rec(p);float u=1-(c.x+.032f)/.064f,w=1-(c.y-.006f+.022f)/.044f;float k=amostra(u,w);*emi=v(.05f*k,.05f*k,.04f*k);return v(.66f*k,.58f*k,.42f*k);}
 case M_PELE:{float s=.85f+.15f*fbm(p.x*60,p.y*60+p.z*60);*esp=.25f;return v(.55f*s,.38f*s,.30f*s);}
 case M_LUZINHA:{float g=1.6f*q.luzCor;*emi=v(g,g*.62f,g*.28f);return v(.5f,.4f,.3f);}
 case M_CAM:{*esp=.6f;return v(.6f,.6f,.62f);}
 case M_TAPETE:{float s=.7f+.4f*fbm(p.x*8,p.z*8);if(p.z>1.44f)return v(.50f*s,.44f*s,.30f*s);if(p.z>.12f)return v(.30f*s,.10f*s,.08f*s);return v(.20f*s,.17f*s,.15f*s);}
 case M_CORT:{float s=.75f+.3f*sinf(p.z*60+ns(p.y*4,p.z*9)*3);return v(.48f*s,.50f*s,.56f*s);}
 }return v(.3f,.3f,.3f);}
// ---------- a visão noturna da câmera: só a luz infravermelha que sai da própria câmera ----------
static float nv(V o,V d,unsigned sx,unsigned sy){int c0=comMao;comMao=0;int m;float t=marcha(o,d,9.f,&m);float l=0;
 if(m){V p=add(o,mul(d,t));V n=normal(p);V e;float es;V a=cor(p,n,m,&e,&es);float al=.3f*a.x+.55f*a.y+.15f*a.z;
  int k;float ao=.45f+.55f*cl(mapa(add(p,mul(n,.05f)),&k)/.05f,0,1);
  l=al*(.22f+.78f*mx(-dot(n,d),0))*2.1f/(1+.26f*t*t)*ao+.25f*(e.x+e.y);}
 comMao=c0;return l;}
static V nvcor(float l,float g){l=l*(1+g);l=l/(1+l*.6f);return v(l*.62f+.015f,l*1.05f+.03f,l*.66f+.015f);}
// ---------- luzes dos seus olhos ----------
static float luar(V p){ // a luz da lua entra pela janela da esquerda (abertura e cruz da janela calculadas, sem marchar)
 if(p.z>.1f||p.x<-2.19f)return 0;V L=v(-1,.25f,-.35f);float s=(-2.2f-p.x)/L.x;V w=add(p,mul(L,s));
 float a=ss(.0f,.03f,mn(w.y-.9f,2.0f-w.y))*ss(.0f,.03f,mn(w.z+1.6f,-.55f-w.z));a*=ss(.012f,.03f,fabsf(w.z+1.075f))*ss(.012f,.03f,fabsf(w.y-1.45f));return a;}
static float vao(V p,V L,float zc,float x0,float x1){ // a luz L passa pelo vão de porta da parede zc?
 if((p.z-zc)*(L.z-zc)>=0)return 1;float s=(zc-p.z)/(L.z-p.z);V w=add(p,mul(sub(L,p),s));return ss(-.01f,.02f,mn(w.x-x0,x1-w.x))*ss(-.01f,.02f,2.04f-w.y);}
static V cena(V o,V d,unsigned sx,unsigned sy){int m;float t=marcha(o,d,12.f,&m);if(!m)return v(.004f,.006f,.014f);V p=add(o,mul(d,t));V n=normal(p);
 V e;float es;V a=cor(p,n,m,&e,&es);int k;float ao=.45f+.55f*cl(mapa(add(p,mul(n,.05f)),&k)/.05f,0,1);V c=v(0,0,0);
 // a telinha: a câmera do quarto ao vivo, com linhas de varredura
 if(m==M_TELA){V cc=para_rec(p);float u=cc.x/.027f,w=(cc.y-.018f)/.034f;float kk=tanf(q.bFov*.5f);V bd=nor(add(BF,add(mul(BR,u*kk*.75f),mul(BU,w*kk))));
  float l=nv(BO,bd,sx,sy)*q.tela;float g=(h3(sx,sy,(int)(q.t*24))-.5f)*.5f;l=lerp(l,h3(sx,sy,(int)(q.t*30)+5)*.7f,q.estat);
  float lin=.8f+.2f*sinf(w*90);V z=nvcor(l*lin,g*.6f);z=mul(z,q.tela*.9f+.02f);float vg=1-.35f*ss(.6f,1.f,mx(fabsf(u),fabsf(w)));e=add(e,mul(z,vg*1.25f));}
 if(m==M_LED){V cc=para_rec(p);if(cc.y<-.04f){float on=q.botao>.5f?1.3f:0;e=v(on,.05f*on,.03f*on);}else{int i=(int)roundf((cc.x+.02f)/.01f);float on=q.leds>i+.5f?1.6f:(q.leds>i?.6f:0.02f);
   V co=i<2?v(.2f,1,.25f):i<3?v(1,.85f,.1f):i<4?v(1,.45f,.05f):v(1,.08f,.05f);e=mul(co,on);}}
 // o luar (azul) pela janela
 float lu=luar(p)*q.lua;if(lu>0){V L=v(-1,.25f,-.35f);L=nor(L);float nl=mx(dot(n,L),0);V h=nor(sub(L,d));float sp=es>0?powf(mx(dot(n,h),0),40)*es:0;c=add(c,mul(v(.50f,.62f,.95f),(nl*1.f+sp)*lu*.62f));c.x*=1;}
 // a luz de tomada do corredor (laranja): atravessa só pelos vãos das portas
 {V L=v(.95f,.30f,1.27f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);float vis=1;
  if(p.z<.12f){float x0=HX+.84f*cosf(q.abre);vis=q.abre<.02f?0:vao(p,L,.06f,mn(x0,.42f),.42f);}
  if(p.z>1.32f)vis*=vao(p,L,1.38f,-.42f,.42f);
  if(p.z<.12f)vis*=ss(2.2f,1.1f,p.y);if(vis>0&&nl>0){float at=1.1f*q.luzCor/(1+D*D*1.4f);c=add(c,mul(v(1,.62f,.30f),nl*at*vis));}}
 // a telinha acesa ilumina a sua mão e o que está perto
 if(q.mao>.5f&&q.tela>0&&m!=M_PLAST&&m!=M_TELA&&m!=M_LED&&m!=M_BOTAO&&m!=M_FITA){V S=add(O,add(mul(RR,q.rx),add(mul(UU,q.ry+.02f),mul(FF,q.rz-.03f))));V l_=sub(S,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0)*.8f+.2f;
  float at=q.tela*.0013f/(.004f+D*D);c=add(c,mul(v(.45f,.85f,.55f),nl*at));}
 c=add(c,v(.010f,.012f,.020f));
 c=v(c.x*a.x,c.y*a.y,c.z*a.z);  // (a cor do material multiplica as luzes acima)
 c=add(mul(c,ao),e);
 // os LEDs infravermelhos da câmera, lá no fundo, vistos no escuro (halo calculado pela distância do raio)
 if(q.ir>0){V C=v(0,1.5f,4.41f);V oc=sub(C,o);float tc=dot(oc,d);if(tc>0&&tc<t+.05f){float a2=(dot(oc,oc)-tc*tc)/(tc*tc);float g=q.ir*(1.6e-6f/(a2+1.2e-6f)+.3f*3e-5f/(a2+3e-5f));c=add(c,v(g*1.0f,g*.05f,g*.04f));}}
 return c;}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);O=v(q.cx,q.cy,q.cz);RR=add(mul(R,cr),mul(U,sr));UU=sub(mul(U,cr),mul(R,sr));FF=F;float k=tanf(q.fov*.5f);
  BO=v(0,1.52f,4.40f);BF=v(sinf(q.bYaw)*cosf(q.bPitch),sinf(q.bPitch),cosf(q.bYaw)*cosf(q.bPitch));BR=nor(v(cosf(q.bYaw),0,-sinf(q.bYaw)));BU=v(BF.y*BR.z-BF.z*BR.y,BF.z*BR.x-BF.x*BR.z,BF.x*BR.y-BF.y*BR.x);if(BU.y<0)BU=mul(BU,-1);
  float kb=tanf(q.bFov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){V s;float vg;
   if(q.modo>.5f){ // a câmera em tela cheia: visão noturna
    float u=(2*(i+.5f)-W)/H*kb,w=(H-2*(j+.5f))/H*kb;V d=nor(add(BF,add(mul(BR,u),mul(BU,w))));comMao=0;float l=nv(BO,d,i,j);
    float g=(h3(i,j,(int)(q.t*24))-.5f)*q.grao*2.2f;float st=h3(i/2,j/2,(int)(q.t*30)+7);l=lerp(l,st*.8f,q.estat);
    float lin=.86f+.14f*sinf(j*1.9f);s=nvcor(l*lin,g);vg=1-.6f*powf((u*u+w*w)/(kb*kb*1.25f),1.4f);s=mul(s,1.1f);
   }else{comMao=1;float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(FF,add(mul(RR,u),mul(UU,w))));s=cena(O,d,i,j);vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);}
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
