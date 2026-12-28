// O OLHO MÁGICO: animação 3D própria do Você Escaparia? (raymarching de formas, sem imagem colada).
// gcc -O3 -march=native -ffast-math -fopenmp cena.c -lm -o cena ; ./cena W H bilhete < quadros.txt > rgb24
// Lugar: o hall de um apartamento, a porta com o olho mágico e o corredor do prédio lá fora (visto pela lente).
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
static inline float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return lerp(b,a,h)-k*h*(1-h);}
// parâmetros do quadro (a ordem é a mesma de K em filme.py)
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov, olho,iris,treme,luzCor,apaga,tom,luzDentro,rosto,palp,luzRosto,grao,fresta,pupila,olhoX,entre;}P;
#define NP 23
static P q;
enum{M_PISO=1,M_PAR,M_TETO,M_PORTA,M_NOTA,M_FITA,M_MACA,M_LATAO,M_LENTE,M_CPISO,M_CPAR,M_CTETO,M_TUBO,M_CPORTA,M_JANELA,M_EXT,M_PELE,M_OLHO,M_RODAPE};
#define LZ .066f   // a lente, do lado de fora da porta
static const V CE={0,1.55f,.13f}; static const float RE=.036f;
static float rosto(V p,int*m){ // alguém colado no olho mágico: só pele e um olho grande
 V c=sub(p,v(0,1.50f,.90f));float d=(len(v(c.x/1.05f,c.y,c.z))-.80f);if(d>.08f){*m=M_PELE;return d;}
 d+=.003f*(ns(p.x*50,p.y*50)-.5f)+.0006f*fbm(p.x*200,p.y*200+p.z*40);
 float so=len(sub(p,CE))-(RE+.005f);d=mx(d,-so); // órbita
 for(int s=-1;s<=1;s+=2)d=smin(d,len(sub(p,v(s*.052f,1.60f,.14f)))-.028f,.025f); // maçãs e sobrancelha tortas
 d=smin(d,len(sub(p,v(0,1.605f,.135f)))-.03f,.03f);
 *m=M_PELE;
 V e=sub(p,CE);float bo=len(e)-RE;
 float lid=len(e)-(RE+.0035f);float corte=lerp(-RE*.25f,RE*.42f,q.palp);lid=mx(fabsf(lid)-.0045f,corte-e.y); // pálpebra que sobe
 lid=mx(lid,e.z-.006f);
 float lid2=len(e)-(RE+.003f);lid2=mx(fabsf(lid2)-.0035f,e.y-lerp(-RE*.25f,-RE*.55f,q.palp));lid2=mx(lid2,e.z-.004f);lid=mn(lid,lid2);
 if(bo<d){d=bo;*m=M_OLHO;} if(lid<d){d=lid;*m=M_PELE;}
 return d;}
