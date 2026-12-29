import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(0,1.5),(7,1.5),(5,1),(4,1),(2,1),(0,2)]; DASAR=41
LATAR_BUNYI=[('bawah_air',0,'s10',.55),('ombak','s10',1e9,.50),('angin','s10',1e9,.30)]
globals().update(episode(8,"""
s01 1.0 .5 1.0
panca: Malam kedelapan belas. Pelaut mengira ia batu karang yang berbahaya.
panca: Padahal Karang hanya diam, karena tubuhnya rumah ribuan ikan kecil.
s02 .7 .5 .8
karang: Selamat malam, tetangga. Semua sudah pulang?
s03 .8 .4 1.0
karang: Satu, dua, tiga... Kalian bertiga kenapa di luar?
s04 .7 .5 1.0
karang: Karena aku menolong penyelam itu, rumah kalian patah. Maafkan aku.
s05 .6 .4 1.0
karang: Aku berjanji. Aku tidak akan bergerak lagi.
s06 1.8 .5 .7
karang: Laut bergetar. Ada ombak besar datang.
s07 1.2 .4 1.0
karang: Ombak itu menuju kampung nelayan.
s08 .7 .6 1.2
karang: Kalau aku diam, kampung itu hilang. Kalau aku berdiri, rumah kalian hancur.
s09 1.4 .5 2.4
karang: Kalian... mau ikut?
s10 .8 .5 2.8
karang: Pegangan yang erat, semuanya. Rumah kita akan berjalan.
s11 1.0 .4 .9
anak: Ayah! Karangnya berdiri!
s12 .9 .4 4.0
karang: Tembok karang!
s13 5.4
s14 1.3 .4 1.0
karang: Semua masih di dalam? Bagus.
s15 .8 .4 .7
anak: Raksasa itu... rumah, Ayah.
s16 .6 .5 1.0
karang: Rumah pun boleh berjalan, asal semua ikut.
s17 .9 .5 2.6
panca: Tetapi malam itu tidak ada badai. Lalu, siapa yang memanggil ombak sebesar itu?
""",tanya='Di antara ikan-ikan itu, siapa yang bukan ikan?',latar=('s13',2.5)))
