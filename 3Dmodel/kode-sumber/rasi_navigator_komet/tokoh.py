# Rasi, Navigator Komet - rancangan orisinal: pemuda berambut jabrik oranye tembaga, jaket penjelajah krem-hijau laut dengan selempang, celana abu gelap, bot, dan astrolab bercincin yang melayang di bahunya.
from lemari import *
NAMA = "Rasi Navigator Komet"; VERSI = "1.0"
UKURAN = dict(tinggi=1.74, kepala=.90, kaki=1.14, badan=1.04, lengan=1.06, bahu=1.06, pinggul=.98)
EFEK = dict(utama="#ffb84a", terang="#fff2cc", kedua="#3fc8b0", percik="#ffffff", inti="#ffffff")
AS = (-.285, 1.150, -.060)
def warna():
    wajah(kulit="#f2cdb0", iris="#1f9a88", iris_bawah="#9af0d8", mata="lebar", bentuk="lancip", alis="#8a3f1c", alis_gaya="tegas", mulut="senyum", hidung="mancung", pola="bintang", sorot="jendela", rona_pipi=.12, rona_gaya="hidung", garis_mata="#3a1c12")
    warna_rambut("#c8602a", ujung="#f0a04a", y_ujung=1.34, kilau="#ffe0b0")
    cat_polos(cincin_a="#d8a43c", cincin_b="#3fb8a4", bintang_a="#fff0b0"); bahan("kilap", "cincin_a", "cincin_b"); pijar(bintang_a=("#ffe08a", .8), cincin_b=("#3fc8b0", .25))
def rambut_r(): rambut_dasar(); rambut_jabrik(1.0, .8, 1.245); poni("acak"); rambut_samping(y=1.250, tebal=.8)
def putar_luar(k, t, L_): return 360 * t / L_
def putar_dalam(k, t, L_): return 360 * round(L_ / 2 + 1) * t / L_
def astrolab():
    c = A(*AS); T_c = lambda R, r, e1, e2, n=40: pipa(np.array([c + (A(*e1) * math.cos(a) + A(*e2) * math.sin(a)) * R for a in np.linspace(0, TAU, n, endpoint=False)]), r, n, 7, acuan=lambda p: nrm(p - c), tutup=True)
    tulang("astrolab", "badan", c); TK.KAKU.add("astrolab"); tulang("astrolab_dalam", "astrolab", c); TK.KAKU.add("astrolab_dalam"); TK.PUTAR["astrolab"] = ((0, 1, 0), putar_luar); TK.PUTAR["astrolab_dalam"] = ((1, 0, 0), putar_dalam)
    jaring("cincin_luar", gabung(T_c(.098, .0052, (1, 0, 0), (0, 1, 0)), *[elip_jaring(c + A(math.cos(b), math.sin(b), 0) * .098, (.010,) * 3, None, 7, 9) for b in np.arange(4) * TAU / 4]), "astrolab", "cincin_a", garis=.0010); jaring("cincin_tengah", T_c(.074, .0045, (1, 0, 0), (0, 0, 1)), "astrolab_dalam", "cincin_b", garis=.0009); jaring("cincin_kecil", T_c(.052, .0036, (0, 1, 0), (0, 0, 1)), "astrolab_dalam", "cincin_a", garis=.0008); jaring("bintang_a", elip_jaring(c, (.024, .034, .024), None, 6, 4), "astrolab_dalam", "bintang_a", 20, garis=.0008)
def baju_r():
    k_atasan(False, .003, .30, .048, .038, .78, .006, "tegak", kulit_=False); kain("k_atas", "#1f6a60", None, [h_belahan("#e8c06a", .003)])
    k_jaket("#efe4cc", "#1f6a60", .735, .345, .062, .054, .016, (.034, .060), False, "#efe4cc", [h_bahu("#1f7a6c", 1.060, .24, "#d8a43c"), h_lis_bawah(.735, .020, "#1f7a6c"), h_lengan(.295, .35, "#1f7a6c"), h_lengan(.280, .288, "#d8a43c", False), h_saku(-.088, .835, .032, .026, "#e0d0ae"), h_saku(.088, .835, .032, .026, "#e0d0ae"), cap_ikon("bintang5", 0, .975, .046, "#d8a43c", "#1f7a6c", -1)])
    k_celana(.24, .012, -.002); kain("k_celana", "#3a3f4a", None, [h_strip_celana("#1f7a6c", .006)]); k_dalaman("#3a3f4a"); k_sabuk("#5a3a26", .800, .034, "#d8a43c"); k_sepatu(.250, "#6a4630", "#2a201a", "#d8a43c", None, "#efe4cc"); k_sarung_tangan("#5a3a26", .55); k_syal("#e8873a", ((1, .30), (-1, .22)), .028, -1, None)
def bentuk(): warna(); kulit(); rambut_r(); baju_r(); astrolab()
from jurus import gerak, EFEK_SENDIRI