static float mapa(V p,int*m){float d=1e9,e;*m=0;
 if(p.z<.01f){ // dentro: o hall
  d=mn(.82f-p.x,p.x+.82f);*m=M_PAR;e=p.y;if(e<d){d=e;*m=M_PISO;}e=2.5f-p.y;if(e<d){d=e;*m=M_TETO;}e=p.z+4.2f;if(e<d){d=e;*m=M_PAR;}
  e=mx(mn(.82f-p.x,p.x+.82f)-.012f,p.y-.1f);if(e<d){d=e;*m=M_RODAPE;}
 }
 // parede da porta (z de 0 a .05) com o vão
 e=mx(fabsf(p.z-.025f)-.025f,-mx(fabsf(p.x)-.47f,p.y-2.12f));if(e<d){d=e;*m=M_PAR;}
 e=mx(fabsf(p.z+.008f)-.012f,mx(-mx(fabsf(p.x)-.47f,p.y-2.12f),mx(fabsf(p.x)-.55f,p.y-2.2f)));if(e<d){d=e;*m=M_RODAPE;} // batente
 {float tz=q.treme;e=box(sub(p,v(0,1.08f,.025f+tz)),v(.455f,1.04f,.025f));e=mx(e,-(len(v(p.x,p.y-1.55f,0))-.007f));if(e<d){d=e;*m=M_PORTA;}
  if(p.z<.02f){
   e=cap(p,v(.30f,1.0f,-.045f+tz),v(.40f,1.0f,-.045f+tz),.011f);e=mn(e,cap(p,v(.38f,1.0f,-.0f+tz),v(.38f,1.0f,-.045f+tz),.012f));e=mn(e,box(sub(p,v(.38f,1.05f,-.004f+tz)),v(.022f,.09f,.004f)));
   e=mn(e,cap(p,v(.38f,1.2f,tz),v(.38f,1.2f,-.022f+tz),.016f));if(e<d){d=e;*m=M_LATAO;}
   e=cap(p,v(0,1.55f,.0f+tz),v(0,1.55f,-.016f+tz),.0135f);e=mx(e,-(len(sub(p,v(0,1.55f,-.03f+tz)))-.0185f));if(e<d){d=e;*m=M_LATAO;}
   e=mx(len(sub(p,v(0,1.55f,-.0145f+tz)))-.0085f,p.z-(-.004f+tz));if(e<d){d=e;*m=M_LENTE;}
   e=box(sub(p,v(.0f,1.21f,-.0016f+tz)),v(.085f,.115f,.0008f));if(e<d){d=e;*m=M_NOTA;}
   e=box(sub(p,v(-.06f,1.325f,-.0024f+tz)),v(.035f,.012f,.0012f));if(e<d){d=e;*m=M_FITA;}
   e=box(sub(p,v(.065f,1.322f,-.0024f+tz)),v(.035f,.012f,.0012f));if(e<d){d=e;*m=M_FITA;}
  }}
 if(p.z>.05f){ // fora: o corredor do prédio
  float c=1.15f-fabsf(p.x);int cm=M_CPAR;
  float zz=p.z-3.2f-roundf(cl((p.z-3.2f)/3.4f,0,2))*3.4f;float rb=box(v(fabsf(p.x)-1.175f,p.y-1.05f,zz),v(.025f,1.05f,.46f));
  c=mx(c,-rb);if(fabsf(p.x)>1.17f&&fabsf(zz)<.46f&&p.y<2.1f)cm=M_CPORTA;
  if(c<d){d=c;*m=cm;}
  e=p.y;if(e<d){d=e;*m=M_CPISO;}e=2.62f-p.y;if(e<d){d=e;*m=M_CTETO;}
  e=12.2f-p.z;{float jw=mx(fabsf(p.x)-.5f,fabsf(p.y-1.55f)-.55f);if(jw<0)e=12.35f-p.z;}if(e<d){d=e;*m=(p.z>12.25f)?M_JANELA:M_CPAR;}
  for(int i=0;i<4;i++){e=len(sub(p,v(0,2.50f,1.6f+i*3.2f)))-.10f;e=mn(e,cap(p,v(0,2.62f,1.6f+i*3.2f),v(0,2.58f,1.6f+i*3.2f),.05f));if(e<d){d=e;*m=M_TUBO;}}
  e=box(sub(p,v(1.10f,1.25f,4.9f)),v(.05f,.24f,.16f));if(e<d){d=e;*m=M_EXT;}
  if(q.rosto>.5f&&p.z<.7f){int k;e=rosto(p,&k);if(e<d){d=e;*m=k;}}
 }
 return d;}
static V normal(V p){float e=.0007f;int m;float d=mapa(p,&m);return nor(v(mapa(v(p.x+e,p.y,p.z),&m)-d,mapa(v(p.x,p.y+e,p.z),&m)-d,mapa(v(p.x,p.y,p.z+e),&m)-d));}
static float marcha(V o,V d,float mxd,int*m){float t=.004f;for(int i=0;i<170;i++){V p=add(o,mul(d,t));int k;float s=mapa(p,&k);if(s<.0005f*(1+t*2)){*m=k;return t;}t+=s*.85f;if(t>mxd)break;}*m=0;return mxd;}
static float sombra(V p,V l){V d=sub(l,p);float L=len(d);d=mul(d,1/L);float r=1,t=.03f;for(int i=0;i<40&&t<L-.1f;i++){int k;float h=mapa(add(p,mul(d,t)),&k);if(k==M_TUBO){t+=.12f;continue;}if(h<.002f)return 0;r=mn(r,10*h/t);t+=cl(h,.02f,.4f);}return r;}
static unsigned char nt[320*440];static float amostra(float u,float w){int x=cl(u*320,0,319),y=cl(w*440,0,439);return nt[y*320+x]/255.f;}
static float tubo(int i){ // quanto o tubo i (0 = o mais perto da porta) está aceso
 float on=q.luzCor;if(q.apaga>0&&i>=4-(int)q.apaga)on=0;if(q.apaga>0&&i==4-(int)ceilf(q.apaga)&&q.apaga!=floorf(q.apaga))on*=h3((int)(q.t*20),i,4)>.5f?1:.1f;
 on*=(h3((int)(q.t*13),i,9)<q.tom?.15f:1);return on;}
