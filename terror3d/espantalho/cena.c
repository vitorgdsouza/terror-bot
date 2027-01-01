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
typedef struct{float t,cx,cy,cz,yaw,pitch,roll,fov,lua,lant,ang,solto,ex,ez,eang,incl,mexe,mz,grao,vento,hy;}P;
#define NP 21
static P q;
enum{M_CHAO=1,M_MILHO,M_MOURAO,M_ARAME,M_TABUA,M_MADEIRA,M_SACO,M_CHAPEU,M_CAMISA,M_PALHA,M_CORDA,M_PE,M_PENDAO,M_ESPIGA};
static unsigned char tx[320*300];static float amostra(float u,float w,int y0,int hh){int x=cl(u*320,0,319),y=y0+cl(w*hh,0,hh-1);return tx[y*320+x]/255.f;}
#define SX 3.2f
#define SZ 7.0f
#define TZ 5.0f
static V FW;   // para onde a câmera (e a lanterna) aponta
// ---------- o milharal: duas fileiras de pés na beira (caule, folhas caídas, espiga, pendão) e a massa escura atrás ----------
static float borda_d(float z){return 2.3f+1.9f*expf(-(z-SZ)*(z-SZ)/5.5f);}   // a clareira do espantalho
static float baixa(float z,float x){return x>0?1-.3f*expf(-(z-SZ)*(z-SZ)/3.f):1;}   // atrás da cruz o milho é mais baixo (a cruz fica contra o céu)
static float milho(V p){float w=q.t*1.3f*q.vento;
 float on=.1f*ns(p.y*2.2f,p.z*1.6f-w)+.05f*ns(p.y*7.f,p.z*6.f-w*2.2f);
 float d;
 if(p.x>0)d=borda_d(p.z)+.85f+on-p.x;else d=p.x-(-2.85f-on);
 float top=(2.1f+.25f*ns(p.z*1.3f,p.x*1.3f)+.15f*ns(p.z*6.f-w,p.x*6.f))*baixa(p.z,p.x);
 return mx(d,p.y-top)*.6f;}
static float pe(V p,float bx,float bz,float h,int id,int*m){
 float dx=p.x-bx,dz=p.z-bz;float r2=dx*dx+dz*dz;if(r2>.9f*.9f)return sqrtf(r2)-.8f;if(p.y>h+.45f)return p.y-h-.35f;
 float fase=q.t*1.3f*q.vento+bz*.7f+id*.37f;float sw=.05f*sinf(fase)+.02f*sinf(fase*2.3f);float swx=.02f*sinf(fase*.8f+1);
 float fora=0;if(bx<0&&q.mexe>0){fora=q.mexe*expf(-(bz-q.mz)*(bz-q.mz)/.45f);sw+=fora*.32f*sinf(q.t*8.5f+bz*2.5f);swx+=fora*(.22f+.08f*sinf(q.t*11+id));}   // fora do ritmo: alguém passando por dentro
 float k=p.y/h;k=k*k;V c=v(p.x-swx*k,p.y,p.z-sw*k);
 float d=cap(c,v(bx,0,bz),v(bx,h,bz),.02f-.008f*k);*m=M_PE;
 float hs=h/2.5f;
 for(int j=0;j<4;j++){float y=(.45f+.42f*j)*hs;float a=id*1.7f+j*2.4f;V dir=v(cosf(a),0,sinf(a));float L=(.55f-.06f*j)*(.8f+.4f*h3(id,j,5));
  V n0=v(bx,y,bz),m1=add(n0,add(mul(dir,L*.45f),v(0,.15f,0))),t1=add(n0,add(mul(dir,L),v(0,-.1f-.12f*h3(id,j,6)+.03f*sinf(q.t*4+j+id),0)));
  V t2=add(t1,add(mul(dir,L*.25f),v(0,-.18f,0)));float e=mn(mn(cap(c,n0,m1,.015f),cap(c,m1,t1,.011f)),cap(c,t1,t2,.006f));if(e<d){d=e;*m=M_PE;}}
 {float a=id*2.9f;V dir=v(cosf(a),0,sinf(a));V e0=add(v(bx,1.05f*hs,bz),mul(dir,.045f));float e=cap(c,e0,add(e0,add(mul(dir,.05f),v(0,.16f,0))),.03f);if(e<d){d=e;*m=M_ESPIGA;}}   // a espiga
 for(int j=0;j<4;j++){float a=id+j*1.6f;V t0=v(bx,h,bz);float e=cap(c,t0,add(t0,v(.08f*cosf(a),.2f+.05f*j,.08f*sinf(a))),.005f);if(e<d){d=e;*m=M_PENDAO;}}   // o pendão
 return d;}
