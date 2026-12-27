# gaya.py - pembantu foto: data(jam=9), JS berisi S.taruh/S.jalan/S.kam/S.tunggu; lihat foto_contoh.py
import os, sys, json; A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); SIMPAN = os.environ.get('SIMPAN', '/tmp/data_bot.json')
from alat_uji import *
D=json.load(open(SIMPAN))
def data(**k):
    d=json.loads(json.dumps(D)); d['jam']=k.pop('jam',9.5); d['misi']={'selesai':['u%d'%i for i in range(1,10)],'aktif':{},'lacak':None}; d.update(k); return json.dumps(d)
JS='''window.S = { taruh(x,z,a=0){ SN.G.uji=false; SN.G.pemain.taruh(x,z,a); }, jalan(n){ for(let i=0;i<n;i++) SN.langkah(1/30); }, kam(y,p,j){ const k=SN.G.pemain.kam; k.yaw=y; k.pit=p; k.j=k.jk=j; }, tunggu: (ms)=>new Promise(r=>setTimeout(r,ms)) }'''
