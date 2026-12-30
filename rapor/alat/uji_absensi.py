# uji_absensi.py - uji layar absensi otomatis Rapor SD dengan Firebase dan Presensi tiruan (database asli tidak disentuh). Pakai: python3 rapor/alat/uji_absensi.py
import json,re,threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
import os,tempfile; SINI=os.path.dirname(os.path.abspath(__file__)); AKAR=os.path.dirname(os.path.dirname(SINI)); GBR=tempfile.mkdtemp(prefix='uji-rapor-')+'/'
h=functools.partial(type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory=AKAR)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),h); threading.Thread(target=srv.serve_forever,daemon=True).start()
FB=open(SINI+'/firebase-tiruan.js',encoding='utf-8').read()
siswa={f's{i}':{'nama':n,'nis':nis,'kelas':'k1','urut':i,'agama':'Islam'} for i,(n,nis) in enumerate([('Ani Lestari','101'),('Budi Santoso','102'),('Citra Dewi',''),('Dodi Putra','104'),('Eka Baru','999')],1)}
AWAL={'users':{'adm':{'email':'a@x','nama':'Admin','admin':True,'wali':[],'gm':[]},'wal':{'email':'w@x','nama':'Wali','admin':False,'wali':['k1'],'gm':[]},'kep':{'email':'k@x','nama':'Kepsek','kepsek':True,'wali':[],'gm':[]}},
 'pengaturan':{'umum':{'tahun':'2026/2027','sekolah':'SD Uji','kepsek':'Bu K','tgl':'2027-06-18'}},'kelas':{'k1':{'nama':'IV A','wali':'Wali'}},'siswa':siswa,'mapel':{'m1':{'nama':'Matematika','urut':1}},'ekskul':{},'nilai':{},
 'absen':{'s2_2':{'kelas':'k1','sem':'2','siswa':'s2','s':5},'s1_1':{'kelas':'k1','sem':'1','siswa':'s1','s':3,'i':1,'a':0}}}
PRES={'mode':'ok','hari':3,'baris':[{'nama':'Ani Lestari','nis':'101','s':1,'i':0,'a':0},{'nama':'Budi Santoso','nis':'102','s':2,'i':0,'a':1},{'nama':'citra  dewi','nis':None,'s':0,'i':1,'a':0},{'nama':'Dodi Putra','nis':'104','s':0,'i':0,'a':0}]}
minta=[]; gagal=[]; n=0
def cek(b,m,x=None):
    global n; n+=1
    if not b: gagal.append(f'{m} -> {x}')
