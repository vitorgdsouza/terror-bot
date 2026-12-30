import json,re,subprocess as sp,wave,numpy as np
SR=48000;U='/tmp/rv/';D='/tmp/filme/'
def le(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float64)/32768
def gr(f,x):
    w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
def ff(x,af):
    gr('/tmp/filme/_a.wav',x);sp.run(['ffmpeg','-v','error','-y','-i','/tmp/filme/_a.wav','-af',af,'-ar',str(SR),'-ac','1','/tmp/filme/_b.wav'],check=True);return le('/tmp/filme/_b.wav')
E_=[];p=None;RAW={};CH={}
for l in open(D+'edl.txt'):
    l=l.strip()
    if l.startswith('#'):p=l[1:];continue
    if not l:continue
    t,s,g,tx=l.split('|',3)
    if p not in RAW:RAW[p]=ff(le(U+p+'.wav'),'highpass=f=62,afftdn=nr=9:nf=-46:tn=1');CH[p]=json.load(open(U+p+'.json'))
    k=[c for c in CH[p] if abs(c[0]-float(t))<.012];assert len(k)==1,(p,t,k)
    i=CH[p].index(k[0]);a,b=k[0][:2];ant=CH[p][i-1][1] if i else 0;pro=CH[p][i+1][0] if i+1<len(CH[p]) else len(RAW[p])/SR
    a2=max(a-.09,(a+ant)/2);b2=min(b+.20,(b+pro)/2);E_.append(dict(p=p[:2],s=s,g=float(g),t=tx,a=a2,b=b2,pre=a-a2,dur=b-a,raw=p))
