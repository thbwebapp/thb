import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,.5),(14,.5),(16,1),(14,.5),(12,.5),(9,1),(7,1.5),(9,.5),(12,2)]; DASAR=45
LATAR_BUNYI=[('jangkrik',0,'s06',.35),('sungai','s06','s15',.55),('sungai','s15',1e9,.25)]
globals().update(episode(11,"""
s01 1.0 .5 1.0
panca: Malam kelima belas. Sagara penari air yang tidak mau lagi menyentuh air.
panca: Ia menari di halaman kering, dan penontonnya hanya ayam.
s02 1.8 .5 1.5
sagara: Terima kasih, terima kasih! Penonton yang setia.
s03 .8 .6 .8
anak2: Kak Sagara, kenapa tidak menari di sungai?
sagara: Air? Jangan. Aku tidak suka air.
s04 .8 .5 1.8
sagara: Dulu banjir membawaku pergi. Sejak itu, kakiku selalu gemetar.
s05 1.5 .5 1.4
sagara: Layang-layang? Basah kuyup. Dari mana asalnya?
s06 4.6
s07 .5 .4 1.3
bapak: Sungai meluap! Semua naik ke bukit!
s08 .9 .5 1.4
sagara: Kakiku... tidak mau bergerak.
s09 .6 .4 1.3
anak2: Kak Sagara! Tolong!
s10 1.2 .5 1.4
sagara: Baiklah, Air. Aku tidak akan melawanmu.
s11 .6 .4 2.4
sagara: Ayo kita menari. Ikuti langkahku!
s12 7.2
s13 .8 .5 1.4
sagara: Ke kiri... putar... dan pulanglah ke sungai!
s14 5.6
s15 .8 .5 1.5
anak2: Airnya menurut, Kak!
sagara: Air tidak bisa dilawan. Air diajak menari.
s16 .7 .5 1.8
mc: Luar biasa! Maukah kamu tampil di gelanggang kelilingku?
sagara: Dengan penonton sungguhan?
s17 .9 .5 3.2
panca: Di gelanggang itu, seorang juara sedang makan malam sendirian.
""",tanya='Siapa yang ikut hanyut di atas daun pisang?',latar=('s12',3.0)))
