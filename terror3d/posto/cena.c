// O POSTO DE ESTRADA: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: o caixa blindado de um posto de beira de estrada sem bandeira, de madrugada. Você fica dentro da cabine (balcão,
// monitor das câmeras, a lâmpada fluorescente); na frente, o vidro blindado com a gaveta passa-valores por baixo e as 3 tiras
// de fita crepe coladas por dentro. Lá fora, o balcão de fora, o pátio, a cobertura com 6 luminárias e as 4 bombas.
// Três olhares: modo 0 = os seus olhos; modo 1 = uma câmera em tela cheia (q.cam); modo 2 = o mosaico das 4 câmeras.
// A figura colada no vidro e você mesmo só existem para as câmeras (nos seus olhos não há ninguém).
// O vidro não é forma: é um plano (z = GZ) que o raio atravessa, com tinta verde, reflexo fraco, a fita e o bafo embaçando.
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
static inline V crs(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mx(float a,float b){return a>b?a:b;} static inline float mn(float a,float b){return a<b?a:b;}
static inline float lerp(float a,float b,float t){return a+(b-a)*t;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return lerp(lerp(h3(i,j,1),h3(i+1,j,1),a),lerp(h3(i,j+1,1),h3(i+1,j+1,1),a),b);}
static float fbm(float x,float y){return .55f*ns(x,y)+.28f*ns(x*2.1f,y*2.1f)+.17f*ns(x*4.3f,y*4.3f);}
static inline float box(V p,V b){V d=v(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);float o=len(v(mx(d.x,0),mx(d.y,0),mx(d.z,0)));return o+mn(mx(d.x,mx(d.y,d.z)),0);}
static inline float rbox(V p,V b,float r){return box(p,v(b.x-r,b.y-r,b.z-r))-r;}
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-r;}
static inline float cap2(V p,V a,V b,float r1,float r2){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-lerp(r1,r2,h);}
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
// parâmetros do quadro (a ordem é a mesma de K em filme.py)
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,modo,cam,lamp,patio,b4,litros,gav,nota,fig,neb1,r1,neb2,r2,semsinal,estat,grao,mon;}P;
#define NP 25
static P q;
enum{M_PISO=1,M_ASF,M_PAREDE,M_TETO,M_BALCAO,M_FORA,M_MOLD,M_GAVETA,M_NOTA,M_MONITOR,M_TELA,M_CAIXA,M_COPO,M_TUBO,M_COBERT,M_LUZ,M_BOMBA,M_ILHA,M_PILAR,M_MANG,M_CRIA,M_VOCE,M_MURO};
#define GZ .05f                 // o plano do vidro
#define WX 1.15f                // meia largura da janela
#define WY0 1.0f
#define WY1 2.2f
#define SX .19f                 // meia largura do vão da gaveta
#define SY 1.07f                // altura do vão
static unsigned char tx[320*400];
static float amostra(float u,float w){int x=cl(u*320,0,319),y=cl(w*400,0,399);return tx[y*320+x];}
static __thread int emCam;
static float zm=1;             // zoom das câmeras em tela cheia (o raio de câmera vê a figura e você)
static const V MC={-.8f,1.2f,-.32f},MF={.826f,0,-.564f},MR={.564f,0,.826f};   // o monitor: centro, frente, direita (de quem olha)
static const float LX[3]={-4,0,4},LZ[2]={5.5f,10};
static const float BX[4]={-4.5f,-1.5f,1.5f,4.5f};
#define BZ 7.f
// câmeras de segurança: posição e para onde olham
static const V CP[4]={{-5.6f,4.6f,2.6f},{6.7f,3.3f,4.3f},{3.2f,4.7f,13.2f},{1.75f,2.6f,1.55f}};
static const V CA[4]={{1.5f,.4f,8.5f},{4.75f,.85f,6.6f},{-.2f,1.0f,1.2f},{.02f,1.22f,.12f}};
static const float CFOV[4]={1.15f,.78f,.9f,1.05f};
static float gavz(){return lerp(.27f,-.22f,q.gav);}
static inline float onk(int k){return cl(q.patio*6-k,0,1);}   // a luminária k (apagam da 5 para a 0)
static float figura(V p){   // debruçada no balcão de fora, a testa e o rosto colados no vidro; comprida demais, braços soltos
 V c=v(.05f,1.2f,.35f);if(len(sub(p,c))>1.4f)return len(sub(p,c))-1.2f;
 float d=cap2(p,v(-.06f,0,.62f),v(-.02f,.93f,.55f),.045f,.07f);d=mn(d,cap2(p,v(.13f,0,.66f),v(.08f,.93f,.55f),.045f,.07f));
 float tr=cap2(p,v(.03f,.95f,.55f),v(.05f,1.36f,.27f),.13f,.15f);d=smin(d,tr,.06f);
 d=smin(d,cap(p,v(.05f,1.38f,.25f),v(.06f,1.47f,.19f),.05f),.04f);
 V h=sub(p,v(.07f,1.55f,.155f));d=smin(d,(len(v(h.x/.095f,h.y/.12f,h.z/.1f))-1)*.095f,.03f);
 d=smin(d,cap2(p,v(-.1f,1.37f,.3f),v(-.17f,.98f,.44f),.05f,.035f),.03f);d=mn(d,cap2(p,v(-.17f,.98f,.44f),v(-.2f,.62f,.46f),.035f,.028f));
 d=smin(d,cap2(p,v(.2f,1.37f,.3f),v(.26f,.98f,.44f),.05f,.035f),.03f);d=mn(d,cap2(p,v(.26f,.98f,.44f),v(.29f,.6f,.47f),.035f,.028f));
 return d;}
