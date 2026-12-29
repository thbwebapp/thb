import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(12,.5),(14,.5),(16,1),(19,1),(16,.5),(14,.5),(12,1),(7,1),(12,2)]; DASAR=44
LATAR_BUNYI=[('ombak',0,'s05',.40),('bawah_air','s05','s13',.55),('ombak','s13',1e9,.40)]
globals().update(episode(7,"""
s01 1.0 .5 1.0
panca: Malam kesembilan belas. Di pesisir ini, semua orang tahu siapa penyelam terbaik.
panca: Terutama Togar sendiri.
s02 .9 .5 1.5
togar: Aku pernah menyelam sampai ikan pun bertanya jalan kepadaku!
s03 .6 .4 .8
nala: Togar, kami butuh mutiara bercahaya dari palung terdalam.
togar: Gampang. Sambil tidur juga bisa.
s04 .7 .5 1.6
nala: Pakai tali pengamannya.
togar: Tali? Aku tidak butuh siapa-siapa!
s05 6.4
s06 1.3 .4 1.7
togar: Lihat, kan? Gampang.
s07 3.6 .4 1.8
togar: Ketemu!
s08 1.6 .5 1.6
togar: Kakiku... terjepit!
s09 1.0 .5 1.2
togar: Napasku tinggal sedikit. Seandainya tadi kupakai talinya.
s10 3.8
s11 6.2
s12 1.6 .4 1.7
togar: Tangan... siapa itu?
s13 1.6 .4 1.0
nala: Togar! Kamu selamat!
togar: Mutiaranya juga.
s14 1.1 .4 4.8
togar: Menyalalah!
s15 1.2 .4 1.0
nala: Hebat! Kamu berhasil!
togar: Bukan aku. Kami. Ada yang menolongku di bawah sana.
s16 .5 .5 .8
togar: Menyelam sendirian itu hebat. Pulang bersama, itu lebih hebat.
s17 .8 .5 2.4
panca: Di dasar laut, sepasang mata membuka pelan. Sudah seratus tahun ia tidak bergerak.
""",tanya='Cangkang mana yang berisi mata ungu?',latar=('s14',3.0)))
