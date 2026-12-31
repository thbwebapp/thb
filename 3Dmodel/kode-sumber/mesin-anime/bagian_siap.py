# bagian_siap.py - potongan bentuk yang hampir selalu dipakai tokoh dari gambar turnaround: helai rambut runcing, kuncir, celana, bot bertali, pelindung lengan, pedang bersarung, bulu, cat kulit dan kain
# Pakai: from bagian_siap import *   (sudah termasuk perlengkapan.py dan alat.py)
from perlengkapan import *; import lukis; from muka import kulit_rata
g_ = garis_tipis; BADAN = lambda V: satu(len(V), "badan"); WP = lambda V: w_batang(V, .815, .955)
tetap = lambda n: (lambda V: satu(len(V), n))
def di(W, p): return lambda V: W(np.tile(A(*p), (len(V), 1)))               # bobot satu titik untuk seluruh benda (benda kaku yang menempel di kain)

# ================================================================= rambut
def z_poni(x, y): return -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .003
def poni_runcing(L_, pusat=0.0, pilin=.25, naik_warna=None, n=21, tipis=1.0):
    """poni dari daftar (azimut akar, azimut tengah, x ujung, y ujung, setengah lebar, lentik ujung ke samping, lapisan 0-.006); pusat = azimut belahan. y ujung di atas mata .02 lebih tinggi dari yang tampak di gambar supaya mata tidak tertutup"""
    for a0, a1, x, y, w, tw, up in L_:
        c = pusat; rambut("poni", [bl(c + (a0 - c) * pilin, 84, .0088), bl(c + (a0 - c) * (pilin + .35), 71, up + .0070), bl(c + (a0 - c) * .92, 56, up + .0095), bl(a0, 40, up + .0112), (x * .92 - tw * .75, y + .045, z_poni(x * .9, y + .045) + .011 + up * .4), (x - tw * .2, y + .018, z_poni(x, y + .018) + .008 + up * .4), (x + tw * .75, y - .004, z_poni(x, y) + .005)], [.004, w * .64, w * 1.01, w * 1.18, w * .94, w * .43, .0005], [.002, .0065 * tipis, .0095 * tipis, .0118 * tipis, .0098 * tipis, .0055, .0005], n, bobot_=kep, naik_warna=naik_warna)
def duri(az, el0, el1, L_, naik=.2, w=1.0, sisi=0.0, depan=0.0, up=0.0, lentur=.55, naik_warna=None, nama="rambut_ats", n=17):
    """helai runcing: mengikuti kepala dari elevasi el0 ke el1 lalu mencuat sepanjang L_. naik = ke atas, sisi = menyamping, depan = ke muka"""
    p, q = bl(az, el1 + 15, .016 + up), bl(az, el1, .019 + up); o = luar(q); t = nrm(q - p); s = nrm(np.cross(o, t)); e = nrm(t + o * lentur + A(0, naik, depan) + s * sisi)
    rambut(nama, [bl(az, min(89, el0 + 10), .008), bl(az, el0, .013 + up), bl(az, (el0 + el1 + 15) / 2, .017 + up), p, q, q + nrm(t + o * lentur * .45) * L_ * .42, q + nrm(t + o * lentur * .45) * L_ * .42 + e * L_ * .62], [.004, .015 * w, .026 * w, .031 * w, .030 * w, .019 * w, .0005], [.003, .008, .012, .014, .014, .010, .0005], n, bobot_=kep, naik_warna=naik_warna)
def rambut_landak(n=54, L_=.095, w=.030, tegak=.50, condong=(0, 0, 0), naik=.15, mahkota=(180, 68), tepi=((0, 52), (50, 34), (90, 16), (130, 2), (180, -4)), benih=5, acak=.18, naik_warna=None, ruas=13):
    """rambut pendek runcing yang menutup seluruh kepala: gumpalan mengalir menjauhi mahkota (azimut, elevasi) lalu ujungnya mencuat. L_ = panjang (angka atau fungsi az, el), tegak = seberapa menjauh dari kepala, condong = arah sisir bersama, naik = tarikan ke atas, tepi = (azimut, elevasi akar terendah). Tambah poni_runcing dan duri di tengkuk."""
    g = np.random.default_rng(benih); LF = L_ if callable(L_) else (lambda az, el: L_); C0 = bl(*mahkota); N_ = int(n * 1.9); D = []
    for i in range(N_):
        y = 1 - 1.12 * (i + .5) / N_
        if y < -.12: continue
        az = (i * 137.508 + 11) % 360; el = math.degrees(math.asin(y)); ab = abs((az + 180) % 360 - 180)
        if el >= np.interp(ab, [q[0] for q in tepi], [q[1] for q in tepi]): D.append((el, az, ab))
    for el, az, ab in sorted(D):
        k = g.uniform(-1, 1, 5); q = bl(az + 3 * k[0], el + 2 * k[1], .004); o = luar(q); t = q - C0; t = t - o * (t @ o); jt = np.linalg.norm(t); f = t / max(jt, .045) + A(*condong) + nrm(np.cross(o, A(0, 1, .01))) * acak * k[2]; f = f - o * (f @ o); f = nrm(f) if np.linalg.norm(f) > 1e-3 else A(1, 0, 0); L1 = LF(az, el) * (1 + acak * k[3]); e = nrm(f + o * tegak * (1 + .25 * k[4]) + A(0, naik, 0)); up = .008 * max(0, el) / 90
        a = q - f * L1 * .42; a = CR + RR * nrm((a - CR) / RR) * 1.02; m = q + f * L1 * .22 + o * (.010 + .05 * L1 + up); rambut("rambut_ats", [a, q + o * (.012 + up), m, m + nrm(f + e) * L1 * .22, m + nrm(f + e) * L1 * .22 + e * L1 * .52], [.006, w * .92, w, w * .74, .0005], [.004, .012, .014, .011, .0005], ruas, bobot_=kep, naik_warna=naik_warna)
