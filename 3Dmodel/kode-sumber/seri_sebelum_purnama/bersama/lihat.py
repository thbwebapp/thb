import sys,os,re,time; sys.path.insert(0,'/root/.claude/skills/synced/002a909b-b724-486a-a284-c8ea7a66848c_f60586e0-9b7c-44c2-88ef-4c9d9b2536e9/video-3d-cerita/mesin/dunia'); sys.path.insert(0,'/root/.claude/skills/synced/002a909b-b724-486a-a284-c8ea7a66848c_f60586e0-9b7c-44c2-88ef-4c9d9b2536e9/video-3d-cerita/mesin')
_a=sys.argv; sys.argv=[_a[0]]
import dunia as D, numpy as np, cv2
def lihat(spek,sk=.4,keluar='kerja/L.jpg',kol=3):
    pg,tutup,W,H_=D.buka(sk); I=[]
    for q in spek.split(';'):
        n,ts=q.split(':')
        try:
            t0=time.time(); info=D.keterangan(n); pg.evaluate('([n,i])=>siapkan(n,i)',[n,info]); ol=D.olah(n,info); t1=time.time()
            for t in map(float,ts.split(',')):
                a,L=D.satu(pg,t,W,H_,sk); im=ol(a,t,int(t*30),L,True)[...,::-1].copy(); h=im.shape[0]; im=im[int(h*.05):int(h*.97)].copy(); cv2.putText(im,f'{n} {t}',(8,24),0,.6,(0,255,255),2); I.append(im)
            print(n,'siap',round(t1-t0,1),'gambar',round((time.time()-t1)/len(ts.split(',')),2),flush=True)
        except Exception as e: print('GAGAL',n,str(e)[:500],flush=True)
    w=1920//kol; I=[cv2.resize(i,(w,int(w*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA) for i in I]; I+=[I[0]*0]*(-len(I)%kol); cv2.imwrite(keluar,np.vstack([np.hstack(I[i:i+kol]) for i in range(0,len(I),kol)]),[1,90])
if __name__=='__main__': lihat(_a[1],float(_a[2]) if len(_a)>2 else .4,_a[3] if len(_a)>3 else 'kerja/L.jpg',int(_a[4]) if len(_a)>4 else 3)
