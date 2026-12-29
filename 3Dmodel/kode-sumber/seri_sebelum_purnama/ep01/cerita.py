# Sebelum Purnama, episode 1 - Damar: Lampu Terakhir. Adegan di dunia.js, musik dan bunyi di bunyi.py
JUDUL='Damar: Lampu Terakhir'; FILE='Ep01 Damar - Lampu Terakhir'; UKURAN=(1920,1080); BAHASA='id'
BARIS_TOKOH=''; KREDIT=['']; LATAR_KREDIT='s01'; LAMA_KREDIT=5.0
W=lambda h: tuple(int(h[i:i+2],16) for i in (1,3,5))
TOKOH=dict(
 panca=dict(nama='Kakek Panca',jenis='kakek',warna=W('#9fe0b4'),suara=dict(sid=6,sp=.90,p=1.0)),
 damar=dict(nama='Damar',jenis='pria',warna=W('#ffd070'),suara=dict(sid=8,sp=1.03,p=1.10)),
 pipit=dict(nama='Pipit',jenis='anak_p',warna=W('#fff07a'),suara=dict(sid=0,sp=.95,p=1.24)),
 nenek=dict(nama='Nenek',jenis='nenek',warna=W('#ffcfa0'),suara=dict(sid=3,sp=.84,p=.90)))
NASKAH=[(a,b,c,d) for a,b,c,d in [
('a1','panca','Dua puluh lima malam sebelum purnama, cahaya Nusantara mulai hilang.',''),
('a2','panca','Semuanya bermula di Kampung Sela, dari seorang penjaga lampu bernama Damar.',''),
('b1','damar','Selamat malam, Lampu Empat. Jangan padam dulu, ya.',''),
('b2','damar','Kamu juga, Lampu Lima.',''),
('c1','panca','Tidak ada yang tahu rahasia Damar. Penjaga lampu itu... takut gelap.',''),
('d1','damar','Lho? Lampu Tujuh?',''),
('d2','damar','Lampu Enam juga? Siapa di sana?',''),
('e1','damar','Tunggu! Jangan padam semua!',''),
('f1','damar','Tinggal satu. Kalau yang ini ikut padam...',''),
('f2','damar','Aku pulang saja.',''),
('g1','pipit','Ayah... Ayah di mana?',''),
('g2','damar','Ada anak kecil di sana.',''),
('h1','damar','Jangan lihat ke belakang. Jangan lihat ke belakang.',''),
('i1','damar','Hei. Kamu sendirian?',''),
('i2','pipit','Namaku Pipit. Aku terpisah dari Ayah. Kakak tidak takut?',''),
('i3','damar','Takut. Takut sekali.',''),
('i4','pipit','Kalau begitu, kita takutnya berdua saja.',''),
('j1','pipit','Lampionku mati. Boleh minta apinya?',''),
('j2','damar','Kalau kubagi, nanti punyaku padam.',''),
('k1','nenek','Damar, api yang dibagi tidak pernah berkurang.',''),
('l1','damar','Tidak berkurang. Malah jadi dua!',''),
('l2','pipit','Ayo, kita bagi ke semua orang!',''),
('m1','damar','Ambil apinya! Bagikan lagi!',''),
('n1','damar','Pipit, ke belakangku!',''),
('n2','damar','Kampung ini tidak akan gelap lagi!',''),
('o1','damar','Kamu... juga takut?',''),
('p1','pipit','Kak, bunyi apa itu?',''),
('p2','damar','Gong Kak Laras. Kenapa suaranya sumbang?',''),
('q1','panca','Malam itu juga, Damar berangkat ke bukit. Perjalanannya baru dimulai.','')]]
NASKAH=[(a,b,c,d or c) for a,b,c,d in NASKAH]
S=lambda n,**k: dict(n=n,jenis='dunia',kontras=.14,jenuh=1.04,wb=(1.0,1.0,1.0),**k)
SHOT=[
 S('s01',dialog=['a1','a2'],awal=.8,jeda=.45,akhir=.9,masuk=.8),
 S('s02',dialog=['b1','b2'],awal=.7,jeda=.9,akhir=.7),
 S('s03',dialog=['c1'],awal=.4,akhir=1.0),
 S('s04',dialog=['d1','d2'],awal=1.5,jeda=1.1,akhir=.5),
 S('s05',dialog=['e1'],awal=.6,akhir=2.4),
 S('s06',dialog=['f1','f2'],awal=1.2,jeda=.9,akhir=.6),
 S('s07',dialog=['g1','g2'],awal=.9,jeda=.6,akhir=.8),
 S('s08',dialog=['h1'],awal=.7,akhir=1.6),
 S('s09',dialog=['i1','i2','i3','i4'],awal=.6,jeda=.35,akhir=.5),
 S('s10',dialog=['j1','j2'],awal=.4,jeda=.4,akhir=.9),
 S('s11',dialog=['k1'],awal=.9,akhir=.9),
 S('s12',dialog=['l1','l2'],awal=2.1,jeda=.4,akhir=.4),
 S('s13',dialog=['m1'],awal=1.0,akhir=5.6),
 S('s14',dialog=['n1','n2'],awal=1.6,jeda=2.2,akhir=1.5),
 S('s15',dialog=['o1'],awal=1.3,akhir=1.9),
 S('s16',dialog=['p1','p2'],awal=1.7,jeda=.3,akhir=.6),
 S('s17',dialog=['q1'],awal=.6,akhir=1.0)]
LANJUT=dict(latar=('s17',2.5),ep=2,malam=24,nama='LARAS',judul='Gong yang Kehilangan Suara',potret='laras',warna='#3f63a8',tanya='Gulita kecil bersembunyi 3 kali. Kamu menemukannya?')
