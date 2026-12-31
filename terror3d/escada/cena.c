// A ESCADA DE INCÊNDIO: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H texturas < quadros.txt > rgb24
// Lugar: a escada de um prédio de 10 andares (térreo + 9), em "U": dois lances por andar, patamar do meio com janela,
// patamar do andar com a porta corta-fogo, o número pintado na parede e a luz de sensor. No meio, o vão: dá para ver até o térreo.
// Motor leve: nenhuma sombra marchada. Cada andar tem a sua luz (l0..l9), a placa verde de saída e o luar da janela.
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
static inline float cap(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-r;}
// parâmetros do quadro (a ordem é a mesma de K em filme.py)
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,l[10],fogo,fh,grao,mao;}P;
#define NP 22
static P q;
enum{M_PISO=1,M_PAR,M_DEGRAU,M_CORR,M_PORTA,M_METAL,M_NUM,M_AVISO,M_SAIDA,M_LAMP,M_JAN,M_BATENTE,M_PELE};
#define FH 2.8f      // altura de um andar
#define XW 1.3f      // meia largura da caixa da escada
#define ZW 2.3f      // meia profundidade
#define GX .5f      // meia largura do vão
#define ZL 1.25f     // onde terminam os lances (patamares de |z|>ZL)
#define NF 10
#define RS (1.4f/9)  // espelho do degrau
#define TR (2.5f/9)  // piso do degrau
static unsigned char tx[320*400];static float amostra(float u,float w,int y0,int hh,int x0,int ww){int x=x0+cl(u*ww,0,ww-1),y=y0+cl(w*hh,0,hh-1);return tx[y*320+x]/255.f;}
// um lance: s vai de 0 a 2,5 ao longo da subida, y é a altura local (0 no pé do lance)
static float lance(float s,float y,float x,float xc){float k=cl(floorf(s/TR),0,8),d=1e9;
 for(int j=-1;j<=1;j++){float kk=cl(k+j,0,8);float e=box(v(x-xc,y-((kk+1)*RS-.21f),s-(kk+.5f)*TR),v((XW-GX)*.5f,.21f,TR*.5f));d=mn(d,e);}return d;}
static float celula(V p,int n,int*m){float y=p.y-n*FH,d=1e9,e;float xa=(XW+GX)*.5f;
 // os dois lances: A sobe para +z do lado +x, B sobe para -z do lado -x
 e=lance(p.z+ZL,y,p.x,xa);if(e<d){d=e;*m=M_DEGRAU;}
 e=lance(ZL-p.z,y-1.4f,p.x,-xa);if(e<d){d=e;*m=M_DEGRAU;}
 // patamar do meio e laje do andar de cima (patamar do andar n+1 fica na célula n+1)
 e=box(v(p.x,y-(1.4f-.11f),p.z-(ZL+ZW)*.5f),v(XW,.11f,(ZW-ZL)*.5f));if(e<d){d=e;*m=M_PISO;}
 e=box(v(p.x,y+.11f,p.z+(ZL+ZW)*.5f),v(XW,.11f,(ZW-ZL)*.5f));if(e<d){d=e;*m=M_PISO;}
 // corrimão do lado do vão, com as barrinhas
 {float r=1e9;
  r=mn(r,cap(p,v(GX+.02f,n*FH+.92f,-ZL),v(GX+.02f,n*FH+1.4f+.92f,ZL),.024f));
  r=mn(r,cap(p,v(-GX-.02f,n*FH+1.4f+.92f,ZL),v(-GX-.02f,n*FH+FH+.92f,-ZL),.024f));
  r=mn(r,cap(p,v(GX+.02f,n*FH+1.4f+.92f,ZL),v(-GX-.02f,n*FH+1.4f+.92f,ZL),.024f));
  r=mn(r,cap(p,v(GX+.02f,n*FH+.92f,-ZL),v(-GX-.02f,n*FH+.92f,-ZL),.024f));
  if(fabsf(p.z)<ZL+.1f&&fabsf(fabsf(p.x)-GX-.02f)<.1f){float sx=p.x>0?1:-1,b=p.x>0?0:1.4f;
   for(int k=0;k<9;k++){float sk=(k+.5f)*TR;float zk=p.x>0?sk-ZL:ZL-sk;float y0=n*FH+b+(k+1)*RS,y1=n*FH+b+sk*(1.4f/2.5f)+.92f;r=mn(r,cap(p,v(sx*(GX+.02f),y0,zk),v(sx*(GX+.02f),y1,zk),.009f));}}
  if(fabsf(p.z-ZL)<.05f&&fabsf(p.x)<GX+.03f){float xx=p.x-roundf(p.x/.18f)*.18f;r=mn(r,box(v(xx,y-1.4f-.46f,p.z-ZL),v(.009f,.46f,.009f)));}
  if(fabsf(p.z+ZL)<.05f&&fabsf(p.x)<GX+.03f){float xx=p.x-roundf(p.x/.18f)*.18f;r=mn(r,box(v(xx,y-.46f,p.z+ZL),v(.009f,.46f,.009f)));}
  if(r<d){d=r;*m=M_CORR;}}
 // a porta corta-fogo, o batente, a placa de saída, a luz e o número pintado (parede z=-ZW, patamar do andar)
 e=box(v(p.x-.65f,y-1.05f,p.z+ZW),v(.46f,1.08f,.03f));if(e<d){d=e;*m=M_BATENTE;}
 e=box(v(p.x-.65f,y-1.03f,p.z+ZW-.03f),v(.41f,1.03f,.022f));if(e<d){d=e;*m=M_PORTA;}
 e=cap(p,v(.35f,n*FH+1.0f,-ZW+.1f),v(.95f,n*FH+1.0f,-ZW+.1f),.016f);e=mn(e,box(v(p.x-.32f,y-1.0f,p.z+ZW-.07f),v(.03f,.05f,.04f)));e=mn(e,box(v(p.x-.98f,y-1.0f,p.z+ZW-.07f),v(.03f,.05f,.04f)));if(e<d){d=e;*m=M_METAL;}
 e=box(v(p.x-.65f,y-2.3f,p.z+ZW-.03f),v(.15f,.06f,.03f));if(e<d){d=e;*m=M_SAIDA;}
 e=box(v(p.x+.7f,y-2.42f,p.z+ZW-.05f),v(.13f,.045f,.05f));if(e<d){d=e;*m=M_LAMP;}
 // janela do patamar do meio (parede z=+ZW)
 e=box(v(p.x,y-1.4f-1.35f,p.z-ZW),v(.38f,.5f,.04f));if(e<d){d=e;*m=M_JAN;}
 return d;}
