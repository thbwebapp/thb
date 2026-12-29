# klip.py laras:Tabuh_Gong,Gema_Penyibak ki_wungkal:Tempa -> /tmp/klip.jpg : enam pose tiap klip (depan-samping)
import sys,os,subprocess,glob; AR=sys.argv[1:]; S=glob.glob('/root/.claude/skills/synced/*/model-3d-rig/scripts')[0]; sys.path.insert(0,S)
import pratinjau as P,struct,json,numpy as np; from PIL import Image,ImageDraw
D=os.path.dirname(os.path.abspath(__file__)); L=P.Layar(); R=[]
for a in AR:
    i,ks=a.split(':'); f=f'{D}/model/{i}.glb'; b=open(f,'rb').read(); j=json.loads(b[20:20+struct.unpack('<I',b[12:16])[0]]); A=j['accessors']; du={q['name']:max(A[s['input']]['max'][0] for s in q['samplers']) for q in j['animations']}; L.muat(f)
    for k in ks.split(','):
        I=[]
        for n in range(7): t=du[k]*(n+.3)/7; im=P.alas(L.foto(w=260,h=300,az=35,klip=k,t=t,zum=1.15)).convert('RGB'); ImageDraw.Draw(im).text((4,4),f'{i} {k} {t:.1f}/{du[k]:.1f}',fill=(200,0,0)); I.append(np.array(im))
        R.append(np.hstack(I))
L.tutup(); Image.fromarray(np.vstack(R)).save('/tmp/klip.jpg',quality=85)