static float voce(V p){V c=v(.05f,1.1f,-.88f);if(len(sub(p,c))>1.f)return len(sub(p,c))-.8f;
 float d=cap2(p,v(.05f,.9f,-.92f),v(.05f,1.34f,-.88f),.16f,.19f);V h=sub(p,v(.05f,1.55f,-.86f));d=smin(d,(len(v(h.x/.09f,h.y/.115f,h.z/.1f))-1)*.09f,.05f);
 d=smin(d,cap(p,v(-.16f,1.3f,-.86f),v(-.2f,1.04f,-.6f),.045f),.04f);d=smin(d,cap(p,v(.26f,1.3f,-.86f),v(.3f,1.04f,-.6f),.045f),.04f);return d;}
static float mapa(V p,int*m){float d=1e9,e;*m=0;
 if(p.z<.11f){   // ---------- a cabine ----------
  e=p.y;if(e<d){d=e;*m=M_PISO;}
  e=2.5f-p.y;if(e<d){d=e;*m=M_TETO;}
  e=mn(1.3f-fabsf(p.x),p.z+1.4f);if(e<d){d=e;*m=M_PAREDE;}
  // a parede da frente, com o buraco da janela (e o vão da gaveta embaixo)
  {float par=box(sub(p,v(0,1.25f,.05f)),v(1.4f,1.3f,.05f));float win=box(sub(p,v(0,(WY0+WY1)/2,.05f)),v(WX,(WY1-WY0)/2,.2f));float vao=box(sub(p,v(0,(WY0+SY)/2-.01f,.05f)),v(SX,(SY-WY0)/2+.01f,.2f));
   e=mx(par,-mn(win,vao));if(e<d){d=e;*m=M_PAREDE;}
   float mo=mx(box(sub(p,v(0,(WY0+WY1)/2,.05f)),v(WX+.04f,(WY1-WY0)/2+.04f,.035f)),-win);if(mo<d){d=mo;*m=M_MOLD;}}
  // o balcão de dentro
  e=rbox(sub(p,v(0,.5f,-.3f)),v(1.3f,.5f,.3f),.01f);if(e<d){d=e;*m=M_BALCAO;}
  // o monitor das câmeras (tubo, caixa cinza), virado para você
  {V r=sub(p,MC);V l=v(dot(r,MR),r.y,dot(r,MF));e=rbox(sub(l,v(0,0,-.02f)),v(.23f,.18f,.16f),.025f);e=smin(e,rbox(sub(l,v(0,-.01f,-.2f)),v(.15f,.12f,.09f),.03f),.03f);
   e=mx(e,-(box(sub(l,v(0,0,.18f)),v(.185f,.14f,.05f))));if(e<d){d=e;*m=M_MONITOR;}
   float tl=box(sub(l,v(0,0,.128f)),v(.19f,.145f,.004f));if(tl<d){d=tl;*m=M_TELA;}}
  e=rbox(sub(p,v(.78f,1.08f,-.33f)),v(.2f,.08f,.15f),.02f);e=mn(e,rbox(sub(p,v(.78f,1.19f,-.42f)),v(.12f,.05f,.02f),.01f));if(e<d){d=e;*m=M_CAIXA;}
  e=mx(cap(p,v(.36f,1.0f,-.27f),v(.36f,1.1f,-.27f),.035f),-cap(p,v(.36f,1.02f,-.27f),v(.36f,1.2f,-.27f),.03f));if(e<d){d=e;*m=M_COPO;}
  e=cap(p,v(-.6f,2.42f,-.7f),v(.6f,2.42f,-.7f),.022f);if(e<d){d=e;*m=M_TUBO;}
  e=box(sub(p,v(0,2.47f,-.7f)),v(.66f,.03f,.06f));if(e<d){d=e;*m=M_MOLD;}
 }
 if(p.z>-.02f){  // ---------- lá fora ----------
  e=p.y;if(e<d){d=e;*m=M_ASF;}
  e=box(sub(p,v(0,1.25f,.08f)),v(1.6f,1.25f,.03f));if(p.z>.04f){float win=box(sub(p,v(0,(WY0+WY1)/2,.05f)),v(WX+.04f,(WY1-WY0)/2+.04f,.2f));e=mx(e,-win);if(e<d){d=e;*m=M_FORA;}}
  e=box(sub(p,v(0,.98f,.26f)),v(1.3f,.02f,.16f));e=mn(e,box(sub(p,v(0,.5f,.15f)),v(1.3f,.48f,.04f)));if(e<d){d=e;*m=M_FORA;}
  if(p.y>3.5f){e=box(sub(p,v(0,5.2f,8)),v(7.5f,.2f,5.5f));if(e<d){d=e;*m=M_COBERT;}
   for(int i=0;i<3;i++)for(int j=0;j<2;j++){e=box(sub(p,v(LX[i],4.985f,LZ[j])),v(.6f,.02f,.3f));if(e<d){d=e;*m=M_LUZ;}}}
  if(fabsf(p.z-BZ)<1.2f&&p.y<5.1f){
   for(int s=-1;s<=1;s+=2){e=rbox(sub(p,v(s*3.f,.08f,BZ)),v(2.4f,.08f,.62f),.04f);if(e<d){d=e;*m=M_ILHA;}e=rbox(sub(p,v(s*3.f,2.6f,BZ)),v(.17f,2.45f,.17f),.02f);if(e<d){d=e;*m=M_PILAR;}}
   for(int k=0;k<4;k++){V b=sub(p,v(BX[k],1.08f,BZ));e=rbox(b,v(.36f,.92f,.22f),.03f);e=smin(e,rbox(sub(b,v(0,.93f,0)),v(.3f,.08f,.19f),.02f),.02f);if(e<d){d=e;*m=M_BOMBA;}
    if(k<3){e=cap(p,v(BX[k]+.38f,1.62f,BZ-.05f),v(BX[k]+.5f,1.0f,BZ-.12f),.02f);e=mn(e,cap(p,v(BX[k]+.5f,1.0f,BZ-.12f),v(BX[k]+.4f,1.25f,BZ-.2f),.02f));e=mn(e,rbox(sub(p,v(BX[k]+.39f,1.3f,BZ-.2f)),v(.03f,.07f,.04f),.01f));}
    else{   // a bomba 4: o bico fora do suporte, a mangueira esticada até o chão, o bico largado no asfalto
     e=cap(p,v(BX[k]+.38f,1.62f,BZ-.05f),v(BX[k]+.62f,.55f,BZ-.3f),.02f);e=mn(e,cap(p,v(BX[k]+.62f,.55f,BZ-.3f),v(BX[k]+.8f,.04f,BZ-.75f),.02f));
     V b=sub(p,v(BX[k]+.86f,.045f,BZ-.9f));e=mn(e,rbox(b,v(.035f,.035f,.11f),.012f));e=mn(e,cap(p,v(BX[k]+.86f,.05f,BZ-1.0f),v(BX[k]+.88f,.03f,BZ-1.12f),.012f));}
    if(e<d){d=e;*m=M_MANG;}}
  }
  e=box(sub(p,v(0,.6f,23)),v(30,.6f,.3f));if(e<d){d=e;*m=M_MURO;}
  if(emCam&&q.fig>.5f){e=figura(p);if(e<d){d=e;*m=M_CRIA;}}
 }
 // a gaveta passa-valores (atravessa o vão) e a nota dobrada dentro dela
 {float z=gavz();V g=sub(p,v(0,1.03f,z));e=mx(rbox(g,v(.17f,.03f,.2f),.01f),-rbox(sub(g,v(0,.025f,0)),v(.15f,.03f,.18f),.01f));if(e<d){d=e;*m=M_GAVETA;}
  if(q.nota>.5f){V n=sub(p,v(.02f,1.013f,z+.02f));float c=cosf(.3f),s=sinf(.3f);n=v(c*n.x-s*n.z,n.y-.012f*(1-fabsf(n.x)/.075f),s*n.x+c*n.z);e=box(n,v(.09f,.0015f,.044f));if(e<d){d=e;*m=M_NOTA;}}}
 if(emCam){e=voce(p);if(e<d){d=e;*m=M_VOCE;}}
 return d;}