// a mão: alguém pendurado no vão, segurando o corrimão do 8º logo ao seu lado (só no susto)
static __thread float ponta;   // perto da ponta de um dedo (para escurecer)
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
static float rcone(V p,V a,V b,float r1,float r2){V ba=sub(b,a);float l2=dot(ba,ba),rr=r1-r2,a2=l2-rr*rr,il2=1/l2;V pa=sub(p,a);float y=dot(pa,ba),z=y-l2;V xv=sub(mul(pa,l2),mul(ba,y));float x2=dot(xv,xv),y2=y*y*l2,z2=z*z*l2;
 float k=copysignf(rr*rr,rr)*x2;if(copysignf(1,z)*a2*z2>k)return sqrtf(x2+z2)*il2-r2;if(copysignf(1,y)*a2*y2<k)return sqrtf(x2+y2)*il2-r1;return (sqrtf(x2*a2*il2)+y*rr)*il2-r1;}
static inline float rbox(V p,V b,float r){return box(p,v(b.x-r,b.y-r,b.z-r))-r;}
static float mao(V p){V A=nor(v(0,1.4f,2.5f));V X=v(1,0,0);V U=v(0,A.z,-A.y);float sl=(q.mao-1)*.035f;V C=add(v(GX+.02f,8*FH+.92f+(-.4f+ZL)*1.4f/2.5f,-.4f),mul(A,sl));ponta=0;
 if(len(sub(p,C))>1.2f)return len(sub(p,C))-1.0f;
 // palma achatada por cima do corrimão, com os ossos das costas da mão
 V pc=add(C,add(mul(X,-.028f),mul(U,.034f)));V l=sub(p,pc);V lo=v(dot(l,X),dot(l,U),dot(l,A));
 float d=rbox(lo,v(.036f,.012f,.04f),.0115f);for(int k=0;k<4;k++)d=smin(d,cap(lo,v(-.03f,.008f,(k-1.5f)*.022f),v(.03f,.009f,(k-1.5f)*.026f),.004f),.006f);
 float aperta=.012f*cl(q.mao-1,0,1);float tp=1e9;
 for(int k=0;k<4;k++){float o=(k-1.5f)*.026f,L=k==1||k==2?1.f:.84f;
  V K0=add(C,add(v(.006f,.036f,0),mul(A,o)));V K1=add(C,add(v(.055f*L,.033f,0),mul(A,o*1.12f)));V K2=add(C,add(v(.094f*L-aperta,-.012f*L,0),mul(A,o*1.18f)));V K3=add(C,add(v(.088f*L-aperta*1.6f,-.074f*L,0),mul(A,o*1.22f)));V K4=add(C,add(v(.062f*L-aperta*2,-.108f*L,0),mul(A,o*1.24f)));
  float f=rcone(p,K0,K1,.0075f,.0062f);f=smin(f,rcone(p,K1,K2,.0062f,.0053f),.003f);f=smin(f,rcone(p,K2,K3,.0053f,.0046f),.003f);f=smin(f,rcone(p,K3,K4,.0046f,.0036f),.003f);
  f=smin(f,len(sub(p,K1))-.0072f,.004f);f=smin(f,len(sub(p,K2))-.0061f,.003f);
  d=smin(d,f,.008f);tp=mn(tp,len(sub(p,K4)));}
 ponta=ss(.022f,.004f,tp);
 // polegar por baixo, do lado do vão
 d=smin(d,rcone(p,add(C,add(v(-.05f,.012f,0),mul(A,.045f))),add(C,add(v(-.022f,-.036f,0),mul(A,.07f))),.0085f,.0055f),.008f);
 // pulso fino e antebraço magro descendo pelo vão
 V Wr=add(C,v(-.085f,.004f,0));d=smin(d,rcone(p,add(C,v(-.045f,.026f,0)),Wr,.02f,.0135f),.012f);
 d=smin(d,rcone(p,Wr,add(C,v(-.2f,-.6f,.03f)),.0135f,.024f),.01f);d=smin(d,rcone(p,add(C,v(-.2f,-.6f,.03f)),add(C,v(-.32f,-3.2f,.1f)),.024f,.026f),.02f);
 return d;}
