// O ESPANTALHO (isca): animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: estrada de terra na roça, de noite. Lua atrás de nuvem, cerca de arame farpado à direita, milharal alto dos dois lados
// (uma massa de folhas que o vento mexe). Pregada num mourão, a tábua pintada à mão. Numa clareira do milho, o espantalho na cruz:
// saco de pano no lugar da cabeça (sem rosto, só a costura), chapéu de palha, camisa velha. Quando ele sai da cruz (q.solto),
// a camisa fica no chão e ele é só palha amarrada, gravetos e o saco. Luz: a lua (q.lua) e a sua lanterna (q.lant).
// Motor leve: nenhuma sombra marchada.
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
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
static inline float elip(V p,V r){float k0=len(v(p.x/r.x,p.y/r.y,p.z/r.z)),k1=len(v(p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)));return k0*(k0-1)/(k1+1e-6f);}
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,lua,lant,ang,solto,ex,ez,eang,incl,mexe,mz,grao,vento;}P;
#define NP 20
static P q;
enum{M_CHAO=1,M_MILHO,M_MOURAO,M_ARAME,M_TABUA,M_MADEIRA,M_SACO,M_CHAPEU,M_CAMISA,M_PALHA,M_CORDA};
static unsigned char tx[320*300];static float amostra(float u,float w,int y0,int hh){int x=cl(u*320,0,319),y=y0+cl(w*hh,0,hh-1);return tx[y*320+x]/255.f;}
#define SX 3.2f
#define SZ 7.0f
#define TZ 5.0f
static V FW;   // para onde a câmera (e a lanterna) aponta
// ---------- o milharal: massa de folhas, o vento passando em ondas ao longo da estrada ----------
static float borda_d(float z){return 2.3f+1.9f*expf(-(z-SZ)*(z-SZ)/5.5f);}   // a clareira do espantalho
static float milho(V p){float w=q.t*1.3f*q.vento;
 float on=.12f*ns(p.y*2.2f+.3f*sinf(w*.4f),p.z*1.6f-w)+.07f*ns(p.y*7.f,p.z*6.f-w*2.2f)+.03f*ns(p.y*19.f,p.z*17.f-w*3.f);
 float d;
 if(p.x>0){d=borda_d(p.z)+on-p.x;}
 else{float bu=q.mexe*.7f*expf(-(p.z-q.mz)*(p.z-q.mz)/.5f)*ss(.2f,1.2f,p.y)*ss(2.8f,1.6f,p.y);   // o milho empurrado de dentro, contra o vento
  d=p.x-(-2.0f-on+bu+.06f*q.mexe*sinf(q.t*23+p.y*5)*expf(-(p.z-q.mz)*(p.z-q.mz)/.8f));}
 float top=2.45f+.3f*ns(p.z*1.3f,p.x*1.3f)+.18f*ns(p.z*6.f-w,p.x*6.f)+.05f*sinf(w*2+p.z);
 return mx(d,p.y-top)*.6f;}
// ---------- o espantalho (coordenadas dele: pés na origem, frente = +x) ----------
static V loc(V p,float x0,float z0,float a){V c=sub(p,v(x0,0,z0));float ca=cosf(a),sa=sinf(a);return v(c.x*ca+c.z*sa,c.y,-c.x*sa+c.z*ca);}
static float cabeca(V c,int*m){   // o saco e o chapéu, inclinando no pescoço
 V h=sub(c,v(0,2.0f,0));float ci=cosf(q.incl),si=sinf(q.incl);h=v(h.x,h.y*ci-h.z*si,h.y*si+h.z*ci);
 float d=elip(sub(h,v(0,.19f,0)),v(.155f,.19f,.165f))+.008f*sinf(h.y*31+h.z*17)*sinf(h.x*23+1);*m=M_SACO;
 float e=cap(h,v(0,-.03f,0),v(0,.06f,0),.05f);d=smin(d,e,.04f);
 e=len(v(len(v(h.x,0,h.z))-.065f,h.y-.02f,0))-.016f;if(e<d){d=e;*m=M_CORDA;}   // a corda amarrando o pescoço
 float r=len(v(h.x-.015f,0,h.z));float dy=h.y-(.37f-.07f*r*r+.025f*sinf(q.t*2.1f+h.z*3)*r);e=mx(r-.31f+.018f*ns(atan2f(h.z,h.x)*4+9,h.y*3),fabsf(dy)-.012f)*.8f;if(e<d){d=e;*m=M_CHAPEU;}
 e=mx(len(v(h.x-.015f,0,h.z))-.125f+.08f*(h.y-.37f),fabsf(h.y-.44f)-.075f);if(e<d){d=e;*m=M_CHAPEU;}
 return d;}
