# rekam.py - rekam dialog (Supertonic), berhenti begitu pengenal ucapan cocok, lalu bukaan mulut dan garis waktu. Hasil disimpan tiap kalimat, jadi bisa dilanjutkan.
import sys,os,json,re,subprocess,glob,numpy as np,soundfile as sf; sys.argv=['x']; V=glob.glob('/root/.claude/skills/synced/*/video-3d-cerita/mesin')[0]; sys.path[:0]=[os.getcwd(),V]
import suara as S, cerita
os.makedirs('kerja/suara',exist_ok=True); S.unduh(); J='kerja/suara/lines.json'; lama=json.load(open(J)) if os.path.exists(J) else {}; info={}; t=r=None; MAKS=int(os.environ.get('COBA','3'))
for k,w,sc,tx,*g_ in cerita.NASKAH:
    T=cerita.TOKOH[w]; c={**S.SUARA[T['jenis']],**T.get('suara',{}),**(g_[0] if g_ else {})}; sig=json.dumps([w,sc,tx,c],sort_keys=True)
    if lama.get(k,{}).get('sig')==sig and os.path.exists(f'kerja/suara/d_{k}.wav'): info[k]=lama[k]; continue
    # kalimat yang sama pada kunci lain (naskah digeser) dipakai lagi
    best=None; t=t or S.load(); r=r or S.asr()
    for j in range(MAKS):
        x,sr=S.gen(t,tx,c['sid'],c['sp']*(1+.02*(j-1)),16); q,h=S.check(r,x,sr,sc)
        if best is None or q>best[0]+.004: best=(q,h,x)
        if q>=.94: break
    q,h,x=best; m=np.abs(x); i=np.where(m>.012*max(1,m.max()/.5))[0]; x=x[max(0,i[0]-int(.03*sr)):i[-1]+int(.09*sr)]; f=f'kerja/suara/t.wav'; sf.write(f,x,sr); p=c['p']; af=f"asetrate={int(sr*p)},aresample=48000,atempo={1/p:.4f}" if abs(p-1)>.001 else 'aresample=48000'
    if c.get('getar'): af+=',vibrato=f=5.2:d=0.06'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',af+','+c['eq']+',acompressor=threshold=0.1:ratio=2.5:attack=5:release=90,loudnorm=I=-18:TP=-2:LRA=7,alimiter=limit=.89,aresample=48000','-ac','1',f'kerja/suara/d_{k}.wav'],check=True)
    y,_=sf.read(f'kerja/suara/d_{k}.wav',dtype='float32'); info[k]=dict(who=w,text=sc,dur=len(y)/S.SR,q=q,sig=sig,arti=None); json.dump({**lama,**info},open(J,'w'),ensure_ascii=False)
    if q<.86: print('PERIKSA',k,w,round(q,2),'|',sc,'|',h,flush=True)
json.dump(info,open(J,'w'),ensure_ascii=False,indent=1); S.mulut(); s,T=S.garis_waktu()
