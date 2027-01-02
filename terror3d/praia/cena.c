// A CASA DE PRAIA ALUGADA: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: a sala de uma casa de praia alugada, 2h da manhã. Piso de tábua, parede caiada com barrado azul, sofá de frente
// para a porta de vidro da varanda (a cortina de linho recolhida no canto), mesinha de centro com o celular, abajur de pé,
// a porta do quarto na parede de trás e um quadro de mar. Lá fora: a varanda, o guarda-corpo, o mar escuro e a lua.
// O vidro é um plano analítico (z=GZ): de noite, com a sala acesa, ele devolve a sala (reflexo traçado) e deixa ver pouco de fora.
// O que só existe no reflexo (REFLEXO=1): a porta do quarto aberta (q.portaR) e a figura molhada (q.fvis, q.fpos).
// A figura: alta, magra, cabelo comprido molhado caído na frente do rosto (sem rosto), as mãos sempre escondidas atrás do sofá.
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
static inline float cap(V p,V a,V b,float r0,float r1){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-lerp(r0,r1,h);}
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
static inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
static inline V mul3(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline V ry(V p,float a){float c=cosf(a),s=sinf(a);return v(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov, cort,onda,portaR,porta,fvis,fpos,prog,cel,lamp,refl,eu,ex,ez,eyaw,grao;}P;
#define NP 23
static P q; static __thread int REFLEXO=0;
enum{M_PISO=1,M_PAR,M_TETO,M_SOFA,M_ALMO,M_MESA,M_CEL,M_TELA,M_ABAJ,M_CUPULA,M_PORTA,M_MACA,M_QUADRO,M_CAIXI,M_CORT,M_TRILHO,M_FORA,M_GUARDA,M_TAPETE,M_ROUPA,M_PELE,M_CALCA,M_CABELO,M_ELA,M_FIO,M_ESCURO,M_RODA};
#define GZ 3.4f     // o vidro da varanda
#define GX 1.9f     // meia largura do vão
#define GY 2.25f    // altura do vão
#define XR 2.6f     // paredes laterais
#define ZB -3.0f    // parede de trás (a porta do quarto)
#define YT 2.6f
static unsigned char tx[320*620];static float amostra(float u,float w,int y0,int hh){int x=cl(u*320,0,319),y=y0+cl(w*hh,0,hh-1);return tx[y*320+x]/255.f;}
// ---------- você (só aparece no reflexo) ----------
static float sentado(V p,int*m){ // origem no chão, embaixo do quadril, olhando para +z
 if(len(sub(p,v(0,.8f,.2f)))>1.1f){*m=M_ROUPA;return len(sub(p,v(0,.8f,.2f)))-.95f;}
 float d=cap(p,v(0,.55f,-.05f),v(0,.98f,-.02f),.16f,.18f);*m=M_ROUPA;
 for(int s=-1;s<=1;s+=2){V om=v(s*.19f,1.0f,-.02f),co=v(s*.25f,.68f,.08f),ma=v(s*.1f,.62f,.34f);d=smin(d,cap(p,om,co,.062f,.05f),.04f);d=smin(d,cap(p,co,ma,.05f,.04f),.03f);}
 float l=1e9;for(int s=-1;s<=1;s+=2){l=mn(l,cap(p,v(s*.1f,.52f,0),v(s*.11f,.52f,.45f),.085f,.07f));l=mn(l,cap(p,v(s*.11f,.52f,.45f),v(s*.12f,.06f,.52f),.065f,.05f));}if(l<d){d=l;*m=M_CALCA;}
 float c=len(mul3(sub(p,v(0,1.22f,.0f)),v(1.08f,.92f,1.02f)))*.92f-.105f;c=smin(c,cap(p,v(0,1.0f,-.01f),v(0,1.15f,0),.05f,.048f),.03f);
 c=smin(c,cap(p,v(0,1.235f,.1f),v(0,1.195f,.118f),.012f,.016f),.012f);                       // nariz
 c=smin(c,len(sub(p,v(0,1.165f,.07f)))-.055f,.03f);                                          // queixo
 for(int s=-1;s<=1;s+=2){c=smin(c,len(mul3(sub(p,v(s*.112f,1.225f,-.005f)),v(2.2f,1,1.5f)))/2.2f-.012f,.01f);   // orelhas
  c=smax(c,-(len(sub(p,v(s*.038f,1.248f,.112f)))-.02f),.01f);}                              // olhos fundos (sombra)
 if(c<d){d=c;*m=M_PELE;}
 float hl=1.275f-2.2f*p.x*p.x+.006f*sinf(p.x*95)-1.3f*mx(0,-p.z)-.6f*mx(0,fabsf(p.x)-.07f)*ss(-.02f,.06f,p.z);
 float k=mx(len(sub(p,v(0,1.24f,-.012f)))-.122f,-(p.y-hl));if(k<d){d=k;*m=M_CABELO;}
 return d;}
static float empe(V p,int*m){ // em pé, olhando para +z
 if(len(sub(p,v(0,.9f,0)))>1.5f){*m=M_ROUPA;return len(sub(p,v(0,.9f,0)))-1.2f;}
 float d=cap(p,v(0,.95f,0),v(0,1.36f,0),.17f,.19f);*m=M_ROUPA;
 for(int s=-1;s<=1;s+=2){V co=v(s*.24f,1.1f,.04f),ma=v(s*.2f,.86f,.12f);d=smin(d,cap(p,v(s*.19f,1.4f,0),co,.068f,.056f),.05f);d=smin(d,cap(p,co,ma,.054f,.044f),.03f);}
 float l=1e9;for(int s=-1;s<=1;s+=2)l=mn(l,cap(p,v(s*.09f,.9f,0),v(s*.11f,.06f,0),.085f,.06f));if(l<d){d=l;*m=M_CALCA;}
 float c=(len(sub(p,v(0,1.62f,0)))-.115f);c=smin(c,cap(p,v(0,1.4f,0),v(0,1.55f,0),.055f,.05f),.03f);if(c<d){d=c;*m=M_PELE;}
 float k=mx(len(sub(p,v(0,1.655f,-.022f)))-.13f,(p.z-.045f)-.02f);if(k<d){d=k;*m=M_CABELO;}
 return d;}
// ---------- ela (só no reflexo) ----------
// fpos 0: em pé atrás do sofá, reta; fpos 1: curvada por cima do encosto, a cabeça colada no seu ombro esquerdo.
static float ela(V p,int*m){
 float f=q.fpos; V base=v(lerp(-.55f,-.50f,f),0,lerp(-1.45f,-1.02f,f));V r=sub(p,base);
 if(len(sub(r,v(0,1.1f,.3f)))>1.6f){*m=M_ELA;return len(sub(r,v(0,1.1f,.3f)))-1.4f;}
 float br=.006f*sinf(q.t*1.3f);
 V qd=v(0,1.0f,0),pt=v(lerp(0,.05f,f),lerp(1.58f,1.40f,f)+br,lerp(0,.33f,f)),pe=v(lerp(0,.07f,f),lerp(1.74f,1.28f,f),lerp(.02f,.52f,f)),ca=v(lerp(.02f,.08f,f),lerp(1.88f,1.17f,f),lerp(.05f,.61f,f));
 // o vestido encharcado, pesado, grudado, até o chão
 float an=atan2f(r.x,r.z);float dob=.012f*sinf(an*9+r.y*2)+.006f*sinf(an*17-r.y*5);
 float d=cap(r,v(0,.03f,0),qd,.19f+dob,.13f+dob*.5f);
 d=smin(d,cap(r,qd,pt,.13f+dob*.6f,.12f),.07f);
 d=smin(d,cap(r,pt,pe,.038f,.034f),.04f);
 for(int s=-1;s<=1;s+=2){V om=add(pt,v(s*.15f,-.02f,0)),co=add(om,v(s*.04f,-.33f,lerp(.02f,-.05f,f))),ma=add(co,v(s*.01f,-.30f,lerp(.02f,-.08f,f)));
  d=smin(d,cap(r,om,co,.04f,.03f),.05f);d=smin(d,cap(r,co,ma,.03f,.02f),.02f);}  // braços caídos; as mãos ficam abaixo do encosto
 *m=M_ELA;
 // a cabeça, toda coberta pelo cabelo molhado (sem rosto), e o cabelo caindo reto até o peito
 V c=sub(r,ca);float cab=(len(v(c.x/.1f,c.y/.125f,c.z/.11f))-1)*.1f;
 float rho=sqrtf(c.x*c.x+c.z*c.z),ang=atan2f(c.x,c.z);float L=lerp(.5f,.36f,f)*(.82f+.3f*ns(ang*6+3,1.7f));
 float fio=.006f*sinf(ang*38+c.y*6)+.004f*sinf(ang*71);
 float cai=mx(fabsf(rho-.105f-fio-.02f*cl(-c.y/L,0,1))-.014f,mx(c.y,-c.y-L));   // a cortina de mechas em volta da cabeça
 cai=mx(cai,-(c.z+.06f)*.8f);    // por trás, o cabelo fica colado
 float h=smin(cab-.012f,cai,.04f);
 if(h<d){d=smin(d,h,.02f);*m=M_CABELO;}
 return d;}
// ---------- a sala ----------
static float cortina(V p){ // recolhida no canto direito (cort=0) ou fechada no vão (cort=1)
 float W=.55f+q.cort*(4.3f-.55f);float x0=2.42f-W;
 float u=(2.42f-p.x)/W;float A=lerp(.075f,.03f,q.cort)+.02f*q.onda*sinf(u*9-q.t*11);float ph=u*14*6.2832f;float zc=3.22f+A*sinf(ph)+q.onda*.05f*sinf(u*3.2f-q.t*6)*ss(0,1,p.y/2.4f);
 float kk=A*6.2832f*14/W;float e=(fabsf(p.z-zc)-.01f)*mn(.45f,.9f/sqrtf(1+kk*kk));float b=mx(mx(x0-p.x,p.x-2.42f),mx(p.y-2.38f,.04f-p.y));return mx(b,e);}
static float mapa(V p,int*m){float d,e;int mm;
 // paredes, piso e teto (a caixa da sala, com o vão do vidro e o vão da porta do quarto)
 d=mx(p.y,p.z-5.6f);*m=p.z>GZ+.1f?M_FORA:M_PISO;e=mx(YT-p.y,p.z-5.6f);if(e<d){d=e;*m=M_TETO;}
 e=mx(mn(XR-p.x,p.x+XR),p.z-5.6f);if(e<d){d=e;*m=M_PAR;}
 e=mx(mx(GZ-p.z,p.z-GZ-.16f),-mx(fabsf(p.x)-GX,mx(p.y-GY,-p.y)));if(e<d){d=e;*m=M_PAR;}                 // a parede do vidro, com o vão
 {float ho=mx(fabsf(p.x+1.3f)-.42f,mx(p.y-2.08f,-p.y));e=mx(mx(p.z-ZB,ZB-.12f-p.z),-ho);if(e<d){d=e;*m=M_PAR;}}   // a parede de trás, com o vão da porta
 if(p.z<ZB-.05f){e=mx(-box(sub(p,v(-1.3f,1.25f,ZB-1.5f)),v(1.3f,1.25f,1.45f)),p.z-(ZB-.06f));if(e<d){d=e;*m=M_ESCURO;}}   // o quarto, escuro
 // a porta do quarto (gira para dentro do quarto); no reflexo ela pode estar aberta
 {float ang=(REFLEXO?q.portaR:q.porta)*1.35f;V hp=sub(p,v(-1.72f,0,ZB-.02f));V r=ry(hp,-ang);e=box(sub(r,v(.41f,1.03f,-.02f)),v(.405f,1.03f,.022f));if(e<d){d=e;*m=M_PORTA;}
  e=len(sub(r,v(.74f,1.0f,.03f)))-.028f;if(e<d){d=e;*m=M_MACA;}}
 e=mx(mx(fabsf(p.x+1.3f)-.47f,p.y-2.13f),fabsf(p.z-ZB)-.03f);e=mx(e,-mx(fabsf(p.x+1.3f)-.42f,p.y-2.08f));if(e<d){d=e;*m=M_RODA;}   // batente
 // o quadro de mar na parede de trás
 e=box(sub(p,v(.9f,1.55f,ZB+.02f)),v(.42f,.3f,.02f));if(e<d){d=e;*m=M_QUADRO;}
 // rodapé
 e=mx(mn(mn(XR-p.x,p.x+XR),p.z-ZB)-.015f,p.y-.1f);if(e<d){d=e;*m=M_RODA;}
 // o sofá de frente para o vidro
 {float bb=box(sub(p,v(0,.6f,-.3f)),v(1.25f,.6f,.7f));if(bb>.05f){if(bb<d){d=bb;*m=M_SOFA;}}else{
  e=rbox(sub(p,v(0,.24f,-.28f)),v(1.08f,.22f,.5f),.05f);                // base
  e=mn(e,rbox(sub(p,v(0,.62f,-.66f)),v(1.08f,.36f,.13f),.08f));         // encosto
  for(int s=-1;s<=1;s+=2)e=mn(e,rbox(sub(p,v(s*1.0f,.5f,-.28f)),v(.12f,.22f,.52f),.06f)); // braços
  float as=1e9;for(int s=-1;s<=1;s+=2)as=mn(as,rbox(sub(p,v(s*.45f,.5f,-.22f)),v(.43f,.07f,.42f),.06f));if(as<e){e=smin(e,as,.02f);}
  if(e<d){d=e;*m=M_SOFA;}
  e=rbox(sub(ry(sub(p,v(.62f,.72f,-.5f)),.3f),v(0,0,0)),v(.2f,.18f,.06f),.05f);if(e<d){d=e;*m=M_ALMO;}}}
 // o tapete e a mesinha de centro com o celular
 e=box(sub(p,v(0,.004f,.75f)),v(1.2f,.004f,.8f));if(e<d){d=e;*m=M_TAPETE;}
 {float bb=box(sub(p,v(0,.3f,1.0f)),v(.7f,.3f,.5f));if(bb>.05f){if(bb<d){d=bb;*m=M_MESA;}}else{e=box(sub(p,v(0,.42f,1.0f)),v(.55f,.025f,.32f));for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2)e=mn(e,box(sub(p,v(i*.5f,.2f,1.0f+j*.27f)),v(.025f,.2f,.025f)));if(e<d){d=e;*m=M_MESA;}
  e=rbox(sub(p,v(.12f,.452f,.98f)),v(.047f,.006f,.08f),.004f);if(e<d){d=e;*m=M_CEL;}}}
 // o abajur de pé, à direita do sofá
 {float bb=box(sub(p,v(1.55f,.9f,-.75f)),v(.35f,.9f,.35f));if(bb>.05f){if(bb<d){d=bb;*m=M_ABAJ;}}else{e=cap(p,v(1.55f,.02f,-.75f),v(1.55f,1.35f,-.75f),.015f,.015f);e=mn(e,cap(p,v(1.55f,0,-.75f),v(1.55f,.02f,-.75f),.15f,.15f));if(e<d){d=e;*m=M_ABAJ;}
  V c=sub(p,v(1.55f,1.5f,-.75f));float rr=lerp(.2f,.13f,cl((c.y+.15f)/.3f,0,1));e=mx(fabsf(len(v(c.x,0,c.z))-rr)-.006f,fabsf(c.y)-.15f);if(e<d){d=e;*m=M_CUPULA;}}}
 // a cortina e o trilho
 e=cortina(p);if(e<d){d=e;*m=M_CORT;}
 e=cap(p,v(-2.2f,2.42f,3.22f),v(2.45f,2.42f,3.22f),.016f,.016f);if(e<d){d=e;*m=M_TRILHO;}
 {float xc=2.42f-(.55f+q.cort*3.75f)-.02f;e=cap(p,v(xc,2.4f,3.17f),v(xc+.01f*sinf(q.t*.7f),1.05f,3.17f),.005f,.005f);e=mn(e,cap(p,v(xc,1.08f,3.17f),v(xc,.98f,3.17f),.016f,.01f));if(e<d){d=e;*m=M_TRILHO;}}   // a cordinha da cortina
 // a caixilharia do vidro (duas folhas de correr)
 if(fabsf(p.z-GZ)>.1f){e=fabsf(p.z-GZ)-.06f;if(e<d){d=e;*m=M_CAIXI;}}else{e=box(sub(p,v(.78f,GY/2,GZ)),v(.028f,GY/2,.035f));for(int s=-1;s<=1;s+=2)e=mn(e,box(sub(p,v(s*GX,GY/2,GZ)),v(.03f,GY/2,.04f)));
  e=mn(e,box(sub(p,v(0,GY-.02f,GZ)),v(GX,.03f,.04f)));e=mn(e,box(sub(p,v(0,.03f,GZ)),v(GX,.03f,.045f)));if(e<d){d=e;*m=M_CAIXI;}}
 // lá fora: a varanda e o guarda-corpo
 if(p.z<GZ+.1f){e=GZ+.12f-p.z;if(e<d){d=e;*m=M_GUARDA;}}else{e=mx(p.y+.0f,mx(fabsf(p.x)-3.2f,p.z-5.6f));if(e<d){d=e;*m=M_FORA;}
  float g=box(sub(p,v(0,1.0f,5.45f)),v(3.2f,.035f,.04f));float xx=p.x-roundf(p.x/.9f)*.9f;g=mn(g,box(v(xx,p.y-.5f,p.z-5.45f),v(.035f,.5f,.035f)));if(g<d){d=g;*m=M_GUARDA;}}
 // você (só no reflexo)
 if(REFLEXO&&q.eu>.5f){if(q.eu<1.5f)e=sentado(ry(sub(p,v(q.ex,.0f,q.ez)),-q.eyaw),&mm);else e=empe(ry(sub(p,v(q.ex,0,q.ez)),-q.eyaw),&mm);if(e<d){d=e;*m=mm;}}
 if((REFLEXO||q.refl<0)&&q.fvis>.5f){e=ela(p,&mm);if(e<d){d=e;*m=mm;}}
 return d;}
static V normal(V p){float e=.0012f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.01f;for(int i=0;i<170;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0009f*(1+t)){*m=k;return t;}t+=s*.9f;if(t>mxd)break;}*m=0;return mxd;}
#define LAMP v(1.55f,1.48f,-.75f)
static float sombra(V p,V l){V d=sub(l,p);float L=len(d);d=mul(d,1/L);float r=1,t=.04f;for(int i=0;i<36&&t<L-.2f;i++){int k;float h=mapa(add(p,mul(d,t)),&k);if(k==M_CUPULA||k==M_ABAJ){t+=.04f;continue;}if(h<.002f)return 0;r=mn(r,10*h/t);t+=cl(h,.02f,.35f);}return cl(r,0,1);}
static V ceu(V d){float g=cl(d.y,0,1);V c=add(v(.006f,.01f,.022f),mul(v(.012f,.02f,.04f),1-g));V M=nor(v(.45f,.32f,1));float mo=dot(d,M);if(mo>.9994f)c=add(c,v(.9f,.9f,.82f));c=add(c,mul(v(.03f,.04f,.07f),powf(mx(mo,0),30)));
 if(d.y<-.002f){float X=d.x/-d.y,Z=d.z/-d.y;float on=ns(X*1.5f+q.t*.3f,Z*.6f-q.t*.2f);V r=nor(v(d.x+(on-.5f)*.06f,-d.y,d.z));float sp=powf(mx(dot(r,M),0),80);c=add(v(.004f,.007f,.012f),mul(v(.6f,.62f,.58f),sp*.8f));}
 return c;}