def tengkuk(y=1.24, n=14, keluar_=1.14, acak=.010, benih=23, dari=66, sampai=294, naik_warna=None):
    """rambut pendek belakang yang menutup tengkuk, ujung runcing"""
    g = np.random.default_rng(benih)
    for az in np.linspace(dari, sampai, n): j = g.uniform(-1, 1, 3); a = rad(az + 5 * j[0]); yy = y + acak * j[1]; c = lambda k, y: A(sin(a) * .1165 * k, y, -.010 + cos(a) * .124 * k); rambut("rambut_blk", [bl(az, 40, .002), bl(az, 14, .006), bl(az + 3 * j[0], -12, .006), c(1.0, yy + .024), c(keluar_, yy - .012)], [.014, .025, .026, .017, .0006], [.006, .011, .012, .009, .0006], 13, bobot_=kep, naik_warna=naik_warna)
def rambut_tarik(T0, tepi=((52, -2), (110, -14), (178, -26)), n=13, naik_warna=None, bengkak=.012, benih=37, W=None):
    """sisi dan belakang kepala disisir ke ikatan kuncir di T0; tepi = (azimut, elevasi garis rambut)"""
    g = np.random.default_rng(benih)
    for sd in (-1, 1):
        for i, az in enumerate(np.linspace(tepi[0][0], tepi[-1][0], n)):
            e0 = np.interp(az, [t[0] for t in tepi], [t[1] for t in tepi]); up = .0025 * (i % 2); q = T0 + A(sd * .018 * (1 - i / n), -.004, .010 - .012 * i / n); m_ = bl(sd * az * .98, (e0 + 70) / 2, .013 + up); rambut("rambut_ats", [bl(sd * az, e0 - 8, .0015), bl(sd * az, e0 + 10, .0085 + up), bl(sd * az, e0 + 28, .0115 + up), m_, (m_ * .35 + q * .65) + luar(m_) * bengkak, q], [.010, .021, .0245, .0230, .0165, .0080], [.004, .009, .011, .011, .010, .007], 20, bobot_=W or kep, naik_warna=naik_warna)
def ekor_kuda(nama, P_, ix, n=13, kembang=(.007, .026, .036, .040, .058), tebal=1.0, pendek=.74, kaku=(46, 34, 28), redam=3.8, batas=("kepala", .0, -1), benih=5, gepeng=.7, naik_warna=None, induk="kepala"):
    """kuncir dari jalur titik P_ (n, 3) dengan rantai tulang di indeks ix; kembang = jari-jari sebaran helai dari pangkal ke ujung. Mengembalikan fungsi bobot"""
    w = tulang_rantai(nama, P_, ix, induk, kaku=kaku, redam=redam, batas=batas); g = np.random.default_rng(benih); N = len(P_) - 1
    for i in range(n):
        a = TAU * i / n; d = nrm(A(cos(a), .15, sin(a) * gepeng)); j = g.uniform(-1, 1, 3); L_ = pendek + (1.04 - pendek) * g.uniform(); K = [P_[min(N, int(q * L_ * N))] + d * np.interp(q, np.linspace(0, 1, len(kembang)), kembang) * (1 + .12 * j[1]) for q in np.linspace(0, 1, 7)]
        rambut(nama, K, [.009 * tebal, .0160 * tebal, .0195 * tebal, .0190 * tebal, .0160 * tebal, .0100 * tebal, .0005], [.007, .012, .013, .012, .010, .006, .0005], 24, bobot_=w, acuan=lambda p, d=d: d, gantung=True, naik_warna=naik_warna)
    return w
def ikat_kuncir(T0, o, warna, lapis=(.004, .010, .016), r=.0165, tebal=.0036, W="kepala"):
    B_ = bingkai(o); jaring("ikat_kuncir", gabung(*[pipa([T0 + o * h + B_ @ A(cos(b) * r, sin(b) * r, 0) for b in np.linspace(0, TAU, 20, endpoint=False)], tebal, m=6, acuan=lambda _: o, tutup=True) for h in lapis]), W, warna, garis=.0008)
def bulu_hias(nama, p, d, o, pj, lb, W, warna, lengkung_=.10, tebal=.0024, garis=.0009, **x):
    """sehelai bulu burung: pangkal p, arah d, permukaan menghadap o. b["uvp"] = (0-1 melintang, 0-1 pangkal ke ujung) untuk cat_fungsi (lihat cat_bulu)"""
    d = nrm(A(*d)); o = nrm(A(*o)); s = nrm(np.cross(o, d)); J = helai([p, p + d * pj * .30, p + d * pj * .66 + s * pj * lengkung_ * .45, p + d * pj + s * pj * lengkung_], [lb * .22, lb * .92, lb, lb * .62, .0006], [tebal * .7, tebal, tebal * .9, tebal * .6, .0005], lambda _: o, 11, 7, 1.0); return jaring(nama, J, W, warna, garis=garis, uv2=J[2], gantung=True, **x)
def cat_bulu(dasar_, ujung, pita=None, batang="#6b5a4a", mulai=.62, garis_=.5):
    """cat bulu burung: warna dasar -> ujung gelap, pita melintang bergelombang (daftar letak 0-1), batang tengah"""
    D_, U_, B_ = rgb(dasar_), rgb(ujung), rgb(batang)
    def f(P, N, b):
        u, v = b["uvp"].T; x = np.abs(u - .5) * 2; q = v - .10 * x; c = lerp(np.tile(D_, (len(P), 1)), U_, sst(q, mulai, mulai + .16))
        for y in pita or (): c = lerp(c, U_, .85 * np.clip(1.6 - np.abs(q - y - .012 * np.sin(u * 22)) / .022, 0, 1))
        c = c * (1 - .10 * np.clip(np.sin((v * 34 + x * 9)), 0, 1))[:, None]; return lerp(c, B_, garis_ * np.clip(1.4 - x / .09, 0, 1) * (v < .93))
    return f