static V normal(V p){float e=.0008f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.004f;for(int i=0;i<240;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0005f*(1+t*2)){*m=k;return t;}t+=s*.8f;if(t>mxd)break;}*m=0;return mxd;}
static int naJanela(float x,float y){return (fabsf(x)<WX&&y>WY0&&y<WY1&&!(fabsf(x)<SX&&y<SY))||(fabsf(x)<SX&&y>WY0&&y<SY);}
static int vidro(float x,float y){return fabsf(x)<WX&&y<WY1&&(y>(fabsf(x)<SX?SY:WY0));}
static float passa(V p,V L){   // a luz L chega em p? (só atravessa a parede da frente pela janela)
 if((p.z-GZ)*(L.z-GZ)>=0)return 1;float s=(GZ-p.z)/(L.z-p.z);V w=add(p,mul(sub(L,p),s));return naJanela(w.x,w.y)?1:0;}
static V cor(V p,V n,int m,V*emi,float*esp){*emi=v(0,0,0);*esp=0;switch(m){
 case M_PISO:{float s=.8f+.2f*fbm(p.x*7,p.z*7);float g=(fabsf(fmodf(p.x+10,.4f)-.2f)<.004f||fabsf(fmodf(p.z+10,.4f)-.2f)<.004f)?.6f:1;return v(.34f*s*g,.32f*s*g,.29f*s*g);}
 case M_ASF:{float s=.6f+.5f*fbm(p.x*3,p.z*3);float sob=(fabsf(p.z-8)<5.6f&&fabsf(p.x)<7.6f)?1.6f:1;float fx=(p.z>14&&p.z<20&&fabsf(p.z-17)<.06f&&fmodf(p.x+100,4)<2)?3:1;return mul(v(.11f,.11f,.115f),s*sob*fx);}
 case M_PAREDE:{float s=.85f+.15f*fbm(p.y*5+p.x*3,p.z*5+p.x);if(p.y<.12f)return v(.12f,.13f,.13f);return v(.5f*s,.56f*s,.52f*s);}
 case M_TETO:return v(.5f,.5f,.48f);
 case M_BALCAO:{float s=.85f+.15f*fbm(p.x*20,p.z*20);*esp=.5f;if(p.y>.985f)return v(.32f*s,.27f*s,.22f*s);return v(.22f*s,.24f*s,.26f*s);}
 case M_FORA:{float s=.8f+.2f*fbm(p.x*4,p.y*4);*esp=.4f;if(p.y>.95f&&p.z>.1f)return v(.42f,.43f,.45f);return v(.55f*s,.55f*s,.5f*s);}
 case M_MOLD:*esp=1.2f;return v(.45f,.46f,.48f);
 case M_GAVETA:*esp=1.6f;return v(.42f,.43f,.45f);
 case M_NOTA:{float s=.8f+.2f*ns(p.x*200,p.z*200);float z=gavz();float ax=p.x-.02f,az=p.z-z-.02f;float c=cosf(.3f),sn=sinf(.3f);float lx=c*ax-sn*az,lz=sn*ax+c*az;
  if(fabsf(lx)>.066f||fabsf(lz)>.028f)s*=.75f;if(lx*lx/(.018f*.018f)+lz*lz/(.016f*.016f)<1)s*=.8f;if(fabsf(lx+.045f)<.012f&&fabsf(lz)<.012f)s*=.7f;return v(.38f*s,.48f*s,.42f*s);}
 case M_MONITOR:*esp=.3f;return v(.2f,.2f,.19f);
 case M_TELA:return v(.02f,.02f,.02f);
 case M_CAIXA:*esp=.3f;return v(.09f,.09f,.1f);
 case M_COPO:return v(.6f,.55f,.45f);
 case M_TUBO:{float g=3.2f*q.lamp;*emi=v(g*.85f,g*.95f,g);return v(.5f,.5f,.5f);}
 case M_COBERT:{if(p.y<5.01f){float s=.85f+.15f*fbm(p.x,p.z);return v(.5f*s,.5f*s,.5f*s);}return v(.55f,.1f,.08f);}
 case M_LUZ:{int i=p.x<-2?0:p.x<2?1:2,j=p.z<7.75f?0:1;float on=onk(i+j*3);float g=4.f*on;*emi=v(g,g*.97f,g*.9f);return v(.6f,.6f,.6f);}
 case M_ILHA:{float s=.8f+.2f*fbm(p.x*6,p.z*6);if(p.y>.14f)return v(.5f*s,.5f*s,.48f*s);return v(.55f*s,.45f*s,.12f*s);}
 case M_PILAR:{float fx=fmodf(p.y+10,.8f)<.4f?1:.35f;if(p.y>.4f)fx=1;return v(.55f*fx,.55f*fx,.55f*fx);}
 case M_MANG:*esp=.6f;return v(.05f,.05f,.05f);
 case M_BOMBA:{int k=p.x<-3?0:p.x<0?1:p.x<3?2:3;float lx=p.x-BX[k];*esp=.5f;
  if(n.z<-.7f){float y=p.y;
   if(fabsf(lx)<.22f&&y>1.28f&&y<1.5f){float u=(lx+.22f)/.44f,w=(y-1.28f)/.22f;float on=k==3?q.b4:0;   // o visor: 5 algarismos
    if(u>.06f&&u<.94f&&w>.15f&&w<.85f){float uu=(u-.06f)/.88f*5;int c=(int)uu;float fr=uu-c;int val=(int)(q.litros*100);int dg=1;for(int z=0;z<4-c;z++)dg*=10;int dd=(val/dg)%10;
     float tv=amostra((dd*24+fr*24)/320.f,(342+(1-(w-.15f)/.7f)*38)/400.f)/255.f;float g=on*(.12f+1.6f*tv);if(c==2&&fr<.08f&&w<.3f)g=on*1.5f;*emi=v(g*1.0f,g*.35f,g*.08f);return v(.01f,.01f,.01f);}
    *emi=v(.03f*on,.01f*on,0);return v(.02f,.02f,.02f);}
   if(fabsf(lx)<.14f&&y>1.72f&&y<1.96f){float u=(lx+.14f)/.28f,w=(y-1.72f)/.24f;float tv=amostra(((k+1)*24+4+u*16)/320.f,(342+(1-w)*38)/400.f)/255.f;float s=1-.92f*tv;*esp=.2f;return v(.8f*s,.8f*s,.78f*s);}   // a placa com o número
   if(fabsf(lx)<.3f&&y>.35f&&y<1.12f){float gr=fmodf(y*40,1)<.5f?.9f:1;return v(.16f*gr,.17f*gr,.18f*gr);}}
  if(p.y>1.6f&&p.y<1.67f)return v(.75f,.32f,.05f);
  if(p.y<.3f)return v(.2f,.2f,.21f);
  if(p.y>1.95f){float on=k==3?q.b4:0;if(fabsf(lx-.2f)<.04f&&n.y>.5f){*emi=v(.05f*on,1.2f*on,.2f*on);}return v(.55f,.08f,.06f);}
  return v(.62f,.62f,.6f);}
 case M_MURO:return v(.08f,.09f,.08f);
 case M_CRIA:{*esp=.15f;return v(.012f,.012f,.013f);}
 case M_VOCE:{*esp=.1f;if(p.y>1.42f)return v(.35f,.28f,.24f);return v(.08f,.1f,.16f);}
 }return v(.3f,.3f,.3f);}