# nível de cada frase: aproxima da média do personagem sem achatar a emoção
def rms(x):
    q=x[:len(x)//480*480].reshape(-1,480);e=np.sqrt((q**2).mean(1));e=e[e>e.max()*.15];return np.sqrt((e**2).mean())
for e in E_:
    x=RAW[e['raw']][int(e['a']*SR):int(e['b']*SR)].copy();n1,n2=int(.02*SR),int(.09*SR);x[:n1]*=np.linspace(0,1,n1);x[-n2:]*=np.linspace(1,0,n2)**1.5;r=rms(x);e['x']=x*(.10/r)**.62*(1 if True else 0)
def ir(dur,esc,pre,seed):
    n=int(SR*dur);r=np.random.default_rng(seed).normal(0,1,n);t=np.arange(n)/SR;o=np.zeros(n);y=0
    for k in range(n):y+=(esc*np.exp(-t[k]*3/dur)+.02)*(r[k]-y);o[k]=y
    o*=np.exp(-t*6.9/dur);o=np.concatenate([np.zeros(int(SR*pre)),o]);return o/np.sqrt((o**2).sum())
SALA=ir(.55,.35,.012,1);PISC=ir(2.4,.30,.03,2);ESC=ir(1.7,.12,.02,3);MEM=ir(1.2,.22,.02,4);CORR=ir(1.1,.35,.018,5)
CP='acompressor=threshold=-22dB:ratio=3:attack=6:release=150'
TR={# (filtro, sala, dB da sala, ganho dB)
'N':('rubberband=pitch=0.935,bass=g=4:f=130,equalizer=f=3200:t=q:w=1:g=2,treble=g=-2.5:f=8000,'+CP,SALA,-19,0),
'V':('rubberband=pitch=0.985,equalizer=f=2600:t=q:w=1:g=2,'+CP,SALA,-17,0),
'P':('rubberband=pitch=0.88,bass=g=4:f=120,treble=g=-4:f=5500,'+CP,CORR,-18,0),
'T':('rubberband=pitch=0.99,bass=g=3:f=150,treble=g=-3:f=6500,'+CP,MEM,-13,0),
'F':('highpass=f=380,lowpass=f=3100,equalizer=f=1700:t=q:w=1:g=5,volume=8dB,asoftclip=type=tanh',None,0,-3),
'G':('rubberband=pitch=0.80,bass=g=6:f=110,treble=g=-4:f=6000,acompressor=threshold=-24dB:ratio=4',ESC,-12,0),
'D':('rubberband=pitch=0.87,bass=g=3:f=120,treble=g=-2:f=6000,'+CP,CORR,-13,0),
'R':('rubberband=pitch=0.915,equalizer=f=900:t=q:w=1.2:g=-3,equalizer=f=3600:t=q:w=1:g=4,aecho=0.8:0.5:23:0.28,'+CP,PISC,-15,0),
'M':('rubberband=pitch=0.73,bass=g=6:f=95,treble=g=-5:f=4500,acompressor=threshold=-24dB:ratio=4',PISC,-15,1),
'B':('highpass=f=130,rubberband=pitch=0.86,equalizer=f=420:t=q:w=4:g=8,equalizer=f=1150:t=q:w=5:g=6,lowpass=f=4300,aecho=0.8:0.6:9|17:0.42|0.28,acompressor=threshold=-20dB:ratio=4',PISC,-9,0),
'E':('highpass=f=160,rubberband=pitch=1.05,treble=g=2:f=6000,'+CP,SALA,-18,-6),
'L':('highpass=f=110,rubberband=pitch=1.03,equalizer=f=2800:t=q:w=1:g=3,'+CP,PISC,-11,2),
'O':('highpass=f=150,rubberband=pitch=1.13,'+CP,CORR,-17,-1),
'X':('highpass=f=180,rubberband=pitch=1.04,'+CP,CORR,-9,-2)}
T0=1.2;t=T0
TP={'N':1.075,'X':1.05,'V':1.03,'F':1.03,'T':1.03,'D':1.03,'P':1.02}
for e in E_:
    e['tp']=TP.get(e['s'],1.)*(1.05 if e['p'] in('07','12') and e['s']=='N' else 1.);g=e['g'];luta=e['p'] in('07','12')
    g=g*(.55 if luta else .66) if g<.75 else .5+(g-.75)*.95+(0 if luta else .06);e['t0']=t;e['t1']=t+e['dur']/e['tp'];t=e['t1']+g
TOT=t+.5;MIX=np.zeros(int((TOT+4)*SR))
for s,tpk in sorted(set((e['s'],e['tp']) for e in E_)):
    L=[e for e in E_ if e['s']==s and e['tp']==tpk];sep=np.zeros(int(.5*SR));f,h,w,gn=TR[s];f=re.sub(r'(rubberband=pitch=[0-9.]+)',lambda m:m[1]+f':tempo={tpk}',f) if 'rubberband' in f else f'rubberband=tempo={tpk},'+f;bl=[];pos=[];q=0
    for e in L:pos.append(q);bl+= [e['x'],sep];q+=len(e['x'])+len(sep)
    cru=np.concatenate(bl);y=ff(np.concatenate([cru,np.zeros(SR)]),f)
    R=np.sqrt((y**2).mean())/max(1e-9,np.sqrt((cru**2).mean()));y=y/R*10**(gn/20)
    for e,p0 in zip(L,pos):
        a=int(p0/tpk);z=y[a:a+int(len(e['x'])/tpk)+int(.12*SR)].copy();k=int(.05*SR);z[-k:]*=np.linspace(1,0,k)
        if h is not None:
            c=np.convolve(z,h) if len(z)<1 else np.fft.irfft(np.fft.rfft(z,len(z)+len(h))*np.fft.rfft(h,len(z)+len(h)));c*=np.sqrt((z**2).sum()/(c**2).sum())*10**(w/20);c[:len(z)]+=z;z=c
        i=int((e['t0']-e['pre']/tpk)*SR);n=min(len(z),len(MIX)-i);MIX[i:i+n]+=z[:n]
    
MIX/=np.abs(MIX).max()/.9;gr(D+'voz.wav',MIX)
json.dump([{k:(round(v,3) if isinstance(v,float) else v) for k,v in e.items() if k in('p','s','t','t0','t1')} for e in E_],open(D+'falas.json','w'),ensure_ascii=False)
P={}
for e in E_:P.setdefault(e['p'],[e['t0'],0]);P[e['p']][1]=e['t1']
print('total %.1f s = %d:%02d'%(TOT,TOT//60,TOT%60),len(E_),'frases');print({k:'%.0f-%.0f'%tuple(v) for k,v in P.items()})