# ================================================================= celana
def bentuk_celana(ruas, pinggang=((.665, .092, .068, -.002), (.70, .121, .102, .000), (.76, .128, .111, .003), (.82, .1205, .1045, .006), (.86, .1155, .1000, .008), (.895, .1135, .0985, .009)), gabung_=.010, kerut=()):
    """celana dari ruas kaki [(geser luar, y, z, jari-jari), ...] atas ke bawah. kerut = [(y, lebar, besar, rapat)] lipatan mendatar. gabung_ kecil = dua kaki tidak menyatu"""
    b = kerucut(list(pinggang))
    for n, sd in SISI:
        X = titik_kaki(sd); k = None
        for (d0, y0, z0, r0), (d1, y1, z1, r1) in zip(ruas[:-1], ruas[1:]): c = kapsul(X(d0, y0, z0), X(d1, y1, z1), r0, r1); k = c if k is None else k.atau(c, .028)
        b = b.atau(k, gabung_)
    def kr(P):
        r = 0; a = np.arctan2(np.abs(P[..., 0]) - LP, P[..., 2])
        for y, l, h, f in kerut: r = r + h * np.exp(-((P[..., 1] - y) / l) ** 2) * np.sin(f * P[..., 1] + 3 * np.sin(2.4 * a + y * 40))
        return r
    c = b; return Bentuk(lambda P: c(P) - kr(P), c.lo - .006, c.hi + .006)
def pasang_celana(CL, y0, warna="celana", y1=.872, lubang=(.049, .043), nt=6400, rapat=1.15, geser=.003, dalam_=.014):
    """potong dan daftarkan bentuk_celana; y0 = ujung bawah; lubang = jari-jari rongga di ujung kaki (bawah, atas), geser = pusatnya ke luar, dalam_ = dalamnya (celana lebar: .06)"""
    b = CL.dan(medan(lambda P: mx(y0 - P[..., 1], P[..., 1] - y1), (-1, y0 - .004, -1), (1, y1 + .008, 1)))
    if lubang:
        for n, sd in SISI: b = b.kurang(kapsul(titik_kaki(sd)(geser, y0 - .042, -.006), titik_kaki(sd)(geser * .8, y0 + dalam_, -.006), *lubang))
    V, T, N = sdf(b, .0048, nt, .023); W = np.where((V[:, 0] <= 0)[:, None], w_kaki(V, -1), w_kaki(V, 1)); W = campur(satu(len(V), "pinggul"), W, np.where(V[:, 1] > .62, sst(np.abs(V[:, 0]), 0, .03), 1)); W = campur(W, WP(V), sst(V[:, 1], .78, .81)); return bagian("celana", V, T, N, rapikan(W, T, 6), warna, rapat=rapat)
def satu_kaki(CL, sd): return CL.dan(medan(lambda P: -sd * P[..., 0] + .004, (-1, 0, -1), (1, 1, 1)))                                  # sisi satu kaki saja, untuk lilit() tali paha
def bentuk_bot(sd, tinggi, g=.004):
    """bentuk luar bot yang sama dengan sepatu(tinggi, longgar=g): dipakai untuk menempelkan tali, lipatan, gesper"""
    X = titik_kaki(sd); y0 = .024; f = kapsul(X(0, .14, -.004), X(0, .080, -.010), .0290 + g, .0300 + g).atau(elips(X(0, y0 + .028, -.030), (.0300 + g, .032, .036)), .02).atau(elips(X(0, y0 + .026, .025), (.0330 + g, .030, .062), (12, 0, 0)), .03).atau(elips(X(.001, y0 + .018, .070), (.0390 + g, .0230, .040)), .025)
    return f.atau(kapsul(X(0, .12, -.004), X(.002, tinggi + .03, -.009 if tinggi > .2 else -.006), .0300 + g, float(np.interp(tinggi, [.12, .20, .30], [.0330, .0430, .0500])) + g), .025) if tinggi > .12 else f
def tali_silang_bot(f, sd, warna, y0=.066, y1=.194, k=6, lebar=.0135, r=.0019, simpul=True):
    """tali sepatu bersilang di muka bot"""
    X = titik_kaki(sd); w = lambda V: w_kaki(V, sd); sp = (y1 - y0) / .128
    def muka(x, s): y = y0 + (y1 - y0) * s; z0 = .052 - .064 * min(1, s * 2.0 * sp); c = X(0, y - .022 * (1 - min(1, s * sp)), z0 - .030); d = nrm(A(x * 11, .55 * (1 - min(1, s * sp)) ** .8 + .02, 1)); return c + d * (cari_luar(f, c, d) + .0020)
    J = []
    for i in range(k): s0, s1 = i / (k + .4), (i + .85) / (k + .4); J += [pipa(kurva([muka(-lebar, s0), muka(0, (s0 + s1) / 2), muka(lebar, s1)], 8), r, 8, 5, halus=False), pipa(kurva([muka(lebar, s0), muka(0, (s0 + s1) / 2) + A(0, .0010, .0010), muka(-lebar, s1)], 8), r, 8, 5, halus=False)]
    if simpul: q = muka(0, .95); J += [pipa(kurva([q, q + A(s_ * .010, .006, .006), q + A(s_ * .020, -.002, .004), q + A(s_ * .010, -.007, .005), q], 12), r * .9, 12, 5, halus=False) for s_ in (-1, 1)] + [pipa(kurva([q, q + A(s_ * .008, -.018, .008), q + A(s_ * .013, -.034, .010)], 7), r * .9, 7, 5, halus=False) for s_ in (-1, 1)]
    jaring("tali_sepatu", gabung(*J), w, warna, garis=.0007, rapat=.5)
