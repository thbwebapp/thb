# main_bot.py u1 u2 … - bot memainkan misi utama sampai selesai; hasil simpanan ditulis ke /tmp/data_bot.json
import os, sys, json; A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); SIMPAN = os.environ.get('SIMPAN', '/tmp/data_bot.json')
from alat_uji import *
u=Uji(640,360); print(u.mulai()); u.e('() => { '+open(A + '/../bot.js').read()+' }')
for m in sys.argv[1:]:
    t=time.time(); ok=u.e('(m) => BOT.main(m, 900)',m); print(m,ok,round(time.time()-t),'dtk'); L=u.e('() => { const l = BOT.log; BOT.log = []; return l; }'); print('\n'.join('  '+x for x in L)); u.cetak()
    if not ok: break
print(u.e('() => ({obat:BOT.obat,makan:BOT.makan,gugur:BOT.gugur,pindah:BOT.pindah,lv:SN.G.data.lv,kep:SN.G.data.kepeng,main:SN.G.data.main,tas:SN.G.data.tas,cat:SN.G.data.catatan.length})')); u.e('() => { localStorage.x = JSON.stringify(SN.G.data); }'); open(SIMPAN,'w').write(u.e('() => JSON.stringify(SN.G.data)')); u.tutup()
