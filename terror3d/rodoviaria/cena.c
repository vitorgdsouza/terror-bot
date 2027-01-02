// A RODOVIÁRIA DE MADRUGADA (isca): animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: plataforma de rodoviária às 3h: piso de granito, meio-fio com faixa amarela, cobertura de concreto com lâmpadas
// tubulares frias, pilares, banco de metal, relógio pendurado, a parede com o guichê fechado (vidro + porta de enrolar).
// O ônibus (sem nome de empresa): carroceria branca com faixa cinza, vidros escuros, aceso por dentro, poltronas azuis.
// No último banco, junto da janela, alguém de capuz mostarda com a mochila vermelha no colo: você.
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
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float k=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,k)))-r;}
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
// parâmetros do quadro (a ordem é a mesma de K em filme.py)
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,bz,bon,farol,porta,pz,cab,cel,neon,rel,eu,freio,grao;}P;
#define NP 20
static P q;
enum{M_PISO=1,M_FAIXA,M_MEIO,M_ASF,M_TETO,M_PILAR,M_TUBO,M_PAREDE,M_AZUL,M_ENROLA,M_VIDRO,M_PAPEL,M_BALCAO,M_PLACA,M_BANCO,M_MOCHILA,M_RELOGIO,M_FUNDO,
 M_LATA,M_JAN,M_FAROL,M_LETREIRO,M_PNEU,M_ASSENTO,M_PISOB,M_LUZB,M_PORTA,M_DEGRAU,M_JAQUETA,M_CAPUZ,M_CALCA,M_CEL,M_TELA,M_LANTERNA,M_BOLSO,M_CORDAO};
#define TW 320
#define TH 520
static unsigned char tx[TW*TH];static float amostra(float u,float w,int y0,int hh){int x=cl(u*TW,0,TW-1),y=y0+(int)cl(w*hh,0,hh-1);return tx[y*TW+x]/255.f;}
// ---- lugar ----
#define GX -5.5f      // parede do guichê
#define GZ -2.2f      // centro do guichê
#define XB 1.6f       // eixo do ônibus (o lado da porta fica em x=.35)
static __thread int REFL=0;    // 1 nos raios refletidos no vidro do guichê: só neles aparece você (em pé, onde está a câmera)
static V O,EUF;       // a câmera e para onde ela olha (no chão)
// ---- a mochila (local: frente +z = lado do bolso, y para cima, origem no fundo)
static __thread int BOLSO;
static float mochila(V l){float d=rbox(sub(l,v(0,.2f,0)),v(.165f,.2f,.075f),.035f);
 d=mn(d,rbox(sub(l,v(0,.38f,-.01f)),v(.15f,.045f,.065f),.045f));            // a tampa, mais estreita
 float bo=rbox(sub(l,v(0,.12f,.085f)),v(.12f,.085f,.03f),.02f);BOLSO=bo<d;d=mn(d,bo);   // o bolso da frente
 d=mn(d,cap(l,v(-.05f,.44f,-.01f),v(.05f,.44f,-.01f),.012f));
 for(int k=-1;k<=1;k+=2)d=mn(d,cap(l,v(k*.09f,.36f,-.085f),v(k*.1f,.05f,-.09f),.016f));return d;}