static V luzes(V p,V n,V d,float es,int m){V c=v(0,0,0);
 // a fluorescente da cabine (atravessa o vidro para fora)
 {V L=v(0,2.4f,-.7f);V l=sub(L,p);float D=len(l);l=mul(l,1/D);float nl=mx(dot(n,l),0);if(nl>0&&passa(p,L)>0){V h=nor(sub(l,d));float sp=es>0?powf(mx(dot(n,h),0),40)*es:0;float at=q.lamp*1.5f/(1+D*D*.9f);c=add(c,mul(v(.85f,.96f,1.0f),(nl+sp)*at));}}
 // as 6 luminárias da cobertura
 for(int i=0;i<3;i++)for(int j=0;j<2;j++){float on=onk(i+j*3);if(on<=0)continue;V L=v(LX[i],4.9f,LZ[j]);V l=sub(L,p);float D=len(l);l=mul(l,1/D);float nl=mx(dot(n,l),0);float dn=mx(l.y,0);
  if(nl>0&&p.y<4.98f&&passa(p,L)>0){V h=nor(sub(l,d));float sp=es>0?powf(mx(dot(n,h),0),30)*es*.6f:0;float at=on*9.f*(.3f+.7f*dn)/(1+D*D*.5f);c=add(c,mul(v(1,.96f,.88f),(nl+sp)*at));}}
 // o brilho do monitor na cabine
 if(p.z<.05f&&q.mon>0){V L=add(MC,mul(MF,.2f));V l=sub(L,p);float D=len(l);l=mul(l,1/D);float nl=mx(dot(n,l),0)*.8f+.2f;c=add(c,mul(v(.55f,.7f,.75f),nl*q.mon*.02f/(.03f+D*D)));}
 // o visor aceso da bomba 4 ilumina em volta
 if(q.b4>0&&p.z>5&&p.z<8){V L=v(BX[3],1.4f,BZ-.3f);V l=sub(L,p);float D=len(l);l=mul(l,1/D);float nl=mx(dot(n,l),0);c=add(c,mul(v(1,.4f,.1f),nl*q.b4*.05f/(.05f+D*D)));}
 c=add(c,v(.012f,.014f,.022f));(void)m;return c;}
