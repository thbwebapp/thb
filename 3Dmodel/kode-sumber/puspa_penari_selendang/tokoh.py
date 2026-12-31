# Puspa, Penari Selendang - rancangan orisinal: penari Nusantara bersanggul hitam berhias kamboja, kulit kuning langsat, kebaya biru laut, kain songket emas selutut, dua selendang putih-biru yang berayun.
from lemari import *
NAMA = "Puspa Penari Selendang"; VERSI = "1.0"
UKURAN = dict(tinggi=1.64, kepala=.97, kaki=1.08, badan=1.0, lengan=1.02, bahu=.96, pinggul=1.0)
EFEK = dict(utama="#4aa8ff", terang="#e4f4ff", kedua="#ffd45a", percik="#fff6d0", inti="#ffffff")
def warna():
    wajah(kulit="#eec39c", iris="#2f6a9a", iris_bawah="#9ad8f0", mata="anggun", bentuk="hati", alis="#241a1c", alis_gaya="tegas", mulut="kecil", bibir="#c2584a", hidung="kecil", pola="kelopak", sorot="jendela", rona_pipi=.20, rona_gaya="garis", garis_mata="#1c1418", tanda=lambda K: K.garis([(-.0012, 1.352), (.0012, 1.352)], .0030, "#d8a53c"))
    warna_rambut("#1d1a22", ujung="#2c2a38", y_ujung=1.25, kilau="#7f93b8")
def rambut_p():
    T0 = bl(180, 20, .012); rambut_dasar(); rambut_tarik(T0); o = luar(T0)
    cat_fungsi("sanggul", lambda P, N, b: rgb("#1d1a22") * (1 + .30 * np.clip(N[:, 1], 0, 1) + .22 * (np.sin(np.arctan2(P[:, 1] - T0[1], P[:, 0]) * 9 + np.hypot(P[:, 0], P[:, 1] - T0[1]) * 190) > .6))[:, None])
    jaring("sanggul", elip_jaring(T0 + o * .034, (.060, .054, .042), None, 17, 26), "kepala", "sanggul", garis=.0014); poni("belah"); rambut_samping(1.214, .72)
    cat_polos(kamboja="#fffaf0", putik="#ffc83c", emas="#d8a53c"); bahan("kilap", "emas")
    for az, el, r in ((118, 34, .034), (134, 14, .030), (104, 14, .026)): p = bl(az, el, .020); k, q = bunga_kelopak(p, luar(p), r, 5, 1, .006, .40, .0034, az); jaring("kamboja", k, "kepala", "kamboja"); jaring("putik", q, "kepala", "putik")
    for i, az in enumerate((-150, -168, 174)): p = bl(az, 46 - abs(i - 1) * 5, .020); d = nrm(luar(p) + A(0, .9, 0)); jaring("tusuk", gabung(pipa([p, p + d * .058], .0022, 7, 4), elip_jaring(p + d * .062, (.0075,) * 3, None, 7, 10)), "kepala", "emas")
def selendang():
    cat_kain = lambda P, N, b: lerp(np.tile(rgb("#f6fbff"), (len(P), 1)), rgb("#2f7ac0"), sst(-P[:, 1], -.86, -.42)) * (1 + .06 * N[:, 1])[:, None]; cat_fungsi("selendang", cat_kain)
    for n, sd in SISI: strip_kain(f"selendang_{n}", [(sd * .126, .846, .036), (sd * .160, .74, .030), (sd * .176, .60, .020), (sd * .184, .46, .008), (sd * .186, .36, -.004)], [.012, .026, .032, .036, .034], .0042, lambda p, sd=sd: nrm(A(sd, 0, .15)), "pinggul", "selendang", tl=(f"selendang_{n}", (1, 10, 19, 27), (60, 44, 34)), ujung="lurus")
def baju_p():
    k_atasan(True, .0050, .345, .050, .043, .735, .024, "v", 1.158); kain("k_atas", "#2566a8", pola("melati", "#8cc4f0", "#ffe39a", .010, .044, 5, .8), [h_belahan("#d8a53c", .0045), h_kancing([1.04, .98, .92, .86], "#d8a53c", r=.0058), h_lis_bawah(.735, .014, "#d8a53c"), h_lengan(.326, .36, "#d8a53c")], .7)
    k_dalaman("#8a5a20"); k_kaus_kaki(.10, "#eec39c"); k_rok("#c08a2c", .42, 16, 1.04, pola("songket", "#f2d27a", "#8a2f2a", jarak=.056), [h_lis_bawah(.42, .030, "#8a2f2a")])
    lilit("sabuk", dada_(True, .0060).atau(kerucut([(.78, .136, .116, .004), (.86, .121, .105, .008), (.905, .117, .103, .010)]), .01), .866, .040, .0040, .0050, "k_sabuk", lambda V: w_batang(V, .815, .955)); cat_polos(k_sabuk="#d8a53c"); bahan("kilap", "k_sabuk")
    k_sandal("#8a5a3a", "#d8a53c"); cat_polos(kuku="#c2584a"); tangan(warna_kuku="kuku")
def bentuk(): warna(); kulit(); rambut_p(); baju_p(); selendang()
def gerak(): klip_siap("Diam", "Siaga", "Jalan", "Lari", "Pukul", "Tendang", "Lompat", "Jurus", "Melambai", "Bicara", "Kena")