static V cor(V p,V n,int m,V*emi,float*esp){*emi=v(0,0,0);*esp=0;switch(m){
 case M_PISO:{float s=.75f+.35f*fbm(p.x*2,p.z*14);float tab=fabsf(fmodf(p.x+20,.14f)-.07f)<.003f?.55f:1;*esp=.3f;{float gl=mn(q.fresta,1.f)*(tubo(0)*.8f+tubo(1)*.2f)*expf(p.z*7)*ss(.62f,.3f,fabsf(p.x))*.5f;if(q.fresta>1.5f){float pe=mn(fabsf(p.x-.13f),fabsf(p.x+.11f));gl*=ss(.035f,.07f,pe+.02f*fbm(p.z*30,1));}*emi=v(gl*.8f,gl*.9f,gl*.8f);}return v(.26f*s*tab,.15f*s*tab,.08f*s*tab);}
 case M_PAR:{float s=.78f+.3f*fbm(p.x*3+p.z*3,p.y*3);return v(.36f*s,.37f*s,.40f*s);}
 case M_RODAPE:return v(.30f,.28f,.25f);
 case M_TETO:return v(.33f,.33f,.34f);
 case M_PORTA:{float s=.8f+.25f*fbm(p.x*2,p.y*26);float X=fabsf(p.x),Y=p.y;int pain=(X>.08f&&X<.38f)&&((Y>1.25f&&Y<1.95f)||(Y>.22f&&Y<.95f));float b=pain?.82f:1;if(pain&&(fabsf(X-.08f)<.012f||fabsf(X-.38f)<.012f))b=.6f;*esp=.25f;return v(.25f*s*b,.13f*s*b,.07f*s*b);}
 case M_NOTA:{float u=(p.x+.085f)/.17f,w=1-(p.y-1.21f+.115f)/.23f;float k=amostra(u,w);float a=.85f+.15f*ns(p.x*80,p.y*80);return v(.82f*k*a,.76f*k*a,.56f*k*a);}
 case M_FITA:*esp=.8f;return v(.62f,.55f,.28f);
 case M_LATAO:*esp=1.2f;return v(.42f,.32f,.14f);
 case M_LENTE:{float l=0;for(int i=0;i<2;i++)l+=tubo(i);*emi=v(.05f*l,.06f*l,.05f*l);*esp=1;return v(.02f,.02f,.03f);}
 case M_CPISO:{float s=.8f+.3f*fbm(p.x*9,p.z*9);float bo=fabsf(p.x)>.8f?.55f:1;float lo=(fabsf(fmodf(p.z+40,.6f)-.3f)<.025f&&fabsf(p.x)<.8f)?1.5f:1;return v(.30f*s*bo*lo,.06f*s*bo*lo,.05f*s*bo);}
 case M_CPAR:{float s=.75f+.35f*fbm(p.z*1.4f+3,p.y*1.6f);if(p.y<1.0f){float lin=p.y>.96f?.6f:(fabsf(fmodf(p.z+40,.25f)-.125f)<.006f?.6f:1);*esp=.3f;return v(.26f*s*lin,.14f*s*lin,.07f*s*lin);}float li=fabsf(fmodf(p.z+40,.18f)-.09f)<.02f?.85f:1;float man=ss(.55f,.82f,fbm(p.z*.6f+9,p.y*.4f))*.4f;return v(.55f*s*li*(1-man),.45f*s*li*(1-man),.30f*s*li*(1-man));}
 case M_CTETO:{float s=.7f+.4f*fbm(p.x*2,p.z*2);return v(.40f*s,.40f*s,.37f*s);}
 case M_TUBO:{int i=(int)cl(roundf((p.z-1.6f)/3.2f),0,3);float on=tubo(i);if(p.y>2.585f)return v(.1f,.08f,.05f);*emi=v(2.6f*on,1.9f*on,1.0f*on);return v(.5f,.45f,.35f);}
 case M_CPORTA:{float zz=p.z-3.2f-roundf(cl((p.z-3.2f)/3.4f,0,2))*3.4f;if(p.x<0&&p.z>9.f&&zz>.46f-.55f*q.entre)return v(0,0,0);float s=.8f+.3f*fbm(p.z*2,p.y*7);*esp=.2f;if(fabsf(p.y-1.62f)<.05f&&fabsf(zz)<.07f){*esp=1;return v(.45f,.34f,.12f);}if(fabsf(p.y-1.0f)<.025f&&fabsf(zz-.36f)<.025f){*esp=1;return v(.45f,.34f,.12f);}return v(.22f*s,.11f*s,.06f*s);}
 case M_JANELA:{float gr=(fabsf(p.x)<.012f||fabsf(p.y-1.55f)<.012f)?.1f:1;*emi=v(.16f*gr,.24f*gr,.45f*gr);return v(0,0,0);}
 case M_EXT:{float vid=fabsf(p.z-4.9f)<.12f&&fabsf(p.y-1.25f)<.19f?.6f:1;*esp=.6f;return v(.50f*vid,.04f,.03f);}
 case M_PELE:{V ee=sub(p,CE);if(len(ee)<RE+.008f&&ee.z<.004f){float c1=lerp(-RE*.25f,RE*.42f,q.palp),c2=lerp(-RE*.25f,-RE*.55f,q.palp);if((ee.y-c1)>0&&(ee.y-c1)<.0012f&&ns(ee.x*900,3)>.35f)return v(.02f,.015f,.01f);}float s=.8f+.2f*fbm(p.x*40,p.y*40+p.z*20)+.1f*(ns(p.x*400,p.y*400)-.5f);float ve=ss(.47f,.5f,fbm(p.x*90+3,p.y*70))*(1-ss(.5f,.53f,fbm(p.x*90+3,p.y*70)));*esp=.35f;return v(.62f*s*(1-.25f*ve),.45f*s*(1-.35f*ve),.36f*s*(1-.35f*ve));}
 case M_OLHO:{V e=nor(sub(p,CE));V alvo=nor(v(q.olhoX,0,-1));float a=acosf(cl(dot(e,alvo),-1,1));float pu=.11f*q.pupila;*esp=2.0f;
   if(a<pu){*esp=3;return v(.004f,.004f,.004f);}
   if(a<.31f){float ang=atan2f(e.y,e.x);float f=.5f*ns(ang*14,a*8)+.5f*ns(ang*40,a*20);float k=.55f+.7f*f;float lim=ss(.24f,.31f,a);k*=1-.7f*lim;float ce=ss(pu+.06f,pu,a);*emi=v(.05f*k*q.luzRosto,.05f*k*q.luzRosto,.03f*k*q.luzRosto);return v(lerp(.42f,.62f,ce)*k,lerp(.44f,.45f,ce)*k,lerp(.30f,.14f,ce)*k);}
   float ve=ss(.48f,.5f,fbm(e.x*30,e.y*30+e.z*20))*(1-ss(.5f,.52f,fbm(e.x*30,e.y*30+e.z*20)))*ss(.6f,1.2f,a);*emi=v(.012f*q.luzRosto,.011f*q.luzRosto,.009f*q.luzRosto);return v(.80f,.76f-.3f*ve,.64f-.3f*ve);}
 }return v(.3f,.3f,.3f);}
