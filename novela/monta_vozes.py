"""Junta novela/vozes/*.mp3 numa trilha e escreve vozes_dados.js (início, duração e abertura da boca a 24 fps). python3 monta_vozes.py trilha.wav"""
import subprocess,sys,json
import numpy as np
from pathlib import Path
P=Path(__file__).resolve().parent
O="binho re pudim gi zero teo lua".split();SR=24000;t=0;D=[];A=[]
for i in O:
    a=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",str(P/f"vozes/{i}.mp3"),"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.int16)
    f=np.abs(a.astype(np.float32));v=np.nonzero(f>500)[0];a=a[max(0,v[0]-2400):v[-1]+3600]
    n=SR//24;m=len(a)//n;e=np.sqrt((a[:m*n].astype(np.float32).reshape(m,n)**2).mean(1));e=np.clip(e/np.percentile(e,92),0,1)
    e=np.where(e<.08,0,e**.7)
    a=np.concatenate([np.zeros(int(.3*SR),np.int16),a,np.zeros(int(.45*SR),np.int16)]);d=len(a)/SR
    D.append(dict(id=i,t=round(t,3),d=round(d,3),e=[0]*7+[round(float(x),2) for x in e]));A.append(a);t+=d
(P/"vozes_dados.js").write_text("const VOZ="+json.dumps(D,separators=(",",":"))+",DUR2="+str(round(t,2))+";\n")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar",str(SR),"-ac","1","-i","-",sys.argv[1]],input=np.concatenate(A).tobytes(),check=True)
print(t,[(x["id"],x["t"]) for x in D])
