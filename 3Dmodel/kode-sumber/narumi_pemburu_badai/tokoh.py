# Narumi, Pemburu Badai - rancangan orisinal: rambut cokelat tua dikepang ke samping dengan helai toska menyala, mantel pendek putih-jingga berkerah tinggi, celana hitam, bot tinggi, sabit besar berbilah listrik.
from lemari import *; from gerak_tongkat import RT, CT
NAMA = "Narumi Pemburu Badai"; VERSI = "1.0"
UKURAN = dict(tinggi=1.70, kepala=.90, kaki=1.14, badan=1.04, lengan=1.08, bahu=1.0, pinggul=1.0)
EFEK = dict(utama="#2fe0d0", terang="#d8fff8", kedua="#ff9a3c", percik="#fff2b0", inti="#ffffff")
PT_ARAH = (-.545, .835, .060); PT_PUSAT = (.030, .915, -.185); PT_ = .640
def warna():
    wajah(kulit="#f6d9c4", iris="#e0a020", iris_bawah="#ffe48a", mata="tegas", bentuk="lancip", alis="#33201c", alis_gaya="tegas", alis_miring=.06, mulut="miring", hidung="mancung", pola="cincin", sorot="lonjong", rona_pipi=.10, garis_mata="#241814")
    warna_rambut("#4a2c24", ujung="#6a4030", y_ujung=1.10, y_bawah=.86, kilau="#d8a888")
    cat_polos(helai_t="#2fd6c6", gagang_s="#2b2d36", lilit_s="#15161c", emas_s="#e08a34", bilah_s="#7ff4e8", inti_s="#f2fffd"); bahan("kilap", "emas_s"); bahan("licin", "gagang_s"); pijar(helai_t=("#2fd6c6", .45), bilah_s=("#46e8da", .75), inti_s=("#e8fffb", .9))
def rambut_n():
    rambut_dasar(); rambut_atas(ujung=-22); rambut_belakang(1.150, lentik=1.3, n=17, dari=72, sampai=288, acak=.022); poni([(-58, -60, -.096, 1.268, .018), (-40, -48, -.078, 1.296, .021), (-20, -34, -.050, 1.318, .022), (0, -18, -.018, 1.334, .021), (20, 6, .012, 1.342, .018), (38, 44, .066, 1.316, .022), (56, 58, .092, 1.284, .018)]); rambut_samping(1.135, 1.0)
    P_ = kurva([(.092, 1.236, -.030), (.108, 1.196, .030), (.096, 1.140, .092), (.080, 1.060, .116), (.074, .960, .120), (.082, .850, .118), (.092, .760, .108)], 44); w = tulang_rantai("kepang_n", P_, [0, 14, 28, 43], "kepala", kaku=(56, 44, 34), batas=("badan", .0, 1)); lr = lambda p: nrm(A(.35, .1, 1)); p, tg, sm, o = kepang("kepang_n", P_, 15, .54, .34, w, lr, inti=(.014, .010))
    jaring("ikat_k", elip_jaring(p, (.017, .012, .017), None, 8, 12), w, "emas_s", gantung=True); J = helai([p, p + A(.004, -.030, .004), p + A(.000, -.072, .002)], [.010, .020, .0006], [.010, .012, .0006], lambda _: lr(p), 9, 7); jaring("ujung_k", J, w, "helai_t", gantung=True)
    for az, x, y in ((-62, -.098, 1.200), (38, .070, 1.300)): jaring("helai_t", helai([bl(az * .7, 78, .016), bl(az, 50, .020), bl(az, 20, .020), (x * 1.06, (1.318 + y) / 2, .070 if az < 0 else .100), (x, y, .066 if az < 0 else .104)], [.002, .006, .007, .006, .0006], [.002, .004, .004, .003, .0006], luar, 16, 6), "kepala", "helai_t")
def tongkat_kembar(J, warna_, pusat, arah_, hias=()):
    """seperti gerak_tongkat.tongkat_kembar, tetapi bilah di punggung menghadap ke samping kanan supaya tidak menutup wajah"""
    y = nrm(A(*arah_)); z = A(-1, 0, .12); z = nrm(z - y * (z @ y)); Rp = np.stack([np.cross(y, z), y, z], 1); c = A(*pusat); ct = SENDI["kanan"][2] + CT; tulang("tongkat_punggung", "badan", c); tulang("tongkat_tangan", "akar", ct)
    for t in ("tongkat_punggung", "tongkat_tangan"): TK.KAKU.add(t)
    for R, p, t in ((Rp, c, "tongkat_punggung"), (RT, ct, "tongkat_tangan")):
        for nm, Jj, w, x in [("tongkat", J, warna_, {})] + list(hias): jaring(nm, (Jj[0] @ R.T + p, Jj[1], Jj[2]), t, w, x.get("sudut", 60), garis=x.get("garis", .0011), lokal=(R, p), rapat=x.get("rapat", 1.6))