static float neblina(float x,float y){   // o bafo no vidro (do lado de fora), na altura do seu rosto
 float dn=0;if(q.neb1>0){float r=len(v((x-.06f)*.9f,(y-1.5f)*(y<1.5f?.95f:1.25f),0));float b=q.r1*(1+.5f*(fbm(x*12+3,y*12)-.5f)+.2f*(ns(x*34,y*34)-.5f));dn=mx(dn,q.neb1*ss(b,b*.45f,r));}
 if(q.neb2>0){float r=len(v((x-.04f)*.85f,(y-1.5f)*(y<1.5f?.95f:1.3f),0));float b=q.r2*(1+.55f*(fbm(x*11+9,y*11+2)-.5f)+.2f*(ns(x*30,y*30)-.5f));dn=mx(dn,q.neb2*ss(b,b*.35f,r));}
 if(dn>0)dn*=.62f+.28f*ns(x*260,y*260)+.25f*fbm(x*40,y*40);
 if(q.neb2>.05f){   // no susto, o bafo deixa a marca de um rosto colado do outro lado: testa, nariz e a boca aberta limpos no meio do embaçado
  float X=x-.04f,Y=y-1.475f,g=.35f*(fbm(x*38+5,y*38)-.5f)+.12f*(ns(x*120,y*120)-.5f),ab=1+.18f*sinf(q.t*9);
  float d1=len(v(X/.055f,(Y-.085f)/.025f,0))+g, d2=len(v(X/.016f,(Y-.02f)/.026f,0))+g, d3=len(v(X/(.036f*ab),(Y+.058f)/(.021f*ab),0))+g*.6f, d4=len(v(X/.02f,(Y+.115f)/.012f,0))+g*1.3f;
  float me=.9f*(1-ss(.7f,1.1f,d1));me=mx(me,.85f*(1-ss(.7f,1.2f,d2)));me=mx(me,1-ss(.75f,1.05f,d3));me=mx(me,.4f*(1-ss(.6f,1.2f,d4)));me=mx(me,.45f*(1-ss(.6f,1.2f,len(v(X/.011f,(Y-.065f)/.03f,0))+g)));
  float base=dn;dn=dn*(1-.9f*me*ss(.05f,.3f,q.neb2));dn+=.2f*base*ss(.0f,.4f,me)*(1-ss(.4f,.9f,me));}
 return cl(dn,0,1);}