def gesper_di(p, o, a, b, W, warna, r=.0026, miring=0.0):
    """gesper persegi berlidah di titik p menghadap o"""
    R = bingkai(nrm(A(*o))) @ rz(miring); jaring("gesper", gabung(gesper_(p, R, a, b, r), pipa([p + R @ A(-a, 0, 0), p + R @ A(a * .5, 0, .003)], r * .7, 3, 6, halus=False)), W, warna, 50, garis=.0008)

# ================================================================= lengan
def di_lengan(n, s, a, r):
    """titik dan arah luar pada lengan n: s = jarak dari bahu, a = sudut (0 = sisi luar, + = depan), r = jari-jari"""
    q = NORM[n] * cos(a) + Z_ * sin(a); return SENDI[n][0] + ARAH[n] * s + q * r, q
def wl(n): sd = -1 if n == "kanan" else 1; return lambda V: w_lengan(V, sd)
def gelang(n, s0, s1, r, warna, tebal=.0045, dalam_=.010, nama="gelang", garis=.0011, seg=26, **x):
    """gelang / ban di lengan dari s0 ke s1; r = jari-jari (angka atau (awal, akhir))"""
    r0, r1 = (r, r) if np.isscalar(r) else r; e = min(.003, (s1 - s0) * .25); return jaring(nama, putar_jaring([(r0 - dalam_, s0), (r0 + tebal * .7, s0), (r0 + tebal, s0 + e), (r1 + tebal, s1 - e), (r1 + tebal * .7, s1), (r1 - dalam_, s1)], SENDI[n][0], seg, arah(ARAH[n])), wl(n), warna, 60, garis=garis, **x)
def tabung_lengan(n, prof, warna, nama="tabung_lengan", garis=.0012, seg=24, **x):
    """selubung lengan mengikuti prof = [(s, r), ...]; ujungnya ditutup ke dalam"""
    p = [(prof[0][1] - .008, prof[0][0])] + [(r, s) for s, r in prof] + [(prof[-1][1] - .008, prof[-1][0])]; return jaring(nama, putar_jaring(p, SENDI[n][0], seg, arah(ARAH[n])), wl(n), warna, 60, garis=garis, **x)
def pelat_lengan(nama, n, s0, s1, r, sudut_, warna, tebal=.0052, pusat=0.0, atas=.0, bawah=.0, cekung=.0, ujung=.0, uk=None, W=None, nu=15, nv=11, garis=.0014, **x):
    """pelat melengkung di lengan: r = fungsi(s) jari-jari, sudut_ = setengah bukaan radian (angka atau (awal, akhir)), pusat = sudut tengah; cekung = tepi atas menurun di tengah, ujung = tepi bawah meruncing, atas/bawah = pelebaran di tepi"""
    a0, a1 = (sudut_, sudut_) if np.isscalar(sudut_) else sudut_
    def f(u, v): s = s0 - cekung * (1 - abs(u)) * (1 - v) + (s1 - s0 + ujung * (1 - abs(u))) * v; a = pusat + u * (a0 + (a1 - a0) * v); p, q = di_lengan(n, s, a, r(s) + atas * (1 - v) ** 2.5 + bawah * v ** 5); return p, q
    return papan(nama, f, nu, nv, tebal, W or wl(n), warna, 55, uk=uk or (.044, s1 - s0), garis=garis, **x)
def pelat_tangan(n, warna, v1=.046, lebar=.86, ujung=.22, nama="pelat_tangan", **x):
    """pelindung punggung tangan"""
    d, o = ARAH[n], NORM[n]
    def h(u, v): p = SENDI[n][2] + d * (-.002 + v1 * v); a = u * (lebar - ujung * v); q = o * cos(a) + Z_ * sin(a); return p + o * -.005 + q * (.0290 - .0035 * v) + Z_ * .010 * sin(a), q
    return papan(nama, h, 11, 7, .0042, f"tangan_{n}", warna, 55, uk=(.024, v1), garis=.0011, **x)
def cat_tangan(kulit_, batas, warna_, ibu=.40, garis_="#241811", jahit=True):
    """cat tangan bersarung tanpa jari: batas = pecahan panjang tangan yang tertutup (1.2 = sarung penuh); warna_ = angka hex atau fungsi(P, s, zz) -> warna; batas boleh {"kanan": .., "kiri": ..}"""
    def f(P, N, b):
        n = "kanan" if P[:, 0].mean() < 0 else "kiri"; B_ = batas[n] if isinstance(batas, dict) else batas; q = (P - SENDI[n][2]) / TG; s = q @ ARAH[n]; zz = q[:, 2]; ds, pj = kulit_rata(kulit_); ib = sst(zz, .19, .23) * (s < .62); bt = np.where(ib > .5, ibu if B_ < 1 else 9, B_ + .02 * np.cos(zz * 18)); sr = s < bt
        h = warna_(P, s, zz) if callable(warna_) else np.tile(rgb(warna_), (len(P), 1)) * (1 + .10 * np.sin(zz * 30) * np.sin(s * 26))[:, None]
        if jahit: h = lerp(h, rgb(garis_), .8 * g_(s - bt + .030, .010))
        return np.where(sr[:, None], h, ds), np.where(sr[:, None], 0, pj)
    return f

# ================================================================= pedang bersarung (pasangan gerak_pedang.py / pedang.py)
def rangka_tangan(TU_=None, miring=None):
    """rangka dan letak titik nol pedang di tangan kanan; telapak tepat di bawah pelindung (TU_.GESER)"""
    g = 0 if TU_ is None else getattr(TU_, "GESER", TU_.TSU - .042); R, c = rangka_genggam("kanan", miring if miring is not None else GM if TU_ is None else TU_.MIRING, g); return R, SENDI["kanan"][2] + c
