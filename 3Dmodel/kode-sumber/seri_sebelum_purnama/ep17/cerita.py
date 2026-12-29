import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(7,.5),(7,.25),(7,.25),(12,1),(11,.5),(9,.5),(7,1),(9,.5),(11,.5),(12,1),(14,.5),(12,1.5)]; DASAR=45
LATAR_BUNYI=[('ramai',0,'s04',.30),('jangkrik','s04',1e9,.35)]
globals().update(episode(17,"""
s01 1.0 .5 1.3
panca: Malam kesembilan. Siang ia menjual kerupuk. Malam ia menjadi pahlawan.
panca: Perisainya dari kerupuk, dan perisai itu selalu remuk.
s02 .8 .5 2.2
kerupuk: Aku Kapten Kerupuk! Perisaiku tidak bisa ditembus!
s03 .6 .5 1.4
ibu: Hahaha! Remuk lagi, Kapten?
kerupuk: Hahaha! Iya, remuk lagi.
s04 1.6 .5 1.4
kerupuk: Semua orang tertawa. Aku juga ikut tertawa.
s05 .9 .5 1.8
kerupuk: Padahal, aku ingin sekali bisa menjaga mereka.
s06 4.8
s07 .5 .4 1.0
anak: Ada bayangan besar! Lari!
s08 .8 .4 1.4
anak2: Aduh, kakiku! Tolong!
s09 .7 .4 1.6
kerupuk: Berdiri di belakangku!
s10 .7 .4 3.4
kerupuk: Tangkis kriuk!
s11 .7 .5 1.2
anak2: Perisainya remuk!
kerupuk: Tenang. Aku masih punya satu kaleng penuh.
s12 6.8
s13 1.1 .5 1.3
kerupuk: Sembilan puluh sembilan. Seratus. Semua sudah pulang?
s14 .6 .5 1.5
anak: Sudah, Kapten! Semuanya selamat!
s15 1.0 .5 1.8
kerupuk: Perisaiku boleh remuk. Aku tidak.
s16 1.1 .5 1.7
kerupuk: Wah, berat juga kamu. Ayo, kuantar ke Dokter Kabel.
s17 .9 .5 2.8
panca: Bayangan itu sekarang sebesar kerbau. Dan ia menuju dapur-dapur kampung.
""",tanya='Kerupuk ke berapa yang terakhir dipakai Kapten?',latar=('s12',3.4)))
