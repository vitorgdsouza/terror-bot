"""python3 render.py folha saida.jpg t1 t2 ...  |  python3 render.py video saida.mp4 [audio.wav]"""
import base64,os,sys,subprocess
from io import BytesIO
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
P=Path(__file__).resolve().parent
with sync_playwright() as p:
    try:b=p.chromium.launch()
    except Exception:b=p.chromium.launch(channel="chrome")
    pg=b.new_page();er=[];pg.on("pageerror",lambda e:er.append(str(e)));pg.goto((P/os.environ.get("FILME","filme.html")).as_uri());assert not er,er
    f=lambda t,q=.92:base64.b64decode(pg.evaluate("([t,q])=>foto(t,q)",[t,q]))
    if sys.argv[1]=="folha":
        T=[float(x) for x in sys.argv[3:]];n=6;L=[Image.open(BytesIO(f(t))).resize((360,640)) for t in T]
        S=Image.new("RGB",(360*n,640*-(-len(L)//n)))
        for i,x in enumerate(L):S.paste(x,(i%n*360,i//n*640))
        S.save(sys.argv[2],quality=88)
    else:
        D=pg.evaluate("typeof DUR2!='undefined'?DUR2:DUR");N=int(D*24);a=["-i",sys.argv[3],"-c:a","aac","-b:a","160k","-shortest"] if len(sys.argv)>3 else []
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate","24","-c:v","mjpeg","-i","-",*a,"-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",sys.argv[2]],stdin=subprocess.PIPE)
        A,B=map(int,os.environ.get("PARTE","0/1").split("/"))
        for i in range(N*A//B,N*(A+1)//B):ff.stdin.write(f(i/24,.93))
        ff.stdin.close();ff.wait()