static float milharal(V p,int*m){float d=1e9;int k;
 if(p.x>0){float B=borda_d(p.z);if(p.x<B-1.1f)return (B-.9f-p.x)*.6f;
  for(int r=0;r<2;r++){float S=.55f,o=r*.27f;int c0=(int)floorf((p.z+o)/S+.5f);for(int cc=c0-1;cc<=c0+1;cc++){int id=cc*2+r+100;float bz=cc*S-o+.12f*(h3(id,1,1)-.5f);float bx=borda_d(bz)+.12f+r*.42f+.1f*h3(id,2,1);
    float h=(2.3f+.45f*h3(id,3,1))*baixa(bz,1);float e=pe(p,bx,bz,h,id,&k);if(e<d){d=e;*m=k;}}}}
 else{if(p.x>-.7f)return (p.x+.75f)*.6f;
  for(int r=0;r<2;r++){float S=.55f,o=r*.27f;int c0=(int)floorf((p.z+o)/S+.5f);for(int cc=c0-1;cc<=c0+1;cc++){int id=cc*2+r+500;float bz=cc*S-o+.12f*(h3(id,1,1)-.5f);float bx=-2.05f-r*.42f-.1f*h3(id,2,1);
    float h=2.3f+.45f*h3(id,3,1);float e=pe(p,bx,bz,h,id,&k);if(e<d){d=e;*m=k;}}}}
 return d;}
// ---------- o espantalho (coordenadas dele: pés na origem, frente = +x) ----------
static V loc(V p,float x0,float z0,float a){V c=sub(p,v(x0,0,z0));float ca=cosf(a),sa=sinf(a);return v(c.x*ca+c.z*sa,c.y,-c.x*sa+c.z*ca);}
static V hloc(V c){V h=sub(c,v(0,2.0f,0));float cy=cosf(q.hy),sy=sinf(q.hy);h=v(h.x*cy+h.z*sy,h.y,-h.x*sy+h.z*cy);float ci=cosf(q.incl),si=sinf(q.incl);return v(h.x,h.y*ci-h.z*si,h.y*si+h.z*ci);}
static float cabeca(V c,int*m){   // o saco de pano franzido e amarrado, e o chapéu; vira (q.hy) e inclina (q.incl) no pescoço
 V h=hloc(c);float an=atan2f(h.z,h.x);
 float fr=ss(.16f,.0f,h.y)*(.014f*sinf(an*11+1.3f*ns(h.y*20,an))+.006f*sinf(an*23));   // o franzido perto da corda
 float d=elip(sub(h,v(0,.2f,0)),v(.15f,.19f,.16f))+.012f*ns(h.x*9+h.y*7,h.z*9)-.006f+fr;*m=M_SACO;
 float e=cap(h,v(0,-.05f,0),v(0,.07f,0),.055f)+fr*1.5f;d=smin(d,e,.05f);
 e=len(v(len(v(h.x,0,h.z))-.06f,h.y-.03f,0))-.014f;if(e<d){d=e;*m=M_CORDA;}   // a corda amarrando o pescoço
 e=mn(cap(h,v(.06f,.03f,.01f),v(.09f,-.09f,.03f),.007f),cap(h,v(.06f,.03f,-.01f),v(.08f,-.07f,-.04f),.007f));if(e<d){d=e;*m=M_CORDA;}   // as pontas do nó
 float r=len(v(h.x-.015f,0,h.z));float dy=h.y-(.37f-.07f*r*r+.025f*sinf(q.t*2.1f+h.z*3)*r);e=mx(r-.31f+.018f*ns(an*4+9,h.y*3),fabsf(dy)-.012f)*.8f;if(e<d){d=e;*m=M_CHAPEU;}
 e=mx(len(v(h.x-.015f,0,h.z))-.125f+.08f*(h.y-.37f),fabsf(h.y-.44f)-.075f);if(e<d){d=e;*m=M_CHAPEU;}
 return d;}