def ramping(J, tsu=.088, k=.80):
    """gagang diperamping di bagian yang digenggam supaya jari bisa melingkar penuh; pelindung dan hiasan lebar tidak berubah"""
    V = np.array(J[0], float); r = np.hypot(V[:, 0], V[:, 2]); q = np.where(V[:, 1] < tsu + .002, k + (1 - k) * sst(r, .0175, .027), 1.0); V[:, 0] *= q; V[:, 2] *= q; return (V, *J[1:])
def pendek_gagang(J, k=.52):
    """gagang senjata satu tangan: bagian di bawah titik nol dipendekkan supaya tidak menonjol jauh di bawah kelingking"""
    V = np.array(J[0], float); V[:, 1] = np.where(V[:, 1] < 0, V[:, 1] * k, V[:, 1]); return (V, *J[1:])
def bilah_(prof, tsu, zc=lambda y: 0 * y, mata=1, k=24):
    """bilah lokal: prof = [(y dari pelindung, z punggung, z mata, setengah tebal)]; mata=1 satu sisi tajam, 2 = dua sisi"""
    Y = np.array([p[0] for p in prof], float); y = np.linspace(Y[0], Y[-1], k); a, b, h = (np.interp(y, Y, [p[i] for p in prof]) for i in (1, 2, 3)); y = y + tsu; c = np.asarray(zc(y), float) * np.ones(k); V = []
    for i in range(k):
        z0, z1 = c[i] + a[i], c[i] + b[i]; w = z1 - z0; V += [(0, y[i], z1), (h[i], y[i], z1 - w * .34), (h[i] * .9, y[i], z0 + w * .05), (-h[i] * .9, y[i], z0 + w * .05), (-h[i], y[i], z1 - w * .34)] if mata == 1 else [(0, y[i], z1), (h[i], y[i], z0 + w * .62), (h[i], y[i], z0 + w * .38), (0, y[i], z0), (-h[i], y[i], z0 + w * .38), (-h[i], y[i], z0 + w * .62)]
    m = 5 if mata == 1 else 6; V = np.array(V); T = np.concatenate([kisi(k, m, True), [(0, j + 1, j) for j in range(1, m - 1)], [((k - 1) * m, (k - 1) * m + j, (k - 1) * m + j + 1) for j in range(1, m - 1)]]); return V, pal(V - V.mean(0), T), np.zeros((len(V), 2))
def pasang_pedang(TU_, bagian_, sarung_=None):
    """dua kembar pedang: di sarung dan di tangan kanan (bergantian tampil). TU_ = modul tokoh_ukuran (MULUT, T_SARUNG, MIRING, TSU, rangka_pedang); bagian_ = [(nama, jaring lokal, warna, sudut tajam, tampil di sarung)]; sarung_ = [(nama, jaring lokal, warna)] menempel tulang 'sarung'.
    Mengembalikan (R, g0, f) - f(p) mengubah titik lokal pedang di sarung ke tubuh"""
    R, o = TU_.rangka_pedang(), TU_.MULUT; tulang("sarung", "pinggul", o); TK.KAKU.add("sarung"); g0 = o - TU_.T_SARUNG * TU_.TSU; tulang("pedang_sarung", "sarung", g0); TK.KAKU.add("pedang_sarung"); Rt, ct = rangka_tangan(TU_); pd_ = getattr(TU_, "SATU_TANGAN", False); bagian_ = [(nm, J if nm == "bilah" else ramping(pendek_gagang(J) if pd_ else J, TU_.TSU), *q) for nm, J, *q in bagian_]; tulang("pedang_tangan", "tangan_kanan", ct); TK.KAKU.add("pedang_tangan"); TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5); ps = lambda J, R, c: (J[0] @ R.T + c, J[1], J[2])
    for Rr, c, t in ((R, g0, "pedang_sarung"), (Rt, ct, "pedang_tangan")):
        for nm, J, w, sdt, tampil in bagian_:
            if tampil or t == "pedang_tangan": jaring(nm, ps(J, Rr, c), t, w, sdt, garis=.0011, lokal=(Rr, c), rapat=2.0)
    for nm, J, w in sarung_ or []: jaring(nm, ps(J, R, g0), "sarung", w, 60, garis=.0012, lokal=(R, g0), rapat=1.6)
    return R, g0, lambda p: g0 + R @ A(*p)
def lokal_(b, P): R, c = b["lokal"]; return (P - c) @ R                     # koordinat lokal pedang untuk cat_fungsi

# ================================================================= cat
def usang(P, k=1.0):
    """noda acak halus 0-k untuk kain dan kulit lama"""
    q = np.sin(P @ A(38, 21, 27) + 1.7 * np.sin(P @ A(23, -31, 19))) + .6 * np.sin(P @ A(-61, 47, 52) + 1.9 * np.sin(P @ A(41, 29, -33))) + .3 * np.sin(P @ A(131, -97, 88)); return np.clip((q - .55) * .9, 0, 1) * k
def cat_kulit(w="#4c382d", gelap_=None, jahit=.66):
    """kulit (leather) dengan jahitan sepanjang tepi bila bagian punya uvp"""
    K1 = rgb(w); K2 = rgb(gelap_) if gelap_ else K1 * .52
    def f(P, N, b):
        c = np.tile(K1, (len(P), 1)) * (1 + .11 * np.sin(P[:, 0] * 160 + P[:, 1] * 90) * np.sin(P[:, 1] * 210 + P[:, 2] * 130) + .06 * N[:, 1])[:, None]
        if b.get("uvp") is None: return c
        t, v = b["uvp"].T; return lerp(c, K2, .75 * g_(np.abs(v) - jahit, .07))
    return f
