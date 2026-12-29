import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(0,1),(0,.5),(3,.5),(5,1),(7,1),(5,.5),(3,.5),(0,1),(-2,.5),(0,1.5)]; DASAR=48
LATAR_BUNYI=[('ramai',0,'s03',.45),('jangkrik','s03','s06',.35),('ramai','s06','s15',.40),('jangkrik','s15',1e9,.30)]
globals().update(episode(12,"""
s01 1.0 .5 1.6
panca: Malam keempat belas. Jagat belum pernah kalah.
panca: Karena itu, tidak ada lagi yang mau duduk di dekatnya.
s02 .6 .5 2.2
mc: Juara kita, Jagat! Ada penantang? Ada? Tidak ada?
s03 1.6 .5 1.6
jagat: Menang lagi. Makan sendiri lagi.
s04 1.0 .6 1.2
sagara: Boleh aku duduk di sini?
jagat: Kamu tidak takut kepadaku?
s05 .6 .5 1.6
sagara: Aku lebih takut air.
jagat: Hahaha! Duduklah.
s06 .6 .5 1.4
mc: Babak berikutnya! Jagat, naik ke panggung!
s07 4.6
s08 .6 .4 1.2
ibu: Gelap! Jangan dorong!
s09 .9 .4 1.6
anak: Tribunnya miring!
s10 .7 .5 1.8
jagat: Pukulan tidak ada gunanya di sini.
s11 1.4 .5 1.3
jagat: Aku tahan! Semua turun pelan-pelan!
s12 .9 .5 1.3
jagat: Berat sekali. Aku... tidak kuat sendiri.
s13 .5 .5 2.6
sagara: Kalau begitu, jangan sendiri!
s14 6.6
s15 .8 .5 1.6
mc: Waktu habis! Jagat dinyatakan kalah.
jagat: Tidak apa-apa.
s16 1.2 .5 2.0
jagat: Tangan ini ternyata lebih enak dipakai mengangkat.
s17 .9 .5 2.8
panca: Lawannya di babak akhir ikut menahan tribun itu. Wajahnya selalu tertutup topeng.
""",tanya='Siapa yang bersembunyi di bawah tribun?',latar=('s14',3.0)))
