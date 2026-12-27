// O ELEVADOR: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H < quadros.txt > rgb24
// Cada linha de entrada traz os parâmetros de um quadro (ver struct P e filme.py).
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
// parâmetros do quadro
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov, porta, luzCab, luzCor, tom, fz, fgira, fpose, fvis, espelho, trasAqui, num, bola, apaga, face, grao, placaN;}P;
static P q; static __thread int REFLEXO=0;
enum{M_PISO=1,M_PAR,M_TETO,M_CAB,M_CPISO,M_PORTA,M_AVISO,M_VISOR,M_LAMP,M_PCOR,M_PELE,M_ROUPA,M_CALCA,M_BOLA,M_PLACA,M_MACA,M_CLUZ,M_CABELO,M_BOTAO,M_OLHO,M_OCO};
static inline float box(V p,V b){V d=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);float o=len(v(mx(d.x,0),mx(d.y,0),mx(d.z,0)));return o+mn(mx(d.x,mx(d.y,d.z)),0);}
static inline float cap(V p,V a,V b,float r0,float r1){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-lerp(r0,r1,h);}
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
static inline V ry(V p,float a){float c=cosf(a),s=sinf(a);return v(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
// a criatura: alta demais, braços até o joelho, pescoço torto. origem no pé; olha para -z quando gira=0
static float bicho(V p,float pose,float t,int*m){
 if(len(sub(p,v(0,1.25f,0)))>2.2f){*m=M_PELE;return len(sub(p,v(0,1.25f,0)))-1.9f;}
 float resp=.012f*sinf(t*1.7f),inc=pose*.55f; // inc = curva para a frente
 V qd=v(0,1.22f,0),pt=v(0,1.86f+resp,-.10f-inc*.35f),pe=v(.03f,2.05f-inc*.1f,-.18f-inc*.55f),ca=v(.07f,2.27f-inc*.28f,-.22f-inc*.85f);
 float d=cap(p,qd,pt,.115f,.165f);
 for(int i=0;i<4;i++){float y=1.42f+i*.11f;V a=v(-.13f,y,-.10f-inc*.2f),b=v(.13f,y,-.10f-inc*.2f);d=smin(d,cap(p,a,b,.026f,.026f),.03f);} // costelas
 d=smin(d,cap(p,pt,pe,.055f,.05f),.06f);
 for(int s=-1;s<=1;s+=2){V jo=v(s*.13f,.64f,-.05f),pes=v(s*.12f,.04f,.02f);
  d=smin(d,cap(p,v(s*.08f,1.2f,0),jo,.075f,.048f),.05f);d=smin(d,cap(p,jo,pes,.05f,.035f),.03f);d=smin(d,cap(p,pes,v(s*.13f,.03f,-.17f),.035f,.025f),.03f);
  V om=v(s*.2f,1.82f+resp,-.08f-inc*.32f),co=v(s*(.30f+.02f*sinf(t*1.1f)),1.30f,-.02f-inc*.55f),ma=v(s*(.25f+.03f*s*sinf(t*.9f)),.78f+inc*.1f,-.12f-inc*.85f);
  d=smin(d,cap(p,om,co,.05f,.034f),.06f);d=smin(d,cap(p,co,ma,.034f,.026f),.025f);
  for(int k=0;k<4;k++){float a=(k-1.5f)*.028f;d=smin(d,cap(p,ma,add(ma,v(a*1.6f,-.27f+fabsf(a)*.9f,-.03f-.02f*sinf(t*2+k))),.014f,.006f),.012f);}}
 *m=M_PELE;
 V c=sub(p,ca);float ang=.35f+.05f*sinf(t*.8f);float cx=c.x*cosf(ang)-c.y*sinf(ang),cy=c.x*sinf(ang)+c.y*cosf(ang);c.x=cx;c.y=cy;
 float cab=(len(v(c.x/.115f,c.y/.17f,c.z/.135f))-1)*.115f;
 cab=mx(cab,-(len(sub(c,v(.045f,.025f,-.125f)))-.036f));cab=mx(cab,-(len(sub(c,v(-.045f,.025f,-.125f)))-.036f)); // órbitas
 V b=sub(c,v(0,-.095f,-.115f));cab=mx(cab,-((len(v(b.x/.042f,b.y/.062f,b.z/.05f))-1)*.042f)); // boca aberta
 {float oc=mn(mn(len(sub(c,v(.045f,.025f,-.125f))),len(sub(c,v(-.045f,.025f,-.125f))))-.0385f,(len(v(b.x/.042f,b.y/.062f,b.z/.05f))-1.06f)*.042f);if(cab<d+.02f&&oc<0)*m=M_OCO;}
 d=smin(d,cab,.035f);
 for(int s=-1;s<=1;s+=2){float o=len(sub(c,v(s*.045f,.025f,-.098f)))-.0085f;if(o<d){d=o;*m=M_OLHO;}}
 return d;}
// você: pessoa comum de moletom, celular na mão
static float pessoa(V p,float t,int*m){
 if(len(sub(p,v(0,.9f,0)))>1.5f){*m=M_ROUPA;return len(sub(p,v(0,.9f,0)))-1.2f;}
 float d=cap(p,v(0,.95f,0),v(0,1.36f,0),.17f,.19f);*m=M_ROUPA;
 for(int s=-1;s<=1;s+=2){V co=v(s*.29f,1.12f,-.10f),ma=v(s*.12f,1.25f,-.36f);d=smin(d,cap(p,v(s*.19f,1.4f,0),co,.07f,.058f),.05f);d=smin(d,cap(p,co,ma,.056f,.045f),.03f);}
 float l=1e9;for(int s=-1;s<=1;s+=2)l=mn(l,cap(p,v(s*.09f,.9f,0),v(s*.11f,.06f,0),.085f,.06f));if(l<d){d=l;*m=M_CALCA;}
 float c=(len(sub(p,v(0,1.62f,0)))-.115f);c=smin(c,cap(p,v(0,1.4f,0),v(0,1.55f,0),.055f,.05f),.03f);if(c<d){d=c;*m=M_PELE;}
 float k=mx(len(sub(p,v(0,1.655f,.022f)))-.13f,-(p.z+.045f)*1.f+ -.02f);if(k<d){d=k;*m=M_CABELO;}
 float ce=box(sub(p,v(0,1.34f,-.40f)),v(.042f,.08f,.008f));if(ce<d){d=ce;*m=M_VISOR;}
 return d;}
#define CORR 13.5f
static float mapa(V p,int*m){float d=1e9,e;int mm;*m=0;
 if(p.z<.12f){ // cabine
  float w=mn(mn(1.02f-p.x,p.x+1.02f),p.z+1.75f);*m=M_CAB;d=w;e=p.y;if(e<d){d=e;*m=M_CPISO;}e=2.42f-p.y;if(e<d){d=e;*m=M_TETO;}
  e=box(sub(p,v(0,2.405f,-.85f)),v(.42f,.02f,.30f));if(e<d){d=e;*m=M_CLUZ;}
  for(int s=-1;s<=1;s+=2){e=cap(p,v(s*.965f,.98f,-1.6f),v(s*.965f,.98f,-.12f),.022f,.022f);if(e<d){d=e;*m=M_MACA;}}
  // parede da frente com vão da porta (|x|<.62, y<2.08)
  float f=mx(-(p.z+.10f),-mx(fabsf(p.x)-.62f,p.y-2.08f));f=mx(f,p.z-.14f);if(p.z>-.6f){if(f<d){d=f;*m=M_CAB;}
   e=box(sub(p,v(0,2.24f,-.11f)),v(.20f,.09f,.02f));if(e<d){d=e;*m=M_VISOR;}
   e=box(sub(p,v(.82f,1.18f,-.11f)),v(.09f,.34f,.012f));if(e<d){d=e;*m=M_BOTAO;}
   e=box(sub(p,v(-.82f,1.50f,-.108f)),v(.155f,.215f,.006f));if(e<d){d=e;*m=M_AVISO;}}
  if(q.trasAqui>.01f&&(REFLEXO||q.trasAqui>1.5f)){e=bicho(ry(sub(p,v(.28f,-.02f,-1.42f)),3.14159f),.9f,q.t,&mm);if(e<d){d=e;*m=mm;}}
 }
 { float s=q.porta*.60f;for(int k=-1;k<=1;k+=2){e=box(sub(p,v(k*(.312f+s),1.04f,.0f)),v(.31f,1.05f,.028f));if(e<d){d=e;*m=M_PORTA;}} }
 if(p.z>-.15f&&q.porta>.002f){float c;
  c=mn(.98f-p.x,p.x+.98f);int cm=M_PAR;float pz=p.z-1.9f;float zi=roundf(pz/2.9f);zi=cl(zi,0,3);float lz=pz-zi*2.9f; // portas dos apartamentos, recuadas
  float vao=mx(mx(fabsf(lz)-.44f,p.y-2.06f),.90f-fabsf(p.x));float fundo=1.10f-fabsf(p.x);if(vao<c+.0f&&vao<.14f){float cc=mn(mx(c,-vao),fundo);if(vao<0){c=fundo;cm=M_PCOR;}else c=mn(c,mx(.02f,vao*.9f));if(c>cc)c=cc;}
  
  if(p.z>.13f){if(c<d){d=c;*m=cm;}e=p.y;if(e<d){d=e;*m=M_PISO;}e=2.45f-p.y;if(e<d){d=e;*m=M_TETO;}
   e=mx(fabsf(p.z-.135f)-.015f,-mx(fabsf(p.x)-.62f,p.y-2.08f));if(e<d){d=e;*m=M_PAR;}
   if(q.espelho<.5f){e=CORR-p.z;if(e<d){d=e;*m=M_PAR;}}
   float lzz=p.z-1.8f-roundf(cl((p.z-1.8f)/3.f,0,3))*3.f;e=box(v(p.x,p.y-2.43f,lzz),v(.24f,.03f,.24f));if(e<d){d=e;*m=M_LAMP;}
   e=box(sub(p,v(-.965f,1.62f,.98f)),v(.012f,.17f,.17f));if(e<d){d=e;*m=M_PLACA;}
   if(q.fvis>.5f){e=bicho(ry(sub(p,v(.05f,0,q.fz)),q.fgira),q.fpose,q.t,&mm);if(e<d){d=e;*m=mm;}}
   if(q.bola>-5){e=len(sub(p,v(q.bola,.13f,3.1f+.25f*q.bola)))-.13f;if(e<d){d=e;*m=M_BOLA;}}
   if(q.espelho>.5f){ // no fim do corredor, a mesma cabine
    float Z=6.4f;V r=sub(p,v(0,0,Z));float f=mx(-r.z,-mx(fabsf(p.x)-.62f,p.y-2.08f));f=mx(f,r.z-.12f);if(f<d){d=f;*m=M_CAB;}
    if(r.z>-.1f){e=1.85f-r.z;if(e<d){d=e;*m=M_CAB;}e=box(sub(r,v(0,2.44f,.9f)),v(.42f,.03f,.3f));if(e<d){d=e;*m=M_CLUZ;}}
    e=box(sub(r,v(0,2.24f,-.01f)),v(.2f,.09f,.02f));if(e<d){d=e;*m=M_VISOR;}
    if(r.z>-1){e=pessoa(ry(sub(r,v(-q.cx,0,.75f)),-q.yaw*.8f),q.t,&mm);if(e<d){d=e;*m=mm;}
     if(q.espelho>1.5f){e=bicho(sub(r,v(.22f,-.02f,1.42f)),.75f,q.t,&mm);if(e<d){d=e;*m=mm;}}}
   }}}
 return d;}
static V normal(V p){float e=.0022f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.02f;for(int i=0;i<150;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0012f*(1+t)){*m=k;return t;}t+=s*.88f;if(t>mxd)break;}*m=0;return mxd;}
static float sombra(V p,V l){V d=sub(l,p);float L=len(d);d=mul(d,1/L);float r=1,t=.05f;for(int i=0;i<44&&t<L-.12f;i++){int k;float h=mapa(add(p,mul(d,t)),&k);if(k==M_LAMP||k==M_CLUZ){t+=.05f;continue;}if(h<.003f)return 0;r=mn(r,9*h/t);t+=cl(h,.03f,.4f);}return r;}
// textura do aviso (320x440) e dígitos
static unsigned char av[320*440];static float amostra(float u,float w){int x=cl(u*320,0,319),y=cl(w*440,0,439);return av[y*320+x]/255.f;}
static int SEG[10]={0x3f,0x06,0x5b,0x4f,0x66,0x6d,0x7d,0x27,0x7f,0x6f};
static float dig(float x,float y,int n,float g){ // x,y em -1..1 (y para cima)
 float r=0;int s=SEG[n];float w=g;
#define HS(Y,b) if(s&b)r=mx(r,(fabsf(y-(Y))<w&&fabsf(x)<.52f)?1:0)
#define VS(X,Y,b) if(s&b)r=mx(r,(fabsf(x-(X))<w&&fabsf(y-(Y))<.42f)?1:0)
 HS(.92f,1);VS(.52f,.46f,2);VS(.52f,-.46f,4);HS(-.92f,8);VS(-.52f,-.46f,16);VS(-.52f,.46f,32);HS(0,64);return r;}
static V cor(V p,V n,int m,V*emi,float*esp){*emi=v(0,0,0);*esp=0;float u,w;switch(m){
 case M_PISO:{int a=((int)floorf(p.x/.33f+100)+(int)floorf(p.z/.33f+100))&1;float s=.75f+.4f*fbm(p.x*3,p.z*3);*esp=.35f;return a?v(.34f*s,.30f*s,.25f*s):v(.10f*s,.07f*s,.06f*s);}
 case M_PAR:{float e=fabsf(p.x)>.9f?p.z:p.x;float s=.72f+.45f*fbm(e*1.3f+7,p.y*1.6f);float man=ss(.55f,.8f,fbm(e*.7f+3,p.y*.35f+9))*.45f;if(p.y<.95f){float r=fabsf(fmodf(e+50,.22f)-.11f)<.008f?.5f:1;s*=r;V c=v(.24f*s,.13f*s,.075f*s);return p.y>.90f?mul(c,1.5f):c;}
   float li=(fmodf(e+50,.16f)<.08f)?1:.86f;s*=li*(1-man);return v(.50f*s,.47f*s,.32f*s);}
 case M_TETO:{float s=.7f+.4f*fbm(p.x*2,p.z*2);return v(.42f*s,.41f*s,.36f*s);}
 case M_CAB:{float s=.8f+.3f*fbm(p.x*1.2f+p.z*1.2f,p.y*9);float r=(fabsf(fmodf(p.x+p.z+20,.51f)-.25f)<.006f)?.45f:1;*esp=.5f;if(p.y<.97f)s*=.75f;return v(.30f*s*r,.25f*s*r,.19f*s*r);}
 case M_CPISO:{float s=.7f+.5f*ns(p.x*40,p.z*40);return v(.20f*s,.05f*s,.05f*s);}
 case M_PORTA:{float s=.85f+.2f*fbm(p.x*30,p.y*.8f);*esp=.5f;return v(.27f*s,.275f*s,.29f*s);}
 case M_PCOR:{float s=.8f+.3f*fbm(p.z*2,p.y*7);float a=fabsf(p.y-1.45f)<.35f||fabsf(p.y-.55f)<.35f?1:.72f;*esp=.25f;return v(.22f*s*a,.115f*s*a,.07f*s*a);}
 case M_AVISO:{u=(p.x+.82f+.155f)/.31f;w=1-(p.y-1.5f+.215f)/.43f;float k=amostra(u,w);return v(.86f*k,.82f*k,.70f*k);}
 case M_VISOR:{ if(p.z>.3f&&p.y<2){*emi=v(.5f,.62f,.8f);return v(0,0,0);} float X=p.x/.2f,Y=(p.y-2.24f)/.09f;if(p.z>1)X=-X;float n2=q.num;int N=(int)(n2+.5f);float pis=N==7?(h3((int)(q.t*17),3,5)>.25f?1:.25f):1;float k=N<0?0:dig(X*2.2f,Y*1.35f,N%10,.15f);*emi=v(1.5f*k*pis,.05f*k*pis,.03f*k*pis);return v(.02f,.02f,.02f);}
 case M_LAMP:*emi=v(0,0,0);return v(.9f,.9f,.8f);
 case M_CLUZ:{float l=p.z>1?1:q.luzCab;*emi=v(2.0f*l,1.95f*l,1.65f*l);return v(.5f,.5f,.5f);}
 case M_PELE:{float s=.8f+.35f*fbm(p.x*9,p.y*9+p.z*9);if(q.espelho>.5f&&p.z>5&&p.z<7.5f&&p.y<1.8f&&fabsf(p.x+q.cx)<.2f)return v(.55f*s,.36f*s,.27f*s);{float ve=ss(.46f,.5f,fbm(p.x*14+3,p.y*11+p.z*9))*(1-ss(.5f,.54f,fbm(p.x*14+3,p.y*11+p.z*9)));float su=ss(.45f,.75f,fbm(p.x*5+11,p.y*4));*esp=.3f;s*=1-.45f*su;return v(.36f*s*(1-.42f*ve),.335f*s*(1-.42f*ve),.30f*s*(1-.36f*ve));}}
 case M_OCO:return v(.012f,.008f,.008f);
 case M_OLHO:*emi=v(1.3f,1.25f,1.05f);return v(.2f,.2f,.2f);
 case M_ROUPA:return v(.30f,.06f,.05f);case M_CALCA:return v(.05f,.07f,.13f);case M_CABELO:return v(.05f,.03f,.02f);
 case M_BOLA:{float a=ss(-.01f,.01f,sinf(p.y*30+p.x*4));*esp=.5f;return v(.62f,.05f+.4f*a,.04f+.3f*a);}
 case M_MACA:*esp=1;return v(.42f,.36f,.22f);
 case M_PLACA:{float X=(p.z-.98f)/.17f,Y=(p.y-1.62f)/.17f;float k=dig(X*1.5f,Y*1.45f,(int)q.placaN,.2f);float b=mx(fabsf(X),fabsf(Y))>.88f?1:0;return k>0||b>0?v(.82f,.72f,.42f):v(.05f,.05f,.06f);}
 case M_BOTAO:{float X=(p.x-.82f)/.09f,Y=(p.y-1.18f)/.34f;int i=(int)floorf((Y+1)*2.5f),j=X>0;float by=(Y+1)*2.5f-i-.5f,bx=fabsf(X)-.45f;float r=sqrtf(bx*bx*1.1f+by*by*2.2f);int n=i*2+j+1;if(r<.32f){if(n==(int)q.num)*emi=v(1.2f,.7f,.2f);return v(.6f,.58f,.5f);}*esp=.6f;return v(.22f,.22f,.23f);}
 }return v(.3f,.3f,.3f);}
static V luz(V p,V n,V vd,V al,float esp,int rapida){V r=v(0,0,0);
 #define ADD(L,C,I,S) {V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);if(nl>0&&(I)>.004f){float at=(I)/(1+D*D*1.1f);if(at>.002f){float sh=(S)&&!rapida?sombra(add(p,mul(n,.02f)),L):1;V h=nor(sub(l_,vd));float sp=esp>0?powf(mx(dot(n,h),0),26)*esp*.9f:0;float k=at*sh;r=add(r,v((al.x*nl+sp)*k*(C).x,(al.y*nl+sp)*k*(C).y,(al.z*nl+sp)*k*(C).z));}}}
 V branca=v(1,.93f,.74f);
 if(p.z<2.2f||q.porta>.05f){float I=(p.z<.05f?3.4f:3.0f*q.porta)*q.luzCab;ADD(v(0,2.3f,-.85f),v(1,.95f,.78f),I,p.z>.05f||1)}
 if(p.z>-1.8f&&q.porta>.01f){for(int i=0;i<4;i++){float z=1.8f+i*3;if(fabsf(p.z-z)>5.2f)continue;float on=q.luzCor;if(q.apaga>0&&i>=4-(int)q.apaga)on=0;on*=(h3((int)(q.t*14),i,9)<q.tom?.12f:1);if(q.espelho>.5f&&z>6)on=0;if(on<.01f)continue;ADD(v(0,2.32f,z),branca,3.6f*on,fabsf(p.z-z)<3.4f)}}
 if(q.espelho>.5f&&p.z>2){float l=1;ADD(v(0,2.3f,7.2f),v(1,.95f,.78f),3.2f*l,1)}
 if(q.face>0){ADD(v(.15f,1.5f,q.cz-.1f),v(.85f,.95f,1),1.6f*q.face,0)}
 return r;}
static V cena(V o,V d,int refl,unsigned sx,unsigned sy);
static V cena(V o,V d,int refl,unsigned sx,unsigned sy){int m;float t=marcha(o,d,16.5f,&m);if(!m)return v(0,0,0);V p=add(o,mul(d,t));V n=normal(p);if(m==M_PELE){float b=.35f;V g=v(fbm(p.y*34,p.z*34)-.5f,fbm(p.x*34,p.z*34+5)-.5f,fbm(p.x*34,p.y*34+9)-.5f);n=nor(add(n,mul(g,b)));}V e;float es;V a=cor(p,n,m,&e,&es);
 if(m==M_LAMP){int i=(int)(cl(roundf((p.z-1.8f)/3),0,3));float on=q.luzCor;if(q.apaga>0&&i>=4-(int)q.apaga)on=0;on*=(h3((int)(q.t*14),i,9)<q.tom?.12f:1);if(q.espelho>.5f&&p.z>6)on=0;e=v(2.2f*on,2.05f*on,1.6f*on);}
 int k;float ao=cl(mapa(add(p,mul(n,.14f)),&k)/.14f,0,1);ao=.35f+.65f*ao;
 V c=luz(p,n,d,a,es,refl);float amb=.012f+.03f*(p.z<.05f?q.luzCab:q.luzCor*(1-.24f*q.apaga));c=add(c,mul(a,amb));c=add(mul(c,ao),e);
 if(!refl&&(m==M_PORTA&&p.z<.0f&&n.z<-.5f)){ // aço da porta: reflexo fosco, você e quem estiver atrás
  V s=v(0,0,0);for(int i=0;i<3;i++){float j1=h3(sx,sy,(int)(q.t*24)*3+i)-.5f,j2=h3(sy,sx,(int)(q.t*24)*3+i+77)-.5f;V r=sub(d,mul(n,2*dot(d,n)));r=nor(add(r,v(j1*.075f,j2*.12f,0)));V o2=add(p,mul(n,.03f));int mm;V corpo=v(q.cx,0,q.cz);REFLEXO=1;
    float bt=1e9;V cc=cena(o2,r,1,sx,sy);{float tt=.05f;for(int g=0;g<40;g++){V pp=sub(add(o2,mul(r,tt)),corpo);float D=pessoa(pp,q.t,&mm);if(D<.004f){bt=tt;break;}tt+=D;if(tt>3)break;}}
    if(bt<1e8){V pp=add(o2,mul(r,bt));V al=mm==M_PELE?v(.5f,.33f,.25f):mm==M_ROUPA?v(.34f,.07f,.06f):mm==M_VISOR?v(.4f,.4f,.45f):v(.06f,.06f,.09f);float l=q.luzCab*(.25f+.75f*ss(.3f,1.9f,pp.y));cc=mul(al,l*1.1f);}s=add(s,mul(cc,.333f));REFLEXO=0;}
  c=add(mul(c,.42f),mul(s,.5f));}
 else if(!refl&&m==M_PISO){V r=sub(d,mul(n,2*dot(d,n)));r=nor(add(r,v((h3(sx,sy,7)-.5f)*.05f,0,(h3(sy,sx,8)-.5f)*.05f)));V s=cena(add(p,mul(n,.02f)),r,1,sx,sy);float fr=.06f+.5f*powf(1-mx(-dot(d,n),0),4);c=add(c,mul(s,fr));}
 float f=expf(-mx(t-1.5f,0)*(.055f+.03f*(1-q.luzCor)));return mul(c,f);}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){fread(av,1,sizeof av,f);fclose(f);}unsigned char*b=malloc(W*H*3);float x[24];
 for(;;){for(int i=0;i<24;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);U=mul(U,-1);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V R2=add(mul(R,cr),mul(U,sr)),U2=sub(mul(U,cr),mul(R,sr));V o=v(q.cx,q.cy,q.cz);float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,6)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(R2,u),mul(U2,w))));V s=cena(o,d,0,i,j);
   float vg=1-.55f*powf((u*u+w*w)/(k*k*1.3f),1.2f);float g=(h3(i,j,(int)(q.t*24))-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
