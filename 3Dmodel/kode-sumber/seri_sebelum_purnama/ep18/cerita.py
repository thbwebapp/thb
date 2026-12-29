import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,.25),(12,.25),(16,.5),(14,.5),(17,.5),(16,.5),(12,.5),(14,1),(11,.5),(12,1.5),(7,.5),(12,1.5)]; DASAR=48
LATAR_BUNYI=[('jangkrik',0,'s12',.30),('ramai','s12',1e9,.35)]
globals().update(episode(18,"""
s01 1.0 .5 1.7
panca: Malam kedelapan. Di kampung ini ada penemu yang semua penemuannya meledak.
panca: Namanya Dokter Kabel.
s02 .8 .5 2.8
kabel: Penemuan nomor seratus dua. Sapu otomatis!
s03 1.6 .5 1.6
kabel: Gagal lagi.
s04 .8 .5 1.0
kerupuk: Dok, ada pasien. Berat sekali.
kabel: Tirta Baja? Wah, ini parah.
s05 .9 .5 1.8
kabel: Kabel merah ke dada. Kabel biru ke... Nasibot?
s06 4.6
s07 .6 .4 1.5
kabel: Berhenti, Nasibot! Sudah matang! Berhenti!
s08 6.2
s09 1.0 .5 1.6
kabel: Aduh, malu sekali. Satu kampung kebanjiran nasi.
s10 1.0 .5 1.3
ibu: Api dapurku hilang! Semua dapur padam!
s11 .9 .6 1.5
anak: Bu, aku lapar. Eh, itu... nasi?
s12 .7 .4 1.6
bapak: Ambil piring! Semuanya, ambil piring!
s13 7.4
s14 .7 .5 1.0
ibu: Terima kasih, Dokter. Tanpa nasimu, kami lapar malam ini.
kabel: Jadi, ini bukan gagal?
s15 .8 .5 2.0
kabel: Ini bukan gagal. Ini kelebihan berhasil!
s16 1.3 .5 1.7
tirta: Sistem menyala. Siapa pemenangnya?
kabel: Semua yang kenyang!
s17 .9 .5 2.8
panca: Perut mereka kenyang. Tetapi tidak ada yang berani tidur dalam gelap.
""",tanya='Apa yang ditelan Gulita malam ini?',latar=('s13',3.4)))