def cat_pelat(w, tepi=None, paku=None, lebar_tepi=.0050, gelap_=.52, pola=None):
    """pelat dari papan(..., uk=(lebar, tinggi)): gradasi, garis tepi, pinggir berwarna, paku [(u, y dari atas)]"""
    W1 = rgb(w)
    def f(P, N, b):
        u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = np.tile(W1, (len(P), 1)) * (1.06 + .16 * np.cos(u * 1.8) - .12 * v)[:, None]
        if pola is not None: c = pola(c, u, v, X_, Y_, d)
        if tepi: c = np.where((d < lebar_tepi)[:, None], rgb(tepi) * (1 + .10 * np.cos(u * 3))[:, None], c)
        c = lerp(c, W1 * gelap_, .8 * g_(d - lebar_tepi, .0010))
        if paku: pk = np.min([np.hypot(X_ - x * hw, Y_ - (y if y > 0 else hh + y)) for x, y in paku], 0); c = np.where((pk < .0034)[:, None], rgb("#a39a88"), c); c = lerp(c, W1 * .4, .8 * g_(pk - .0040, .0008))
        return c
    return f
def cat_lilit(w, wg, jarak=.0115, tepi_=.0010):
    """lilitan tali atau perban pada gagang / sarung (butuh lokal=)"""
    def f(P, N, b): q = lokal_(b, P); a = np.arctan2(q[:, 0], q[:, 2]); f_ = (q[:, 1] / jarak + a / TAU) % 1; c = np.tile(rgb(w), (len(P), 1)) * (1.08 - .22 * f_)[:, None]; return lerp(c, rgb(wg), .85 * g_(np.minimum(f_, 1 - f_) * jarak, tepi_))
    return f
def cat_perban_lengan(w="#d9cdb8", wg="#8f8068", jarak=.017):
    """perban melilit lengan"""
    def f(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); f_ = ((s + .012 * a / math.pi) / jarak) % 1; c = np.tile(rgb(w), (len(P), 1)) * (1.08 - .20 * f_)[:, None]; return lerp(c, rgb(wg), .8 * g_(np.minimum(f_, 1 - f_) * jarak, .0011))
    return f
def sd_kaki(P): return np.sign(P[:, 0].mean())
def w_rok_baju(V, y0=.82, y1=.66, kuat_=.92, dasar=None):
    """ujung baju di bawah sabuk: mengikuti badan (WP) di atas y0, lalu tulang kain (paha) di bawahnya"""
    M = w_kain(V * A(1, 0, 1), .755, .60, 1.0); return campur((dasar or WP)(V), M, kuat_ * sst(-V[:, 1], -y0, -y1) ** .8)

# ================================================================= hiasan kain: tali pilin, pita kupu-kupu, rumbai, lonceng, pita silang di betis
def tali_pilin(P, r=.0036, n=None, tutup=False): return pipa(P, r, n or len(P), 7, tutup=tutup, halus=False)
def pita_tali(p, o, atas, uk=1.0, ekor=((-.020, -.066), (.016, -.082)), r=.0036, lingkar=(.046, .020)):
    """pita kupu-kupu dari tali bulat: dua lingkar, simpul, dua ekor. o = arah hadap, atas = arah atas; ekor = ujung (samping, naik)"""
    o = nrm(A(*o)); s = nrm(np.cross(atas, o)); a = np.cross(o, s); f = lambda x, y, z=0: p + (s * x + a * y) * uk + o * z * uk; lx, ly = lingkar; J = [elip_jaring(p + o * .004 * uk, (.0085 * uk, .0075 * uk, .0070 * uk), bingkai(o), 7, 10)]
    for q in (-1, 1): J.append(tali_pilin(kurva([f(0, 0, .003), f(q * lx * .40, ly * .8, .006), f(q * lx * .87, ly, .004), f(q * lx, ly * .2, .002), f(q * lx * .65, -ly * .35, .005), f(0, 0, .005)], 22), r * uk))
    for x, y in ekor: J.append(tali_pilin(kurva([f(0, 0, .002), f(x * .55, y * .45, .007), f(x, y, .003)], 11), r * uk))
    return gabung(*J)
def pita_lebar(p, o, atas, uk=1.0, ekor=((-.016, -.060), (.020, -.072)), lebar=.0095, tebal=.0032, lingkar=(.034, .012)):
    """pita kupu-kupu dari kain pipih"""
    o = nrm(A(*o)); s = nrm(np.cross(atas, o)); a = np.cross(o, s); f = lambda x, y, z=0: p + (s * x + a * y + o * z) * uk; lx, ly = lingkar; L_, t = lebar * uk, tebal * uk; J = [elip_jaring(p + o * .003 * uk, (L_ * .75, L_ * .75, L_ * .60), bingkai(o), 7, 10)]
    for q in (-1, 1): J.append(helai([f(0, 0, .002), f(q * lx * .45, ly, .007), f(q * lx, ly * .7, .003)], [L_ * .42, L_ * .95, L_ * .80], [t, t * 1.3, t * .6], lambda _: o, 9, 7, 1.0))
    for x, y in ekor: J.append(helai([f(0, 0, .001), f(x * .5, y * .45, .007), f(x, y, .004)], [L_ * .40, L_ * .80, L_ * .95], [t, t, t * .6], lambda _: o, 9, 7, 1.0))
    return gabung(*J)
def rumbai(p, pj=.050, r=.0062, seg=13, kepala=True):
    """rumbai benang tergantung dari p ke bawah"""
    return putar_jaring([(0, .006), (r * .85, .004), (r, -.002), (r * .80, -.008), (r * .98, -.012), (r * 1.05, -pj * .45), (r * 1.45, -pj), (0, -pj * .97)] if kepala else [(0, .002), (r * .6, 0), (r, -pj * .35), (r * 1.4, -pj), (0, -pj * .96)], A(*p), seg)
