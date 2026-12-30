import json,wave,subprocess as sp,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;P=json.load(open('planos.json'));F=json.load(open('falas.json'));DUR=661.0;N=int(DUR*SR);R=np.random.default_rng(7)
def le(f):w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
def fl(x,t,f,o=2):return sosfilt(butter(o,np.array(f)/(SR/2),t,output='sos'),x).astype(np.float32)
T_=lambda d:np.arange(int(d*SR))/SR
ru=lambda d:R.normal(0,1,int(d*SR)).astype(np.float32)
nz=lambda x:x/max(1e-9,np.abs(x).max())
def ir(dur,cor,seed):
    r=np.random.default_rng(seed);t=T_(dur);x=r.normal(0,1,len(t))*np.exp(-t*6.9/dur);x=fl(x,'low',cor,1);x=fl(x,'high',120,1);return x/np.sqrt((x**2).sum())
IRS={k:(ir(d,c,s),ir(d,c,s+50)) for k,d,c,s in(('pis',2.6,3800,1),('cor',1.5,4200,2),('rua',.9,5000,3),('hall',3.6,2600,4))}
def rev(x,k,w):  # mono -> estéreo
    x=np.asarray(x,np.float32);o=np.stack([x,x],1);a,b=IRS[k];n=len(x)+len(a)-1;y=np.zeros((n,2),np.float32);y[:len(x)]+=o;y[:,0]+=w*fftconvolve(x,a);y[:,1]+=w*fftconvolve(x,b);return y
FX=np.zeros((N+SR*8,2),np.float32);AM=np.zeros_like(FX);MU=np.zeros_like(FX)
def poe(B,x,t,g=1.,pan=0.):
    i=int(t*SR)
    if x.ndim==1:x=np.stack([x,x],1)
    if i<0:x=x[-i:];i=0
    n=min(len(x),len(B)-i)
    if n>0:B[i:i+n]+=x[:n]*g*np.array([min(1,1-pan),min(1,1+pan)],np.float32)
# ---------- efeitos
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def tom(f0,f1,d,k=18):t=T_(d);f=f1+(f0-f1)*np.exp(-t*k);return np.sin(2*np.pi*np.cumsum(f)/SR)
def soco(s=1.):  # couro: estalo curto, corpo e peso
    d=.5;n=int(d*SR);e=fl(ru(d),'band',[900,4200])*env(n,.001,.012)*.9;c=fl(ru(d),'band',[180,700])*env(n,.002,.045)*1.6;g=tom(150,52,d)*env(n,.002,.10)*1.3*s;return nz(np.tanh((e+c+g)*1.4))
def estrondo():
    d=2.2;n=int(d*SR);g=tom(95,30,d,9)*env(n,.003,.42)*1.5;c=fl(ru(d),'low',420)*env(n,.004,.22)*2.4;q=np.zeros(n)
    for _ in range(46):
        t0=R.uniform(.02,1.1)**1.5;i=int(t0*SR);b=fl(ru(.09),'band',[R.uniform(900,2200),R.uniform(3000,7000)])*env(int(.09*SR),.001,R.uniform(.006,.022));q[i:i+len(b)]+=(b*R.uniform(.1,.5)*np.exp(-t0*1.6))[:max(0,n-i)]
    return nz(np.tanh(g+c+q))
def vento(d=.5,f=(400,1800),p=.45):
    n=int(d*SR);t=np.arange(n)/n;x=ru(d);y=fl(x,'band',f);return nz(y*np.exp(-((t-p)/.17)**2))
def sino():
    d=5.;t=T_(d);y=sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/q) for f,a,q,p in((392,1,1.9,0),(394.5,.7,1.8,1),(784,.5,1.3,.4),(1080,.62,1.0,2),(1620,.36,.6,1),(2290,.25,.38,.3),(3150,.16,.2,.8),(196,.5,2.4,0)));y[:int(.02*SR)]+=fl(ru(.02),'high',2500)*.6;return nz(y*np.minimum(1,t/.0015))
def ferro(d=2.2,b=0):
    t=T_(d);y=sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t/q) for i,(f,a,q) in enumerate(((143,1,.5),(231,.8,.42),(377,.7,.36),(611,.5,.28),(987,.4,.2),(1597,.25,.13))));y[:int(.05*SR)]+=fl(ru(.05),'band',[500,4000])*env(int(.05*SR),.001,.01);return nz(np.tanh(y))
def ranger(d=1.0):  # portão
    t=T_(d);f=240+60*np.sin(t*7)+90*t;x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*31*t));x=fl(x,'band',[500,2400]);return nz(x*np.sin(np.pi*t/d)**.5)
def batida():
    d=.35;n=int(d*SR);return nz(tom(210,110,d,40)*env(n,.001,.05)+fl(ru(d),'band',[250,1400])*env(n,.001,.018)*1.3)