static float espeta(V c,V o,V dir,float l,int n,int sd){float d=1e9;for(int k=0;k<n;k++){V r=v(h3(k,sd,1)-.5f,h3(k,sd,2)-.5f,h3(k,sd,3)-.5f);V b=add(o,mul(nor(add(dir,mul(r,1.1f))),l*(.6f+.7f*h3(k,sd,4))));d=mn(d,cap(c,add(o,mul(r,.04f)),b,.0045f));}return d;}   // pontas de palha espetadas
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
  {V s=sub(c,v(.45f,0,.05f));float dob=.025f*sinf(s.x*16+2*sinf(s.z*9))*ss(.3f,.0f,fabsf(s.z-.05f))+.02f*ns(s.x*8,s.z*8);
   e=mx(elip(sub(s,v(0,.02f,0)),v(.27f,.035f,.22f))-dob*.5f,-s.y);if(e<d){d=e;*m=M_CAMISA;}   // o corpo da camisa amarfanhado
   float tw=.015f*sinf(atan2f(s.y-.04f,s.z)*3+s.x*40);e=mn(cap(s,v(.1f,.045f,.2f),v(.26f,.05f,.42f),.04f),cap(s,v(.26f,.05f,.42f),v(.48f,.035f,.5f),.034f))+tw;if(e<d){d=e;*m=M_CAMISA;}   // a manga torcida
   e=cap(s,v(-.05f,.04f,-.22f),v(-.2f,.08f,.02f),.035f)+.01f*sinf(s.x*30);if(e<d){d=e;*m=M_CAMISA;}   // outra manga dobrada por baixo
   e=len(v(len(v(s.x+.27f,0,s.z-.02f))-.07f,s.y-.07f,0))-.022f;if(e<d){d=e;*m=M_CAMISA;}}   // a gola
 }
 return d;}
static float bicho(V p,int*m){   // fora da cruz: feixes de palha amarrados, galhos no lugar dos braços e o saco
 *m=M_PALHA;V c=loc(p,q.ex,q.ez,q.eang);float bb=len(sub(c,v(0,1.2f,0)))-1.55f;if(bb>.1f)return bb;
 float d=1e9,e;
 for(int k=0;k<18;k++){float a=k*.349f+.25f*h3(k,1,9);float ca=cosf(a),sa=sinf(a);float rk=.75f+.3f*h3(k,5,9);   // os feixes do tronco, finos e tortos
  V o=v(.035f*ca*rk,1.9f-.04f*h3(k,6,9),.05f*sa*rk),m_=v(.1f*ca*rk,1.62f,.17f*sa*rk),w=v(.075f*ca*rk+.02f*(h3(k,2,9)-.5f),1.19f,.125f*sa*rk),f=v(.15f*ca*rk,.76f+.1f*h3(k,3,9),.23f*sa*rk);
  float rr=.024f+.008f*h3(k,4,9);e=mn(mn(cap(c,o,m_,rr*.8f),cap(c,m_,w,rr)),cap(c,w,f,rr*.85f));if(e<d)d=e;}
 d+=.007f*ns(atan2f(c.z,c.x)*14,c.y*22)-.0035f;
 {float ee=1e9;for(int k=0;k<34;k++){float a=h3(k,11,1)*6.283f,y=.85f+.95f*h3(k,12,1);float ca=cosf(a),sa=sinf(a);V o=v(.08f*ca,y,.13f*sa);V b=add(o,v(.09f*ca+.03f*(h3(k,13,1)-.5f),.05f*(h3(k,14,1)-.6f),.13f*sa));ee=mn(ee,cap(c,o,b,.004f));}if(ee<d)d=ee;}   // fios soltos espetados pelo corpo todo
 e=cap(c,v(0,1.72f,0),v(0,1.98f,0),.045f);d=smin(d,e,.03f);
 for(int s=-1;s<=1;s+=2){e=cap(c,v(.0f,.82f,s*.09f),v(.02f,.05f,s*.13f),.05f)+.006f*sinf(c.y*60);if(e<d)d=e;}   // as pernas, palha amarrada
 *m=M_PALHA;
 e=espeta(c,v(0,1.85f,0),v(0,.6f,0),.14f,14,1);if(e<d){d=e;*m=M_PALHA;}   // a gola espetada
 e=espeta(c,v(0,.8f,0),v(0,-.7f,0),.16f,16,2);if(e<d){d=e;*m=M_PALHA;}    // a barra
 for(int s=-1;s<=1;s+=2){e=espeta(c,v(0,1.76f,s*.2f),v(.3f,.2f,s*1.f),.13f,8,3+s);if(e<d){d=e;*m=M_PALHA;}   // saindo dos ombros
  e=espeta(c,v(.02f,.06f,s*.13f),v(.4f,-.3f,s*.4f),.1f,6,6+s);if(e<d){d=e;*m=M_PALHA;}}
 int k;e=cabeca(c,&k);if(e<d){d=e;*m=k;}
 for(int j=0;j<1;j++){float y=1.2f;e=mx(elip(sub(c,v(0,y,0)),v(.115f-.02f*j,.5f,.19f-.03f*j)),fabsf(c.y-y)-.018f);if(e<d){d=e;*m=M_CORDA;}}   // as cordas
 for(int s=-1;s<=1;s+=2){float bal=.015f*sinf(q.t*2.3f+s);V o=v(0,1.74f,s*.2f),j=v(.18f,1.5f,s*.36f),f=v(.4f,1.42f,s*.33f+bal);   // os braços: galho torto com gravetos
  float nd=.003f*sinf(len(sub(c,o))*90);e=mn(cap(c,o,j,.017f+nd),cap(c,j,f,.013f+nd));
  e=mn(e,cap(c,j,add(j,v(.02f,.1f,s*.08f)),.006f));
  for(int g=0;g<4;g++){V t=add(f,v(.12f+.04f*h3(g,s+5,1),-.08f+.055f*g,s*(.06f*(g-1.5f))));V t2=add(t,v(.05f,-.03f+.02f*g,s*.02f));e=mn(e,mn(cap(c,f,t,.006f),cap(c,t,t2,.004f)));}
  if(e<d){d=e;*m=M_MADEIRA;}}
 return d;}