def sabit_():
    y = np.linspace(-PT_, PT_ - .02, 41); J = pipa([(0, v, 0) for v in y], .0140, 41, 12, halus=False, acuan=lambda _: A(0, 0, 1)); X_ = lambda _: A(1, 0, 0)
    bl_ = helai([(0, PT_ - .10, -.030), (0, PT_ - .015, .060), (0, PT_ + .020, .190), (0, PT_ - .030, .330), (0, PT_ - .150, .450), (0, PT_ - .290, .520)], [.030, .058, .064, .054, .034, .0008], [.010, .013, .013, .011, .008, .0008], X_, 26, 9, .2); it = helai([(0, PT_ - .070, .000), (0, PT_ + .000, .080), (0, PT_ + .026, .190), (0, PT_ - .018, .325), (0, PT_ - .140, .440)], [.006, .012, .013, .010, .001], [.016, .020, .020, .016, .001], X_, 22, 7, .2)
    bk = helai([(0, PT_ - .055, -.010), (0, PT_ - .010, -.085), (0, PT_ - .040, -.165)], [.034, .024, .0008], [.012, .010, .0008], X_, 10, 7, .2); cp = gabung(elip_jaring((0, PT_ - .055, 0), (.030, .046, .034), None, 11, 16), putar_jaring([(.012, -.018), (.022, -.014), (.022, .014), (.012, .018)], (0, .30, 0), 16), putar_jaring([(.012, -.018), (.022, -.014), (.022, .014), (.012, .018)], (0, -.30, 0), 16), elip_jaring((0, -PT_, 0), (.021, .050, .021), None, 11, 14))
    pb = pipa([(0, v, 0) for v in np.linspace(-.24, .24, 20)], .0158, 20, 12, halus=False, acuan=lambda _: A(0, 0, 1)); tongkat_kembar(J, "gagang_s", PT_PUSAT, PT_ARAH, [("sabit_bilah", bl_, "bilah_s", dict(sudut=60, garis=.0010)), ("sabit_inti", it, "inti_s", dict(garis=0)), ("sabit_kait", bk, "emas_s", dict(garis=.0011)), ("sabit_emas", cp, "emas_s", dict(garis=.0011)), ("sabit_lilit", pb, "lilit_s", dict(garis=0))])
def ekor_mantel(w="ekor_m", y=.812):
    for i, (x, z, dx, dz, pj, lb) in enumerate(((.050, -.108, .040, -.120, .50, .050), (.112, -.050, .080, -.070, .44, .046))):
        for sd in (-1, 1): nm = f"ekor_{i}_{'kiri' if sd > 0 else 'kanan'}"; strip_kain(nm, [(sd * (x + dx * u ** .8), y - pj * u, z + dz * u ** .8) for u in (0, .22, .5, .78, 1)], [lb * .8, lb * 1.05, lb * 1.22, lb * 1.2, lb * .7], .0052, lambda p, sd=sd, i=i: nrm(A(sd * (.25 if i == 0 else 1), 0, -1 if i == 0 else -.6)), "pinggul", w, tl=(nm, (1, 10, 19, 27), (46, 36, 28)), ujung="runcing")
def cat_ekor(a, b, y0=.40): cat_fungsi("ekor_m", lambda P, N, q: np.where((np.abs(q["uvp"][:, 0]) > .80)[:, None], rgb(b), lerp(np.tile(rgb(a), (len(P), 1)), rgb(b), sst(-P[:, 1], -y0 - .09, -y0 + .02))) * (1 + .06 * N[:, 1])[:, None])
def baju_n():
    k_atasan(True, .003, .30, .046, .036, .80, .0, "tegak", kulit_=False); kain("k_atas", "#22242c", None, [h_belahan("#2fd6c6", .003)])
    k_jaket("#f3f0ea", "#e07a30", .868, .330, .056, .050, .011, (.030, .050), True, "#f3f0ea", [h_bahu("#e8873a", 1.085, .16, "#22242c"), h_lis_bawah(.868, .020, "#e8873a"), h_lengan(.285, .34, "#e8873a"), h_lengan(.262, .272, "#22242c", False), cap_ikon("petir", 0, .985, .038, "#2fb8ac", "#e8873a", -1)])
    k_celana(.29, .004, -.004); kain("k_celana", "#24262f", None, [h_strip_celana("#e8873a", .005)]); k_dalaman("#24262f"); k_sabuk("#e8873a", .822, .030, "#e08a34"); k_sabuk("#3a2c28", .790, .030, "#e08a34"); k_sepatu(.325, "#f0ece4", "#22242c", "#e8873a", None, "#22242c"); k_sarung_tangan("#2b2d36", .9); k_pelindung("#c9ced8", "#e08a34", True, False); cat_ekor("#f3f0ea", "#e8873a"); ekor_mantel()
def bentuk(): warna(); kulit(); rambut_n(); baju_n(); sabit_()
from jurus import gerak, EFEK_SENDIRI
