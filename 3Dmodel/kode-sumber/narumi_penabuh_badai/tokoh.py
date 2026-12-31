# Narumi, Penabuh Badai - rancangan orisinal: rambut pendek hijau tua berujung krem, kulit sawo matang, rompi festival krem bermotif ombak, celana gembung merah bata, sepasang pemukul gendang.
from lemari import *
NAMA = "Narumi Penabuh Badai"; VERSI = "1.0"
UKURAN = dict(tinggi=1.58, kepala=1.0, kaki=1.04, badan=1.0, lengan=1.02, bahu=1.02, pinggul=.98)
EFEK = dict(utama="#c8f04a", terang="#f6ffd0", kedua="#36c9a6", percik="#fff6b0", inti="#ffffff")
def warna():
    wajah(kulit="#c98f66", iris="#e0a11e", iris_bawah="#ffe28a", mata="bulat", bentuk="tegas", alis="#16382f", alis_gaya="tegas", mulut="taring", hidung="bulat", pola="bintang", sorot="jendela", rona_pipi=.16, rona_gaya="hidung", garis_mata="#152a24", alis_tebal=1.1)
    warna_rambut("#1f5a4a", ujung="#e9dcb8", y_ujung=1.27, kilau="#a9e6cf")
def rambut_n():
    rambut_dasar(); rambut_atas(ujung=-26); rambut_belakang(1.232, lentik=1.3, acak=.018); poni([(-46, -40, -.078, 1.318, .017), (-24, -26, -.050, 1.338, .019), (-6, -14, -.024, 1.346, .018), (14, 4, .006, 1.336, .021), (32, 26, .046, 1.330, .020), (50, 44, .080, 1.314, .016)]); rambut_samping(1.236, .9)
    duri(150, 70, 44, .052, .5, .7); duri(-160, 74, 50, .046, .6, .6)
def pemukul():
    cat_polos(kayu="#d9b27a", ujung_p="#c4452f"); bahan("licin", "ujung_p")
    for n in ("kanan", "kiri"):
        pegang(f"pemukul_{n}", pipa([(0, -.075, 0), (0, 0, 0), (0, .20, 0), (0, .315, 0)], .0105, 10, 14), n, "kayu", garis=.0011)
        pegang(f"kepala_{n}", elip_jaring(A(0, .335, 0), (.021, .027, .021), None, 11, 14), n, "ujung_p", garis=.0011)
def baju_n():
    k_atasan(True, .004, .0, .050, .044, .775, .012, kulit_=False); kain("k_atas", "#26463f", None, [h_belahan(None)]); lengan_kulit(.02)
    k_jaket("#efe3c6", "#c4583a", .735, 0, buka=(.040, .062), P_=True, hiasan=[h_tabur_bawah(pola("ombak", "#c4583a", "#1f7a68", .024, .075), .735, .92), h_lis_bawah(.735, .030, "#c4583a"), cap_ikon("petir", 0, .985, .052, "#c4583a", "#e8b64a", -1)])
    k_celana(.29, .034, .004); kain("k_celana", "#b04a34", None, [h_lis_bawah(.29, .028, "#7f3022")]); k_sabuk("#1f7a68", .812, .044, "#e8b64a")
    kaki("k_balut", y_bawah=.095, warna_pinggul="k_dalaman"); k_dalaman("#b04a34"); cat_polos(k_balut="#efe3c6"); k_sepatu(.092, "#26463f", "#d9c9a0", None, None, "#e8b64a"); tangan()
    manset("k_balut", .335, .043, .058)
def bentuk(): warna(); kulit(); rambut_n(); baju_n(); pemukul()
def gerak(): klip_siap("Diam", "Siaga", "Jalan", "Lari", "Pukul", "Tebas", "Tendang", "Lompat", "Jurus", "Melambai", "Bicara", "Kena")
