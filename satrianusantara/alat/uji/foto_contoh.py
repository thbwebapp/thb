# foto_contoh.py - contoh memotret tempat, pertarungan, menu, dan peta ke /tmp/g_*.jpg
from gaya import *
u=Uji(1100,620); print(u.mulai(data())); u.e('() => { '+JS+' }')
def ambil(n,js,tunda=300,g=True):
    try: print(n,u.e('async () => { '+js+'; await S.tunggu(%d); return SN.G.mode + " " + SN.G.pemain.st; }'%tunda))
    except Exception as e: print(n,'GAGAL',str(e)[:400])
    if g: u.gambar()
    u.foto(f'/tmp/g_{n}.jpg'); u.cetak()
ambil('srikandi','S.taruh(76,4,3); S.jalan(30); await S.tunggu(2500); SN.G.pemain.ganti(1); for(const m of SN.G.musuh.L) m.sadar(); S.jalan(40); SN.I.tekan.add("jurus"); S.jalan(14); SN.I.tahan.add("serang"); S.jalan(26); const m=SN.G.musuh.L.find(m=>m.hidup); const P=SN.G.pemain; S.kam(Math.atan2(m.pos.x-P.pos.x,m.pos.z-P.pos.z)-.4,.24,5.5)')
ambil('timun','SN.I.tahan.clear(); S.jalan(20); SN.G.pemain.cdGanti=0; SN.G.pemain.ganti(2); SN.G.data.tenaga.timun_mas=60; SN.G.pemain.kebal=9; SN.I.tekan.add("pamungkas"); S.jalan(50); const m=SN.G.musuh.L.find(m=>m.hidup)||{pos:SN.G.pemain.pos}; const P=SN.G.pemain; S.kam(Math.atan2(m.pos.x-P.pos.x,m.pos.z-P.pos.z)-.4,.3,6.5)')
ambil('bos','SN.I.tahan.clear(); SN.G.musuh.bubar(); SN.G.langit.jam=17.7; S.taruh(860,300,0); const k=SN.G.musuh.grup.g_klana; k.aktif=true; k.tamat=0; k.bersih=0; SN.G.musuh.panggilGrup("g_klana"); await S.tunggu(3000); S.jalan(120); S.kam(.2,.14,6)')
ambil('malam','SN.G.musuh.bubar(); SN.G.langit.jam=20; S.taruh(476,82,1.2); await S.tunggu(2500); S.jalan(60); S.kam(1.0,.12,6)')
ambil('ratu','SN.G.langit.jam=9; S.taruh(498,63.5,3.14); S.jalan(20); await S.tunggu(2500); SN.G.dialog.mulai([["ratu","Kerajaan besar bukan yang temboknya tinggi, tetapi yang tetangganya merasa aman."]],{npc:"ratu"}); await S.tunggu(2500); S.jalan(30)')
ambil('peta','for(let i=0;i<3;i++){SN.G.dialog.ketuk?.(); await S.tunggu(100);} S.jalan(5); SN.G.ui.peta(true)',600,False)
ambil('nusantara','SN.G.ui.petaBesar.s=.125; SN.G.ui.petaBesar.x=1300; SN.G.ui.petaBesar.z=-700; SN.G.ui.petaBesar.gambar(); SN.G.ui.petaBesar.sorot({w:"papua"})',300,False)
ambil('regu','SN.G.ui.buka("regu")',500,False)
u.tutup()