// ---- pessoa: capuz mostarda, calça escura, mochila vermelha. Sentada (no ônibus) ou em pé (o seu reflexo).
// coordenadas locais: frente +z, direita +x, y para cima; origem no assento (sentada) ou no chão (em pé)
static float pessoa(V l,int sentada,float giro,int*m){float d,e;
 float hy=sentada?0:.92f; // o quadril
 V s1=v(-.19f,hy+.52f,.0f),s2=v(.19f,hy+.52f,.0f);
 // tronco de jaqueta (estufado), ombros
 d=cap(l,v(0,hy+.10f,-.02f),v(0,hy+.46f,-.01f),.165f);d=smin(d,cap(l,s1,s2,.085f),.08f);*m=M_JAQUETA;
 // braços: sentada, os antebraços vêm para o colo segurando o celular; em pé, caídos
 V c1,c2,h1,h2;if(sentada){c1=v(-.22f,hy+.26f,.13f);c2=v(.22f,hy+.26f,.13f);h1=v(-.07f,hy+.30f,.30f);h2=v(.07f,hy+.30f,.30f);}
 else{c1=v(-.25f,hy+.22f,.02f);c2=v(.25f,hy+.22f,.02f);h1=v(-.26f,hy-.05f,.06f);h2=v(.26f,hy-.05f,.06f);}
 e=mn(mn(cap(l,s1,c1,.062f),cap(l,s2,c2,.062f)),mn(cap(l,c1,h1,.055f),cap(l,c2,h2,.055f)));d=smin(d,e,.03f);
 // pernas
 if(sentada){e=mn(cap(l,v(-.1f,.04f,.02f),v(-.11f,.06f,.44f),.082f),cap(l,v(.1f,.04f,.02f),v(.11f,.06f,.44f),.082f));e=mn(e,mn(cap(l,v(-.11f,.06f,.44f),v(-.12f,-.40f,.50f),.066f),cap(l,v(.11f,.06f,.44f),v(.12f,-.40f,.50f),.066f)));}
 else{e=mn(cap(l,v(-.1f,.92f,0),v(-.1f,.06f,.0f),.08f),cap(l,v(.1f,.92f,0),v(.1f,.06f,0),.08f));}
 if(e<d){d=e;*m=M_CALCA;}
 // a mochila: no colo (sentada) ou nas costas, com as alças por cima dos ombros (em pé)
 if(sentada){V b=sub(l,v(0,hy+.04f,.27f));e=mochila(v(b.x,b.y,b.z));if(BOLSO&&e<d){d=e;*m=M_BOLSO;e=1e9;}}
 else e=1e9;
 if(e<d){d=e;*m=M_MOCHILA;}
 // o celular, nas mãos
 if(sentada){V c=sub(l,v(0,hy+.33f,.33f));float a=.9f;V k=v(c.x,c.y*cosf(a)-c.z*sinf(a),c.y*sinf(a)+c.z*cosf(a));e=rbox(k,v(.036f,.072f,.005f),.004f);if(e<d){d=e;*m=k.z<-.003f?M_TELA:M_CEL;}}
 // cabeça dentro do capuz; gira em torno do pescoço (giro: 0 olhando para a frente, 1 virada para a direita dela)
 {V hc=v(0,hy+.76f,.02f);V h=sub(l,hc);float a=giro*1.45f+(sentada?0:0);float ca=cosf(a),sa=sinf(a);
  float baixa=sentada?.5f*(1-mn(giro,1)):0; // olhando o celular: cabeça baixa
  V k=v(h.x*ca-h.z*sa,h.y,h.x*sa+h.z*ca);float cb=cosf(baixa),sb=sinf(baixa);k=v(k.x,k.y*cb+k.z*sb,-k.y*sb+k.z*cb);
  float cz=len(v(k.x*(1+.25f*ss(0,.12f,k.y)),(k.y+.01f)/1.15f,(k.z+.02f)/(k.z<-.02f?1.18f:1.02f)));float casca=mx(cz-.142f,-(cz-.118f));
  float boca=mx(len(v(k.x*1.15f,k.y*.85f,0))-.078f,-(k.z-.0f));e=mx(casca,-boca);   // o capuz, com a boca aberta na frente
  e=smin(e,cap(l,v(0,hy+.62f,-.04f),v(0,hy+.5f,-.02f),.12f),.05f);
  if(e<d){d=e;*m=M_JAQUETA;}
  float ca_=len(v(k.x/.085f,k.y/.105f,(k.z+.015f)/.095f))-1;ca_*=.085f;if(ca_<d){d=ca_;*m=M_CAPUZ;}   // dentro do capuz: escuro, sem rosto
  e=cap(l,v(0,hy+.55f,0),v(0,hy+.68f,.01f),.06f);if(e<d){d=e;*m=M_JAQUETA;}
  {float ci=ca,si=-sa;for(int k=-1;k<=1;k+=2){V a0=v(k*.045f,hy+.68f,.125f),a1=v(k*.05f+.01f*k,hy+.47f,.15f);   // os cordões, acompanhando o giro do capuz
    V b0=v(a0.x*ci-a0.z*si,a0.y,a0.x*si+a0.z*ci),b1=v(a1.x*ci-a1.z*si,a1.y,a1.x*si+a1.z*ci);b0=add(b0,v(0,0,.02f));b1=add(b1,v(0,0,.02f));
    V bm=add(mul(add(b0,b1),.5f),v(0,0,.012f));e=mn(cap(l,b0,bm,.0042f),cap(l,bm,b1,.0042f));e=mn(e,cap(l,b1,add(b1,v(0,-.025f,0)),.0065f));if(e<d){d=e;*m=M_CORDAO;}}}}
 return d;}