static V shade(V o,V d,float t,int m,int rap){V p=add(o,mul(d,t));V n=normal(p);V a=v(.3f,.3f,.3f);V e=v(0,0,0);float es=0;
 switch(m){
  case M_PISO:{float pl=floorf(p.x/.19f);float s=.7f+.35f*fbm(p.x*1.5f+pl*3,p.z*.35f+pl*7);float j=fabsf(fmodf(p.x+40,.19f)-.095f)>.09f?.5f:1;float k=fabsf(fmodf(p.z+40+h3((int)pl,2,2)*2,2.f)-1)<.004f?.55f:1;a=v(.36f*s*j*k,.25f*s*j*k,.16f*s*j*k);es=.25f;break;}
  case M_PAR:{float ee=fabsf(p.x)>XR-.05f?p.z:p.x;float s=.8f+.25f*fbm(ee*1.2f+7,p.y*1.4f);if(p.y<.95f){a=v(.22f*s,.33f*s,.40f*s);if(fabsf(p.y-.95f)<.02f)a=mul(a,.6f);}else a=v(.58f*s,.56f*s,.5f*s);break;}
  case M_TETO:{float s=.8f+.2f*fbm(p.x,p.z);float vg=fabsf(fmodf(p.z+40,1.2f)-.6f)<.05f?.7f:1;a=v(.4f*s*vg,.32f*s*vg,.24f*s*vg);break;}
  case M_SOFA:{float s=.85f+.2f*fbm(p.x*12,p.y*12+p.z*12);a=v(.30f*s,.28f*s,.22f*s);break;}
  case M_ALMO:{float lis=fabsf(fmodf(p.x*8+40,1.f)-.5f)<.25f?1:.6f;a=v(.5f*lis,.18f*lis,.1f*lis);break;}
  case M_MESA:{float s=.75f+.3f*fbm(p.x*8,p.z*2);a=v(.28f*s,.17f*s,.09f*s);es=.35f;break;}
  case M_CEL:{a=v(.02f,.02f,.025f);es=1.2f;if(n.y>.5f){float u=(p.x-.12f+.043f)/.086f,w=(p.z-.98f+.076f)/.152f;if(u>0&&u<1&&w>0&&w<1){float k=amostra(u,1-w,0,560);
     // a onda do áudio: as barras já tocadas ficam verdes
     float X=u*320,Y=(1-w)*560;if(k>.93f&&Y>300&&Y<360&&X>96&&X<282&&(X-96)/186<q.prog)e=mul(v(.25f,.95f,.55f),q.cel*1.4f);else e=mul(v(.9f,.92f,1),k*q.cel*1.1f);a=v(0,0,0);}}break;}
  case M_ABAJ:a=v(.05f,.04f,.03f);es=.8f;break;
  case M_CUPULA:{float s=.9f+.1f*ns(p.y*80,atan2f(p.z+.75f,p.x-1.55f)*20);a=v(.8f*s,.7f*s,.5f*s);e=mul(v(1,.62f,.28f),.55f*q.lamp*s);break;}
  case M_PORTA:{float s=.88f+.15f*fbm(p.x*3,p.y*9);float al=(fabsf(fmodf(p.y+40,.34f)-.17f)<.008f)?.7f:1;a=v(.70f*s*al,.68f*s*al,.62f*s*al);break;}
  case M_MACA:a=v(.5f,.42f,.25f);es=1.5f;break;
  case M_RODA:a=v(.52f,.5f,.44f);break;
  case M_QUADRO:{if(n.z>.5f){float u=(p.x-.9f+.42f)/.84f,w=(p.y-1.55f+.3f)/.6f;if(u<.04f||u>.96f||w<.05f||w>.95f){a=v(.25f,.16f,.08f);}else{float hz=.55f+.03f*sinf(u*9);if(w>hz){float cc=.6f+.4f*w;a=v(.55f*cc,.42f*cc,.38f*cc);if(len(v((u-.7f)*1.4f,w-.75f,0))<.06f)a=v(.9f,.8f,.55f);}else{float o=.6f+.4f*ns(u*30,w*60);a=v(.08f*o,.2f*o,.28f*o);if(w<.18f)a=v(.55f,.5f,.38f);}}}else a=v(.25f,.16f,.08f);break;}
  case M_CAIXI:a=v(.55f,.55f,.52f);es=.7f;break;
  case M_CORT:{float s=.85f+.15f*ns(p.x*60,p.y*3)+.06f*ns(p.x*4,p.y*.5f);a=v(.8f*s,.76f*s,.66f*s);break;}
  case M_TRILHO:a=v(.2f,.18f,.15f);es=.9f;break;
  case M_FORA:{float pl=fabsf(fmodf(p.x+40,.15f)-.075f)<.004f?.5f:1;float s=.6f+.4f*fbm(p.x*2,p.z*2);a=v(.2f*s*pl,.17f*s*pl,.13f*s*pl);break;}
  case M_GUARDA:a=v(.3f,.24f,.17f);break;
  case M_TAPETE:{float lis=fabsf(fmodf(p.z*5+40,1.f)-.5f)<.12f?.7f:1;float s=.8f+.25f*ns(p.x*90,p.z*90);a=v(.42f*s*lis,.38f*s*lis,.3f*s*lis);break;}
  case M_ROUPA:a=v(.12f,.18f,.26f);break;
  case M_CALCA:a=v(.2f,.16f,.11f);break;
  case M_PELE:{float s=.9f+.1f*ns(p.x*40,p.y*40);a=v(.40f*s,.30f*s,.25f*s);break;}
  case M_CABELO:{float s=.7f+.3f*ns(p.x*160,p.y*8);a=v(.02f*s,.018f*s,.017f*s);es=2.2f;break;}   // molhado: escuro e brilhante
  case M_ELA:{float s=.8f+.3f*fbm(p.x*14,p.y*10+p.z*14);a=v(.03f*s,.034f*s,.033f*s);es=1.8f;break;}  // pano encharcado, quase preto
  case M_ESCURO:a=v(.006f,.006f,.008f);break;
 }
 V c=v(0,0,0);
 // o abajur (a luz quente da sala)
 {V L=LAMP;V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);float lm=q.lamp;
  if(p.y>1.49f&&m!=M_CUPULA)lm*=.35f;   // a cúpula tapa para cima
  if(p.z>GZ+.05f)lm*=.12f;               // lá fora, só um resto da sala
  if(nl>0&&lm>.01f){float sh=rap?1:sombra(add(p,mul(n,.015f)),L);V h=nor(sub(l_,d));float sp=es>0?powf(mx(dot(n,h),0),40)*es:0;c=add(c,mul(v(1,.72f,.42f),(nl+sp)*sh*2.4f*lm/(1+D*D*.9f)));}
  c=add(c,mul(v(.5f,.38f,.26f),.05f*lm));}   // a luz rebatida
 // o luar que entra pelo vidro
 {V M=nor(v(.45f,.32f,1));float nl=mx(dot(n,mul(M,-1)),0);if(p.z<GZ&&m!=M_FORA)nl*=.25f;c=add(c,mul(v(.1f,.13f,.22f),nl*.5f+.04f));}
 // o celular aceso na mesinha
 if(q.cel>.01f){V S=v(.12f,.5f,.98f);V l_=sub(S,p);float D=len(l_);float at=q.cel*.02f/(.01f+D*D);c=add(c,mul(v(.6f,.75f,1),at*(mx(dot(n,mul(l_,1/D)),0)*.8f+.2f)));}
 int k;float ao=cl(mapa(add(p,mul(n,.1f)),&k)/.1f,0,1);c=mul(c,.4f+.6f*ao);
 return add(vm(c,a),e);}
