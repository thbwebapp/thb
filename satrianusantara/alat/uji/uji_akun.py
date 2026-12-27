# uji_akun.py - masuk, simpan online, dan muat ulang memakai Postgres di memori (tanpa Supabase). Perlu skill keamanan-login.
import glob, sys, subprocess, os, json, urllib.request, time; A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A); from alat_uji import *
S=os.path.dirname((glob.glob('/root/.claude/skills/**/keamanan-login/SKILL.md',recursive=True)+glob.glob('/mnt/**/keamanan-login/SKILL.md',recursive=True))[0])
srv=subprocess.Popen(['node',S+'/scripts/uji/server_uji.mjs',A+'/../../guru','8755'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,env={**os.environ,'MODUL_UJI':os.path.expanduser('~/.cache/modul-uji')})
while 'SIAP' not in srv.stdout.readline(): pass
U='http://127.0.0.1:8755'; rpc=lambda f,**k: json.load(urllib.request.urlopen(urllib.request.Request(U+'/rest/v1/rpc/satria_'+f,data=json.dumps(k).encode(),headers={'content-type':'application/json'})))
kode=urllib.request.urlopen(U+'/_kode').read().decode()
import inspect
try:
    sql=open(A+'/../../guru/sql/pasang.sql').read(); src=open(S+'/scripts/sql/thb_inti.sql').read(); import re
    for f in ('admin_pertama','akun_simpan','masuk'): print(re.search(r'function public\.\{\{p\}\}'+f+r'\([^)]*\)',src).group(0))
    SA='kopi hangat di beranda sore'; r=rpc('admin_pertama',p_kode=kode,p_user='admin',p_nama='Bu Admin',p_rahasia=SA); print(r)
    a=rpc('masuk',p_user='admin',p_rahasia=SA,p_perangkat='uji'); t=a['token']
    m=rpc('akun_simpan',p_token=t,p_isi=dict(username='dika',nama='Dika Pratama',peran='murid',kelas='5A')); print({k:v for k,v in m.items() if k!='pin'}); pin=m.get('pin') or m.get('rahasia_baru')
    u=Uji(844,390,uji=True,sentuh=True); u.g.route('https://lrhagtxqswcwnpdorbuk.supabase.co/**',lambda r:r.fulfill(response=r.fetch(url=r.request.url.replace('https://lrhagtxqswcwnpdorbuk.supabase.co',U))))
    u.g.click('text=Masuk dengan akun'); u.g.wait_for_selector('input[name=username]'); u.foto('/tmp/l1.jpg')
    u.g.fill('input[name=username]','dika'); u.g.fill('input[name=rahasia]',pin); u.g.click('button:text-is("Masuk")'); u.tunggu('document.body.innerText.includes("Halo, Dika")'); u.foto('/tmp/l2.jpg')
    print(u.e('() => document.getElementById("pilih").innerText')); print(u.e('async () => { SN.G.r.setAnimationLoop(null); const d=SN.dataBaru(); d.lv=4; d.main=700; d.misi.selesai=["u1","u2"]; d.catatan=["gatotkaca"]; await SN.mulai(d); return await SN.G.simpan(true); }'))
    k=rpc('kemajuan',p_token=t); print(k)
    u.g.reload(); u.tunggu('window.SN && window.SN.siap'); print(u.e('() => document.getElementById("pilih").innerText')); u.e('() => localStorage.clear()'); u.g.reload(); u.tunggu('window.SN && window.SN.siap'); print('tanpa simpanan lokal:',u.e('() => document.getElementById("pilih").innerText')); u.foto('/tmp/l3.jpg')
    u.tutup()
finally: srv.terminate()
from PIL import Image
o=Image.new('RGB',(844*3,390)); [o.paste(Image.open(f'/tmp/l{i+1}.jpg').resize((844,390)),(i*844,0)) for i in range(3)]; o.save('/tmp/l.jpg')