// ---- o ônibus (coordenadas locais: centro em x=XB, z=bz; frente em -z; o lado da porta em x=-1.25)
#define BL 6.0f
#define BW 1.25f
static int fileira(float z){return (int)cl(roundf((z+4.2f)/.85f),0,11);}
static float assento(V l,float xc,float zc){float d=rbox(sub(l,v(xc,1.3f,zc)),v(.2f,.065f,.22f),.05f);
 V b=sub(l,v(xc,1.76f,zc+.25f));float a=-.12f;b=v(b.x,b.y*cosf(a)-b.z*sinf(a),b.y*sinf(a)+b.z*cosf(a));d=mn(d,rbox(b,v(.205f,.43f,.055f),.05f));
 d=mn(d,rbox(sub(l,v(xc,.99f,zc-.02f)),v(.05f,.14f,.05f),.02f));return d;}
static float onibus(V p,int*m){V l=v(p.x-XB,p.y,p.z-q.bz);float d=1e9,e;
 if(box(sub(l,v(0,1.7f,0)),v(1.45f,1.8f,6.3f))>.3f){*m=M_LATA;return box(sub(l,v(0,1.7f,0)),v(1.45f,1.8f,6.3f));}
 // carroceria oca
 float out=rbox(sub(l,v(0,1.78f,0)),v(BW,1.53f,BL),.2f);float in=box(sub(l,v(0,2.0f,0)),v(BW-.08f,1.15f,BL-.08f));float s=mx(out,-in);
 // janelas dos lados (de z=-4.6 a 5.6), o para-brisa e o vidro de trás
 float jb=mx(mx(fabsf(l.y-1.95f)-.6f,fabsf(l.z-.5f)-5.1f),BW-.2f-fabsf(l.x));s=mx(s,-jb);
 float pb=mx(mx(fabsf(l.y-2.05f)-.85f,fabsf(l.x)-1.08f),-(l.z+BL-.3f));s=mx(s,-pb);
 float vt=mx(mx(fabsf(l.y-2.55f)-.35f,fabsf(l.x)-1.0f),l.z-BL+.3f);s=mx(s,-vt);
 float po=mx(mx(fabsf(l.z+5.05f)-.45f,fabsf(l.y-1.6f)-1.3f),l.x+BW-.3f);s=mx(s,-po); // o vão da porta
 d=s;*m=M_LATA;
 // colunas entre as janelas (uma por fileira)
 {float zz=l.z+4.2f;float f=zz-floorf(zz/.85f)*.85f-.425f;e=mx(box(v(fabsf(l.x)-(BW-.05f),l.y-1.95f,f),v(.06f,.6f,.045f)),fabsf(l.z-.5f)-5.15f);if(e<d){d=e;*m=M_LATA;}}
 // vidros
 e=mx(fabsf(fabsf(l.x)-(BW-.04f))-.006f,mx(fabsf(l.y-1.95f)-.6f,fabsf(l.z-.5f)-5.1f));if(e<d){d=e;*m=M_JAN;}
 e=mx(fabsf(l.z+BL-.05f+.1f*(l.y-2.05f))-.006f,mx(fabsf(l.y-2.05f)-.85f,fabsf(l.x)-1.1f));if(e<d){d=e;*m=M_JAN;}
 e=mx(fabsf(l.z-BL+.05f)-.006f,mx(fabsf(l.y-2.55f)-.35f,fabsf(l.x)-1.02f));if(e<d){d=e;*m=M_JAN;}
 // a porta: folha que sai um pouco para fora e corre para trás
 {float a=q.porta;V c=sub(l,v(-BW-.02f-.06f*ss(0,.25f,a),1.6f,-5.05f+.92f*ss(.15f,1,a)));e=rbox(c,v(.03f,1.28f,.44f),.02f);if(e<d){d=e;*m=(fabsf(c.z)<.36f&&c.y>-.2f&&c.y<1.1f)?M_JAN:M_PORTA;}}
 // degraus da porta
 e=mn(box(sub(l,v(-1.0f,.42f,-5.05f)),v(.2f,.04f,.42f)),box(sub(l,v(-.8f,.64f,-5.05f)),v(.2f,.04f,.42f)));if(e<d){d=e;*m=M_DEGRAU;}
 // rodas
 {float zr=l.z<0?-3.9f:3.6f;V c=sub(l,v(0,.15f,zr));float r=len(v(c.y,c.z,0));e=mx(r-.5f,fabsf(c.x)-1.32f);e=mx(e,-(fabsf(c.x)-.9f));if(e<d){d=e;*m=M_PNEU;}}
 // faróis, lanternas e o letreiro
 for(int k=-1;k<=1;k+=2){e=rbox(sub(l,v(k*.88f,.62f,-BL-.18f)),v(.2f,.07f,.04f),.03f);if(e<d){d=e;*m=M_FAROL;}
  e=rbox(sub(l,v(k*1.05f,.75f,BL+.18f)),v(.1f,.2f,.04f),.03f);if(e<d){d=e;*m=M_LANTERNA;}}
 e=box(sub(l,v(0,3.08f,-BL-.12f)),v(.8f,.11f,.06f));if(e<d){d=e;*m=M_LETREIRO;}
 // por dentro: piso, luzes do teto e as poltronas
 e=mx(fabsf(l.y-.85f)-.02f,box(l,v(BW-.05f,5,BL-.1f)));e=mx(e,-mx(fabsf(l.z+5.05f)-.45f,l.x+.95f));if(e<d){d=e;*m=M_PISOB;}
 e=box(sub(l,v(0,3.11f,.3f)),v(.08f,.025f,5.4f));{V c=v(fabsf(l.x)-.62f,l.y-3.05f,l.z-.3f);e=mn(e,box(c,v(.05f,.02f,5.3f)));}if(e<d){d=e;*m=M_LUZB;}
 {int k=fileira(l.z);for(int j=k-1;j<=k+1;j++){if(j<0||j>11)continue;float zc=-4.2f+j*.85f;for(int s_=0;s_<4;s_++){float xc=(s_<2?-1:1)*(s_%2?.35f:.8f);if(j==0&&xc<0)continue;e=assento(l,xc,zc);if(e<d){d=e;*m=M_ASSENTO;}}}}
 {e=assento(l,.72f,-5.25f);if(e<d){d=e;*m=M_ASSENTO;}
  V W=v(.72f,1.75f,-5.72f),nn=nor(v(0,.5f,-.87f));V c=sub(l,W);float h=dot(c,nn);float r=len(sub(c,mul(nn,h)));e=sqrtf((r-.22f)*(r-.22f)+h*h)-.02f;e=mn(e,cap(l,W,v(.72f,1.35f,-5.95f),.03f));if(e<d){d=e;*m=M_PNEU;}}
 if(q.pz>0){V c=sub(l,v(-.8f,1.37f,-4.2f+11*.85f));V k=v(-c.x,c.y,-c.z);if(box(k,v(.5f,1.2f,.8f))<d){int mm;e=pessoa(k,1,q.cab,&mm);if(e<d){d=e;*m=mm;}}}
 return d;}
