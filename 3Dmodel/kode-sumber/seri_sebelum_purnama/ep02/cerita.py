import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(7,1),(12,1),(16,1.5),(14,.5),(12,1),(9,1),(7,2)]; DASAR=46
LATAR_BUNYI=[('jangkrik',0,'s12',.30),('jangkrik','s15',1e9,.26),('angin',0,1e9,.16)]
globals().update(episode(2,"""
s01 1.0 .5 .9
panca: Malam kedua puluh empat. Di atas bukit, sebuah gong menjaga seluruh lembah.
panca: Penjaganya bernama Laras. Suaranya sangat pelan.
s02 .9 1.1 1.6
laras: Selamat malam, Pak.
bapak: Hmm, sepi sekali malam ini.
s03 .5 .4 .6
laras: Tidak apa-apa. Kamu yang bersuara untukku, ya.
s04 2.0 .4 .9
laras: Lho? Kenapa diam?
s05 2.2 .4 .9
laras: Lampu kampung padam. Aku harus membangunkan semua orang!
s06 1.0 .9 2.5
laras: Ayo, bunyi!
laras: Lebih keras lagi!
s07 .9 .4 .9
laras: Retak... Aku memang tidak pernah didengar.
s08 .7 .35 .5
damar: Kak Laras! Aku mendengar gongmu dari kampung.
laras: Kamu mendengarnya?
damar: Sumbang, tapi sampai.
s09 1.6 .4 1.6
damar: Kak, ada sesuatu di dalamnya.
s10 1.4 .6 1.0
laras: Dia meringkuk di dalam.
laras: Dia takut suara keras.
s11 .5 .5 .8
laras: Selama ini aku memukul makin keras.
laras: Padahal yang keras tidak selalu didengar.
s12 .8 .4 5.2
laras: Dengarkan. Pelan saja.
s13 1.6 .4 4.2
panca: Pelan pun, bisa sampai jauh.
s14 2.2 .4 2.6
damar: Dia tersenyum.
s15 1.9 .4 .8
laras: Gongnya sudah memberikan semua suaranya.
damar: Kita bawa ke Ki Wungkal. Dia yang dulu menempanya.
s16 .7 .4 .6
bapak: Laras! Suaramu terdengar sampai ke sawah!
laras: Selamat malam, Pak.
bapak: Selamat malam, Nak.
s17 1.0 .4 1.8
panca: Malam itu juga, gong yang terbelah dibawa turun ke bengkel tua.
""",tanya='Gulita kecil bersembunyi di mana malam ini?',latar=('s17',1.5)))