def passo(m=0):
    d=.25;n=int(d*SR);y=tom(120,70,d,30)*env(n,.002,.035)+fl(ru(d),'band',[300,2600 if m else 1500])*env(n,.002,.022)*.9
    if m:y+=fl(ru(d),'band',[1500,6000])*env(n,.02,.05)*.25
    return nz(y)
def agua(d=.9,n=26):
    y=np.zeros(int((d+.2)*SR))
    y[:int(d*SR)]+=fl(ru(d),'band',[700,5200])*env(int(d*SR),.012,.13)*1.0
    for _ in range(n):
        t0=R.uniform(.03,d*.85);q=.06;f=R.uniform(700,2300);t=T_(q);b=np.sin(2*np.pi*(f*t+f*2.2*t*t))*np.exp(-t/.014)*R.uniform(.05,.28);i=int(t0*SR);y[i:i+len(b)]+=b
    return nz(y)
def gota():
    t=T_(.12);f=R.uniform(850,1700);return np.sin(2*np.pi*(f*t+f*2.6*t*t))*np.exp(-t/.018)
def pano(d=.8,v=7):
    t=T_(d);x=fl(ru(d),'band',[250,2600]);return nz(x*(.35+.65*np.abs(np.sin(2*np.pi*v*t/2+.6*np.sin(5*t)))**2)*np.sin(np.pi*t/d)**.6)
