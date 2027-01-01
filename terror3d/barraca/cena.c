// A BARRACA: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: dentro de uma barraca canadense de lona laranja, no mato, de madrugada. Duas paredes inclinadas, a porta na frente
// com o zíper no meio (abre de baixo para cima), o cartão plastificado do guarda-parque preso na lona da porta, os dois sacos
// de dormir (o do amigo, vazio), a mochila. Luz: só a lanterna de cabeça (fraca) e o luar atravessando a lona.
// A lona é uma casca fina: afunda com a mão de fora (marca da palma), com um ombro passando e com as estacas soltando.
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
static float rcone(V p,V a,V b,float r1,float r2){V ba=sub(b,a);float l2=dot(ba,ba),rr=r1-r2,a2=l2-rr*rr,il2=1/l2;V pa=sub(p,a);float y=dot(pa,ba),z=y-l2;V xv=sub(mul(pa,l2),mul(ba,y));float x2=dot(xv,xv),y2=y*y*l2,z2=z*z*l2;
 float k=copysignf(rr*rr,rr)*x2;if(copysignf(1,z)*a2*z2>k)return sqrtf(x2+z2)*il2-r2;if(copysignf(1,y)*a2*y2<k)return sqrtf(x2+y2)*il2-r1;return (sqrtf(x2*a2*il2)+y*rr)*il2-r1;}
// parâmetros do quadro (a ordem é a mesma de K em filme.py)
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,lamp,lua,tre,zip,gap,rz,ra,mao,lift,dedos,olho,sac,bojo,grao;}P;
#define NP 22
static P q;
enum{M_CHAO=1,M_FORA,M_LONA,M_PORTA,M_HASTE,M_SACO,M_SACO2,M_MOCHILA,M_GARRAFA,M_CARTAO,M_PUXADOR,M_PELE,M_ESCURO,M_BRILHO};
#define TW 0.85f     // meia largura no chão
#define TH 1.15f     // altura da cumeeira
#define TL 1.05f     // meio comprimento (a porta fica em z=+TL)
#define ESP .006f    // espessura da lona
#define NN 1.4263f   // sqrt(TH²+TW²)
static unsigned char tx[320*400];
static float amostra(float u,float w){int x=cl(u*320,0,319),y=cl(w*400,0,399);return tx[y*320+x];}
static inline float plano(float x,float y){return (TH*x+TW*y-TW*TH)/NN;}   // distância até a parede do lado +x (negativo dentro)
// a mão que afunda a lona (parede da direita), em coordenadas da parede (z, y): palma e dedos compridos para cima
static float maomask(float z,float y){float zc=.12f,yc=.44f;float a=z-zc,b=y-yc;
 float d=sqrtf(a*a/(.042f*.042f)+b*b/(.048f*.048f))*.045f-.045f;
 for(int k=0;k<4;k++){float o=(k-1.5f)*.024f,L=(k==1||k==2)?.15f:.12f;float ax=o*.9f,ay=.035f,bx=o*2.4f,by=.035f+L;
  float pa=a-ax,pb=b-ay,ba=bx-ax,bb=by-ay,h=cl((pa*ba+pb*bb)/(ba*ba+bb*bb),0,1);float dd=sqrtf((pa-ba*h)*(pa-ba*h)+(pb-bb*h)*(pb-bb*h))-lerp(.0095f,.005f,h);d=smin(d,dd,.006f);}
 {float ax=-.045f,ay=-.01f,bx=-.095f,by=.045f;float pa=a-ax,pb=b-ay,ba=bx-ax,bb=by-ay,h=cl((pa*ba+pb*bb)/(ba*ba+bb*bb),0,1);d=smin(d,sqrtf((pa-ba*h)*(pa-ba*h)+(pb-bb*h)*(pb-bb*h))-.012f,.012f);}
 return d;}
