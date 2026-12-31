# Puspa, Penari Mawar - rancangan orisinal: rambut merah ceri sebahu bergelombang dengan mawar krem, gaun tempur krem-hitam berkelopak merah, kaus kaki putih, sepatu balet bertumit, pedang ramping bergagang mawar.
from lemari import *
NAMA = "Puspa Penari Mawar"; VERSI = "1.0"
UKURAN = dict(tinggi=1.64, kepala=.92, kaki=1.12, badan=1.0, lengan=1.04, bahu=.96, pinggul=1.0)
EFEK = dict(utama="#ff5a7a", terang="#ffe0e6", kedua="#ffd48a", percik="#fff4d0", inti="#ffffff")
def warna():
    wajah(kulit="#fbe2d2", iris="#3f8a5a", iris_bawah="#b8f0b0", mata="anggun", bentuk="bulat", alis="#8a1f2c", alis_gaya="lembut", mulut="kecil", bibir="#c84a58", hidung="kecil", pola="hati", sorot="ganda", rona_pipi=.24, rona_gaya="lembut", garis_mata="#3a141a")
    warna_rambut("#a8202f", ujung="#d8485a", y_ujung=1.16, y_bawah=1.08, kilau="#ffb8b8")
    cat_polos(mawar="#f6e6cc", mawar_m="#d8364e", putik="#e8b84a", bilah="#eef2f8", gagang="#2a2026", logam="#e0b04a", daun_p="#3f7a4a", pita_bl="#d8364e"); bahan("kilap", "bilah", "logam")
def rambut_p():
    rambut_dasar(); rambut_atas(ujung=-30); rambut_belakang(1.135, n=19, dari=70, sampai=290, lentik=1.6, acak=.020); poni("samping"); rambut_samping(1.165, 1.0); rambut_ikal(1.200)
    for az, el, r, w in ((104, 38, .040, "mawar"), (118, 16, .028, "mawar_m")): p = bl(az, el, .022); k, q = bunga_kelopak(p, luar(p), r, 7, 3, .010, .62, .0040, az); jaring("mawar_r", k, "kepala", w); jaring("putik_r", q, "kepala", "putik")
def pedang_(): 
    pedang("kanan", panjang=.74, lebar=.0105, lengkung_=.0, bilah="bilah", gagang="gagang", pelindung="logam", miring=70); k, q = bunga_kelopak((0, .030, 0), (.03, 1, .02), .046, 7, 2, .010, .30, .0040); pegang("mawar_gagang", k, "kanan", "mawar_m", 70, garis=.0010)
def kelopak_rok(w="kelopak"):
    J = []
    for i in range(9):
        a = TAU * (i + .5) / 9; o = A(sin(a), 0, cos(a)); J.append(helai([A(0, .800, .004) + o * A(.124, 0, .108), A(0, .735, .002) + o * A(.158, 0, .142), A(0, .650, 0) + o * A(.192, 0, .176), A(0, .580, 0) + o * A(.214, 0, .198)], [.034, .056, .060, .006], [.0040, .0046, .0044, .0010], lambda p, o=o: nrm(o + A(0, .5, 0)), 12, 9, .8))
    jaring("kelopak_rok", gabung(*J), lambda V: w_batang(V, .84, .905), w, 60, garis=.0012)
def pita_belakang():
    pita("pita_b", (0, .815, -.118), 1.15, "pinggul", False, -1) if 0 else None
    for sd in (-1, 1):
        nm = f"pita_b_{'kiri' if sd > 0 else 'kanan'}"; strip_kain(nm, [(sd * (.018 + .075 * u ** .9), .818 - .46 * u, -.120 - .165 * u ** .6) for u in (0, .2, .45, .75, 1)], [.016, .026, .034, .038, .030], .0040, lambda p, sd=sd: nrm(A(sd * .3, .2, -1)), "pinggul", "pita_bl", tl=(nm, (1, 10, 19, 27), (40, 30, 24)), ujung="burung")
        c = A(sd * .040, .826, -.140); jaring("simpul_b", helai([(sd * .004, .820, -.128), (sd * .034, .846, -.146), (sd * .074, .848, -.150), (sd * .088, .822, -.146), (sd * .060, .806, -.144), (sd * .006, .816, -.130)], [.010, .020, .024, .024, .020, .010], [.006, .009, .009, .009, .008, .006], lambda _: A(0, .1, -1), 22, 7, 1.0), "pinggul", "pita_bl", garis=.0011)
    jaring("simpul_t", elip_jaring((0, .819, -.136), (.014, .016, .011), None, 7, 10), "pinggul", "mawar_m", garis=.0010)
def baju_p():
    k_atasan(True, .0035, .10, .052, .056, .79, .004, "bulat"); kain("k_atas", "#f7efe2", None, [h_belahan("#26202a", .020, y0=.80, y1=1.10), h_kancing([1.06, 1.01, .96, .91, .86], "#e0b04a"), h_lengan(.082, .13, "#d8364e")], .7); k_pita_dada("#d8364e", None, 1.128, .56)
    k_dalaman("#26202a"); k_kaus_kaki(.44, "#f7f2ec", "#d8364e"); k_rok("#f7efe2", .555, 20, 1.20, None, [h_lis_bawah(.555, .014, "#d8364e")]); kelopak_rok(); cat_fungsi("kelopak", lambda P, N, b: lerp(np.tile(rgb("#b8263e"), (len(P), 1)), rgb("#ec5a70"), sst(-P[:, 1], -.80, -.58)) * (1 + .10 * N[:, 1])[:, None]); k_sabuk("#26202a", .815, .046, "#e0b04a"); pita_belakang(); k_sepatu(.120, "#d8364e", "#26202a", "#e0b04a", None, "#f7efe2"); k_sarung_tangan("#f7efe2", 1.2)
def bentuk(): warna(); kulit(); rambut_p(); baju_p(); pedang_()
from jurus import gerak, EFEK_SENDIRI
