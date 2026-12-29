# periksa.py - lembar gambar tiap 2 detik dan hitungan kilatan cahaya
import cv2,numpy as np,os,sys; sys.path.insert(0,os.getcwd()); import cerita; FPS=30 if cerita.NO<5 else 24
c=cv2.VideoCapture(f'hasil/{cerita.FILE}.mp4'); L=[]; I=[]; n=0
while True:
    ok,f=c.read()
    if not ok: break
    s=cv2.resize(f,(64,36),interpolation=cv2.INTER_AREA).astype(np.float32)/255; L.append(((s**2.2)@np.array([.0722,.7152,.2126],np.float32))[4:32])
    if n%(2*FPS)==FPS: I.append(cv2.putText(cv2.resize(f,(384,216),interpolation=cv2.INTER_AREA),f'{n/FPS:.0f}s',(6,18),0,.5,(0,255,255),1))
    n+=1
m=np.array(L).reshape(n,-1); ref=m[0].copy(); ar=np.zeros(m.shape[1]); K=np.zeros((n,m.shape[1]),bool)
for i in range(1,n):
    d=m[i]-ref; up=(d>.10)&(ref<.8)&(ar<=0); dn=(d<-.10)&(m[i]<.8)&(ar>=0); K[i]=up|dn; ar[up]=1; ar[dn]=-1; ref=np.where(up|dn,m[i],np.where(ar>0,np.maximum(ref,m[i]),np.where(ar<0,np.minimum(ref,m[i]),ref)))
S=np.cumsum(K,0); w=[(S[min(n-1,i+FPS)]-S[i]) for i in range(0,n,3)]; b=[(np.sort(x)[int(len(x)*.75)]/2,i*3/FPS) for i,x in enumerate(w)]; print('frame',n,'lama',round(n/FPS,2),'kilat terbanyak per detik di >=25% layar:',max(b))
I+=[I[0]*0]*(-len(I)%8); cv2.imwrite('kerja/akhir.jpg',np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]),[1,86])
