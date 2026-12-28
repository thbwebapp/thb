# ucapan-suara.py - musik ceria dan letupan untuk ucapan-animasi.html (12 detik). Pakai: python3 ucapan-suara.py musik.wav (butuh: pip install soundfile). Setelah direkam, ratakan: ffmpeg loudnorm=I=-15:TP=-1.5
import sys, glob, os; sys.path.insert(0, os.path.dirname(glob.glob("/root/.claude/skills/**/cinematic-video/scripts/audio.py", recursive=True)[0]))
import numpy as np, audio as A
T=12.0; SR=A.SR
def letup(g, sd):   # letupan kembang api lembut + kerlip
    r=np.random.default_rng(sd); n=int(.9*SR); t=np.arange(n)/SR
    x=np.sin(2*np.pi*np.cumsum(60+90*np.exp(-t*28))/SR)*np.exp(-t*11)+A.lp(r.normal(0,1,n),2600)*np.exp(-t*15)*.5
    k=A.hp(r.normal(0,1,n),5000)*(r.random(n)>.996)*np.exp(-t*4)*3.2; x=x+k; p=r.uniform(-.5,.5); y=np.stack([x*(1-p),x*(1+p)],1); return y/np.abs(y).max()*g
mekar=[1.75+((i*5)%13)*.15 for i in range(11)]
m=A.musik("ceria",T,.34,seed=11)
k=[(t,letup(.20 if i%2 else .26,i)) for i,t in enumerate(mekar)]+[(.75,A.whoosh(1.1,.13)),(1.0,A.whoosh(1.0,.10)),(1.42,A.pop(.20)),(2.7,A.kilau(.20)),(5.0,A.kilau(.12))]+[(2.75+i*.045,A.pop(.05)) for i in range(0,18,2)]+[(t,letup(.10,50+i)) for i,t in enumerate((6.3,7.2,8.2,9.1))]
y=m+A.place_at(T,k); y/=max(1,np.abs(y).max()/.92); f=int(.6*SR); y[-f:]*=np.linspace(1,0,f)[:,None]; A.save(sys.argv[1],y)