def rasga(d=.5):
    n=int(d*SR);x=fl(ru(d),'band',[1200,8500]);g=np.repeat(R.uniform(.15,1,n//160+1),160)[:n];return nz(x*g*np.minimum(1,np.arange(n)/SR/.01)*np.exp(-np.arange(n)/SR/.22))
def folha(d=.35):return nz(fl(ru(d),'band',[1500,7000])*np.repeat(R.uniform(0,1,int(d*SR)//300+1),300)[:int(d*SR)]*np.sin(np.pi*T_(d)/d))
def spray(d=1.):
    n=int(d*SR);t=np.arange(n)/SR;return nz(fl(ru(d),'band',[3200,10500])*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)*(1+.12*np.sin(t*50)))
def bolinha(d=.5):
    y=np.zeros(int(d*SR))
    for t0 in np.arange(.02,d-.06,.075):i=int((t0+R.uniform(-.01,.01))*SR);t=T_(.05);y[i:i+len(t)]+=np.sin(2*np.pi*R.uniform(2300,2900)*t)*np.exp(-t/.007)*R.uniform(.5,1)
    return nz(y)
def trovao():
    d=6.;n=int(d*SR);t=np.arange(n)/SR;x=fl(ru(d),'low',160);m=np.interp(t,np.linspace(0,d,40),R.uniform(.25,1,40));y=x*m*np.exp(-t/1.7)*np.minimum(1,t/.02);y=nz(y)+.5*nz(fl(ru(d),'band',[120,1500])*env(n,.01,.18));return nz(np.tanh(y*1.4))
def telefone(d=1.1):
    t=T_(d);y=(np.sin(2*np.pi*1180*t)+.8*np.sin(2*np.pi*1490*t)+.4*np.sin(2*np.pi*2960*t))*(.5+.5*np.sign(np.sin(2*np.pi*23*t)));e=np.where(t<.62,1,np.exp(-(t-.62)/.10));return nz(fl(y*e*np.minimum(1,t/.004),'high',700))
def palma():
    d=.3;n=int(d*SR);return nz(fl(ru(d),'band',[700,2600])*env(n,.0015,.020)+.3*fl(ru(d),'band',[300,900])*env(n,.002,.03))
def coroada():
    d=1.7;t=T_(d);y=sum(a*np.sin(2*np.pi*f*t*(1-.02*t))*np.exp(-t/q) for f,a,q in((523,.6,.5),(1046,.5,.42),(1571,.45,.34),(2350,.35,.26),(3520,.22,.18)));y+=fl(ru(d),'band',[1800,9000])*np.exp(-((t-.10)/.09)**2)*.9;y+=fl(ru(d),'band',[2500,7000])*(R.random(len(t))>.9985).astype(float)*30*np.exp(-t/.5);return nz(np.tanh(y))
def moeda(t0s,f=2100):  # coroa rolando
    y=np.zeros(int(2.4*SR))
    for a,g in t0s:
        t=T_(.5);b=sum(k*np.sin(2*np.pi*f*m*t)*np.exp(-t/q) for m,k,q in((1,1,.10),(1.52,.7,.08),(2.37,.4,.05),(.49,.4,.12)));i=int(a*SR);b=b[:len(y)-i];y[i:i+len(b)]+=b*g
    return nz(y)
def grave(f=46,d=2.4):t=T_(d);return nz(tom(f*1.8,f,d,14)*np.minimum(1,t/.006)*np.exp(-t/.7))
def gente(d,tipo='grito'):  # plateia: vozes sem palavra, muitas fontes com formante
    n=int(d*SR);t=np.arange(n)/SR;y=np.zeros(n)
    for i in range(26):
        f=R.uniform(130,340)*(1.25 if tipo=='grito' else 1);v=f*(1+.05*np.sin(2*np.pi*R.uniform(.4,1.4)*t+R.uniform(0,6))+.02*np.sin(2*np.pi*5.5*t+i));ph=np.cumsum(v)/SR+R.random();s=2*(ph%1)-1;a,b=((650,1150),(500,900),(730,1300))[i%3];s=fl(s,'band',[a*.8,a*1.2])+.6*fl(s,'band',[b*.85,b*1.15]);m=np.interp(t,np.linspace(0,d,max(4,int(d*2.2))),R.uniform(.1,1,max(4,int(d*2.2))));y+=s*m
    y=nz(y)+.55*nz(fl(ru(d),'band',[500,3000])*np.interp(t,np.linspace(0,d,max(4,int(d*3))),R.uniform(.5,1,max(4,int(d*3)))));return nz(fl(y,'low',3400))
def riso(d=1.1):
    y=np.zeros(int((d+.4)*SR))
    for p in range(4):
        f=R.uniform(150,300);t0=R.uniform(0,.15)
        for j in range(6):
            q=.13;t=T_(q);ph=np.cumsum(f*(1.15-.05*j)*(1+.1*np.sin(np.pi*t/q)))/SR;s=fl(2*(ph%1)-1,'band',[550,1400])+.25*fl(ru(q),'band',[900,3000]);i=int((t0+j*(.165+.01*p))*SR);y[i:i+len(s)]+=s*np.sin(np.pi*t/q)**.7*(1-.10*j)
    return nz(y)
SPR={k:[f() for _ in range(m)] for k,f,m in(('soco',soco,4),('passo',passo,5),('passoM',lambda:passo(1),5),('agua',agua,4),('estrondo',estrondo,2),('vento',vento,4),('gota',gota,9))}
def fx(k,t,g,sala='pis',w=.35,pan=0.,x=None):
    x=x if x is not None else SPR[k][int(R.integers(len(SPR[k])))];poe(FX,rev(x,sala,w),t,g,pan)
# ---------- os planos mandam nos sons
AMB={'pis':'pis','pisP':'pis','povo':'pis','mural':'pis','chao':'pis','teto':'pis','alto':'pis','par':'pis','pisV':'pis','esc':'pis','escB':'pis','arq':'pis','arqP':'pis','cor':'cor','corP':'cor','armP':'cor','jan':'cor','arms':'cor','corF':'cor','janF':'cor','cid':'chuva','cidP':'chuva','laje':'chuva','lajeL':'chuva','fach':'chuva','rua':'chuva','ruaJ':'janela','quarto':'janela','quartoP':'janela','quartoE':'janela','porta':'casa','sala':'casa','salaP':'casa','tel':'casa','lajeQ':'tarde','lajeQP':'tarde','caderno':'tarde','patio':'vento','patioP':'vento','dia':'manha','diaP':'manha','fachA':'manha','porA':'pis','pisA':'pis'}
S_={'cor':'cor','chuva':'rua','janela':'cor','casa':'cor','tarde':'rua','vento':'rua','manha':'rua'}
amb=[];ult='pis'
for i,t0,d,cen,sp_,tre in P:
    a=AMB.get(cen,ult);ult=a
    if amb and amb[-1][2]==a:amb[-1][1]=t0+d
    else:amb.append([t0,t0+d,a])
    sala=S_.get(a,'pis');tem=lambda *n:any(x in sp_ for x in n);prim=sp_[0] if sp_ else ''
    for q,A in tre:
        t=t0+q
        if tem('g_sino'):poe(FX,rev(sino(),'pis',.5),t,.34)
        elif tem('L_m_parede','L_m_erra2','L_m_senta'):fx('estrondo',t,.80);
        elif tem('L_r_coroada'):fx('soco',t+.03,.75);poe(FX,rev(coroada(),'pis',.6),t-.02,.42)
        elif tem('L_m_imp','L_r_imp'):fx('soco',t,1.0);poe(FX,rev(grave(44,2.0),'pis',.5),t,.75)
        elif tem('L_v_cai','L_r_cai'):fx('estrondo',t,.50);fx('agua',t+.02,.35)
        elif tem('L_m_sobe','L_r_sobe'):fx('agua',t+.02,.45);poe(FX,rev(vento(.8,(300,2400),.2),'pis',.5),t,.40)
        elif any(x.startswith('L_') for x in sp_):
            if cen!='ris' or tem('L_v_cru_v','L_v_jab_v'):fx('soco',t,.62+.012*min(A,30))
            else:fx('vento',t-.15,.3)
        elif cen=='porta':poe(FX,rev(batida(),'cor',.4),t,.55)
        elif cen=='rua':poe(FX,rev(ferro(),'rua',.5),t,.60);poe(FX,rev(ranger(1.0),'rua',.4),t0+.05,.16)
        elif cen=='cid':poe(FX,rev(trovao(),'hall',.35),t0+.2,.62)
        elif cen in('fach','par'):poe(FX,rev(grave(40,2.0),'hall',.4),t,.42)
        elif cen=='escB':poe(FX,rev(batida(),'pis',.8),t,.60);poe(FX,rev(grave(38,1.2),'pis',.5),t,.5)
        elif tem('m_baixo'):poe(FX,rev(grave(34,3),'pis',.6),t,.85)
        elif tem('b_teo_grita'):pass
        elif tem('c_cu'):poe(FX,rev(grave(36,2.6),'hall',.6),t,.6);poe(FX,rev(vento(.9,(700,4200),.25),'hall',.6),t-.05,.30)
    if cen=='ris' and any(x.startswith('L_v') or x.startswith('L_m') or x.startswith('L_r_pov') for x in sp_):fx('vento',t0-.02,.34)
    if tem('L_m_erra1','L_m_erra2') and d<1.2:poe(FX,rev(vento(.55,(160,1100),.4),'pis',.3),t0,.62)
    if tem('L_v_varre'):fx('agua',t0+.06,.40)
    pass_=next((x for x in sp_ if x in('d_anda','p_manca','c_anda','t_embora','m_vai','c_vai')),None)
    if pass_:
        per={'p_manca':.42,'m_vai':.36,'c_anda':.36,'c_vai':.36}.get(pass_,.34);t=t0+.1;j=0
        while t<t0+d-.05:g={'m_vai':.34,'c_anda':.22,'c_vai':.20}.get(pass_,.15);fx('passoM' if sala=='rua' or cen in('escB','arq') else 'passo',t,g*(1.35 if pass_=='p_manca' and j%2 else 1),sala,.4);t+=per*(1.25 if pass_=='p_manca' and j%2 else 1);j+=1
    if tem('p_limpa') and cen in('cor','jan','corF','janF'):
        t=t0+.15
        while t<t0+d-.3:poe(FX,rev(fl(ru(.42),'band',[1800,5200])*np.sin(np.pi*T_(.42)/.42)**1.5*.25,'cor',.4),t,.16);t+=.95
    if tem('c_palma'):
        lt=8/12/.35;k=np.ceil((t0*12*.35/8)-.5)
        while (k+.5)*lt<t0+d:poe(FX,rev(palma(),'pis',.9),(k+.5)*lt,.45);k+=1
pl=lambda ini,cen=None:next(p for p in P if p[1]>=ini-.02 and (cen is None or p[3]==cen))
def f0(x,n=0):return [f for f in F if f['t'].startswith(x)][n]['t0']
# sons escritos à mão
poe(FX,rev(gente(9.0),'pis',.9),.0,.13)
g=gente(2.0);poe(FX,rev(g*np.exp(-T_(2.0)*2.2),'pis',.9),9.0,.13)  # a gritaria para
for t in(f0('E ele joga')+.30,f0('A toalha voa')):poe(FX,rev(pano(1.1),'pis',.4),t,.34)
fx('agua',f0('e cai do seu')+.42,.22)
poe(FX,pano(1.0,3)*.5+0*T_(1.0),f0('você precisa')+.2,.18)
for i in range(9):poe(FX,rev(folha(),'rua',.3),f0('você precisa')+.2+i*.28,.12,R.uniform(-.6,.6))
poe(FX,rev(rasga(.55),'rua',.25),f0('rasgar,')-.02,.46);poe(FX,rev(rasga(.35),'rua',.25),f0('rasgar,')+.22,.25)
for i in range(6):fx('gota',f0('jogar no lixo')+.35+i*.09,.12,'rua',.3)
poe(FX,rev(bolinha(.5),'rua',.3),f0('Pixador')-.12,.16);poe(FX,rev(spray(.7),'rua',.3),f0('Pixador')+.22,.10)
for i in range(4):poe(FX,rev(fl(ru(.55),'band',[500,2600])*np.sin(np.pi*T_(.55)/.55),'rua',.3),f0('Ele sabia bem')+.30+i*.52,.05)
poe(FX,vento(.7),f0('Colou folha')+1.6,.22);poe(FX,rev(soco(.4),'rua',.15),f0('Colou folha')+2.28,.28)
for i in range(4):poe(FX,rev(soco(.5),'rua',.2),f0('Toda tarde')+.25+i*.34,.20)
t=f0('varria pro');poe(FX,rev(spray(1.1),'rua',.4),t+.30,.26);poe(FX,rev(vento(.7,(300,2000),.4),'rua',.3),t+.1,.4)
poe(FX,rev(spray(.9),'rua',.4),f0('O golpe do seu tio')-.05,.20)
for i in range(2):poe(FX,rev(telefone(),'cor',.35),f0('De manhã')+.02+i*1.05,.10)
for a,b,n in((f0('pra escrever uma última'),1.3,0),(f0('pra escrever uma coisa'),1.1,0),(f0('pra escrever uma coisa')+1.2,1.2,0),(f0('você escreve o nome'),1.2,0),(f0('o seu.')+.1,.7,0)):poe(FX,rev(spray(b),'rua',.35),a,.13)
for x,g in((riso(1.1),.34),(riso(.9),.20)):poe(FX,rev(x,'cor',.7),f0('A turma ri')-.05+(.34-g),g)
poe(FX,rev(ferro(1.4),'cor',.5),f0('no fim do corredor')+.55,.30);poe(FX,rev(ranger(.7),'cor',.5),f0('no fim do corredor')+.12,.12)
poe(FX,rev(gente(4.6),'pis',1.0),f0('uma piscina vazia que'),.13)
for q in F:
    if q['s']in'BL' and q['t'].rstrip('.!').lower() in('um','dois','três','seis','sete','oito','nove','dez'):poe(FX,rev(grave(41,1.6),'pis',.7),q['t0']-.02,.34)
fx('gota',f0('Uma pétala')+.45,.24,'pis',.8)
poe(FX,rev(estrondo()[:SR//2]*.6,'pis',.5),f0('E, onde ele bateu')+0,.10);poe(FX,rev(batida(),'pis',.6),f0('solta uma lasca')+1.0,.30)
poe(FX,rev(batida(),'pis',.6),f0('sem encostar')+1.05,.40)
poe(FX,rev(ranger(.8),'rua',.4),f0('Ele tinha aberto')+.05,.12)
t=f0('Ele abaixa, varre');poe(FX,rev(agua(1.6,60),'pis',.8),t+1.18,.62);poe(FX,rev(vento(.9,(250,1800),.35),'pis',.5),t+1.1,.42)
poe(FX,rev(gente(2.4),'pis',1.0),f0('Sexta-feira!')-.1,.17)
for a,b,g in((f0('Você bate!'),4.2,.12),(f0('Primeiro round'),2.6,.12),(f0('Terceiro round'),1.7,.13),(f0('Você levanta!'),4.6,.17)):poe(FX,rev(gente(b),'pis',1.0),a,g)
t=f0('DEZ!');poe(FX,rev(gente(6.5)*np.minimum(1,T_(6.5)/.25)*np.exp(-np.maximum(0,T_(6.5)-3)*.8),'pis',1.1),t+.35,.27)
poe(FX,rev(ferro(2.0),'pis',.9),f0('Ele arranca o balde')+1.05,.32);poe(FX,rev(ferro(1.2),'pis',.9),f0('Ele arranca o balde')+1.62,.18)
poe(FX,rev(moeda([(.0,.9),(.22,.8),(.45,.7),(.67,.55),(.87,.45),(1.05,.36),(1.2,.28),(1.33,.22),(1.44,.17),(1.53,.13),(1.61,.1)]),'pis',.8),f0('A coroa rola')-.03,.30)
poe(FX,rev(pano(.5,5),'pis',.3),f0('Ele coloca a toalha')+.8,.22)
poe(FX,rev(batida(),'pis',.5),f0('deixa no degrau')+.15,.22);poe(FX,rev(batida(),'pis',.5),f0('coloca um banquinho')+.85,.26)
poe(FX,rev(ferro(1.6),'cor',.5),f0('Na segunda, a')+.15,.24)
for a in(f0('E pinta uma'),f0('Um E.')-.1):poe(FX,fl(ru(1.1),'band',[700,3400])*np.sin(np.pi*T_(1.1)/1.1)*.3,a,.10)
# coração no chão
for a,n in((f0('Você tá no chão')-.1,3),(f0('O mesmo azulejo'),6)):
    for i in range(n):
        for q,g in((0,.5),(.20,.34)):poe(FX,grave(48,.5),a+i*.92+q,g)
# ---------- ambientes
def laco(d,x):k=int(np.ceil(d*SR/len(x)))+1;return np.tile(x,(k,1))[:int(d*SR)]
def cruza(x,n=SR):  # laço sem emenda
    f=np.linspace(0,1,n)[:,None];y=x[:-n].copy();y[:n]=y[:n]*f**.5+x[-n:]*(1-f)**.5;return y
def est(f):return np.stack([f(),f()],1)
def chuvaT():
    d=14;y=fl(ru(d),'band',[900,9000],1)*.55+fl(ru(d),'low',500,1)*.35
    for _ in range(900):b=gota()*R.uniform(.05,.45);i=int(R.uniform(0,d-.2)*SR);y[i:i+len(b)]+=b*.9
    return y
CH=cruza(est(chuvaT));CH/=np.sqrt((CH**2).mean())
JA=np.stack([fl(CH[:,i],'low',1300) for i in(0,1)],1);JA/=np.sqrt((JA**2).mean())
def hum(fs,lp,ch=.0):
    d=16;t=T_(d);y=sum(a*np.sin(2*np.pi*f*t) for f,a in fs)+fl(ru(d),'low',lp,1)*1.6;return y
PI=est(lambda:hum(((50,.10),(100,.05)),240));PI/=np.sqrt((PI**2).mean())
for _ in range(15):b=rev(gota(),'pis',1.3)*R.uniform(1,2.8);i=int(R.uniform(0,12)*SR);PI[i:i+len(b)]+=b[:len(PI)-i]
PI=cruza(PI);CO=cruza(est(lambda:hum(((60,.10),(120,.08),(240,.02)),420)));CO/=np.sqrt((CO**2).mean())
def vt():d=16;t=T_(d);x=fl(ru(d),'band',[180,900],1);return x*(.45+.55*np.interp(t,np.linspace(0,d,22),R.uniform(0,1,22)))
VE=cruza(est(vt));VE/=np.sqrt((VE**2).mean())
MA=VE*.6
def pio():
    t=T_(.16);f=R.uniform(2600,3900);return np.sin(2*np.pi*np.cumsum(f*(1+.16*np.sin(2*np.pi*R.uniform(9,16)*t)))/SR)*np.sin(np.pi*t/.16)
MA=np.pad(MA,((0,0),(0,0)))
for _ in range(16):
    i=int(R.uniform(0,len(MA)/SR-1.5)*SR)
    for j in range(int(R.integers(2,5))):b=rev(pio(),'rua',.8)*R.uniform(.25,.7);q=i+int(j*.19*SR);p=R.uniform(-.7,.7);n=min(len(b),len(MA)-q);MA[q:q+n]+=b[:n]*np.array([1-p,1+p])*.5
TIP={'pis':(PI,-41),'cor':(CO,-43),'chuva':(CH,-37),'janela':(JA,-39),'casa':(CO,-46),'tarde':(VE,-42),'vento':(VE,-38),'manha':(MA,-40)}
for a,b,k in amb:
    x,db=TIP[k];d=b-a+.5;y=laco(d,x)*10**(db/20);n=int(.25*SR);y[:n]*=np.linspace(0,1,n)[:,None];y[-n:]*=np.linspace(1,0,n)[:,None];poe(AM,y,a-.12)
# ---------- música: piano abafado e cordas longas, só onde a história pede
NOTA=lambda m:440*2**((m-69)/12)
def piano(m,d=5.,v=1.):
    f=NOTA(m);t=T_(d);y=np.zeros(len(t))
    for h in range(1,9):
        fh=f*h*np.sqrt(1+.0004*h*h)
        if fh<9000:y+=np.sin(2*np.pi*fh*t+h)*(.9**h)/h**1.25*np.exp(-t*(.55+.32*h)*(f/220)**.4)
    y+=.10*fl(ru(d),'band',[200,900])*np.exp(-t/.02);return nz(fl(y,'low',2100+900*v))*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)*v
def corda(ms,d,at=2.0,re=2.4,br=1300):
    t=T_(d);L=np.zeros((len(t),2),np.float32)
    for m in ms:
        for j in range(5):
            f=NOTA(m)*2**(R.uniform(-7,7)/1200);ph=np.cumsum(f*(1+.0025*np.sin(2*np.pi*R.uniform(4.2,5.4)*t+R.uniform(0,6))*np.minimum(1,t/2)))/SR+R.random();s=2*(ph%1)-1;p=R.uniform(-.8,.8);L[:,0]+=s*(1-p);L[:,1]+=s*(1+p)
    for i in(0,1):L[:,i]=fl(L[:,i],'low',br)
    e=np.minimum(1,t/at)**1.3*np.minimum(1,(d-t)/re)**1.2;L*=e[:,None];return L/np.abs(L).max()
def toca(B,x,t,g,k='hall',w=.8):
    if x.ndim==1:y=rev(x,k,w)
    else:a,b=IRS[k];y=np.pad(x,((0,len(a)-1),(0,0)));y[:,0]+=w*fftconvolve(x[:,0],a);y[:,1]+=w*fftconvolve(x[:,1],b)
    poe(B,y,t,g)
G=.105
def frase_p(t,ns,v=1.,g=.15):
    for q,m in ns:toca(MU,piano(m,4.5,v*R.uniform(.85,1)),t+q,g)
# tema do Rodo (nosso): quatro notas que descem e uma que sobe
TEMA=[(0,69),(.9,67),(1.8,64),(3.0,62),(4.4,65)];TEMA2=[(0,69),(.9,72),(1.8,71),(3.0,67),(4.4,69)]
def pad(a,b,ac,g=G,br=1200):  # acordes se cruzando de a até b
    n=len(ac);d=(b-a)/n
    for i,c in enumerate(ac):toca(MU,corda(c,d+2.4,1.6,2.2,br),a+i*d-.4,g)
def tenso(a,b,m=33,g=.13):t=b-a;x=corda([m,m+12,m+13],t,min(2.5,t*.5),min(1.2,t*.3),420);toca(MU,x,a,g)
tenso(3.4,f0('Aí a gritaria')+.1,33,.10);toca(MU,corda([57,60],6.5,1.5,1.0,900),f0('É o seu pai,'),.07)
a=f0('Quem juntou');b=f0('Um dia eu te conto')+1.8
pad(a,b,[[45,57,64,69],[41,57,60,65],[48,55,64,67],[43,55,59,62],[45,57,60,64],[41,53,60,69],[48,60,64,67]],.075,1500)
frase_p(f0('Toda tarde')-.1,TEMA,.7,.10);frase_p(f0('O melhor lutador')+.1,TEMA2,.7,.09)
tenso(f0('Aí chegou'),f0('e o seu pai fechar')+.9,31,.10)
pad(f0('E ele não desceu'),f0('O.')-.2,[[45,52,60],[41,53,60]],.085,900)
pad(f0('Se aquele portão'),f0('ele de pai')+1.6,[[45,57,60],[41,53,57],[38,50,57,65]],.075,900);frase_p(f0('ele de pai')+.2,[(0,69),(.7,67),(1.5,64)],.6,.11)
toca(MU,corda([45,57,64],8,3,2.5,900),f0('No seu bolso'),.075)
tenso(f0('Tem uma escada'),f0('Boxe')-.2,33,.10);pad(f0('e esquece de'),f0('No trampolim')-.2,[[45,57,64,69],[41,53,60,69]],.085,1500);frase_p(f0('É um desenho'),TEMA,.7,.11)
tenso(f0('O Rei.')-1.6,f0('Sexta.')-.2,32,.11);tenso(f0('Tem uma sombra'),f0('faz que sim')+1.8,29,.15)
tenso(f0('Ninguém chega'),f0('Ele solta')-.2,28,.17);toca(MU,corda([52,53],5,2,1,700),f0('e você entende'),.07)
tenso(f0('o Rei chega perto e'),f0('E tudo fica')-.05,33,.14);x=corda([45,46,57,58,64],5.2,3.6,.15,2400);toca(MU,x,f0('E tudo fica')-.1,.12,'pis',.5)
tenso(f0('Aí alguém bate'),f0('Ele tira os')+1.2,29,.15);tenso(f0('Um ano fingindo'),f0('Eles se conhecem')+1.6,31,.12)
pad(f0('O áudio acaba')+.6,f0('fazia um ano')+2.0,[[45,57,60,64],[41,53,60,65],[48,55,64,72]],.095,1300);frase_p(f0('Ele tinha aberto')+.1,TEMA,.8,.14)
pad(f0('E o homem que'),f0('e chora')+2.0,[[41,53,57,60],[45,52,60,64]],.080,1000)
pad(f0('Melhor de mim'),f0('Como o senhor')-.4,[[45,57,60,64],[43,55,59,62],[41,53,57,60]],.070,1100)
a=f0('Desculpa, pai');pad(a+1.0,a+8.5,[[48,55,64,67],[41,53,60,69]],.115,1700);frase_p(a+1.3,TEMA2,.9,.17)
pad(f0('Embaixo tem três'),f0('Não era')-.1,[[45,52,57,64]],.10,1200);pad(f0('Eram três'),f0('E perdeu')+1.2,[[45,57,64],[41,53,60],[38,50,57]],.070,900)
pad(f0('Porque foi a noite')+.2,f0('E o senhor contou')+.6,[[41,57,60,69]],.090,1500);frase_p(f0('Porque foi a noite')+1.7,[(0,69),(.6,67),(1.2,72)],.7,.12)
pad(f0('e na mão dele'),f0('O diretor paga')-.2,[[48,55,64]],.075,1400);tenso(f0('Quem desobedece'),f0('perde.')+.9,33,.10)
pad(f0('Cansei de'),f0('Ele abaixa, varre')-.1,[[45,57,64]],.08,1300);a=f0('Ele abaixa, varre');pad(a+1.1,f0('Sempre foi')+1.8,[[41,53,60,69],[48,60,64,72]],.13,2200);frase_p(a+1.2,TEMA,1.,.16)
a=f0('O mesmo pai');toca(MU,corda([57,64],4.0,1.6,.5,900),a,.055)  # e some: silêncio antes do "Levanta, filho"
a=f0('LEVANTA, CARA')+1.5;pad(a,f0('Você levanta!')+.2,[[45,57,64,69]],.10,1900);a=f0('Você levanta!');pad(a,f0('O Rei cai')+1.0,[[41,53,60,65,69],[43,55,62,67,71]],.15,3000)
a=f0('DEZ!')+.5;pad(a,a+5.2,[[48,60,64,67,72]],.15,3000);frase_p(a+.2,TEMA2,1.,.18)
pad(f0('Mas o Rei tá'),f0('Você não me')-.1,[[45,52,60]],.06,900);tenso(f0('Gancho!'),f0('Naquela noite')-.1,33,.07)
pad(f0('O Gancho para'),f0('Me perdoa')-.2,[[45,57,60,64],[43,55,58,62],[41,53,57,60]],.080,1200);pad(f0('O Gancho não resp'),f0('No dia seguinte')-.2,[[41,53,60,65],[48,55,64,67]],.095,1500);frase_p(f0('Tira a luva')-.1,TEMA,.8,.13)
pad(f0('coloca um banquinho'),f0('Traz a luva')+1.3,[[45,57,64],[41,57,60,69]],.075,1300);pad(f0('Então você pega'),f0('o seu.')+1.2,[[45,57,64,69],[41,53,60,69],[48,55,64,72]],.085,1600);frase_p(f0('você escreve o')+.1,TEMA,.8,.12)
pad(f0('Na segunda, a')+.2,f0('Ele veio buscar')+2.4,[[48,60,64,67],[43,59,62,67],[45,57,64,72]],.085,2000)
a=f0('A cidade');pad(a-.6,f0('Não.',-1)-.2,[[48,55,64],[45,57,60,64],[41,53,60,69],[43,55,62]],.080,1600)
pad(f0('Ele ri.')-.1,f0('E, lá em cima')-.2,[[41,53,60,69],[48,55,64,67],[45,57,64,72]],.095,1900);frase_p(f0('E pinta uma'),TEMA,.8,.13)
a=f0('te ama');pad(a+.05,a+7.2,[[48,60,64,67,72],[41,53,60,65,69,77],[48,60,67,72,76]],.21,3400);frase_p(a+.1,[(0,72),(.9,76),(1.8,74),(3.0,72),(4.3,67),(5.4,72)],1.,.22);poe(FX,rev(grave(41,3.2),'hall',.6),a,.45)
a=f0('todo dia de manhã');pad(a,a+9.5,[[45,57,64],[41,53,60,69],[48,55,64,72]],.075,1500);frase_p(f0('Duas vezes')+.5,TEMA2,.7,.14)
# ---------- silêncios de propósito (tudo cai antes da frase)
def cala(B,a,b,s=.25,fx_=.0):
    i,j=int(a*SR),int(b*SR);n=int(s*SR);e=np.ones(len(B),np.float32);e[i:j]=fx_;e[max(0,i-n):i]=np.linspace(1,fx_,i-max(0,i-n));e[j:j+n]=np.linspace(fx_,1,n);B*=e[:,None]
for a,b in((f0('não.')-.35,f0('não.')+.5),(f0('Ele só diz')+.3,f0('Desculpa.')+.9),(f0('Ele coloca a toalha')-.4,f0('Levanta, filho')+.9),(f0('LEVANTA, CARA')-.55,f0('LEVANTA, CARA')+1.1),(f0('tá escrito'),f0('te ama')-.02)):cala(MU,a,b);cala(AM,a,b,.3,.25)
np.savez('bus.npz',AM=AM,MU=MU,FX=FX)
# ---------- mistura: a voz abaixa a música e os efeitos
V=np.zeros(len(FX),np.float32);v=le('voz.wav');v=v[:len(V)];V[:len(v)]=v
e=np.sqrt(np.convolve(V[:len(V)//480*480].reshape(-1,480).__pow__(2).mean(1),np.ones(9)/9,'same'));e=np.clip(e/np.percentile(e,92),0,1);k=np.zeros(len(e));q=0
for i,z in enumerate(e):q=z if z>q else q*.965+z*.035;k[i]=q
k=np.interp(np.arange(len(V)),np.arange(len(e))*480,k).astype(np.float32)[:,None]
rv=np.sqrt((V[np.abs(V)>.02]**2).mean());V=V/rv*.125
M=np.stack([V,V],1)+AM*1.35*(1-.25*k)+MU*.74*(1-.55*k)+FX*.62*(1-.48*k)
M=M[:N];M=np.tanh(M*1.05)/1.05;w=wave.open('mix_bruto.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M,-1,1)*32767).astype('<i2').tobytes());w.close()
sp.run('ffmpeg -v error -y -i mix_bruto.wav -af loudnorm=I=-14:TP=-1.3:LRA=13 -ar 48000 mix.wav',shell=True,check=True)
db=lambda x:20*np.log10(max(1e-9,np.sqrt((x**2).mean())));print('voz %.1f  ambiente %.1f  música %.1f  efeitos %.1f'%(db(V),db(AM*1.35),db(MU*1.15),db(FX*.62)))
np.save('stems.npy',np.array([[db((B*g)[int(s*SR):int((s+1)*SR)]) for s in range(int(DUR))] for B,g in((np.stack([V,V],1),1),(AM,1.35),(MU,.74),(FX,.62))]))