static float mapa(V p,int*m){float d=p.y;*m=M_CHAO;
 float e=milho(p);if(e<d){d=e;*m=M_MILHO;}
 {int k;e=milharal(p,&k);if(e<d){d=e;*m=k;}}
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
 if(h3((int)floorf(d.x*260+777),(int)floorf(d.y*260+555),(int)floorf(d.z*260+333))>.9975f&&d.y>.1f)c=add(c,mul(v(.5f,.5f,.6f),1-nv));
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
   float fd=.6f+.5f*ns(zz*13-w*2,p.y*11);a=mul(v(.07f,.11f,.05f),(.25f+.9f*mx(fo,talo*.7f))*fd*(1-.75f*bu));
   float topo=ss(2.2f,2.7f,p.y);a=add(mul(a,1-topo*.5f),mul(v(.28f,.25f,.12f),topo*.5f*fd));es=.15f;break;}   // as pontas secas, pendões
  case M_PE:{float s=.6f+.5f*ns(p.y*9,(p.x+p.z)*9);float fora=(p.x<0&&q.mexe>0)?q.mexe*expf(-(p.z-q.mz)*(p.z-q.mz)/.45f):0;a=mul(v(.16f,.23f,.1f),s*(1+1.3f*fora));es=.35f;break;}
  case M_ESPIGA:{float s=.7f+.3f*ns(p.y*40,p.x*40+p.z*40);a=v(.38f*s,.36f*s,.2f*s);es=.2f;break;}
  case M_PENDAO:a=v(.5f,.42f,.22f);break;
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
  case M_SACO:{float s=.7f+.3f*ns(p.y*60,(p.x+p.z)*60);float tr=.85f+.15f*sinf(p.x*500+p.z*500)*sinf(p.y*500);float mancha=.75f+.35f*ns(p.x*12+p.z*12,p.y*12);a=v(.46f*s*tr*mancha,.39f*s*tr*mancha,.29f*s*tr*mancha);
   {V c=q.solto>.5f?loc(p,q.ex,q.ez,q.eang):loc(p,SX,SZ,q.ang);V h=hloc(c);
    if(h.x>.06f){float u=(h.z+.14f)/.28f,w=(h.y-.17f)/.06f+.5f;if(u>0&&u<1&&w>0&&w<1){float k=amostra(u,w,220,80);a=mul(a,1-.85f*k);}   // a costura atravessando a frente
     if(fabsf(h.z)<.012f&&h.y>.2f&&h.y<.33f&&fmodf(h.y+80,.03f)<.018f)a=mul(a,.2f);}}
   break;}
  case M_CHAPEU:{float s=.75f+.25f*ns(p.x*70+p.z*70,p.y*30);float tr=(fabsf(fmodf(atan2f(p.z-SZ,p.x-SX)*20+80,1.f)-.5f)<.2f)?.8f:1;a=v(.55f*s*tr,.45f*s*tr,.25f*s*tr);break;}
  case M_PALHA:{float an=atan2f(p.z-q.ez,p.x-q.ex);float s=.4f+.35f*ns(an*90,p.y*4)+.3f*ns(an*11,p.y*9);a=v(.3f*s,.25f*s,.13f*s);if(q.solto>.5f&&p.y<1.85f&&len(v(p.x-q.ex,0,p.z-q.ez))<.6f)a=mul(a,.45f+.55f*ss(1.5f,1.85f,p.y));es=.15f;break;}
  case M_CORDA:a=v(.3f,.26f,.18f);break;
 }
 V c=mul(v(.035f,.04f,.055f),.55f+.45f*n.y);   // o céu da noite
 {float nl=mx(dot(n,MD),0);V h=nor(sub(MD,d));float sp=es>0?powf(mx(dot(n,h),0),30)*es*.3f:0;c=add(c,mul(v(.42f,.48f,.62f),(nl+sp)*q.lua*.55f));}   // a lua
 if(q.lant>0){V l_=sub(o,p);float D=len(l_);l_=mul(l_,1/D);float co=-dot(l_,FW);float cone=ss(.86f,.965f,co)*(.55f+.45f*ss(.95f,.99f,co));float nl=mx(dot(n,l_),0)*.85f+.15f;
  c=add(c,mul(v(1.f,.86f,.64f),q.lant*cone*nl*1.5f/(.25f+D*D)));}   // a sua lanterna
 float ao;{int k;ao=.5f+.5f*cl(mapa(add(p,mul(n,.08f)),&k)/.08f,0,1);}
 V col=add(mul(vm(c,a),ao),e);float fg=1-expf(-t*.07f);return add(mul(col,1-fg),mul(v(.025f,.03f,.042f),fg*(.6f+.4f*q.lua)));}
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);FILE*f=fopen(a[3],"rb");if(f){if(fread(tx,1,sizeof tx,f)){}fclose(f);}unsigned char*b=malloc(W*H*3);float x[NP];
 MD=nor(v(.56f,.27f,-.79f));
 for(;;){for(int i=0;i<NP;i++)if(scanf("%f",x+i)!=1)return 0;memcpy(&q,x,sizeof q);
  V F=v(sinf(q.yaw)*cosf(q.pitch),sinf(q.pitch),cosf(q.yaw)*cosf(q.pitch)),R=nor(v(cosf(q.yaw),0,-sinf(q.yaw))),U=v(F.y*R.z-F.z*R.y,F.z*R.x-F.x*R.z,F.x*R.y-F.y*R.x);if(U.y<0)U=mul(U,-1);FW=F;
  float cr=cosf(q.roll),sr=sinf(q.roll);V O=v(q.cx,q.cy,q.cz);V RR=add(mul(R,cr),mul(U,sr)),UU=sub(mul(U,cr),mul(R,sr));float k=tanf(q.fov*.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){float u=(2*(i+.5f)-W)/H*k,w=(H-2*(j+.5f))/H*k;V d=nor(add(F,add(mul(RR,u),mul(UU,w))));V s=cena(O,d,i,j);float vg=1-.5f*powf((u*u+w*w)/(k*k*1.3f),1.2f);
   float g=(h3(i,j,(int)(q.t*24)+3)-.5f)*q.grao;float*pp=&s.x;for(int z=0;z<3;z++){float y=pp[z]*vg*1.55f;y=y*(2.51f*y+.03f)/(y*(2.43f*y+.59f)+.14f);y=powf(cl(y,0,1),.4545f)+g;b[(j*W+i)*3+z]=(unsigned char)(cl(y,0,1)*255);}}
  fwrite(b,1,W*H*3,stdout);fflush(stdout);}}