static float tufo(V c,V a,float s,int n,float l){float d=1e9;for(int k=0;k<n;k++){float o=(k-(n-1)*.5f);V b=add(a,v(.025f*o+.01f*h3(k,7,s>0),-l*(.8f+.3f*h3(k,8,1)),s*(.02f+.015f*fabsf(o))+.01f*sinf(q.t*5+k)));d=mn(d,cap(c,a,b,.011f));}return d;}
static float espantalho(V p,int*m){
 *m=M_MADEIRA;V c=loc(p,SX,SZ,q.ang);float bb=len(sub(c,v(0,1.3f,0)))-1.75f;if(bb>.1f&&c.y<2.8f)return bb;
 float sw=.03f*sinf(q.t*1.7f)*q.vento;c=v(c.x,c.y,c.z-sw*c.y*.3f);   // a cruz balançando de leve
 float d=cap(c,v(0,-.2f,0),v(0,2.1f,0),.045f);*m=M_MADEIRA;
 float e=cap(c,v(0,1.9f,-.82f),v(0,1.9f,.82f),.035f);if(e<d){d=e;*m=M_MADEIRA;}
 if(q.solto<.5f){
  int k;e=cabeca(c,&k);if(e<d){d=e;*m=k;}
  float fl=.025f*sinf(q.t*3.3f+c.y*5)*q.vento*ss(1.6f,1.3f,c.y);   // a barra da camisa no vento
  e=rbox(sub(c,v(0,1.6f,fl)),v(.12f,.3f,.23f),.07f);
  for(int s=-1;s<=1;s+=2){float ba=.02f*sinf(q.t*2.7f+s+c.z*4)*q.vento;e=smin(e,cap(c,v(0,1.87f,s*.18f),v(0,1.83f+ba,s*.66f),.075f),.05f);}
  if(e<d){d=e;*m=M_CAMISA;}
  for(int s=-1;s<=1;s+=2){e=tufo(c,v(0,1.83f,s*.7f),s,5,.14f);if(e<d){d=e;*m=M_PALHA;}}
  e=tufo(c,v(0,1.33f,0),1,6,.12f);if(e<d){d=e;*m=M_PALHA;}
 }else{   // a cruz vazia: a camisa caída no chão, no pé dela
  e=rbox(sub(c,v(.42f,.03f,.1f)),v(.3f,.035f,.26f),.02f)+.01f*ns(c.x*14,c.z*14);if(e<d){d=e;*m=M_CAMISA;}
  e=cap(c,v(.45f,.03f,.36f),v(.75f,.03f,.6f),.045f);if(e<d){d=e;*m=M_CAMISA;}
 }
 return d;}