static __thread float mascara;   // quanto da mão está atrás deste ponto da lona (para tapar o luar)
static float afundaD(float y,float z){   // quanto a lona da direita entra
 float s=.03f*(1-z*z/(TL*TL))*sinf(3.1416f*cl(y/TH,0,1));
 s+=q.sac*.018f*sinf(z*7+q.t*31)*sinf(3.1416f*cl(y/TH,0,1));
 if(q.mao>0){float md=maomask(z,y);float m=ss(.022f,-.02f,md);mascara=ss(.006f,-.005f,md)*q.mao;s+=q.mao*(.028f*m+.03f*expf(-((z-.12f)*(z-.12f)+(y-.5f)*(y-.5f))/.03f));}
 return s;}
static float afundaE(float y,float z){   // a lona da esquerda: o ombro de quem dá a volta passa raspando
 float s=.03f*(1-z*z/(TL*TL))*sinf(3.1416f*cl(y/TH,0,1));
 s+=q.sac*.018f*sinf(z*6-q.t*29+1)*sinf(3.1416f*cl(y/TH,0,1));
 if(q.ra>0){float a=z-q.rz,b=y-.42f;float g=expf(-(a*a/.03f+b*b/.05f));s+=q.ra*.13f*g;mascara=mx(mascara,q.ra*ss(.35f,.8f,g)*.8f);}
 return s;}
static inline float furo(float x,float y){   // o buraco do zíper aberto (negativo dentro do buraco)
 if(q.zip<.02f||q.gap<.001f)return 1;float hw=q.gap*powf(cl(1-y/q.zip,0,1),.75f);return mx(fabsf(x)-hw,mx(y-q.zip,-y-.02f));}
static float lona(V p,int*m){float d=1e9,e;
 // paredes inclinadas (com a barra levantando no canto da frente à direita quando as estacas soltam)
 float lift=q.lift*ss(.1f,.95f,p.z)*.13f;mascara=0;
 e=fabsf(plano(p.x,p.y)+afundaD(p.y,p.z))-ESP;e=mx(e,mx(fabsf(p.z)-TL,mx(lift-p.y,-p.x)));if(e<d){d=e;*m=M_LONA;}
 float mk=mascara;
 mascara=0;e=fabsf(plano(-p.x,p.y)+afundaE(p.y,p.z))-ESP;e=mx(e,mx(fabsf(p.z)-TL,mx(-p.y,p.x)));if(e<d){d=e;*m=M_LONA;mk=mascara;}
 mascara=mk;
 // fundo e porta (triângulos)
 float tri=mx(plano(p.x,p.y),mx(plano(-p.x,p.y),-p.y));
 e=mx(fabsf(p.z+TL)-ESP,tri);if(e<d){d=e;*m=M_LONA;mascara=0;}
 float bo=0;if(q.bojo>0){float a=p.x-.07f,b=p.y-.42f;float g=expf(-(a*a/.02f+b*b/.035f));bo=q.bojo*.06f*g;}
 e=mx(mx(fabsf(p.z-TL+bo)-ESP,tri),-furo(p.x,p.y));if(e<d){d=e;*m=M_PORTA;mascara=ss(.004f,.03f,bo)*.8f;}
 return d;}
