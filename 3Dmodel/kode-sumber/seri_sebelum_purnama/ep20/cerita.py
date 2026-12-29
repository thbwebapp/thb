import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(7,.5),(7,.5),(12,1),(7,.5),(7,.5),(9,1),(7,.5),(5,.5),(4,1),(5,.5),(7,1.5)]; DASAR=45
LATAR_BUNYI=[('jangkrik',0,'s06',.45),('angin','s06','s14',.40),('ramai','s14','s17',.35)]
globals().update(episode(20,"""
s01 1.0 .5 2.0
panca: Malam keenam. Pak RT Baja meronda setiap malam.
panca: Selalu sendiri.
s02 1.6 .5 1.4
pakrt: Satu kampung, satu kentongan, satu Pak RT. Aman!
s03 .8 .5 1.3
kerupuk: Pak, saya bantu, ya? || Pak, saya bantu ya?
pakrt: Tidak usah. Ini tugas saya.
s04 .8 .5 1.3
sagara: Gantian, Pak?
pakrt: Tidur saja. Ini tugas saya.
s05 1.6 .5 1.9
pakrt: Sebetulnya, capek juga.
s06 5.8
s07 .7 .5 1.2
pakrt: Ya ampun. Setinggi rumah!
s08 .8 .4 2.8
pakrt: Bangun! Semuanya, bangun!
s09 5.4
s10 1.1 .5 1.3
pakrt: Tidak ada yang menjawab.
s11 .8 .5 2.0
pakrt: Karena selama ini aku selalu bilang, tidak usah.
s12 7.4
s13 .7 .4 1.8
semua: Kami ikut ronda, Pak RT!
s14 .8 .4 6.8
pakrt: Mode baja!
s15 1.0 .5 1.3
mager: Saya juga bangun, Pak. Sebentar saja.
s16 .8 .8 2.2
pakrt: Ronda itu bukan tugas saya. Ronda itu giliran kita.
pakrt: Lho, ada kertas di dalam kentongan.
s17 .9 .5 2.8
panca: Sobekan yang keempat. Bawalah kepadaku, lewat hutan bambu.
""",tanya='Berapa kentongan yang menjawab paling dulu?',latar=('s14',4.0)))
