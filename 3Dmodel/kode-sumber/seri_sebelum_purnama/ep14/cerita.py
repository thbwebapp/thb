import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,1),(9,.5),(7,.5),(9,1),(12,1),(14,.5),(12,.5),(9,1),(7,2)]; DASAR=46
LATAR_BUNYI=[('ramai',0,'s03',.30),('jangkrik','s03','s10',.40),('ramai','s10','s13',.35),('angin','s13',1e9,.35)]
globals().update(episode(14,"""
s01 1.0 .5 1.5
panca: Malam kedua belas. Setiap malam, satu klepon Mpu Gendis hilang.
panca: Pedagang lain menyuruhnya memasang jebakan.
s02 .6 .5 1.4
bapak: Pasang perangkap saja, Mpu! Biar malingnya kapok.
gendis: Maling? Atau tamu yang malu?
s03 .8 .5 1.6
gendis: Satu klepon di atas daun. Sekarang, aku pura-pura tidur.
s04 5.6
s05 4.4
s06 .8 .5 1.6
gendis: Enak, ya?
s07 .8 .5 1.4
gendis: Jangan lari. Lapar itu bukan salahmu, Nak.
s08 5.4
s09 .8 .5 1.6
gendis: Ayo, habiskan. Aku tidak akan bertanya apa-apa.
s10 4.8
s11 .6 .4 1.4
ibu: Lampunya hilang satu-satu!
s12 .8 .5 1.2
gendis: Ia tidak jahat. Ia lapar lagi.
s13 .7 .5 1.2
gendis: Semua ke belakangku! Tungku tua, pinjam anginmu!
s14 7.2
s15 1.4 .5 1.8
gendis: Pergilah, Nak. Besok kleponnya kutaruh lagi.
s16 .7 .5 1.6
bapak: Kenapa tidak ditangkap, Mpu?
gendis: Yang lapar, jangan ditanya dulu siapa namanya.
s17 .9 .5 3.0
panca: Remah gula merahnya terbawa angin, lalu masuk ke sela mesin seorang wasit.
""",tanya='Mata Gulita berubah menjadi warna apa ketika ia makan klepon?',latar=('s14',3.0)))