static float mapa(V p,int*m){float d,e;
 // pista (x>0) e plataforma (x<0)
 d=p.y+.35f;*m=M_ASF;
 e=box(sub(p,v(-3.5f,-.2f,0)),v(3.5f,.2f,60));if(e<d){d=e;*m=p.x>-.28f&&p.y>-.01f?M_FAIXA:(p.y<-.01f&&p.x>-.02f?M_MEIO:M_PISO);}
 // a outra plataforma, lá do outro lado (escura)
 e=box(sub(p,v(9.f,-.2f,0)),v(2.6f,.2f,60));e=mn(e,box(sub(p,v(12.f,2.f,0)),v(.2f,3.f,60)));if(e<d){d=e;*m=M_PAREDE;}
 // cobertura, vigas e a parede do fundo com o guichê
 e=box(sub(p,v(-1.3f,3.75f,0)),v(4.6f,.15f,60));{float zz=p.z-floorf(p.z/5.f)*5.f-2.5f;e=mn(e,box(v(p.x+1.3f,p.y-3.5f,zz),v(4.6f,.13f,.1f)));}if(e<d){d=e;*m=M_TETO;}
 e=box(sub(p,v(GX-.2f,1.8f,0)),v(.2f,1.9f,60));
 float jan=box(sub(p,v(GX,1.52f,GZ)),v(.3f,.5f,.75f));e=mx(e,-jan);if(e<d){d=e;*m=p.y<1.3f?M_AZUL:M_PAREDE;}
 if(fabsf(p.z-GZ)<1.2f&&p.x<GX+.5f){
  e=box(sub(p,v(GX-.28f,1.52f,GZ)),v(.04f,.5f,.75f));if(e<d){d=e;*m=M_ENROLA;}      // porta de enrolar, fechada
  e=box(sub(p,v(GX-.02f,1.52f,GZ)),v(.006f,.5f,.75f));if(e<d){d=e;*m=M_VIDRO;}     // o vidro
  e=box(sub(p,v(GX+.045f,1.57f,GZ)),v(.0015f,.15f,.11f));if(e<d){d=e;*m=M_PAPEL;}   // o papel colado no vidro (do lado de fora)
  e=box(sub(p,v(GX+.12f,1.0f,GZ)),v(.14f,.03f,.85f));if(e<d){d=e;*m=M_BALCAO;}
  e=box(sub(p,v(GX+.03f,2.25f,GZ)),v(.02f,.14f,.62f));if(e<d){d=e;*m=M_PLACA;}}
 // pilares
 {float zz=p.z-floorf((p.z-1.f)/8.f)*8.f-5.f;e=box(v(p.x+.9f,p.y-1.8f,zz),v(.17f,1.8f,.17f));if(e<d){d=e;*m=M_PILAR;}}
 // lâmpadas tubulares: duas linhas, uma a cada 4 m
 {float zz=p.z-floorf(p.z/4.f)*4.f-2.f;for(int k=0;k<2;k++){float xx=k?.6f:-2.6f;e=cap(v(p.x-xx,p.y-3.5f,zz),v(0,0,-.6f),v(0,0,.6f),.035f);if(e<d){d=e;*m=M_TUBO;}
   e=box(v(p.x-xx,p.y-3.56f,zz),v(.08f,.025f,.66f));if(e<d){d=e;*m=M_TETO;}}}
 // o banco de metal (de frente para a pista) e a sua mochila em cima dele
 {V c=sub(p,v(-2.9f,0,.6f));e=rbox(sub(c,v(0,.46f,0)),v(.22f,.025f,1.5f),.01f);e=mn(e,rbox(sub(c,v(-.24f,.75f,0)),v(.02f,.2f,1.5f),.01f));
  for(int k=-1;k<=1;k+=2){e=mn(e,box(sub(c,v(0,.22f,k*1.3f)),v(.2f,.22f,.025f)));}if(e<d){d=e;*m=M_BANCO;}
  if(!REFL&&q.eu<1.5f){{V b=sub(c,v(-.02f,.485f,.78f));e=mochila(v(b.x,b.y,-b.z));}if(e<d){d=e;*m=BOLSO?M_BOLSO:M_MOCHILA;}}}
 // o relógio pendurado na cobertura (duas caras, para a pista e para o guichê)
 {V c=sub(p,v(-1.6f,2.85f,2.0f));float r=len(v(c.x,c.y,0));e=mx(r-.26f,fabsf(c.z)-.05f);if(e<d){d=e;*m=(fabsf(c.z)>.045f&&r<.235f)?M_FUNDO:M_RELOGIO;}
  e=mn(cap(c,v(-.12f,.25f,0),v(-.12f,.75f,0),.01f),cap(c,v(.12f,.25f,0),v(.12f,.75f,0),.01f));if(e<d){d=e;*m=M_RELOGIO;}}
 if(q.bon>0){int k;e=onibus(p,&k);if(e<d){d=e;*m=k;}}

 return d;}
