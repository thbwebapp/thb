import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,1),(16,1),(19,1),(16,.5),(14,.5),(12,1),(9,1),(12,1),(7,2)]; DASAR=48
LATAR_BUNYI=[('jangkrik',0,1e9,.22)]
globals().update(episode(24,"""
s01 1.0 .5 1.4
panca: Malam kedua. Lintang menyimpan suara di dalam kendi.
panca: Ia lebih suka mendengar rekaman daripada bertemu orang.
s02 .8 .7 1.2
lintang: Ini suara Nenek.
nenek: Lintang, kamu sudah makan, Nak?
s03 .8 .5 3.0
lintang: Ini hujan pertama tahun lalu.
s04 1.4 .5 1.0
arang: Lintang! Tolong buka pintunya!
lintang: Taruh saja di depan!
s05 .8 .5 1.2
arang: Ini tidak bisa ditaruh. Ini bisikan.
s06 6.0
s07 1.0 .5 1.0
lintang: Kita buka pelan-pelan.
s08 .9 .8 3.4
bimo: Buah manggis buah kedondong. Jangan menangis, senyumlah dong!
s09 .7 .5 1.4
lintang: Pantun. Gong. Dengkur. Semua yang pernah ia dengar.
s10 4.6
s11 1.2 1.0 2.0
gulita: Lapar. Gelap. || Lapar... Gelap...
gulita: Ada orang?
s12 6.4
s13 1.0 .5 1.8
lintang: Musuh kita bukan jahat. Ia tidak pernah dijawab.
s14 .8 .5 1.2
arang: Lalu, siapa yang akan menjawabnya?
s15 7.0
s16 1.2 .5 1.2
lintang: Halo. Boleh aku ikut?
ibu: Tentu saja boleh!
s17 .9 .5 2.4
panca: Besok bulan purnama. Suara kecil itu harus kudengar malam ini juga.
""",tanya='Suara siapa yang ada di dasar kendi?',latar=('s10',3.0)))
