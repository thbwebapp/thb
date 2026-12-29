import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,1),(9,1),(7,1),(5,1),(7,1.5),(4,.5),(0,2)]; DASAR=48
LATAR_BUNYI=[('jangkrik',0,1e9,.40),('ramai','s03','s06',.25)]
globals().update(episode(19,"""
s01 1.0 .5 1.3
panca: Malam ketujuh. Sudah tiga malam kampung ini tidak tidur.
panca: Semua takut gelap. Kecuali satu orang.
s02 2.6 .5 1.6
mager: Lima menit lagi.
s03 .6 .4 1.0
ibu: Bayiku menangis terus!
bapak: Aku juga mau menangis!
s04 .6 .4 1.0
kakek: Kamu menginjak sandalku!
bapak: Sandalmu yang menginjak kakiku!
s05 2.4 .5 1.0
ibu: Siapa yang mendengkur?
s06 .7 .5 1.0
bapak: Mager! Kok kamu bisa tidur tenang?
s07 1.4 .5 1.4
mager: Eh, begini. Susah menjelaskannya.
s08 4.4
s09 6.4
s10 .8 .5 1.2
ibu: Aneh. Kenapa aku jadi mengantuk?
s11 .7 .5 1.2
bapak: Kalau semua tidur, siapa yang berjaga?
mager: Tidur dulu. Besok baru bisa berjaga.
s12 .9 .5 1.6
mager: Istirahat itu bukan malas. Istirahat itu mengisi.
s13 6.6
s14 5.4
s15 .9 .5 4.0
mager: Sini. Masih ada tempat.
s16 6.2
s17 .9 .5 2.8
panca: Malam itu ia tidak makan apa-apa. Tetapi ia bangun lebih dulu, dan tidak ada yang berjaga.
""",tanya='Siapa yang ikut tidur di kaki Si Mager?',latar=('s16',3.0)))