// a mão de verdade, no susto: dedos compridos e cinza contornando a borda da fresta, de fora para dentro
static __thread float ponta,junta;
static float mao0(V p);
static float mao(V p){V r=v(p.x,p.y,TL+(p.z-TL)*1.35f);return mao0(r)/1.35f;}
static float mao0(V p){float y0=.285f;V C=v(.02f,y0+.05f,TL+.06f);ponta=0;if(len(sub(p,C))>.5f)return len(sub(p,C))-.4f;
 float d=1e9,tp=1e9,tj=1e9;float ent=ss(0,1,q.dedos);
 // quatro dedos de comprimentos e alturas diferentes, finos, com três falanges, afinando até a ponta e curvando por cima da borda
 const float YY[4]={0,.028f,.058f,.09f},LL[4]={.72f,1.f,.94f,.58f},AN[4]={-.75f,-.3f,.05f,.5f};
 for(int k=0;k<4;k++){float y=y0+YY[k],hw=q.gap*powf(cl(1-y/q.zip,0,1),.75f);float L=LL[k],an=AN[k];float dr=.0025f*sinf(q.t*7+k*1.3f);
  V K0=v(hw+.012f,y+.004f,TL+.065f);V K1=v(hw-.003f,y+.002f,TL+.014f);V K2=v(hw+.018f*ent,y+an*.02f*ent,TL-.0085f);
  V K3=v(hw+.018f+.06f*L*ent,y+an*.055f*ent-.004f+dr,TL-.0115f);V K4=v(hw+.018f+.11f*L*ent,y+an*.09f*ent-.012f+dr,TL-.0085f);
  float f=rcone(p,K0,K1,.0078f,.0066f);f=mn(f,rcone(p,K1,K2,.0066f,.0058f));f=mn(f,rcone(p,K2,K3,.0058f,.0046f));f=mn(f,rcone(p,K3,K4,.0046f,.003f));f=smin(f,len(sub(p,K2))-.0064f,.003f);f=smin(f,len(sub(p,K3))-.0051f,.003f);f-=.0004f*ns(p.x*200+k*7,p.y*200);tj=mn(tj,mn(len(sub(p,K2)),len(sub(p,K3))));
  d=mn(d,f);tp=mn(tp,len(sub(p,K4)));}
 ponta=ss(.018f,.003f,tp);junta=ss(.009f,.005f,tj);
 // a palma lá fora, achatada, e o antebraço magro sumindo no escuro
 V pc=sub(p,v(q.gap*.6f+.05f,y0+.04f,TL+.1f));d=smin(d,rbox(pc,v(.045f,.05f,.012f),.012f),.03f);
 d=smin(d,rcone(p,v(q.gap*.6f+.04f,y0+.0f,TL+.11f),v(q.gap*.6f+.02f,y0-.22f,TL+.34f),.02f,.03f),.03f);
 return d;}
static float cria(V p,int*m){   // a massa escura lá fora e o brilho úmido
 float d=1e9,e;V h=sub(p,v(-.005f,.43f,TL+.36f));e=(len(v(h.x/.11f,h.y/.15f,h.z/.1f))-1)*.1f;if(e<d){d=e;*m=M_ESCURO;}
 e=len(sub(p,v(.0f,.45f,TL+.255f)))-.02f;if(e<d){d=e;*m=M_BRILHO;}
 return d;}