static V cena(V o,V d);
static V tela(V p);
static V raio(V o,V d,float*tt){int m;float t=marcha(o,d,40.f,&m);*tt=t;V fundo=v(.002f,.003f,.006f);if(!m)return fundo;V p=add(o,mul(d,t));V n=normal(p);
 V e;float es;V a=cor(p,n,m,&e,&es);if(m==M_TELA&&!emCam)e=add(e,tela(p));int k;float ao=.5f+.5f*cl(mapa(add(p,mul(n,.06f)),&k)/.06f,0,1);
 V c=luzes(p,n,d,es,m);c=add(mul(vm(c,a),ao),e);
 if(emCam){float ir=.5f*(1-q.patio*.7f);c=add(c,mul(a,ir*mx(-dot(n,d),0)/(1+t*t*.06f)));}   // o infravermelho da própria câmera
 if(p.z>14){float fo=expf(-(p.z-14)*.15f);c=mul(c,fo);}
 return c;}
static V cena(V o,V d){float t;V c=raio(o,d,&t);
 // o vidro: o raio cruza o plano z=GZ antes de bater?
 if(fabsf(d.z)>1e-4f){float tg=(GZ-o.z)/d.z;if(tg>0&&tg<t){V g=add(o,mul(d,tg));if(vidro(g.x,g.y)){
  int dentro=o.z<GZ;
  // a fita crepe, colada por dentro
  float u=(g.x-.475f)/.25f,w=1-(g.y-1.1f)/.4f;if(u>0&&u<1&&w>0&&w<1){float k=amostra(u*200/320.f,w*320/400.f);if(k>=10){V pp=v(g.x,g.y,GZ-.003f);V nn=v(0,0,-1);V a;float es=.15f;
    if(k<100)a=v(.05f,.05f,.055f);else if(k<160)a=v(.5f,.02f,.02f);else if(k<215)a=v(.5f,.44f,.32f);else{float s=k/236.f;a=v(.78f*s,.70f*s,.52f*s);}
    if(!dentro){a=mul(v(.55f,.5f,.38f),1);nn=v(0,0,1);}V L=luzes(pp,nn,d,es,0);return vm(L,a);}}
  float dn=dentro?neblina(g.x,g.y):0;
  V tr=dentro?v(.78f,.86f,.82f):v(.3f,.33f,.32f);c=vm(c,tr);
  float fr=.5f+.5f*(1-fabsf(d.z));V rf=mul(v(.03f,.035f,.04f),q.lamp*fr*(dentro?1:.2f));if(!dentro&&emCam)rf=add(rf,v(.03f,.03f,.03f));c=add(c,rf);
  if(dn>0){V L=v(.62f,.66f,.68f);float lu=(.09f*q.lamp+.012f)*(1+1.6f*q.neb2);for(int i=0;i<6;i++)lu+=.01f*onk(i);c=add(mul(c,1-.72f*dn),mul(L,lu*dn));}
 }}}
 return c;}
