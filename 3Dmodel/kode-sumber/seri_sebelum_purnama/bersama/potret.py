# potret.py id [zum y] - potret besar tokoh latar transparan ke bersama/muka/<id>_besar.png
import sys,os,subprocess; S=os.path.dirname(subprocess.run("find /root/.claude/skills /mnt/skills -path '*/model-3d-rig/SKILL.md' 2>/dev/null | head -1",shell=True,capture_output=True,text=True).stdout.strip()); sys.path.insert(0,S+'/scripts')
import pratinjau as P
D=os.path.dirname(os.path.abspath(__file__)); L=P.Layar()
for a in sys.argv[1:]:
    i,*r=a.split(':'); z,y=(float(r[0]),float(r[1])) if r else (2.6,.30); L.muat(f'{D}/model/{i}.glb'); L.foto(w=900,h=900,az=(float(r[4]) if len(r)>4 else -16),klip=(r[2] if len(r)>2 else 'Diam'),t=float(r[3]) if len(r)>3 else .6,zum=z,tengah=[0,y,0]).save(f'{D}/muka/{i}_besar.png')
L.tutup()