static float mapa(V p,int*m){float d=p.y;*m=(fabsf(p.x)<TW&&fabsf(p.z)<TL)?M_CHAO:M_FORA;float e;
 {int k;float c=lona(p,&k);if(c<d){d=c;*m=k;}}
 // as hastes em A na frente e no fundo
 e=mn(mn(cap(p,v(TW-.04f,0,TL-.03f),v(0,TH-.05f,TL-.03f),.008f),cap(p,v(-TW+.04f,0,TL-.03f),v(0,TH-.05f,TL-.03f),.008f)),mn(cap(p,v(TW-.04f,0,-TL+.03f),v(0,TH-.05f,-TL+.03f),.008f),cap(p,v(-TW+.04f,0,-TL+.03f),v(0,TH-.05f,-TL+.03f),.008f)));if(e<d){d=e;*m=M_HASTE;}
 if(fabsf(p.z)<TL+.05f&&fabsf(p.x)<TW){
  // o seu saco de dormir (você está dentro) e o do amigo, aberto e vazio
  e=rbox(sub(p,v(-.3f,.075f,-.25f)),v(.25f,.075f,.72f),.07f);e=smin(e,rbox(sub(p,v(-.3f,.13f,.2f)),v(.19f,.07f,.22f),.07f),.08f);if(e<d){d=e;*m=M_SACO;}
  e=rbox(sub(p,v(.36f,.03f,-.2f)),v(.23f,.03f,.74f),.028f);float ab=rbox(sub(p,v(.36f,.075f,-.78f)),v(.22f,.03f,.12f),.028f);e=smin(e,ab,.03f);if(e<d){d=e;*m=M_SACO2;}
  e=rbox(sub(p,v(-.5f,.2f,-.86f)),v(.13f,.2f,.11f),.06f);if(e<d){d=e;*m=M_MOCHILA;}
  e=cap(p,v(.12f,.04f,.62f),v(.12f,.17f,.62f),.035f);if(e<d){d=e;*m=M_GARRAFA;}
  // o cartão plastificado na lona da porta
  e=rbox(sub(p,v(-.3f,.36f,TL-ESP-.003f)),v(.08f,.1f,.0025f),.002f);if(e<d){d=e;*m=M_CARTAO;}
  // o puxador do zíper (do lado de dentro)
  {float yz=mx(q.zip,.035f)+.012f;float tr=q.tre*(.004f*sinf(q.t*61)+.003f*sinf(q.t*97));V pz=sub(p,v(tr,yz,TL-ESP-.006f));
   e=rbox(pz,v(.009f,.014f,.004f),.002f);V pt=sub(pz,v(tr*1.5f,-.028f,0));e=mn(e,rbox(pt,v(.006f,.018f,.0018f),.0015f));if(e<d){d=e;*m=M_PUXADOR;}}
 }
 if(q.dedos>0){e=mao(p);if(e<d){d=e;*m=M_PELE;}}
 if(q.olho>0&&p.z>TL){int k;e=cria(p,&k);if(e<d){d=e;*m=k;}}
 return d;}
static V normal(V p){float e=.0007f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.004f;for(int i=0;i<220;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0004f*(1+t*2)){*m=k;return t;}t+=s*.7f;if(t>mxd)break;}*m=0;return mxd;}
static V cor(V p,V n,int m,V*emi,float*esp){*emi=v(0,0,0);*esp=0;switch(m){
 case M_CHAO:{float s=.8f+.25f*fbm(p.x*6,p.z*6);if(fabsf(p.z)>TL-.04f||fabsf(p.x)>TW-.06f)s*=.7f;return v(.13f*s,.15f*s,.17f*s);}
 case M_FORA:{float s=.5f+.6f*fbm(p.x*9,p.z*9);float fo=h3((int)(p.x*40),(int)(p.z*40),3)>.6f?1.3f:.8f;return v(.16f*s*fo,.12f*s*fo,.07f*s);}
 case M_LONA:case M_PORTA:{float s=.86f+.18f*fbm(p.x*4+p.z*3,p.y*5);
  float cost=fabsf(fmodf(p.z+TL+20,.7f)-.35f)<.006f&&m==M_LONA&&fabsf(p.z)<TL-.01f?.7f:1;   // costuras
  float lu=q.lua*(.6f+.4f*fbm(p.z*2+3,p.y*2))*(1-.92f*mascara);
  if(m==M_PORTA){float dz=fabsf(p.x);float fz=furo(p.x,p.y);
   if((dz<.009f&&p.y>q.zip&&p.y<.98f)||(fz>0&&fz<.01f&&p.y<q.zip)){float dn=(int)(p.y*260)%2?.5f:1.f;*esp=.6f;return v(.07f*dn,.07f*dn,.07f*dn);}   // os dentes do zíper
   if(dz<.025f&&p.y<.98f)s*=.75f;}
  *emi=mul(v(.05f,.028f,.016f),lu*s*cost);return v(.62f*s*cost,.30f*s*cost,.11f*s*cost);}
 case M_HASTE:*esp=1;return v(.3f,.3f,.32f);
 case M_SACO:{float s=.85f+.15f*fbm(p.x*8,p.z*8);float f=.75f+.25f*fabsf(sinf(p.z*16));*esp=.4f;return v(.07f*s*f,.10f*s*f,.2f*s*f);}
 case M_SACO2:{float s=.85f+.15f*fbm(p.x*8,p.z*8);float f=.75f+.25f*fabsf(sinf(p.z*16));*esp=.4f;if(p.y>.06f&&p.z<-.64f)return v(.5f*s,.44f*s,.3f*s);return v(.5f*s*f,.12f*s*f,.08f*s*f);}
 case M_MOCHILA:{float s=.8f+.2f*fbm(p.x*9,p.y*9);return v(.12f*s,.16f*s,.1f*s);}
 case M_GARRAFA:*esp=1.2f;return v(.25f,.3f,.32f);
 case M_CARTAO:{float u=(p.x+.38f)/.16f,w=1-(p.y-.26f)/.2f;*esp=1.6f;if(n.z>-.5f)return v(.3f,.3f,.3f);float k=amostra(u,w);
  if(k<100)return v(.04f,.04f,.045f);if(k<160)return v(.62f,.05f,.04f);if(k<210)return v(.1f,.35f,.2f);return v(.8f,.78f,.7f);}
 case M_PUXADOR:*esp=2;return v(.42f,.42f,.44f);
 case M_PELE:{float s=.75f+.35f*fbm(p.x*110+p.z*60,p.y*110);*esp=.7f;float pt=(1-.5f*ponta)*(1-.28f*junta);return v(.15f*s*pt,.16f*s*pt,.15f*s*pt);}
 case M_ESCURO:*esp=.5f;return v(.008f,.009f,.01f);
 case M_BRILHO:*esp=5;return v(.0f,.0f,.0f);
 }return v(.3f,.3f,.3f);}