// o raio de uma câmera de segurança (u, w em [-1,1], aspecto a = largura/altura)
static void camRaio(int c,float u,float w,float a,V*o,V*d){V F=nor(sub(CA[c],CP[c]));V R=nor(v(F.z,0,-F.x));V U=crs(F,R);if(U.y<0)U=mul(U,-1);float k=tanf(CFOV[c]*.5f*zm);
 *o=CP[c];*d=nor(add(F,add(mul(R,u*k*a),mul(U,w*k))));}
static float cinza(V c){return .3f*c.x+.55f*c.y+.15f*c.z;}
static float cftv(int c,float u,float w,float a,int i,int j){   // a imagem de uma câmera, em cinza, com chiado
 if(c==3&&q.semsinal>.5f)return -1;
 V o,d;camRaio(c,u,w,a,&o,&d);int e0=emCam;emCam=1;V s=cena(o,d);emCam=e0;float l=cinza(s)*1.7f;l=l/(1+l*.5f);
 float g=(h3(i,j,(int)(q.t*24)+c*7)-.5f)*.16f;float st=h3(i/2,j,(int)(q.t*30)+11+c);l=lerp(l,st*.7f,q.estat*(c==3?1:.3f));
 l*=.9f+.1f*sinf(w*160+q.t*9);return cl(l+g,0,1.2f);}
