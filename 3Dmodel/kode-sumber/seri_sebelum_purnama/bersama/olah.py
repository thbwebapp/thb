#!/usr/bin/env python3
# olah.py - alur kerja satu episode, dijalankan dari folder episode.  siap [s01,s02] : muat shot, catat bunyi, lembar gambar  |  render [s..] : dua proses, frame tengah dihitung bila aman  |  tunggu detik  |  jadi : musik, gabung, periksa
import sys; AR=list(sys.argv); sys.argv=['x']
import os,json,time,subprocess,glob,base64; B=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.getcwd(),B]
import numpy as np,cv2,builtins
_p=builtins.print; _sudah={}
def print(*a,**k):
    t=' '.join(map(str,a))[:900]; _sudah[t]=_sudah.get(t,0)+1
    if _sudah[t]<=1 and len(_sudah)<160: _p(t,**k)
builtins.print=print
FPS=30 if int(os.path.basename(os.getcwd())[2:4])<5 else 24
V=glob.glob('/root/.claude/skills/synced/*/video-3d-cerita/mesin')[0]; sys.path[:0]=[V+'/dunia',V]
def semua(): import cerita; return [s['n'] for s in cerita.SHOT]
def siap(L,T=None,sk=.3,kol=4):
    import dunia as D; W,H=1920,1080; pg,tutup,_,_=D.buka(sk); f='kerja/catat.json'; C=json.load(open(f)) if os.path.exists(f) else {}; rows=[]; gagal=0
    for n in L:
        try:
            t0=time.time(); info=D.keterangan(n); pg.evaluate('([n,i])=>siapkan(n,i)',[n,info]); C[n]=pg.evaluate('n=>window.CATAT[n]',n); d=info['dur']; I=[]
            for t in (T or [d*(i+.5)/kol for i in range(kol)]):
                im=mentah(D,pg,min(t,d-.03),hemat=False); h=im.shape[0]; im=cv2.resize(im[int(h*.08):int(h*.92)],(480,227),interpolation=cv2.INTER_AREA); k=next((c for w,o,e,c in info['dialog'] if o<=t<=e),''); cv2.putText(im,f'{n} {t:.1f} {k}',(5,15),0,.45,(0,255,255),1); I.append(im)
            rows.append(I); print(n,'ok',round(d,1),'dtk',round(time.time()-t0,1),flush=True)
        except Exception as e: print('GAGAL',n,str(e)[:600],flush=True); gagal=1
    tutup(); json.dump(C,open(f,'w')); I=[x for r in rows for x in r]
    for j in range(0,len(I),24): q=I[j:j+24]; q+=[q[0]*0]*(-len(q)%4); cv2.imwrite(f'kerja/L{j//24+1}.jpg',np.vstack([np.hstack(q[i:i+4]) for i in range(0,len(q),4)]),[1,86])
    print('lembar',(len(I)+23)//24,'GAGAL' if gagal else 'LULUS')
def mentah(D,pg,t,hemat=True): d,_=pg.evaluate('([t,h])=>gambar(t,h)',[t,hemat]); return cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',',1)[1]),np.uint8),1)
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def tengah(a,b,ba=11.,maks=26.):
    """frame di antara a dan b dari aliran gerak; None bila dua arah tidak sepakat (gerak terlalu cepat, kilatan, potongan kamera)"""
    if np.abs(a[::8,::8].astype(int)-b[::8,::8]).mean()>.9: return None
    h,w=a.shape[:2]; s=.5; g=lambda x: cv2.cvtColor(cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY); A,B_=g(a),g(b); f=DIS.calc(A,B_,None); r=DIS.calc(B_,A,None)
    f,r=[cv2.resize(cv2.GaussianBlur(q,(0,0),1.5),(w,h))/s for q in (f,r)]
    if np.percentile(np.hypot(f[::6,::6,0],f[::6,::6,1]),99)>w*.05: return None
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); p=cv2.remap(a,xx-.5*f[...,0],yy-.5*f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=cv2.remap(b,xx-.5*r[...,0],yy-.5*r[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    e=cv2.blur(np.abs(p.astype(np.float32)-q).max(2),(25,25))[::8,::8]
    if e.max()>maks or np.percentile(e,99.5)>ba: return None
    return cv2.addWeighted(p,.5,q,.5,0)
def teks_cepat(o):
    """warna akhir sudah dibuat di kartu gambar; di sini hanya teks dialog pada 250 baris bawah dan terang di awal shot pertama"""
    G=(1-np.clip(np.sin(np.linspace(0,np.pi/2,250,dtype=np.float32)),0,1)**1.3*.42)[:,None,None]; S=[(a,b,im) for a,b,im in o.sub]; ms=o.cs.get('masuk')
    def f(im,t):
        for a,b,q in S:
            k=float(np.clip((t-a)/.12,0,1)*np.clip((b-t)/.15,0,1))
            if k>0: r=im[-250:].astype(np.float32)/255; r*=1-(1-G)*k; r*=1-q[...,3:4]*k; r+=q[...,2::-1]*k; im[-250:]=np.clip(r*255+.5,0,255).astype(np.uint8)
        if ms and t<ms: u=t/ms; im=(im*(u*u*(3-2*u))).astype(np.uint8)
        return im
    return f
def jml(n): s=next(x for x in json.load(open('kerja/tl.json'))['shots'] if x['n']==n); return int(round((s['t0']+s['dur'])*FPS))-int(round(s['t0']*FPS))
def pekerja(L,sk):
    import dunia as D; from concurrent.futures import ThreadPoolExecutor; cv2.setNumThreads(1); pg,tutup,W,H=D.buka(sk); os.makedirs('kerja/klip',exist_ok=True)
    for n in L:
        o=f'kerja/klip/{n}'
        if os.path.exists(o+'.mp4'): continue
        try: os.close(os.open(o+'.kunci',os.O_CREAT|os.O_EXCL))
        except FileExistsError: continue
        for coba in range(3):
            p=None
            try:
                t0=time.time(); info=D.keterangan(n); pg.evaluate('([n,i])=>siapkan(n,i)',[n,info]); ol=teks_cepat(D.olah(n,info)); N=jml(n); hit=0
                p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','8M','-bufsize','16M','-profile:v','high','-g',str(2*FPS),'-threads','1','-pix_fmt','yuv420p','-r',str(FPS),o+'.part.mp4'],stdin=subprocess.PIPE)
                def tulis(im,i): im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC) if im.shape[0]!=H else im; p.stdin.write(ol(im,i/FPS).tobytes())
                with ThreadPoolExecutor(1) as ex:
                    f=None; a=mentah(D,pg,0.); tulis(a,0); i=0
                    while i<N-1:
                        if i+2<=N-1:
                            b=mentah(D,pg,(i+2)/FPS); m=tengah(a,b)
                            if m is None: m=mentah(D,pg,(i+1)/FPS); hit+=1
                            f and f.result(); f=ex.submit(lambda m=m,b=b,i=i: (tulis(m,i+1),tulis(b,i+2))); a=b; i+=2; hit+=1
                        else: a=mentah(D,pg,(i+1)/FPS); f and f.result(); f=ex.submit(tulis,a,i+1); i+=1; hit+=1
                    f and f.result()
                p.stdin.close(); assert p.wait()==0; os.replace(o+'.part.mp4',o+'.mp4'); os.remove(o+'.kunci'); print('KLIP',n,N,'frame, digambar',hit+1,',',round(time.time()-t0),'detik',flush=True); break
            except Exception as e:
                p and p.kill(); print('  ',n,'diulang:',str(e).strip()[:200],flush=True)
                if coba==2: os.remove(o+'.kunci'); break
                try: tutup()
                except Exception: pass
                time.sleep(4); pg,tutup,W,H=D.buka(sk)
    tutup()
def render(L,sk=.74 if FPS==30 else .70):
    for f in glob.glob('kerja/klip/*.kunci'): os.remove(f)
    for n in L:
        if os.path.exists(f'kerja/klip/{n}.mp4'): os.remove(f'kerja/klip/{n}.mp4')
    import dunia as D; L=sorted(L,key=lambda n:-D.keterangan(n)['dur']); g=open('kerja/render.txt','w')
    for i in (0,1): subprocess.Popen(['nice','-n','15',sys.executable,__file__,'pekerja',','.join(L if i==0 else L[1:]+L[:1]),str(sk)],stdout=g,stderr=g,start_new_session=True)
    print('render dimulai',len(L),'shot',round(sum(D.keterangan(n)['dur'] for n in L)*FPS),'frame')
def tunggu(d):
    t0=time.time(); S=semua()
    while time.time()-t0<d:
        r=[n for n in S if not os.path.exists(f'kerja/klip/{n}.mp4')]
        if not r: break
        if not subprocess.run(['pgrep','-f','olah.py pekerja'],capture_output=True,text=True).stdout: break
        time.sleep(3)
    print('belum:',','.join(n for n in S if not os.path.exists(f'kerja/klip/{n}.mp4')) or 'SEMUA SELESAI'); print(open('kerja/render.txt').read()[-700:])
def jadi():
    for q in ('musik.py','dengar.py','gabung.py','periksa.py'): r=subprocess.run([sys.executable,B+'/'+q],capture_output=True,text=True); print('==',q); print(r.stdout[-2600:],r.stderr[-900:] if r.returncode else ''); 
def baru(no):
    os.makedirs('kerja',exist_ok=True)
    for f in ('efek.js','latar.js','sutradara.js','tempat_seri.js','tempat_kota.js','judul.ttf','model'):
        if not os.path.exists(f): os.symlink('../bersama/'+f,f)
def suara(): r=subprocess.run([sys.executable,B+'/rekam.py'],capture_output=True,text=True); print('\n'.join(l[:170] for l in r.stdout.split('\n') if 'PERIKSA' in l or 'GAGAL' in l),r.stderr[-900:] if r.returncode else ''); T=json.load(open('kerja/tl.json')); print('total',round(T['total'],1),' '.join(f"{s['n']}:{s['dur']:.1f}[{' '.join(f'{k}@{o:.1f}' for k,o in s['lines'])}]" for s in T['shots']))
if __name__=='__main__':
    c=AR[1]; a=AR[2] if len(AR)>2 else ''
    if c=='siap': siap(a.split(',') if a else semua(),[float(x) for x in AR[3].split(',')] if len(AR)>3 else None)
    elif c=='render': render(a.split(',') if a else semua())
    elif c=='pekerja': pekerja(a.split(','),float(AR[3]))
    elif c=='tunggu': tunggu(float(a or 540))
    elif c=='jadi': jadi()
    elif c=='baru': baru(a)
    elif c=='suara': suara()
