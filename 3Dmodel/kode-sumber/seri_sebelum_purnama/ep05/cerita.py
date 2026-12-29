import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(0,.5),(4,.5),(7,1),(9,.5),(7,.5),(4,1),(2,.5),(4,.5),(0,1),(7,1),(0,1)]; DASAR=45
LATAR_BUNYI=[('jangkrik',0,'s12',.26),('sungai','s13',1e9,.30)]
globals().update(episode(5,"""
s01 1.0 .5 1.0
panca: Malam kedua puluh satu. Sawah kering, dan Bimo menggali sumur seorang diri.
panca: Badannya besar, jadi orang-orang menghindarinya.
s02 1.1 .5 1.5
anak: Itu Bimo! Lari!
bimo: Hei, aku cuma mau menyapa.
s03 .6 .8 1.0
bimo: Buah manggis buah kedondong. Jangan menangis, senyumlah dong!
bimo: Bagus, tidak?
s04 3.2 .4 1.0
bimo: Astaga! Apa itu?
s05 2.1 .4 1.1
bimo: Ada yang menangis di dalam.
s06 .5 .6 1.0
bimo: Aku tidak akan bertanya kamu siapa.
bimo: Aku duduk di sini saja, ya.
s07 .7 .45 .4
bimo: Jalan-jalan ke Kampung Sela, jangan lupa membawa bakul.
s08 .4 .4 2.4
bimo: Kalau hatimu sedang nelangsa, mari duduk, kita memikul.
s09 .5 .4 .7
bimo: Nah, begitu. Sekarang menepi sedikit. Aku bantu kamu keluar.
s10 1.7 .4 3.6
bimo: Hantam sekop!
s11 1.3 .4 3.2
bimo: Air! Airnya keluar!
s12 1.6 .4 2.1
bimo: Hei, tunggu! Aku belum tahu namamu!
s13 1.4 .4 1.9
semua: Air! Kita punya air!
s14 .5 .4 .6
anak: Kak Bimo, pantunmu bagus. Aku dengar dari rumah.
bimo: Kamu... dengar?
s15 .7 .4 1.6
semua: Burung kenari terbang ke hulu, hinggap sebentar di pohon jati.
semua: Dulu kami takut padamu, sekarang mari duduk di sini.
s16 2.2 .4 1.6
bimo: Kertas apa ini? Sudah robek.
s17 .8 .4 3.0
panca: Air itu mengalir jauh, sampai ke pantai, tempat sebuah kapal tua menunggu.
""",tanya='Siapa yang menangis di dasar sumur?',latar=('s15',3.0)))