def lonceng(p, r=.0150):
    """lonceng bulat (suzu): bola, pita tengah, celah di bawah, cincin"""
    p = A(*p); return gabung(putar_jaring([(0, r), (r * .55, r * .84), (r * .93, r * .36), (r * 1.0, r * .10), (r * 1.10, r * .06), (r * 1.10, -r * .06), (r * 1.0, -r * .10), (r * .93, -r * .38), (r * .55, -r * .84), (0, -r)], p, 18), pipa(kurva([p + A(0, r * .9, 0), p + A(r * .28, r * 1.25, 0), p + A(0, r * 1.5, 0), p + A(-r * .28, r * 1.25, 0), p + A(0, r * .9, 0)], 12), r * .12, 12, 5, halus=False))
def cat_rumbai(w="#a4916b", ujung=None, pj=.05):
    """benang tegak bergantian terang gelap; butuh pusat= titik gantung pada jaring()"""
    def f(P, N, b): c = b["pusat"]; a = np.arctan2(P[:, 0] - c[0], P[:, 2] - c[2]); k = np.tile(rgb(w), (len(P), 1)); k = k if ujung is None else lerp(k, rgb(ujung), sst((c[1] - P[:, 1]) / pj, .25, .75)); return k * (1 + .20 * np.sin(a * 13) * (P[:, 1] < c[1] - .008))[:, None]
    return f
def pita_silang_betis(sd, f, silang, warna, lebar=.0100, tebal=.0034, gelang_=(), simpul=None, uk=1.0, c=None):
    """pita bersilang melilit betis pada bentuk f: silang = [(y tengah, ayunan), ...] membentuk X di depan dan belakang; gelang_ = tinggi pita mendatar; simpul = tinggi pita kupu-kupu di sisi luar"""
    w = lambda V: w_kaki(V, sd); c = c or (sd * LP, -.006)
    for y, am in silang:
        for k in (1, -1): lilit("pita_betis", f, lambda t, y=y, am=am, k=k: y + am * k * sin(t), lebar, .0002 + (.0014 if k > 0 else 0), tebal, warna, w, 30, c=c, garis=.0009, rapat=.8)
    for y in gelang_: lilit("pita_betis", f, y, lebar * 1.05, .0016, tebal, warna, w, 30, c=c, garis=.0009, rapat=.8)
    if simpul: d = nrm(A(sd, 0, .15)); C = A(c[0], simpul, c[1]); p = C + d * (cari_luar(f, C, d) + .0075); jaring("pita_betis", pita_lebar(p, d, A(0, 1, 0), uk), w, warna, garis=.0010)
def poni_rata(y=1.332, n=8, tepi=.078, w=.0170, celah=.0, naik_warna=None, turun_tepi=.010):
    """poni lurus berujung rata (gaya putri): n helai selebar w sampai |x| = tepi"""
    for i, x in enumerate(np.linspace(-tepi, tepi, n)):
        a = math.degrees(math.asin(x / .1165)); up = .0012 + .0030 * (i % 2); ye = y - turun_tepi * (abs(x) / tepi) ** 3 + celah * ((i * 7) % 3 - 1); rambut("poni", [bl(a * .35, 84, .0090), bl(a * .72, 71, up + .0065), bl(a * .95, 56, up + .0085), bl(a, 38, up + .0095), (x * 1.01, ye + .034, z_poni(x, ye + .034) + .007 + up * .4), (x, ye + .012, z_poni(x, ye + .012) + .005 + up * .4), (x, ye, z_poni(x, ye) + .003 + up * .4)], [.004, w * .6, w * .95, w * 1.12, w * 1.05, w * .98, w * .90], [.002, .006, .0085, .0100, .0085, .0065, .0036], 21, bobot_=kep, naik_warna=naik_warna)
# ================================================================= lengan baju lebar terpisah (furisode, lengan lepas)
def lengan_lebar(nama, n, poli, potong, warna, warna_dalam, tebal_atas=.058, tebal_bawah=.022, y_bawah=(.70, .84), rapat=1.8, mulai=(-.060, .075), pinggir=.030):
    """lengan baju lebar dari garis luar 2D poli [(x, y), ...] untuk sisi +X (dicermin sendiri): kain_tipis berlapis dua. potong = [f(P) -> jarak; < 0 dibuang]. Kantongnya memakai tulang lengan_baju_<n> yang selalu jatuh ke bawah.
    Mengembalikan bentuknya (SDF)"""
    sd = -1 if n == "kanan" else 1; tulang_lengan_baju(); q0 = np.array(poli, float); g2 = poli2(halus2(q0, 2)); c0 = A(.118, 1.112)
    def f(P): x, y, z = sd * P[..., 0], P[..., 1], P[..., 2] + .002; t = tebal_bawah + (tebal_atas - tebal_bawah) * sst(y + .55 * (x - .2), *y_bawah); rr = np.minimum(pinggir, t * .6); q = g2(x, y) + rr; u = np.abs(z) - (t - rr); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - rr
    a, b = q0.min(0), q0.max(0); F = Bentuk(f, (a[0] if sd > 0 else -b[0], a[1], -tebal_atas - .015), (b[0] if sd > 0 else -a[0], b[1], tebal_atas + .015))
    def w(V): W = w_lengan(V, sd, None, mulai, .045, .02); W[:, IX[f"lengan_bawah_{n}"]] += W[:, IX[f"tangan_{n}"]]; W[:, IX[f"tangan_{n}"]] = 0; q = V - SENDI[n][0]; s, nn = q @ ARAH[n], q @ NORM[n]; return campur(W, satu(len(V), f"lengan_baju_{n}"), sst(-nn, .052, .135) * sst(s, .10, .22) * .94)
    r = kain_tipis(nama, F, potong, w, warna, warna_dalam, rapat=rapat, halus_bobot=8); return F, w, r
