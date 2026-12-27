# sons do terror 3D, todos sintetizados. Recebe np, SR, N, r
T_ = lambda d: np.arange(int(max(.05, d) * SR)) / SR
def nor(x): return x / (np.abs(x).max() + 1e-9)
def poe(b, s, t, v=1.):
    i = int(max(0, t) * SR); n = min(len(s), len(b) - i)
    if n > 0: b[i:i + n] += s[:n] * v
def rui(d, lo, hi):
    n = int(max(.05, d) * SR); f = np.fft.rfft(r.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR); return np.fft.irfft(f / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4), n)
def bordas(s, a=.08, b=.2):
    x = np.arange(len(s)) / SR; return s * np.minimum(1, x / a) * np.minimum(1, (x[-1] - x) / b)
def cabine(d): x = T_(d); return bordas(nor(np.sin(2*np.pi*58*x) + .6*np.sin(2*np.pi*116.4*x+np.sin(x*2)) + .25*np.sin(2*np.pi*233*x) + .5*nor(rui(d,60,420))) * (.85+.15*np.sin(2*np.pi*.7*x)), .3, .15)
def drone(d, f): x = T_(d); return bordas(nor(sum(np.sin(2*np.pi*f*k*x*(1+.0012*k)+2*np.sin(2*np.pi*.13*k*x)) / k for k in (1, 1.5, 2.03, 3.1, 4.24)) * (.7+.3*np.sin(2*np.pi*.4*x))), .7, .4)
def neon(d): x = T_(d); return bordas(nor(np.sign(np.sin(2*np.pi*120*x))*.4 + rui(d,3000,8000)) * (r.random(len(x)//2600+1).repeat(2600)[:len(x)] > .2), .02, .05)
def ding(): x = T_(1.6); return nor(np.sin(2*np.pi*1046*x)*np.exp(-x*3.2) + .4*np.sin(2*np.pi*2093*x)*np.exp(-x*5) + .2*np.sin(2*np.pi*3150*x)*np.exp(-x*9))
def dingruim(): x = T_(2); f = 1046*(1-.32*np.minimum(1, x*1.1)); return nor(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*1.8) + .5*np.sin(2*np.pi*np.cumsum(f*1.06)/SR)*np.exp(-x*2.4))
def corredica(d): x = T_(d); return bordas(nor(rui(d,120,1500)*(.6+.4*np.sin(2*np.pi*17*x)) + .25*np.sin(2*np.pi*(140+60*x/d)*x)), .05, .08)
def baque(f): x = T_(1.1); return nor(np.sin(2*np.pi*f*x*(1-.2*np.minimum(1,x*3)))*np.exp(-x*6) + .6*nor(rui(1.1,90,1600))*np.exp(-x*22))
def quique(): x = T_(.22); return nor(np.sin(2*np.pi*(210-220*x)*x)*np.exp(-x*22) + .3*nor(rui(.22,300,2400))*np.exp(-x*60))
def pulso(): x = T_(.6); return nor(np.sin(2*np.pi*50*x)*np.exp(-x*13) + np.where(x>.2, np.sin(2*np.pi*46*(x-.2))*np.exp(-(x-.2)*13), 0)*.75)
def osso(): x = T_(.35); return nor(sum(np.where(x>a, nor(rui(.35,900,5200))*np.exp(-np.maximum(0,x-a)*90), 0)*v for a, v in ((0,.6),(.05,.8),(.09,1),(.16,.7),(.2,.9))))
def ranger(d): x = T_(d); f = 310+140*np.sin(2*np.pi*1.3*x)+60*np.sin(2*np.pi*7*x); return bordas(nor(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.3+np.sin(2*np.pi*np.cumsum(f*2.02)/SR)*.5+nor(rui(d,200,2500))*.6))
def sopro(d): x = T_(d); return bordas(nor(rui(d,250,900)*(.6+.4*np.sin(2*np.pi*.31*x))), .5, .3)
def agudo(d): x = T_(d); return bordas(nor(sum(np.sin(2*np.pi*f*x*(1+.02*x)+3*np.sin(2*np.pi*5.5*x+f)) for f in (1180,1249,1322,1401,1870))) * (x/x[-1])**1.2, .02, .05)
def respira(d):
    x = T_(d); c = (x % 2.1)/2.1; e = np.where(c<.42, np.sin(np.pi*c/.42), np.where((c>.5)&(c<.97), .8*np.sin(np.pi*(c-.5)/.47), 0)); return bordas(nor(rui(d,180,1300)*(1+.7*np.sin(2*np.pi*31*x)))*e, .1, .2)
def ofega(d): x = T_(d); c = (x % .62)/.62; return bordas(nor(rui(d,500,2600))*np.maximum(0,np.sin(2*np.pi*c))**1.3, .05, .1)
def pisada(): x = T_(.16); return nor(np.sin(2*np.pi*88*x)*np.exp(-x*34)+.7*nor(rui(.16,200,2600))*np.exp(-x*48))
def estalo(): x = T_(.5); return nor(np.sin(2*np.pi*64*x)*np.exp(-x*14)+.8*nor(rui(.5,700,6000))*np.exp(-x*55))
def grito(d):
    x = T_(d); f = 520+260*np.sin(2*np.pi*9*x)+200*x/d; g = sum(np.sign(np.sin(2*np.pi*np.cumsum(f*k)/SR))/k for k in (1,1.07,1.51,2.13)); return nor(g*(1+.6*np.sin(2*np.pi*43*x))+3.2*nor(rui(d,700,5200)))*np.minimum(1,x*140)