static V tela(V p){   // o monitor aceso, visto pelos seus olhos: o mosaico das 4 câmeras
 V r=sub(p,MC);float lx=dot(r,MR)/.185f,ly=r.y/.14f;if(fabsf(lx)>1||fabsf(ly)>1)return v(0,0,0);
 int qx=lx>0,qy=ly<0;float u=(lx-(qx?.5f:-.5f))*2,w=(ly-(qy?-.5f:.5f))*2;if(fabsf(u)>.96f||fabsf(w)>.94f)return v(.0f,.0f,.0f);int c=qx+qy*2;
 float l=cftv(c,u,w,1.33f,(int)(lx*420),(int)(ly*320));V z=l<0?v(.03f,.07f,.35f):v(l*.82f,l*.9f,l*.88f);float lin=.85f+.15f*sinf(ly*260);return mul(z,q.mon*lin*.95f);}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);zm=q.modo>.5f?q.fov:1;
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){V s;float vg;emCam=0;
   if(q.modo>.5f){float l;float u,w;
    if(q.modo<1.5f){u=(2*(i+.5f)-W)/H;w=(H-2*(j+.5f))/(float)H;l=cftv((int)q.cam,u/((float)W/H),w,(float)W/H,i,j);vg=1-.45f*powf((u*u*3+w*w)/1.3f,1.5f);}
    else{int qx=i>=W/2,qy=j>=H/2;int ii=i-qx*W/2,jj=j-qy*H/2;float qw=W/2,qh=H/2;if(ii<2||jj<2||ii>qw-3||jj>qh-3){b[(j*W+i)*3]=b[(j*W+i)*3+1]=b[(j*W+i)*3+2]=6;continue;}
     u=(2*(ii+.5f)-qw)/qw;w=(qh-2*(jj+.5f))/qh;l=cftv(qx+qy*2,u,w,qw/qh,i,j);vg=1-.35f*powf((u*u+w*w)/2,1.5f);}
    s=l<0?v(.04f+.02f*h3(i,j/3,(int)(q.t*20)),.08f,.42f):v(l*.82f,l*.9f,l*.88f);
    for(int z=0;z<3;z++){float y=(&s.x)[z]*vg;y=powf(cl(y,0,1),.8f);b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}continue;}
   float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));s=cena(O,d);vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.3f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