def rpc(route):
    u=route.request.url; b=json.loads(route.request.post_data or '{}'); f=u.split('/rpc/')[1]; minta.append((f,b))
    if route.request.method=='OPTIONS': return route.fulfill(status=200)
    R={'ok':True}
    if f=='pj_rapor_absensi':
        if PRES['mode']=='putus' or b['p_kunci']!='K'*64: R={'ok':False,'putus':True,'pesan':'Sambungan ke Presensi dan Jurnal sudah dimatikan.'}
        elif PRES['mode']=='mati': return route.abort()
        elif b['p_isi']['dari']!='2027-01-01': R={'ok':True,'hari':0,'terakhir':None,'baris':[{**x,'s':0,'i':0,'a':0} for x in PRES['baris']]}
        else: R={'ok':True,'hari':PRES['hari'],'terakhir':'2027-01-12' if PRES['hari'] else None,'baris':PRES['baris']}
    elif f=='pj_masuk': R={'ok':True,'token':'T','akun':{'peran':'admin','nama':'Kepala'}}
    elif f=='pj_ds_rapor_ambil': R={'ok':True,'siswa':[],'guru':[]}
    elif f=='pj_rapor_sambung': R={'ok':True,'kunci':'K'*64}
    route.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'},body=json.dumps(R))
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'))
    cx=br.new_context(viewport={'width':1200,'height':800},service_workers='block'); state={'u':'adm'}; cx.set_default_timeout(6000)
    def fb(route):
        nm=route.request.url
        if 'firebase-app-compat' in nm: route.fulfill(content_type='text/javascript',body=f"window.__AWAL={json.dumps(AWAL)};window.__USER={json.dumps({'uid':state['u'],'email':state['u']+'@x'})};"+FB)
        else: route.fulfill(content_type='text/javascript',body='')
    cx.route('**/firebasejs/**',fb); cx.route('**/cdnjs.cloudflare.com/**',lambda r:r.fulfill(content_type='text/javascript',body='')); cx.route('**/rest/v1/rpc/**',rpc); cx.route('**/fonts.g**',lambda r:r.abort())
    galat=[]
    def buka(u):
        state['u']=u; pg=cx.new_page(); pg.on('pageerror',lambda e:galat.append(str(e))); pg.on('dialog',lambda d:d.accept()); pg.goto('http://127.0.0.1:8123/rapor/'); pg.wait_for_function("typeof S!='undefined'&&S.kelas.length&&S.siswa.length&&S.me"); return pg
    absen=lambda pg:pg.evaluate("window.__D.absen"); rp=lambda pg:pg.evaluate("window.__D.riwayat||{}")
    kotak=lambda pg:pg.evaluate("[...document.querySelectorAll('tr[data-a]')].map(t=>[...t.querySelectorAll('input.n')].map(i=>i.value).join())")
    # 1. admin, belum menyala: angka tidak berubah
    pg=buka('adm'); pg.evaluate("S.sem='2';nav('absen')"); pg.wait_for_selector('tr[data-a]'); pg.wait_for_timeout(300)
    cek('Nyalakan' in pg.inner_text('main') and kotak(pg)==[',,','5,,',',,',',,',',,'],'sebelum dinyalakan tidak ada yang terisi',kotak(pg)); cek(not [m for m in minta if m[0]=='pj_rapor_absensi'],'tidak meminta data sebelum menyala')
    # 2. menyalakan
    pg.click('text=Nyalakan'); pg.wait_for_selector('#dsk[open]'); cek('belum menyala' in pg.inner_text('#dsk') and 'Hubungkan dulu' in pg.inner_text('#dsk'),'kartu: belum menyala',pg.inner_text('#dsk'))
    pg.fill('#dsu','kepala'); pg.fill('#dsp','rahasia panjang sekali'); pg.click('#dsk button:has-text("Hubungkan")'); pg.wait_for_selector('text=Terhubung sebagai'); pg.screenshot(path=GBR+'1-kartu.png'); pg.click('#dsk button:has-text("Nyalakan")'); pg.wait_for_selector('#dsk >> text=menyala, dinyalakan'); cek(pg.evaluate("window.__D.pengaturan.presensi.k")=='K'*64,'kunci tersimpan di pengaturan')
    pg.screenshot(path=GBR+'2-menyala.png'); pg.close()
    # 3. wali kelas: terisi otomatis, manual tidak ditimpa
    pg=buka('wal'); pg.evaluate("S.sem='2';nav('absen')"); pg.wait_for_selector('text=Terisi otomatis'); pg.wait_for_timeout(300)
    cek(kotak(pg)==['1,0,0','5,0,1','0,1,0','0,0,0',',,'],'terisi dari Presensi, angka manual Budi (5) tetap',kotak(pg)); t=pg.inner_text('main'); cek('3 hari tercatat, terakhir 12 Januari 2027' in t and '1 angka berbeda' in t and 'Presensi: 2' in t and 'Eka Baru' in t,'keterangan di layar',t[:600]); pg.screenshot(path=GBR+'3-absensi.png')
    A=absen(pg); cek(A['s1_2']=={'kelas':'k1','sem':'2','siswa':'s1','s':1,'i':0,'a':0,'p':{'s':1,'i':0,'a':0}},'dokumen absen',A['s1_2']); cek(A['s2_2']['s']==5 and A['s2_2']['p']=={'i':0,'a':1},'catatan otomatis Budi',A['s2_2']); cek('s5_2' not in A,'siswa tanpa pasangan tidak ditulis')
    cek(any('Otomatis dari Presensi' in r['ket'] and 'Ani Lestari: Sakit – → 1' in r['ket'] for r in rp(pg).values()),'riwayat',rp(pg)); m=[b for f,b in minta if f=='pj_rapor_absensi'][-1]; cek(m['p_isi']=={'kelas':'IV A','dari':'2027-01-01','sampai':'2027-06-30'},'rentang semester 2',m)
    k0=len([1 for f,_ in minta if f=='pj_rapor_absensi']); w0=pg.evaluate("window.__tulis.length"); pg.evaluate("nav('beranda')"); pg.evaluate("nav('absen')"); pg.wait_for_timeout(300); cek(len([1 for f,_ in minta if f=='pj_rapor_absensi'])==k0 and pg.evaluate("window.__tulis.length")==w0,'tidak meminta atau menulis berulang')
    # 4. ubah manual, Presensi bertambah
    pg.fill('tr[data-a=s1] input >> nth=0','4'); pg.press('tr[data-a=s1] input >> nth=0','Tab'); pg.wait_for_timeout(250); cek('2 angka berbeda' in pg.inner_text('main') and 'Presensi: 1' in pg.inner_text('tr[data-a=s1]'),'angka yang diubah ditandai',pg.inner_text('main')[:500])
    PRES['baris'][0]['s']=2; PRES['baris'][3]['a']=1; PRES['hari']=5; pg.click('button:has-text("Perbarui")'); pg.wait_for_function("document.querySelector('main').innerText.includes('5 hari tercatat')"); cek(kotak(pg)[0]=='4,0,0' and kotak(pg)[3]=='0,0,1','perbarui: manual tetap, yang lain ikut',kotak(pg)); cek('Presensi: 2' in pg.inner_text('tr[data-a=s1]'),'angka Presensi terbaru tampil')
    # 5. kosongkan = kembali otomatis
    pg.fill('tr[data-a=s1] input >> nth=0',''); pg.press('tr[data-a=s1] input >> nth=0','Enter'); pg.evaluate("document.activeElement.blur()"); pg.wait_for_function("window.__D.absen.s1_2.s===2"); pg.wait_for_timeout(400); cek(kotak(pg)[0]=='2,0,0','dikosongkan kembali ke otomatis',kotak(pg))
    # 6. mengetik saat data datang
    PRES['baris'][2]['i']=2; pg.focus('tr[data-a=s4] input >> nth=1'); pg.keyboard.type('7'); pg.evaluate("AO.isi(1)"); pg.wait_for_function("window.__D.absen.s3_2.i===2"); pg.wait_for_timeout(200); cek(pg.input_value('tr[data-a=s4] input >> nth=1') in ('07','7','70') and pg.evaluate("document.activeElement.matches('tr[data-a=s4] input')"),'ketikan tidak hilang',pg.input_value('tr[data-a=s4] input >> nth=1')); pg.keyboard.press('Tab'); pg.wait_for_timeout(300); cek(absen(pg)['s4_2']['i'] in (7,70) and kotak(pg)[2]=='0,2,0','ketikan tersimpan, yang lain disegarkan',[absen(pg)['s4_2'],kotak(pg)])
    # 7. pakai semua angka Presensi
    pg.click('text=Pakai semua angka Presensi'); pg.wait_for_function("window.__D.absen.s2_2.s===2&&window.__D.absen.s4_2.i===0"); pg.wait_for_timeout(300); cek('berbeda dari Presensi' not in pg.inner_text('main') and absen(pg)['s2_2']['p']['s']==2,'semua angka Presensi dipakai',absen(pg)['s2_2'])
    # 8. semester 1: tidak ada presensi, manual utuh
    pg.evaluate("sel('sem','1')"); pg.wait_for_selector('text=Belum ada presensi kelas ini'); cek(absen(pg)['s1_1']=={'kelas':'k1','sem':'1','siswa':'s1','s':3,'i':1,'a':0} and kotak(pg)[0]=='3,1,0','semester 1 tidak tersentuh',kotak(pg))
    # 9. cetak ikut diperbarui
    pg.evaluate("sel('sem','2')"); pg.wait_for_timeout(200); PRES['baris'][0]['a']=1; pg.evaluate("nav('cetak')"); pg.wait_for_timeout(300); pg.evaluate("AO.isi(1)"); pg.wait_for_function("window.__D.absen.s1_2.a===1"); pg.wait_for_timeout(300); cek('Presensi:' not in pg.inner_text('#rapor') and 'Terisi otomatis' not in pg.inner_text('#rapor'),'keterangan tidak masuk cetakan')
    # 10. perangkat lain mengubah angka sesudah halaman dibuka
    pg.evaluate("nav('absen')"); pg.wait_for_timeout(200); pg.evaluate("window.__D.absen.s1_2.s=9"); PRES['baris'][0]['s']=3; pg.evaluate("AO.isi(1)"); pg.wait_for_timeout(500); cek(absen(pg)['s1_2']['s']==9,'perubahan dari perangkat lain tidak tertimpa',absen(pg)['s1_2'])
    # 11. gangguan dan sambungan mati
    PRES['mode']='mati'; pg.evaluate("AO.isi(1)"); pg.wait_for_selector('text=tidak bisa dihubungi'); PRES['mode']='putus'; pg.click('text=Coba lagi'); pg.wait_for_selector('text=sudah dimatikan'); PRES['mode']='ok'
    # 12. semester dikunci
    pg.evaluate("window.__D.pengaturan.umum.kunci2=true;firebase.firestore().collection('x').doc('y').set({})"); pg.wait_for_timeout(300); w0=pg.evaluate("window.__tulis.filter(x=>x[0]=='absen').length"); PRES['baris'][3]['a']=3; pg.evaluate("AO.isi(1)"); pg.wait_for_timeout(300); cek(pg.evaluate("window.__tulis.filter(x=>x[0]=='absen').length")==w0 and 'Terisi otomatis' not in pg.inner_text('main'),'semester terkunci tidak diubah'); pg.evaluate("window.__D.pengaturan.umum.kunci2=false;firebase.firestore().collection('x').doc('y').set({})"); pg.close()
    # 13. kepala sekolah hanya melihat
    k0=len(minta); pg=buka('kep'); pg.evaluate("S.sem='2';nav('absen')"); pg.wait_for_selector('tr[data-a]'); pg.wait_for_timeout(300); cek(len(minta)==k0 and not pg.evaluate("window.__tulis.filter(x=>x[0]=='absen').length"),'kepala sekolah tidak menulis'); pg.close()
    # 14. HP dan mematikan
    pg=buka('wal'); pg.set_viewport_size({'width':390,'height':800}); pg.evaluate("S.sem='2';nav('absen')"); pg.wait_for_selector('text=Terisi otomatis'); pg.wait_for_timeout(300); pg.screenshot(path=GBR+'4-hp.png'); pg.close()
    pg=buka('adm'); pg.evaluate("PS.buka(true);nav('kelas')"); pg.fill('#dsu','kepala'); pg.fill('#dsp','x'); pg.click('#dsk button:has-text("Hubungkan")'); pg.wait_for_selector('#dsk button:has-text("Matikan")'); pg.click('#dsk button:has-text("Matikan")'); pg.wait_for_selector('#dsk >> text=belum menyala'); cek('presensi' not in pg.evaluate("window.__D.pengaturan") and ('pj_rapor_putus',{'p_token':'T'}) in minta,'dimatikan')
    cek(not galat,'tanpa galat JavaScript',galat); br.close()
print(('GAGAL %d dari %d\n - '%(len(gagal),n)+'\n - '.join(gagal)) if gagal else f'LULUS {n} uji layar absensi otomatis. Gambar: {GBR}')