static float bicho(V p,int*m){   // fora da cruz: palha amarrada, gravetos e o saco
 *m=M_PALHA;V c=loc(p,q.ex,q.ez,q.eang);float bb=len(sub(c,v(0,1.2f,0)))-1.5f;if(bb>.1f)return bb;
 float an=atan2f(c.z,c.x);float fib=.008f*sinf(an*20+2*ns(c.y*4,an*3))+.012f*ns(an*7,c.y*9)+.03f*ns(an*3+5,c.y*5)-.015f;   // fios de palha em pé
 float d=elip(sub(c,v(0,1.42f,0)),v(.15f,.42f,.23f))+fib;
 float e=cap(c,v(0,1.76f,-.2f),v(0,1.76f,.2f),.085f)+fib;d=smin(d,e,.08f);   // os ombros
 e=cap(c,v(0,1.7f,0),v(0,1.97f,0),.07f)+fib*.6f;d=smin(d,e,.06f);
 for(int s=-1;s<=1;s+=2){e=cap(c,v(0,1.1f,s*.09f),v(.03f,.06f,s*.14f),.065f)+fib;d=smin(d,e,.07f);}   // as pernas, palha amarrada
 int k;e=cabeca(c,&k);if(e<d){d=e;*m=k;}
 e=mx(elip(sub(c,v(0,1.18f,0)),v(.135f,.5f,.205f)),fabsf(c.y-1.18f)-.028f);if(e<d){d=e;*m=M_CORDA;}   // a corda na cintura
 for(int s=-1;s<=1;s+=2){float bal=.02f*sinf(q.t*2.3f+s);V o=v(0,1.78f,s*.24f),f=v(.42f,1.38f,s*.3f+bal);
  e=cap(c,o,f,.014f+.004f*sinf(dot(sub(c,o),v(.6f,-.6f,0))*40));   // os braços de graveto, esticados para a frente
  for(int k=0;k<3;k++){V g=add(f,v(.13f+.03f*k,-.06f+.06f*k,s*(.05f*(k-1))));e=mn(e,cap(c,f,g,.007f));}   // os dedos de graveto
  if(e<d){d=e;*m=M_MADEIRA;}
  e=tufo(c,v(.03f,.12f,s*.14f),s,5,.1f);if(e<d){d=e;*m=M_PALHA;}}
 for(int k=0;k<9;k++){float a=k*.7f;V o=v(.15f*cosf(a),1.15f,.22f*sinf(a));e=cap(c,o,add(o,v(.06f*cosf(a),-.16f-.06f*h3(k,2,2),.08f*sinf(a))),.009f);if(e<d){d=e;*m=M_PALHA;}}   // palha saindo por baixo da corda
 e=tufo(c,v(.04f,1.93f,0),1,6,.09f);if(e<d){d=e;*m=M_PALHA;}
 return d;}
static float mapa(V p,int*m){float d=p.y;*m=M_CHAO;
 float e=milho(p);if(e<d){d=e;*m=M_MILHO;}
 // a cerca: mourões a cada 2,5 m e três fios de arame
 if(fabsf(p.x-1.7f)<.4f){float zz=p.z-roundf(p.z/2.5f)*2.5f;e=box(v(p.x-1.7f,p.y-.65f,zz),v(.045f,.65f,.045f));if(e<d){d=e;*m=M_MOURAO;}
  float sg=.05f*(.5f-.5f*cosf(6.2832f*p.z/2.5f));
  for(int i=0;i<3;i++){e=len(v(p.x-1.7f,p.y-(.45f+.35f*i)+sg,0))-.006f;if(e<d){d=e;*m=M_ARAME;}}
  e=box(sub(p,v(1.64f,1.05f,TZ)),v(.012f,.19f,.29f));if(e<d){d=e;*m=M_TABUA;}}
 else d=mn(d,fabsf(p.x-1.7f)-.35f);
 int k;e=espantalho(p,&k);if(e<d){d=e;*m=k;}
 if(q.solto>.5f){e=bicho(p,&k);if(e<d){d=e;*m=k;}}
 return d;}
static V normal(V p){float e=.0015f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.01f;for(int i=0;i<170;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0008f*(1+t*2)){*m=k;return t;}t+=s*.92f;if(t>mxd)break;}*m=0;return mxd;}
// ---------- céu: nuvens e a lua atrás delas ----------
static V MD;
static float nuvem(V d){float a=d.x/(d.y+.12f),b=d.z/(d.y+.12f);return ss(.42f,.72f,fbm(a*.9f+q.t*.03f,b*.9f+q.t*.012f));}
static V ceu(V d){float g=cl(d.y,0,1);V c=add(v(.006f,.008f,.016f),mul(v(.03f,.036f,.055f),powf(1-g,3)));
 float mo=dot(d,MD);float nv=nuvem(d);float lu=q.lua;
 c=add(c,mul(v(.16f,.18f,.24f),powf(mx(mo,0),24)*lu*.6f));   // o halo
 if(mo>.99955f)c=add(c,mul(v(1.1f,1.08f,1.f),lu*(1-.8f*nv)));
 V cn=add(v(.02f,.022f,.03f),mul(v(.35f,.37f,.45f),powf(mx(mo,0),10)*lu));c=add(mul(c,1-nv*.85f),mul(cn,nv));
 if(h3((int)floorf(d.x*260),(int)floorf(d.y*260),(int)floorf(d.z*260))>.9975f&&d.y>.1f)c=add(c,mul(v(.5f,.5f,.6f),1-nv));
 return c;}
