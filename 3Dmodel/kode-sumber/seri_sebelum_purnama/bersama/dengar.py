import sys,json,os,soundfile as sf,numpy as np; V='/root/.claude/skills/synced/002a909b-b724-486a-a284-c8ea7a66848c_f60586e0-9b7c-44c2-88ef-4c9d9b2536e9/video-3d-cerita/mesin'; sys.path.insert(0,V); sys.path.insert(0,os.getcwd()); sys.argv=['x']
import suara as S, cerita, difflib
r=S.asr(); x,sr=sf.read('kerja/campur.wav'); x=x.mean(1).astype(np.float32); NK={n[0]:n for n in cerita.NASKAH}
for s in json.load(open('kerja/tl.json'))['shots']:
    for k,o in s['lines']:
        d=sf.info(f'kerja/suara/d_{k}.wav').duration; a=int((s['t0']+o-.15)*sr); b=int((s['t0']+o+d+.25)*sr); c,h=S.check(r,x[a:b],sr,NK[k][2]); print(f'{k} {c:.2f} | {NK[k][2]} | {h}')