static V normal(V p){float e=.0008f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int n,int*m){float t=.004f;for(int i=0;i<n;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0005f*(1+t*2)){*m=k;return t;}t+=s*.9f;if(t>mxd)break;}*m=0;return mxd;}
// ---- luz ----
static int dentroB(V p){V l=v(p.x-XB,p.y,p.z-q.bz);return q.bon>0&&box(sub(l,v(0,2.0f,0)),v(BW-.02f,1.18f,BL-.02f))<0;}
static float tubo(int k,float z){ // liga/desliga: a do guichê pisca, uma lá no fundo está queimada
 int iz=(int)floorf(z/4.f);if(k==0&&iz==-1)return q.neon;if(k==1&&(iz==3||iz==-2))return .0f;if(k==0&&iz==2)return .0f;return 1.f;}
static V luzes(V p,V n,V d,float es){V c=v(.006f,.007f,.011f);
 #define LUZ(L,C,I,POT) {V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);V h=nor(sub(l_,d));float sp=es>0?powf(mx(dot(n,h),0),POT)*es*2.5f:0;c=add(c,mul(C,(nl+sp)*(I)/(1+D*D)));}
 int db=dentroB(p);
 {float z0=floorf(p.z/4.f)*4.f+2.f;float kd=db?.05f:1.f;for(int k=0;k<2;k++)for(int j=-1;j<=1;j++){float z=z0+j*4;float on=tubo(k,z);if(on<=0)continue;V L=v(k?.6f:-2.6f,3.42f,z);LUZ(L,v(.78f,.95f,.9f),on*1.5f*kd,36)}}
 if(q.bon>0){V l=v(p.x-XB,p.y,p.z-q.bz);float I=db?.55f:.25f;float zz=cl(roundf((l.z-.3f)/1.8f)*1.8f+.3f,-4.2f,5.1f);
  for(int j=-1;j<=1;j++){float z=cl(zz+j*1.8f,-4.5f,5.4f);V L=v(XB,2.95f,q.bz+z);if(!db&&(p.x>XB-BW-.3f))continue;float qb=z>3.9f?.3f:1.f;LUZ(L,v(1.f,.86f,.62f),I*qb,20)}
  if(db){LUZ(v(XB-.8f+.0f,1.75f,q.bz+5.15f-.45f),v(.55f,.7f,1.f),q.cel*.09f,20)}   // o celular de quem está sentado ali
  if(q.farol>0&&!db){for(int k=-1;k<=1;k+=2){V L=v(XB+k*.88f,.62f,q.bz-BL-.3f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float cone=ss(.55f,.9f,l_.z);c=add(c,mul(v(1.f,.92f,.78f),mx(dot(n,l_),0)*cone*q.farol*14.f/(1+D*D)));}}}
 return c;}
static V cena(V o,V d,int refl);
static V base(V o,V d,float t,int m,V p,V n,int refl){
 V a=v(.3f,.3f,.3f),e=v(0,0,0);float es=0,brilho=0;
 switch(m){
  case M_PISO:{float gx=p.x/.6f,gz=p.z/.6f;float fx=gx-floorf(gx),fz=gz-floorf(gz);float j=mn(mn(fx,1-fx),mn(fz,1-fz));float s=.7f+.3f*fbm(p.x*2,p.z*2)+.15f*(ns(p.x*30,p.z*30)-.5f);
   a=mul(v(.36f,.35f,.34f),s*(j<.02f?.6f:1));es=.6f;brilho=.35f*ss(.2f,.7f,fbm(p.x*.6f+4,p.z*.5f));break;}
  case M_FAIXA:{float s=.75f+.25f*fbm(p.x*9,p.z*3);a=mul(v(.75f,.55f,.08f),s);es=.3f;break;}
  case M_MEIO:{float s=.7f+.3f*fbm(p.y*6,p.z*2);a=mul(v(.45f,.44f,.42f),s);break;}
  case M_ASF:{float s=.6f+.4f*fbm(p.x*3,p.z*3);a=v(.06f*s,.06f*s,.065f*s);es=.4f;brilho=.3f+.3f*ss(.4f,.7f,fbm(p.x*.6f,p.z*.5f));
   if(fabsf(p.x-3.2f)<.06f&&fmodf(fabsf(p.z)+100,3.f)<1.5f)a=v(.4f,.38f,.3f);break;}
  case M_TETO:{float s=.7f+.3f*fbm(p.x*2,p.z*2);a=mul(v(.32f,.32f,.31f),s);break;}
  case M_PILAR:{float s=.7f+.3f*fbm(p.y*3,p.z*3+p.x*3);a=mul(v(.42f,.42f,.4f),s);if(p.y<1.1f)a=mul(v(.5f,.2f,.12f),s);if(fabsf(p.y-1.1f)<.03f)a=v(.1f,.1f,.1f);break;}
  case M_TUBO:{float on=tubo(p.x>-1?1:0,p.z);e=mul(v(1.3f,1.6f,1.5f),on);a=v(.4f,.4f,.4f);break;}
  case M_PAREDE:{float s=.7f+.3f*fbm(p.z*1.5f,p.y*2);a=mul(v(.5f,.52f,.46f),s);if(p.x>5)a=mul(a,.5f);break;}
  case M_AZUL:{float gy=p.y/.15f,gz=p.z/.15f;float j=mn(mn(gy-floorf(gy),1-gy+floorf(gy)),mn(gz-floorf(gz),1-gz+floorf(gz)));a=j<.06f?v(.4f,.4f,.38f):v(.14f,.28f,.36f);es=.9f;break;}
  case M_ENROLA:{float r=fabsf(sinf(p.y*60));a=mul(v(.25f,.26f,.27f),.55f+.45f*r);es=.5f;n=nor(add(n,v(0,cosf(p.y*60)*.5f,0)));break;}
  case M_BALCAO:a=v(.35f,.34f,.32f);es=.4f;break;
  case M_PAPEL:{float u=(p.z-(GZ-.11f))/.22f,w=(1.72f-p.y)/.30f;float k=amostra(u,w,0,440);float wr=w*440;if(wr>338&&wr<395&&k<.5f)a=v(.72f,.05f,.04f);else a=v(.82f*k,.8f*k,.72f*k);es=.1f;break;}
  case M_PLACA:{float u=(p.z-(GZ-.62f))/1.24f,w=(2.39f-p.y)/.28f;float k=amostra(u,w,440,80);a=k>.5f?v(.85f,.86f,.85f):v(.05f,.12f,.32f);if(k>.5f)e=v(.12f,.12f,.12f);break;}
  case M_BANCO:{float s=.8f+.2f*fbm(p.z*20,p.y*20);float fu=fabsf(sinf(p.z*40))>.5f?1:.6f;a=mul(v(.32f,.34f,.36f),s*fu);es=1.2f;break;}
  case M_MOCHILA:{float s=.8f+.25f*fbm(p.x*40+p.z*40,p.y*40);a=mul(v(.55f,.06f,.05f),s);es=.3f;break;}
  case M_BOLSO:{float s=.8f+.25f*fbm(p.x*40+p.z*40,p.y*40);a=mul(v(.4f,.045f,.04f),s);es=.3f;float yb=dentroB(p)?p.y-1.41f:p.y-.485f;if(fabsf(yb-.14f)<.014f){a=v(.6f,.6f,.58f);es=1.6f;}break;}
  case M_RELOGIO:a=v(.08f,.08f,.08f);es=.8f;break;
  case M_FUNDO:{V c=sub(p,v(-1.6f,2.85f,2.0f));float cx=c.z<0?c.x:-c.x,cy=c.y;float r=sqrtf(cx*cx+cy*cy);float an=atan2f(cx,cy);a=v(.85f,.85f,.8f);
   float tk=fmodf(an+6.2832f*2+.2618f,.5236f)-.2618f;if(r>.19f&&r<.22f&&fabsf(tk*r)<.006f)a=v(.05f,.05f,.05f);
   float th[3]={q.rel/60.f*6.2832f,(3+q.rel/60.f)/12.f*6.2832f,(q.t*1.f)*6.2832f/60.f*60.f/8.f};float ln[3]={.19f,.12f,.2f},wd[3]={.007f,.011f,.003f};
   for(int k=0;k<3;k++){float dx=sinf(th[k]),dy=cosf(th[k]);float al=cx*dx+cy*dy,pe=fabsf(cx*dy-cy*dx);if(al>-.02f&&al<ln[k]&&pe<wd[k])a=k==2?v(.7f,.05f,.04f):v(.04f,.04f,.04f);}
   e=mul(a,.05f);es=.5f;break;}
  case M_LATA:{V l=v(p.x-XB,p.y,p.z-q.bz);float s=.85f+.15f*fbm(l.z*3,l.y*3);a=mul(v(.55f,.55f,.53f),s);if(l.y>.65f&&l.y<.95f)a=mul(v(.2f,.22f,.25f),s);if(l.y<.35f)a=v(.08f,.08f,.08f);if(dentroB(p))a=v(.075f,.07f,.065f);es=1.2f;break;}
  case M_PORTA:{a=v(.75f,.75f,.73f);es=1.f;break;}
  case M_FAROL:{a=v(.5f,.5f,.5f);if(n.z<-.5f)e=mul(v(5.f,4.6f,4.f),q.farol);break;}
  case M_LANTERNA:{a=v(.3f,.05f,.04f);e=mul(v(1.6f,.08f,.05f),.35f+q.freio);break;}
  case M_LETREIRO:{V l=v(p.x-XB,p.y,p.z-q.bz);float gx=l.x/.03f,gy=(l.y-3.08f)/.03f;float fx=gx-roundf(gx),fy=gy-roundf(gy);int ix=(int)roundf(gx),iy=(int)roundf(gy);
   int on=(iy==0)&&((ix+40)%6<3);a=v(.02f,.02f,.02f);if(on&&fx*fx+fy*fy<.12f)e=v(1.8f,.7f,.05f);break;}   // só tracinhos: sem destino
  case M_PNEU:a=v(.03f,.03f,.03f);break;
  case M_ASSENTO:{float s=.8f+.2f*fbm(p.x*30+p.y*20,p.z*30);a=mul(v(.1f,.16f,.32f),s);if(p.y>2.05f+(q.bz>0?0:0))a=mul(v(.6f,.6f,.58f),s);break;}
  case M_PISOB:a=v(.12f,.12f,.12f);break;
  case M_LUZB:e=v(1.5f,1.25f,.85f);a=v(.5f,.5f,.5f);break;
  case M_DEGRAU:a=v(.2f,.2f,.2f);es=.4f;break;
  case M_JAQUETA:{float s=.72f+.28f*fbm(p.x*25+p.z*25,p.y*25);float dob=fbm(p.x*9+p.z*7,p.y*14);n=nor(add(n,v((dob-.5f)*.55f,(fbm(p.y*11,p.x*9+p.z*9)-.5f)*.55f,(dob-.5f)*.4f)));   // dobras do tecido
   a=mul(v(.42f,.27f,.05f),s*(.75f+.25f*ss(.3f,.7f,dob)));es=.08f;break;}
  case M_CORDAO:a=v(.55f,.53f,.48f);es=.2f;break;
  case M_CAPUZ:a=v(.004f,.004f,.004f);break;
  case M_CALCA:a=v(.06f,.065f,.08f);break;
  case M_CEL:a=v(.02f,.02f,.02f);es=.6f;break;
  case M_TELA:a=v(0,0,0);e=mul(v(.5f,.65f,.9f),q.cel*.9f);break;
 }
 V c=luzes(p,n,d,es+brilho);float ao;{int k;ao=.35f+.65f*cl(mapa(add(p,mul(n,.08f)),&k)/.08f,0,1);}
 V col=add(mul(vm(c,a),ao),e);
 if(brilho>.05f&&!refl&&t<25.f){V r=sub(d,mul(n,2*dot(d,n)));float F=.04f+.96f*powf(1-cl(-dot(d,n),0,1),5);V rc=cena(add(p,mul(n,.01f)),r,1);col=add(mul(col,1-brilho*.3f),mul(rc,brilho*(.18f+.7f*F)));}
 return col;}
static V cena(V o,V d,int refl){V acc=v(0,0,0),thr=v(1,1,1);
 for(int b=0;b<6;b++){int m;float t=marcha(o,d,70.f,refl?80:220,&m);
  if(!m){acc=add(acc,vm(thr,v(.012f,.012f,.02f)));break;}
  V p=add(o,mul(d,t));V n=normal(p);
  if(m==M_JAN){float F=.06f+.9f*powf(1-fabsf(dot(d,n)),5);V lc=luzes(p,n,d,1.5f);acc=add(acc,vm(thr,mul(lc,.05f+F*.3f)));thr=mul(vm(thr,v(.5f,.55f,.55f)),1-F*.5f);o=add(p,mul(d,.015f));continue;}
  if(m==M_VIDRO){ // vidro do guichê: escuro por trás (a porta de enrolar), reflete a plataforma (e você)
   V nn=n;if(dot(nn,d)>0)nn=mul(nn,-1);V r=sub(d,mul(nn,2*dot(d,nn)));float F=.12f+.88f*powf(1-cl(-dot(d,nn),0,1),5);
   if(!refl){int sv=REFL;REFL=1;V rc=cena(add(p,mul(nn,.02f)),r,1);REFL=sv;acc=add(acc,vm(thr,mul(rc,F*1.3f+.22f)));}
   thr=mul(thr,.55f);o=add(p,mul(d,.02f));continue;}
  V col=base(o,d,t,m,p,n,refl);float fog=expf(-mx(t-6.f,0)*.04f);col=mul(col,fog);acc=add(acc,vm(thr,col));break;}
 return acc;}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);O=v(q.cx,q.cy,q.cz);EUF=nor(v(F.x,0,F.z));V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  // brilho dos faróis direto na lente
  V FL[2];for(int i=0;i<2;i++)FL[i]=v(XB+(i?.88f:-.88f),.62f,q.bz-BL-.3f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,0);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   if(q.farol>0&&q.bon>0)for(int z=0;z<2;z++){V l_=sub(FL[z],O);float D=len(l_);l_=mul(l_,1/D);float cz=ss(.3f,.9f,l_.z);float g=mx(dot(d,l_),0);s=add(s,mul(v(1.f,.9f,.75f),q.farol*cz*(powf(g,3000)*2.5f+powf(g,300)*.35f+powf(g,30)*.04f)*mn(1,60/(D*D))));}
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.5f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