static V luz(V p,V n,V vd,V al,float esp,int rapida){V r=v(0,0,0);
 #define ADD(L,C,I,S) {V l_=sub(L,p);float D=len(l_);l_=mul(l_,1/D);float nl=mx(dot(n,l_),0);if(nl>0&&(I)>.004f){float at=(I)/(1+D*D*1.1f);if(at>.002f){float sh=(S)&&!rapida?sombra(add(p,mul(n,.012f)),L):1;V h=nor(sub(l_,vd));float sp=esp>0?powf(mx(dot(n,h),0),30)*esp*.9f:0;float k=at*sh;r=add(r,v((al.x*nl+sp)*k*(C).x,(al.y*nl+sp)*k*(C).y,(al.z*nl+sp)*k*(C).z));}}}
 V branca=v(1,.78f,.48f);
 if(p.z>.04f){for(int i=0;i<4;i++){float z=1.6f+i*3.2f;if(fabsf(p.z-z)>6.5f)continue;float on=tubo(i);if(on<.01f)continue;ADD(v(0,2.36f,z),branca,3.0f*on,fabsf(p.z-z)<3.6f&&p.z>.2f)}
  ADD(v(0,1.6f,11.9f),v(.5f,.65f,1),.9f,0)
  if(q.luzRosto>0){ADD(v(.10f,1.70f,.085f),v(1,.93f,.8f),.30f*q.luzRosto,0) ADD(v(-.10f,1.42f,.08f),v(.6f,.7f,1),.08f*q.luzRosto,0)}}
 else{ ADD(v(-.55f,1.9f,-3.6f),v(.45f,.55f,.95f),1.1f*q.luzDentro,1) // luar da sala, lá atrás
  float fr=mn(q.fresta,1.f)*(tubo(0)*.8f+tubo(1)*.2f);if(fr>.01f&&p.y<.9f){ADD(v(0,.006f,.0f),branca,.22f*fr,0)} }
 return r;}