static V cena(V o,V d,unsigned sx,unsigned sy){int m;float t=marcha(o,d,40.f,&m);if(!m)return ceu(d);V p=add(o,mul(d,t));V n=normal(p);
 V a=v(.3f,.3f,.3f),e=v(0,0,0);float es=0;
 switch(m){
  case M_CHAO:{float ax=fabsf(p.x);float s=.75f+.35f*fbm(p.x*5,p.z*5);
   if(ax<1.35f){float ru=ss(.22f,.05f,fabsf(ax-.62f));float gr=ss(.12f,.03f,ax)*.5f*ss(.4f,.7f,ns(p.x*7,p.z*5));   // terra, os sulcos das rodas e um fio de mato no meio
    a=mul(v(.36f,.28f,.2f),s*(1-.25f*ru));a=add(mul(a,1-gr),mul(v(.12f,.16f,.08f),gr*s));
    a=mul(a,.9f+.2f*ns(p.x*35,p.z*35));}
   else{float gm=ss(1.35f,1.6f,ax);a=add(mul(v(.3f,.24f,.17f),s*(1-gm)),mul(v(.1f,.14f,.07f),s*gm*(.6f+.6f*ns(p.x*9,p.z*9))));}
   break;}
  case M_MILHO:{float w=q.t*1.3f*q.vento;float zz=p.z+.15f*sinf(p.y*2+w*.7f);float n1=ns(zz*3.f-w,p.y*2.f);
   float ta=fabsf(fmodf(zz*4.2f+n1*1.5f+80,1.f)-.5f);float talo=ss(.08f,.02f,ta);
   float l1=fabsf(fmodf(p.y*3.6f+zz*2.4f+1.2f*n1+80,1.f)-.5f),l2=fabsf(fmodf(p.y*3.1f-zz*2.7f+1.4f*ns(zz*2.f,p.y*3.f+9)+80,1.f)-.5f);
   float fo=mx(ss(.5f,.2f,l1)*ss(.35f,.6f,ns(zz*5.f,p.y*4.f)),ss(.5f,.22f,l2)*ss(.4f,.65f,ns(zz*5.f+7,p.y*4.f)));
   float bu=ss(.55f,.3f,ns(zz*6.f-w*1.5f,p.y*5.f));   // os vãos escuros entre as folhas
   float fd=.6f+.5f*ns(zz*13-w*2,p.y*11);a=mul(v(.1f,.16f,.065f),(.25f+.9f*mx(fo,talo*.7f))*fd*(1-.75f*bu));
   float topo=ss(2.2f,2.7f,p.y);a=add(mul(a,1-topo*.5f),mul(v(.28f,.25f,.12f),topo*.5f*fd));es=.15f;break;}   // as pontas secas, pendões
  case M_MOURAO:{float s=.7f+.3f*ns(p.y*18,p.x*40+p.z*40);a=v(.25f*s,.2f*s,.15f*s);break;}
  case M_ARAME:{float zz=fabsf(fmodf(p.z+80,.18f)-.09f);a=v(.35f,.33f,.32f);es=1.2f;if(zz<.012f)a=v(.2f,.15f,.1f);break;}
  case M_TABUA:{float s=.7f+.3f*ns(p.z*4,p.y*40);a=v(.2f*s,.15f*s,.11f*s);
   if(n.x<-.5f){float u=(TZ+.29f-p.z)/.58f,w=(1.24f-p.y)/.38f;float k=amostra(u,w,0,220);if(k>.45f)a=(w>.6f&&w<.79f)?v(.75f,.07f,.04f):v(.78f*s,.76f*s,.7f*s);}
   float pr=len(v(0,fabsf(p.y-1.05f)-.15f,fabsf(p.z-TZ)-.265f))<.011f;if(pr)a=v(.15f,.15f,.15f),es=1;break;}
  case M_MADEIRA:{float s=.45f+.55f*ns(p.y*45,(p.x+p.z)*45)*ns(p.y*9,p.x*9);a=v(.13f*s,.1f*s,.07f*s);break;}
  case M_CAMISA:{V c=loc(p,SX,SZ,q.ang);float xa=fabsf(fmodf(c.y*12+80,1.f)-.5f)<.07f||fabsf(fmodf(c.z*12+80,1.f)-.5f)<.07f;float s=.75f+.3f*ns(c.y*20,c.z*20);
   if(q.solto>.5f)xa=fabsf(fmodf(c.x*12+80,1.f)-.5f)<.07f||fabsf(fmodf(c.z*12+80,1.f)-.5f)<.07f;
   a=xa?v(.32f*s,.12f*s,.1f*s):v(.45f*s,.22f*s,.17f*s);   // xadrez vermelho desbotado
   if(q.solto<.5f&&c.x>.05f&&n.x>.3f){if(fabsf(c.z)<.012f&&fmodf(c.y+80,.11f)<.03f&&c.y>1.35f&&c.y<1.85f)a=v(.05f,.04f,.03f);   // os botões: é a FRENTE dele
    if(c.y>1.78f&&fabsf(c.z)<(c.y-1.78f)*1.4f)a=v(.05f,.045f,.04f);}   // a gola aberta
   break;}
  case M_SACO:{float s=.7f+.3f*ns(p.y*60,(p.x+p.z)*60);float tr=(fabsf(fmodf(p.y*90+80,1.f)-.5f)<.15f)?.88f:1;a=v(.52f*s*tr,.44f*s*tr,.32f*s*tr);
   {V c=q.solto>.5f?loc(p,q.ex,q.ez,q.eang):loc(p,SX,SZ,q.ang);V h=sub(c,v(0,2.f,0));float ci=cosf(q.incl),si=sinf(q.incl);h=v(h.x,h.y*ci-h.z*si,h.y*si+h.z*ci);
    if(h.x>.06f){float u=(h.z+.14f)/.28f,w=(h.y-.17f)/.06f+.5f;if(u>0&&u<1&&w>0&&w<1){float k=amostra(u,w,220,80);a=mul(a,1-.85f*k);}   // a costura atravessando a frente
     if(fabsf(h.z)<.012f&&h.y>.2f&&h.y<.33f&&fmodf(h.y+80,.03f)<.018f)a=mul(a,.2f);}}
   break;}
  case M_CHAPEU:{float s=.75f+.25f*ns(p.x*70+p.z*70,p.y*30);float tr=(fabsf(fmodf(atan2f(p.z-SZ,p.x-SX)*20+80,1.f)-.5f)<.2f)?.8f:1;a=v(.55f*s*tr,.45f*s*tr,.25f*s*tr);break;}
  case M_PALHA:{float an=atan2f(p.z-q.ez,p.x-q.ex);float s=.35f+.45f*ns(an*26,p.y*5)*(.5f+ns(an*4,p.y*7))+.2f*ns(an*9,p.y*3);a=v(.27f*s,.22f*s,.12f*s);es=.15f;break;}
  case M_CORDA:a=v(.3f,.26f,.18f);break;
 }
 V c=mul(v(.035f,.04f,.055f),.55f+.45f*n.y);   // o céu da noite
 {float nl=mx(dot(n,MD),0);V h=nor(sub(MD,d));float sp=es>0?powf(mx(dot(n,h),0),30)*es*.3f:0;c=add(c,mul(v(.42f,.48f,.62f),(nl+sp)*q.lua*.55f));}   // a lua
 if(q.lant>0){V l_=sub(o,p);float D=len(l_);l_=mul(l_,1/D);float co=-dot(l_,FW);float cone=ss(.86f,.965f,co)*(.55f+.45f*ss(.95f,.99f,co));float nl=mx(dot(n,l_),0)*.85f+.15f;
  c=add(c,mul(v(1.f,.86f,.64f),q.lant*cone*nl*1.5f/(.25f+D*D)));}   // a sua lanterna
 float ao;{int k;ao=.5f+.5f*cl(mapa(add(p,mul(n,.08f)),&k)/.08f,0,1);}
 V col=add(mul(vm(c,a),ao),e);float fg=1-expf(-t*.07f);return add(mul(col,1-fg),mul(v(.025f,.03f,.042f),fg*(.6f+.4f*q.lua)));}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 MD=nor(v(.9f,.42f,-.12f));
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);FW=F;
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,i,j);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
