# lembar gerakan: beberapa gambar per detik untuk satu/lebih shot
import sys; AR=list(sys.argv)
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lihat, dunia as D, cv2, numpy as np, time
fps=float(AR[2]); pg,tutup,W,H_=D.buka(.2); t0=time.time()
for n in AR[1].split(','):
    try:
        info=D.keterangan(n); pg.evaluate('([n,i])=>siapkan(n,i)',[n,info]); I=[]
        for k in range(int(info['dur']*fps)):
            t=k/fps+.02; a,L=D.satu(pg,t,W,H_,.2); im=cv2.resize(a[int(H_*.08):int(H_*.92)],(320,151),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{n} {t:.1f}',(4,14),0,.42,(0,255,255),1); I.append(im)
        I+=[I[0]*0]*(-len(I)%6); cv2.imwrite(f'kerja/A_{n}.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]),[1,88]); print(n,len(I),round(time.time()-t0),flush=True)
    except Exception as e: print('GAGAL',n,str(e)[:300])
