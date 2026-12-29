import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(12,1),(14,.5),(16,1.5),(19,1),(16,1),(14,1),(12,2)]; DASAR=46
LATAR_BUNYI=[('ombak',0,1e9,.35),('angin',0,'s13',.40),('hujan','s04','s12',.30)]
globals().update(episode(10,"""
s01 1.0 .5 1.0
panca: Malam yang sama, di pantai. Pipit menunggu perahu ayahnya pulang.
panca: Semua orang berkata ia masih terlalu kecil untuk menolong.
s02 .7 .4 .8
pipit: Aku mau ikut mencari Ayah!
nenek: Jangan, Nak. Kamu masih kecil. Tunggu di sini.
s03 .8 .5 .9
pipit: Kecil, kecil. Selalu kecil.
s04 1.5 .4 .7
pipit: Lampionku mati. Ayah tidak bisa melihat pantai.
s05 .9 .5 1.0
pipit: Kak Damar juga takut gelap, tapi ia tetap jalan.
s06 .6 .5 .9
pipit: Kalau tidak ada lampu, aku yang akan membuatnya!
s07 1.0 .4 2.2
pipit: Ayo naik! Lebih tinggi!
s08 1.4 .5 .8
pipit: Petirnya dekat sekali. Aku takut.
s09 1.6 .5 1.0
pipit: Hei, kamu takut petir juga? Pegang bajuku saja.
s10 .8 .5 .5
pipit: Aku kecil. Tapi benangku panjang!
s11 .7 .4 4.6
pipit: Tangkap petir!
s12 4.6
s13 .8 .4 .9
ayah: Itu cahaya dari pantai! Pipit!
s14 1.4 .5 1.2
pipit: Ayah!
ayah: Kamu yang menyalakan langit, Nak?
s15 1.2 .5 .9
pipit: Yah, layang-layangku putus.
s16 .6 .5 1.2
pipit: Selamat jalan! Cari yang masih gelap, ya!
s17 .8 .5 2.4
panca: Layang-layang itu terbang ke daratan. Ekornya ternyata sobekan gulungan yang kedua.
""",tanya='Ini dongeng. Di dunia nyata, jangan main layang-layang saat ada petir, ya!',latar=('s12',2.0)))