def arah_kepala(p): q = (A(*p) - CR) / RR; return q / np.linalg.norm(q)
def sisir(T0, az, el, w=.021, up=0.0, jarak=.0095, tebal=.0105, bengkak=.004, akhir=.012, n=20, W=None, naik_warna=None, nama="rambut_ats"):
    """helai yang disisir dari garis rambut (az, el) menempel mengikuti lengkung kepala sampai ke ikatan T0 (busur terpendek), tidak pernah memotong kepala"""
    d0 = arah_kepala(bl(az, el)); dT = arah_kepala(T0); th = math.acos(np.clip(d0 @ dT, -1, 1)); P_ = []
    for t in (0, .16, .36, .58, .80): d = (d0 * sin((1 - t) * th) + dT * sin(t * th)) / max(sin(th), 1e-6); P_.append(CR + (RR + jarak * min(1, .15 + t * 5) + up * min(1, t * 6) + bengkak * sin(math.pi * t)) * d)
    s = nrm(P_[-1] - T0); P_.append(T0 + s * akhir); k = min(1.0, .55 + th * .45); rambut(nama, P_, [w * .62, w * k, w * 1.10 * k, w * 1.02 * k, w * .78, w * .40], [tebal * .35, tebal * .8, tebal, tebal, tebal * .9, tebal * .6], n, bobot_=W or kep, naik_warna=naik_warna)
def sisir_semua(T0, garis=((0, 50), (40, 44), (64, 16), (110, 8), (178, 2)), n=15, w=.0215, benih=37, acak=2.0, **x):
    """seluruh kepala disisir ke T0: helai kiri dan kanan dari depan ke belakang; garis = (azimut, elevasi garis rambut)"""
    g = np.random.default_rng(benih)
    for sd in (-1, 1):
        for i, az in enumerate(np.linspace(garis[0][0] + 5, garis[-1][0], n)): j = g.uniform(-1, 1, 2); sisir(T0, sd * (az + acak * j[0]), float(np.interp(az, [q[0] for q in garis], [q[1] for q in garis])) + acak * j[1], w, .0026 * (i % 2), **x)
def rambut_ombak(y=.905, lebar=1.0, am=1.0, n=(13, 15), w=.0280, benih=19, tepi=96, naik_warna=None, acak=.022, tebal=1.0):
    """rambut panjang bergelombang di punggung, dua lapis: y = tinggi ujung, lebar = sebaran ke samping, am = besar gelombang, tepi = sudut helai paling depan dari belakang (derajat)"""
    g = np.random.default_rng(benih); Y = [y - .005, y + .065, y + .175, 1.17, 1.24]; bx = [.205 * lebar, .205 * lebar, .168 * lebar, .122, .112]; z0, z1 = [.120, .122, .112, .078, .040], [.030, .030, .034, .048, .080]
    def blk(u, yy): return A(u * float(np.interp(yy, Y, bx)), yy, -float(np.interp(yy, Y, z0)) - (1 - u * u) * float(np.interp(yy, Y, z1)))
    for lapis, (m, ww, yb, dalam_) in enumerate(((n[0], w * 1.02, y + .025, -.004), (n[1], w * .965, y, .004))):
        for i in range(m):
            u = max(-1, min(1, -1 + 2 * (i + (.5 if lapis else 0)) / (m - (0 if lapis else 1)))); k = g.uniform(-1, 1, 4); az = 180 - u * tepi; s = 1 if u >= 0 else -1; ph = i * 1.9 + k[0]; ye = yb + .040 * u * u + acak * k[1]; t0 = 1.185; gl = lambda yy, a_: (lambda p: p + nrm(A(p[0], 0, p[2] + .01)) * (dalam_ + .010 * am * sin(38 * (1.2 - yy) + ph)) + A(a_ * am * sin(33 * (1.2 - yy) + ph), 0, 0))(blk(u, yy)); L_ = np.linspace(t0, ye + .035, 5)
            P_ = [bl(az * .30 + (0 if az < 180 else 252), 85, .008), bl(az * .85 + (0 if az < 180 else 54), 68, .0095 + .002 * lapis), bl(az, 44, .0112 + .002 * lapis), bl(az, 18, .0120 + .002 * lapis), bl(az, -8, .0110 + .002 * lapis)] + [gl(q, a_) for q, a_ in zip(L_, (.002, .006, .011, .014, .017))] + [gl(ye, .020) + A(s * .012, 0, 0), gl(ye - .030, .010) + A(s * .030 * abs(u) + .012 * k[2], .010, -.004)]
            rambut("rambut_blk", P_, [.005, ww * .70, ww, ww * 1.05, ww, ww * .86, ww * .80, ww * .84, ww * .82, ww * .66, ww * .40, .0006], [.003, .009 * tebal, .012 * tebal, .013 * tebal, .013 * tebal, .012 * tebal, .0115 * tebal, .012 * tebal, .0115 * tebal, .009, .006, .0006], 40, bobot_=w_rambut_panjang, naik_warna=naik_warna)
def bunga_kelopak(p, o, r, n=6, lapis=2, runcing=.0006, mekar=.45, tebal=.0030, putar=0.0):
    """bunga berkelopak runcing: mengembalikan (jaring kelopak, jaring putik)"""
    o = nrm(A(*o)); R = bingkai(o); J = []
    for q in range(lapis):
        for i in range(n): a = TAU * (i + .5 * q) / n + putar; e = R @ A(cos(a), sin(a), 0); k = r * (1 - .26 * q); m = mekar + .35 * q; J.append(helai([A(*p) + e * k * .10, A(*p) + e * k * .52 + o * k * m * .35, A(*p) + e * k + o * k * m * .55], [k * .10, k * .27, runcing], [tebal * .8, tebal, .0005], lambda _, e=e: nrm(o - e * m * .6), 9, 7, 1.0))
    return gabung(*J), gabung(elip_jaring(A(*p) + o * r * .12, (r * .15, r * .15, r * .13), R, 7, 11), *[elip_jaring(A(*p) + o * r * .24 + R @ A(cos(b), sin(b), 0) * r * .12, (r * .045,) * 3, None, 4, 6) for b in np.arange(6) * TAU / 6])