static float mapa(V p,int*m){*m=M_PAR;float d=mn(mn(XW-p.x,XW+p.x),mn(ZW-p.z,ZW+p.z));
 float e=p.y+.0f;if(e<d){d=e;*m=M_PISO;}e=NF*FH-.22f-p.y;if(e<d){d=e;*m=M_PAR;}
 int n0=(int)floorf(p.y/FH);for(int n=n0-1;n<=n0+1;n++){if(n<0||n>=NF)continue;if(n==NF-1){/* o último andar não tem lance para cima */}
  int k;float c=celula(p,n,&k);if(c<d){d=c;*m=k;}}
 if(q.mao>.5f){e=mao(p);if(e<d){d=e;*m=M_PELE;}}
 return d;}
static V normal(V p){float e=.0008f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.004f;for(int i=0;i<230;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0005f*(1+t*2)){*m=k;return t;}t+=s*.85f;if(t>mxd)break;}*m=0;return mxd;}
static inline int andar(float y){int n=(int)floorf((y+.25f)/FH);return n<0?0:n>NF-1?NF-1:n;}
static V cor(V p,V n,int m,V*emi,float*esp){*emi=v(0,0,0);*esp=0;int a=andar(p.y);float y=p.y-a*FH;switch(m){
 case M_PISO:case M_DEGRAU:{float s=.75f+.35f*fbm(p.x*7+p.y*3,p.z*7);*esp=.15f;
  if(m==M_DEGRAU&&n.y>.7f){float s2=p.x>0?p.z+ZL:ZL-p.z;float f=fmodf(s2+20*TR,TR);if(f>TR-.05f)return v(.46f*s,.38f*s,.12f*s);}  // faixa amarela antiderrapante na quina
  return v(.36f*s,.35f*s,.33f*s);}
 case M_PAR:{float s=.82f+.22f*fbm(p.x*2+p.z*2,p.y*2.5f);float yy=p.y-andar(p.y)*FH;
  // barrado verde-cinza até 1,1 m do piso mais perto, branco gasto em cima, com uma faixa escura
  float yl=fabsf(p.z)<ZL?(p.x>0?(p.z+ZL)/2.5f*1.4f:1.4f+(ZL-p.z)/2.5f*1.4f):(p.z>0?1.4f:0);float h=yy-yl;if(h<-.5f)h+=FH;
  if(m==M_PAR&&fabsf(p.z+ZW)<.01f&&p.x>-1.18f&&p.x<-.32f&&yy>.95f&&yy<2.15f){float u=(-.32f-p.x)/.86f,w=1-(yy-.95f)/1.2f;float k=amostra(u,w,220,180,a*32,32);if(k>.4f)return v(.55f*s,.08f*s,.06f*s);}
  if(h<1.1f)return v(.20f*s,.27f*s,.24f*s);if(h<1.16f)return v(.12f*s,.14f*s,.13f*s);return v(.52f*s,.51f*s,.47f*s);}
 case M_CORR:*esp=1.0f;return v(.10f,.09f,.08f);
 case M_BATENTE:*esp=.5f;return v(.25f,.25f,.26f);
 case M_PORTA:{float s=.85f+.15f*fbm(p.x*5,y*5);*esp=.5f;
  if(a==0&&p.x>.47f&&p.x<.87f&&y>1.22f&&y<1.495f){float u=(.87f-p.x)/.4f,w=1-(y-1.22f)/.275f;float k=amostra(u,w,0,220,0,320);if(w>.66f&&k<.55f)return v(.62f,.06f,.05f);return v(.80f*k,.78f*k,.70f*k);}
  return v(.42f*s,.14f*s,.11f*s);}
 case M_METAL:*esp=1.4f;return v(.45f,.45f,.44f);
 case M_PELE:{float s=.8f+.3f*fbm(p.x*80+p.z*40,p.y*80);*esp=.35f;float kn=ss(.6f,.9f,fbm(p.x*30,p.z*30+p.y*30));float pt=1-.5f*ponta;return v((.19f-.05f*kn)*s*pt+.02f*ponta,(.22f-.05f*kn)*s*pt+.015f*ponta,(.25f-.04f*kn)*s*pt);}
 case M_SAIDA:{float g=1.5f;*emi=v(.05f*g,.85f*g,.25f*g);return v(.1f,.5f,.2f);}
 case M_LAMP:{float g=q.l[a]*1.7f;*emi=v(g,g*.9f,g*.7f);return v(.7f,.7f,.68f);}
 case M_JAN:{if(fabsf(p.z-ZW)>.03f&&n.z<-.5f){float yw=y-1.4f-1.35f;if(fabsf(p.x)<.02f||fabsf(yw)<.02f||fabsf(p.x)>.35f||fabsf(yw)>.47f)return v(.28f,.28f,.27f);float k=q.fogo;V f=v(q.fh<.33f?1:.3f,q.fh>.33f&&q.fh<.66f?1:.35f,q.fh>.66f?1:.3f);float sk=.03f+.02f*fbm(p.x*3,y*3);
    float cid=y>1.4f+.9f&&y<1.4f+1.1f&&h3((int)(p.x*90),(int)(y*90),a)>.86f?.3f*h3((int)(p.x*90),(int)(y*90),7):0;*emi=add(v(sk*.25f+cid,sk*.35f+cid*.75f,sk*.8f+cid*.4f),mul(f,k*.35f));return v(0,0,0);}
  return v(.3f,.3f,.3f);}
 }return v(.3f,.3f,.3f);}
