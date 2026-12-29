import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(7,.5),(12,1.5),(10,.5),(7,.5),(9,1),(12,1),(14,1),(12,2)]; DASAR=43
LATAR_BUNYI=[('ramai',0,'s04',.45),('angin','s06',1e9,.45)]
globals().update(episode(13,"""
s01 1.0 .5 1.6
panca: Malam ketiga belas. Semua orang memuja Wulung, sang Elang.
panca: Tidak ada yang tahu, ia takut ketinggian.
s02 .6 .5 3.4
mc: Inilah dia... Wulung, sang Elang!
s03 .8 .5 1.3
anak: Kak Wulung! Terbang yang tinggi, dong!
wulung: Lain kali. Sayapku sedang istirahat.
s04 1.6 .5 1.6
wulung: Panggung setinggi lutut saja aku gemetar.
s05 1.0 .5 1.6
gentala: Topeng ini tidak memberi berani. Ia hanya menutupi gemetarmu.
s06 4.8
s07 .7 .4 1.3
gendis: Tampahku! Terbang ke puncak menara!
s08 .5 .4 2.2
anak: Biar aku yang ambil, Nek!
s09 .8 .4 1.4
ibu: Nak! Turun! Itu tinggi sekali!
s10 1.2 .5 1.6
wulung: Jangan lihat ke bawah. Jangan lihat ke bawah.
s11 1.2 .5 1.8
wulung: Aku lihat ke bawah.
s12 1.4 .5 1.3
wulung: Topengku!
anak: Kak, tanganku licin!
s13 .8 .5 1.4
wulung: Aku takut. Tapi aku tetap datang!
s14 7.0
s15 1.2 .5 1.6
anak: Kakak terbang! Eh, Kakak gemetar, ya?
wulung: Iya. Elang pun belajar terbang dengan jatuh.
s16 .8 .5 1.6
gendis: Lututmu masih goyang. Duduklah, makan klepon.
wulung: Terima kasih, Nek.
s17 .9 .5 3.0
panca: Di tampah itu tinggal tiga klepon. Padahal tadi sore ada empat.
""",tanya='Siapa yang duduk di puncak menara sebelum Wulung?',latar=('s14',2.6)))
