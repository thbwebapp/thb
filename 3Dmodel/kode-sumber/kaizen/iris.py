import numpy as np
from PIL import Image
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def buat_iris(path,N=1024):
    """tekstur mata: 6 cm = lebar penuh; iris cokelat keemasan"""
    g=(np.arange(N)+.5)/N; u,v=np.meshgrid(g,1-g); x=(u-.5)*.060; z=(v-.5)*.060
    r=np.hypot(x,z)/.0108; a=np.arctan2(z,x); C=np.zeros((N,N,3)); C[:]=(.93,.925,.92)
    # bayang kelopak atas pada putih mata + rona hangat tepi
    C*= (1-.42*ss(-.001,.0085,z))[...,None]; C*=np.stack([np.ones_like(r),1-.10*ss(1.5,2.4,r),1-.12*ss(1.5,2.4,r)],-1)
    # iris
    t=np.clip((z/.0108+1)/2,0,1)[...,None]                      # 0 bawah terang -> 1 atas gelap
    dasar=np.array([.98,.66,.20])*(1-t)**1.1+np.array([.36,.17,.05])*(1-(1-t)**1.1)
    rng=np.random.default_rng(3); ser=np.zeros_like(r)
    for k in range(5): ser+=np.sin(a*(23+17*k)+rng.uniform(0,6))*(.5+.5*np.sin(r*9+k))/5
    dasar=dasar*(1+.16*ser*ss(.35,.6,r)*ss(1,.8,r))[...,None]
    seg=np.abs(((a/(2*np.pi)*12)%1)-.5)*2; cin=ss(.035,.0,np.abs(r-(.60+.07*(seg>.5))))      # cincin undakan emas khas Kaizen
    dasar=dasar+cin[...,None]*np.array([.42,.30,.10])*(1-.5*t)
    m=ss(1.02,.97,r)[...,None]; C=C*(1-m)+dasar*m
    tepi=ss(.80,.98,r)*ss(1.06,.99,r); C=C*(1-.86*tepi[...,None])+np.array([.10,.045,.02])*.86*tepi[...,None]
    p=ss(.43,.37,r)[...,None]; C=C*(1-p)+np.array([.035,.018,.012])*p
    # pantulan cahaya
    def el(cx,cz,rx,rz,k): q=np.hypot((x/.0108-cx)/rx,(z/.0108-cz)/rz); return ss(1.08,.92,q)*k
    h=el(-.36,.40,.22,.27,1)+el(.40,-.42,.11,.13,.75); h=np.clip(h,0,1)[...,None]; C=C*(1-h)+h
    Image.fromarray((np.clip(C,0,1)*255).astype(np.uint8)).save(path); return h[...,0]
if __name__=='__main__': buat_iris('tekstur/mata.png')
