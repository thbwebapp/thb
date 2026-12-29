import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(0,1),(7,1),(12,1),(10,.5),(12,.5),(7,1),(5,1),(0,2)]; DASAR=43
LATAR_BUNYI=[('jangkrik',0,1e9,.24)]
globals().update(episode(3,"""
s01 1.0 .5 1.0
panca: Malam kedua puluh tiga. Di kaki bukit ada bengkel yang tungkunya lama dingin.
panca: Pemiliknya, Ki Wungkal, merasa tidak dibutuhkan lagi.
s02 .9 .4 .9
wungkal: Palu tua. Kita sama-sama berkarat.
s03 1.5 .5 .5
damar: Ki Wungkal! Gong bukit terbelah!
wungkal: Bengkel tutup! Pandai besi tua tidak dicari orang lagi.
s04 .5 .5 1.7
laras: Kalau begitu, dengarkan ini sebentar saja.
s05 .9 .5 .8
wungkal: Bunyi itu... aku yang menempanya.
wungkal: Waktu itu rambutku masih hitam.
s06 .5 .5 .5
wungkal: Tapi tungkuku sudah mati sepuluh tahun.
damar: Pakai apiku saja, Ki.
s07 2.6 .4 1.8
wungkal: Hahaha! Besi tua masih bisa merah lagi!
s08 3.6
s09 .4 .35 .4
wungkal: Tinggal satu yang kurang. Besi bintang.
laras: Bintang? Di mana mencarinya?
wungkal: Di bukit seberang ada gadis pembaca langit. Kirim isyarat!
s10 2.2 .4 1.3
damar: Lihat! Dia menjawab!
s11 1.6 .4 1.9
laras: Ki, lihat ke atas!
s12 1.5 .4 1.3
wungkal: Palu tuaku, inilah yang kau rindukan!
s13 .8 .4 4.0
wungkal: Palu meteor!
s14 7.0
s15 .8 .5 1.1
wungkal: Gong besar itu sudah selesai tugasnya. Ini anaknya.
s16 1.7 .4 .7
laras: Suaranya hangat sekali.
damar: Kecil, tapi berani. Seperti Kak Laras.
s17 1.0 .4 2.6
panca: Tungku tua menyala lagi. Tetapi di langit, satu bintang sudah tiada.
""",tanya='Siapa yang ikut menghangatkan tangan di bengkel?',latar=('s07',3.0)))