static V trace(V o,V d,int rap){int m;float t=marcha(o,d,30,&m);if(!m)return ceu(d);V c=shade(o,d,t,m,rap);float f=expf(-mx(t-2,0)*.03f);return mul(c,f);}
static V cena(V o,V d){int m;float t=marcha(o,d,30,&m);
 // o vidro: reflexo (a sala de volta) + um pouco de fora
 if(d.z>0){float tg=(GZ-o.z)/d.z;if(tg>0&&tg<t){V p=add(o,mul(d,tg));if(fabsf(p.x)<GX-.03f&&p.y>.06f&&p.y<GY-.05f&&fabsf(p.x-.78f)>.028f){
   V fora=m?shade(o,d,t,m,1):ceu(d);fora=mul(fora,.12f);
   float ci=d.z;float F=.08f+.92f*powf(1-cl(ci,0,1),5);float R=cl(fabsf(q.refl)*(.6f+F),0,.95f);
   V r=v(d.x,d.y,-d.z);REFLEXO=1;V cr=trace(add(p,mul(r,.005f)),r,0);REFLEXO=0;
   float man=.85f+.15f*fbm(p.x*6,p.y*6);   // marcas de maresia no vidro
   return add(mul(cr,R*man),mul(fora,1-R*.6f));}}}
 if(!m)return ceu(d);
 return shade(o,d,t,m,0);}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
