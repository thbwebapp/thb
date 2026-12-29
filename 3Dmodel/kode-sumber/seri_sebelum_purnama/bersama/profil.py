import sys; AR=list(sys.argv)
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lihat, dunia as D, time
n=AR[1]; t0=float(AR[2]); sk=float(AR[3]) if len(AR)>3 else 1.
pg,tutup,W,H_=D.buka(sk); info=D.keterangan(n); pg.evaluate('([n,i])=>siapkan(n,i)',[n,info])
JS='''([t,k])=>{const g=dunia.r.getContext(),px=new Uint8Array(4),a=performance.now();for(let i=0;i<k;i++){dunia.gambar(t+i/30,true);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px)}return (performance.now()-a)/k}'''
pg.evaluate(JS,[t0,2]); print('dasar',round(pg.evaluate(JS,[t0,4])),'ms')
def uji(nm,js):
    pg.evaluate(js); pg.evaluate(JS,[t0,1]); print(nm,round(pg.evaluate(JS,[t0,4])),'ms',flush=True)