static V cena(V o,V d,V F){int m;float t=marcha(o,d,9.f,&m);V fundo=v(.002f,.003f,.006f);if(!m)return fundo;V p=add(o,mul(d,t));V n=normal(p);if(dot(n,d)>0&&(m==M_LONA||m==M_PORTA))n=mul(n,-1);
 V e;float es;V a=cor(p,n,m,&e,&es);int k;float ao=.45f+.55f*cl(mapa(add(p,mul(n,.05f)),&k)/.05f,0,1);
 // a lanterna de cabeça: presa na testa, aponta para onde você olha, fraca
 V L=add(o,v(0,.05f,0));V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float co=dot(mul(l_,-1),F);float cone=.08f+.92f*ss(.86f,.97f,co);
 float nl=mx(dot(n,l_),0);V h=nor(sub(l_,d));float sp=es>0?powf(mx(dot(n,h),0),m==M_BRILHO?90.f:40.f)*es*.6f:0;float at=q.lamp*cone*.55f/(1+D*D*3.f);
 V c=mul(v(1,.9f,.74f),(nl+sp)*at);
 // o luar que atravessa a lona: um azul fraco de todo lado (lá fora é mais escuro)
 float inside=(fabsf(p.x)<TW&&fabsf(p.z)<TL+.01f)?1:(m==M_ESCURO||m==M_BRILHO?0:.35f);c=add(c,mul(v(.025f,.03f,.05f),q.lua*inside*(.55f+.45f*mx(n.y,0))));
 if(m==M_PORTA&&q.dedos>0){float dm=mao(p);c=mul(c,.3f+.7f*ss(.0f,.03f,dm));}
 c=v(c.x*a.x,c.y*a.y,c.z*a.z);if(m==M_BRILHO)c=add(c,mul(v(1,.95f,.85f),sp*at*3));c=add(mul(c,ao),e);
 if(m==M_PELE){float rim=ss(.0f,.5f,fabsf(dot(n,d)));c=mul(c,.3f+.7f*rim);}
 float fog=p.z>TL?expf(-(p.z-TL)*(m==M_PELE?25.f:2.2f)):1;c=add(mul(c,fog),mul(fundo,1-fog));
 return c;}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,F);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.3f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