static V cena(V o,V d,unsigned sx,unsigned sy){int m;float t=marcha(o,d,15.f,&m);if(!m)return v(0,0,0);V p=add(o,mul(d,t));V n=normal(p);
 if(m==M_PELE){V g=v(fbm(p.y*300,p.z*300)-.5f,fbm(p.x*300,p.z*300+5)-.5f,fbm(p.x*300,p.y*300+9)-.5f);n=nor(add(n,mul(g,.06f)));}
 V e;float es;V a=cor(p,n,m,&e,&es);int k;float ao=cl(mapa(add(p,mul(n,.06f)),&k)/.06f,0,1);ao=.4f+.6f*ao;
 V c=luz(p,n,d,a,es,0);float amb=p.z>.04f?.02f*q.luzCor*(1-.22f*q.apaga):.006f+.01f*q.luzDentro;c=add(c,mul(a,amb));c=add(mul(c,ao),e);
 if(m==M_CPISO){V r=sub(d,mul(n,2*dot(d,n)));r=nor(add(r,v((h3(sx,sy,7)-.5f)*.06f,0,(h3(sy,sx,8)-.5f)*.06f)));int mm;float tt=marcha(add(p,mul(n,.02f)),r,13,&mm);if(mm==M_TUBO||mm==M_JANELA){V e2;float s2;cor(add(p,mul(r,tt)),n,mm,&e2,&s2);float fr=.05f+.45f*powf(1-mx(-dot(d,n),0),4);c=add(c,mul(e2,fr));}}
 float f=expf(-mx(t-1.2f,0)*(.05f+.05f*(1-q.luzCor)));return mul(c,f);}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(nt,1,sizeof nt,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);
  float cr=cosf(q.roll),sr=sinf(q.roll);V R2=add(mul(R,cr),mul(U,sr)),U2=sub(mul(U,cr),mul(R,sr));V o=v(q.cx,q.cy,q.cz);float k=tanf(q.fov*.5f);
  float RO=.48f*W,OX=W*.5f,OY=H*.427f;
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){V s;float vg;
   if(q.olho>.5f){ // a lente do olho mágico: olho de peixe redondo
    float u=(i+.5f-OX)/RO,w=(OY-(j+.5f))/RO,r=sqrtf(u*u+w*w);float ir=q.iris;
    if(r>ir){float an=fabsf(r-ir*1.02f);float br=an<.025f?.10f*(1-an/.025f):0;float gl=.012f*ss(1.4f,ir,r);s=v(br*1.3f+gl,br+gl,br*.5f+gl);vg=1;}
    else{float th=r*1.42f;V dl=r>1e-5f?v(u/r*sinf(th),w/r*sinf(th),cosf(th)):v(0,0,1);V d=nor(add(mul(F,dl.z),add(mul(R2,dl.x),mul(U2,dl.y))));
     V o2=add(o,v(0,0,0));s=cena(o2,d,i,j);float ed=ss(.78f,1.0f,r/ir);s=mul(s,1-.75f*ed);s.z*=1+.25f*ed;vg=1;}
   }else{float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(R2,u),mul(U2,w))));s=cena(o,d,i,j);vg=1-.55f*powf((u*u+w*w)/(k*k*1.3f),1.2f);}
   float g=(h3(i,j,(int)(q.t*24))-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