static V cena(V o,V d,unsigned sx,unsigned sy){int m;float t=marcha(o,d,32.f,&m);if(!m)return v(0,0,0);V p=add(o,mul(d,t));V n=normal(p);
 V e;float es;V a=cor(p,n,m,&e,&es);int k;float ao=.4f+.6f*cl(mapa(add(p,mul(n,.06f)),&k)/.06f,0,1);V c=v(.004f,.005f,.007f);
 int na=andar(p.y);
 for(int f=na-1;f<=na+1;f++){if(f<0||f>=NF)continue;
  // a luz do sensor do andar f (laje de cima bloqueia quem está acima dela)
  if(q.l[f]>0){V L=v(-.7f,f*FH+2.36f,-ZW+.15f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);float vis=1;
   if(p.y>f*FH+2.6f)vis=.25f;if(p.y<f*FH-.05f)vis=.15f;
   V h=nor(sub(l_,d));float sp=es>0?powf(mx(dot(n,h),0),30)*es*.5f:0;float at=q.l[f]*3.6f/(1+D*D*.45f);c=add(c,mul(v(1,.88f,.66f),(nl+sp)*at*vis));}
  // a placa verde de saída
  {V L=v(.65f,f*FH+2.25f,-ZW+.1f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);float vis=(p.y>f*FH+2.6f||p.y<f*FH-.05f)?.2f:1;c=add(c,mul(v(.1f,1,.35f),nl*.22f*vis/(1+D*D*1.0f)));}
  // o luar (e os fogos) pela janela do patamar do meio
  {V L=v(0,f*FH+1.4f+1.35f,ZW-.2f);V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);float vis=(p.y<f*FH+1.3f&&p.z>ZL)?.1f:1;
   V co=add(v(.35f,.45f,.9f),mul(v(q.fh<.33f?1:.2f,q.fh>.33f&&q.fh<.66f?1:.2f,q.fh>.66f?1:.2f),q.fogo*2.2f));c=add(c,mul(co,nl*.22f*vis/(1+D*D*.7f)));}}
 c=v(c.x*a.x,c.y*a.y,c.z*a.z);c=add(mul(c,ao),e);if(m==M_PELE){float rim=ss(.0f,.45f,fabsf(dot(n,d)));c=mul(c,.25f+.75f*rim);}
 return c;}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,i,j);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
