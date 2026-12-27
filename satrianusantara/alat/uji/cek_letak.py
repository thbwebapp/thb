# cek_letak.py - peti, aksara, hewan, kemah, warga, dan titik misi harus berada di darat yang landai (<<<< = perlu dipindah)
import os; R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
import numpy as np, json, re, subprocess
m=json.load(open(R + '/data/jawa_medan.json')); H=np.fromfile(R + '/data/jawa_tinggi.bin','<u2').reshape(m['nz'],m['nx'])/65535*(m['hi']-m['lo'])+m['lo']; J=np.fromfile(R + '/data/jawa_lahan.bin','u1').reshape(m['nz'],m['nx'])&15
def ij(x,z): return int(round((z-m['z0'])/2)),int(round((x-m['x0'])/2))
def h(x,z): return H[ij(x,z)]
o=subprocess.run(['node','--input-type=module','-e',"globalThis.document={createElement:()=>({getContext:()=>new Proxy({},{get:()=>()=>({addColorStop(){}})})})};globalThis.window=globalThis;globalThis.self=globalThis;const d=await import('__R__/js/wilayah/jawa_dunia.js');const c=await import('__R__/js/wilayah/jawa_cerita.js');console.log(JSON.stringify({P:d.PETI,A:d.AKSARA,H:d.HEWAN,K:d.KEMAH,W:c.WARGA,M:c.MISI}))".replace("__R__", R)],capture_output=True,text=True); 
if o.returncode: print(o.stderr[-1500:])
D=json.loads(o.stdout)
def lap(n,x,z,mn=1.0,kem=.9):
    y=h(x,z); i,j=ij(x,z); g=np.hypot(*[a[2,2] for a in np.gradient(H[i-2:i+3,j-2:j+3],2.0)]); f='' if y>mn and g<kem else '  <<<<'
    if f or n.startswith('p01'): print(n,(x,z),'tinggi',round(float(y),1),'miring',round(float(g),2),'jenis',J[i,j],f)
for k,(x,z,_) in D['P'].items(): lap(k,x,z)
for i,(x,z) in enumerate(D['A']): lap('aks%d'%i,x,z)
for a in D['H']: lap('hewan '+a[0],a[1],a[2])
for k,(x,z,*_) in D['K'].items(): lap(k,x,z,1.2,.45)
for w in D['W']: t=m['tempat'][w['di']]; lap('warga '+w['id'],t['x']+w['x'],t['z']+w['z'],1.2,.6)
for q,M in D['M'].items():
    for L in M['langkah']:
        for t in L.get('titik',[]):
            if isinstance(t,list): lap(q+' titik',*t)
print('pulau ujung kulon:'); 
for z in range(-165,-100,6): print(z,' '.join(f"{h(x,z):5.1f}" for x in range(-990,-880,6)))
