# Wira Macan Kumbang - pendekar muda berjiwa macan kumbang. Rancangan orisinal bernuansa Nusantara:
# rompi batik kawung emas, kain parang, kelat bahu, kalung taring, telinga dan ekor macan yang berayun.
from alat import *
import gerak as GR
NAMA = "Wira Macan Kumbang"; VERSI = "1.1"
UKURAN = dict(tinggi=1.64, kepala=1.02, kaki=1.08, badan=1.02, lengan=1.04, bahu=1.05, pinggul=.98)
EFEK = dict(utama="#ffb02e", terang="#ffe9a8", kedua="#8a5cf0", percik="#ffd75e", inti="#fff8e0")      # jurus: emas dan ungu malam
Y_ROMPI = .885

# ---------------------------------------------------------------- lukisan
def tanda(K):                                                             # tanda emas di bawah mata
    for sd in (-1, 1): K.garis([(sd * .046, 1.2895), (sd * .0475, 1.279), (sd * .0465, 1.264)], [.0006, .0052, .0003], "#4b2a96", .92); K.garis([(sd * .0565, 1.2885), (sd * .0575, 1.281), (sd * .057, 1.273)], [.0005, .0032, .0003], "#4b2a96", .92)
def kawung():
    """batik kawung: empat kelopak bersilang, makin ke bawah makin jelas"""
    K = Kanvas(-.26, .26, .86, 1.24, 2600); K.dasar([(1.22, "#2f2459"), (1.0, "#2a2050"), (.88, "#3b2560")]); g = .040
    for i in range(-8, 9):
        for j in range(-1, 11):
            x, y = i * g, .875 + j * g; a = float(np.clip(1.05 - (y - .90) / .22, .20, 1))
            for q in range(4):
                t = math.radians(45 + 90 * q); u, v = A(math.cos(t), math.sin(t)), A(-math.sin(t), math.cos(t)); c = A(x, y) + u * g * .355
                P_ = [c + u * g * .285 * math.cos(s) + v * g * .150 * math.sin(s) for s in np.linspace(0, TAU, 14, endpoint=False)]; K.bidang(P_, "#e0a83a", a, False, pijar=.05 * a); K.garis([c - u * g * .17, c + u * g * .17], [.0004, .0022, .0004], "#3a2560", a, False)
            K.bidang([(x + g / 2 + d * .0032, y + e * .0032) for d, e in ((1, 0), (0, 1), (-1, 0), (0, -1))], "#e0a83a", a * .8, False)
    return K.beku()
def parang():
    """batik parang: lajur miring berisi lekuk pisau, dipisah mlinjon"""
    K = Kanvas(-.56, .56, .34, .90, 1700); K.dasar([(.90, "#5b3020"), (.60, "#4e291c"), (.36, "#3f2118")]); w = .070
    for i in range(-14, 26):
        f = lambda s, d: (-.60 + i * w + s * .7071 + d * .7071, .34 + s * .7071 - d * .7071)                                       # s sepanjang lajur, d melintang
        for d in (-.0215, .0215): K.garis([f(0, d), f(.85, d)], .0022, "#e9cf98", .95, False)
        for k in range(22):
            s = k * .040; K.garis([f(s, -.017), f(s + .013, -.006), f(s + .012, .006), f(s + .028, .017)], [.003, .0105, .0115, .0030], "#e9cf98", .96); K.garis([f(s + .006, -.010), f(s + .013, 0), f(s + .021, .010)], [.0004, .0030, .0004], "#6b3a24", .9)
            c = f(s + .02, .0247 + .0); K.bidang([(c[0] + p * .0040, c[1] + q * .0040) for p, q in ((1, 0), (0, 1), (-1, 0), (0, -1))], "#c98f3a", 1, False)
    for x in (-.40, -.25, -.10, .08, .22, .38): lipatan_gelap(K, [([(x, .80), (x + .010, .66), (x + .004, .48)], .012)], "#24100a", .40, "#180a06")
    return K.beku()
def warna():
    lukis.acak(5); wajah(kulit="#e2ab84", iris="#f2b21e", iris_bawah="#ffe58a", mata="lebar", bentuk=(.0868, 2.65, .74, 1.2035), pupil="celah", pola="cincin", sorot="jendela", alis="#1b1730", alis_gaya="tegas", alis_tebal=1.25, alis_miring=.10, miring=5, hidung="tegas", mulut="taring", rona_pipi=.12, rona_gaya="hidung", garis_mata="#171228", tanda=tanda)
    warna_rambut("#2a2346", ujung="#8f63f2", y_ujung=1.285, lembut=.024, kilau="#9a8fdc", sorot="#372c60")
    cat_polos(baju="#17161f", dalam="#7a2b3f", celana="#242231", obi="#d8562a", obi_ujung="#e0a83a", emas="#e0a83a", kulit_alat="#4a2f26", sandal="#33231d", tali_sandal="#d8562a", bulu="#221c3a", bulu_dalam="#8f63f2", ekor="#221c3a", taring_putih="#f6ecd2", tali="#3a261e", permata="#8f63f2", cakar="#f0dcae")
    bahan("kilap", "emas", "permata", "cakar", "taring_putih"); pijar(permata=("#8f63f2", .55)); rona_tegak("celana", .24, .95, .70, 1.12)
    KW, PR_ = kawung(), parang(); emas, tua = rgb("#e0a83a"), rgb("#140f26")
    def rompi_(P, N, b):
        x, y = P[:, 0], P[:, 1]; t = sst(N[:, 2], -.3, .3); c = lerp(KW.contoh(-x, y), KW.contoh(x, y), t); e = lerp(KW.contoh(-x, y, 1), KW.contoh(x, y, 1), t); d = np.minimum(np.where(P[:, 2] > 0, TK.jaket_buka(P), 9), y - Y_ROMPI); m = d < .0125; c = np.where(m[:, None], emas * .96, c); c = lerp(c, tua, .9 * garis_tipis(d - .0125, .0011)); return lerp(c, tua, .55 * garis_tipis(d - .0052, .0007)), e * ~m[:, None]
    def kain_(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z - .002); u = th * .17; c, e = PR_.contoh(u, y), PR_.contoh(u, y, 1); h = y - hem(th); luar_ = (N[:, 0] * x + N[:, 2] * z > 0)[:, None]; c = np.where((h < .013)[:, None], emas * .95, c); c = lerp(c, rgb("#24100a"), .9 * garis_tipis(h - .013, .0010)); return np.where(luar_, c, rgb("#3a1d14")), e * 0
    cat_fungsi("rompi", rompi_); cat_fungsi("parang", kain_)

# ---------------------------------------------------------------- bagian khusus
def hem(t): t = np.asarray(t, float); return .500 - .085 * np.sin(t + .25) + .060 * np.exp(-((np.arctan2(np.sin(t + .55), np.cos(t + .55))) / .30) ** 2)           # miring: tinggi di kanan, rendah di kiri, terbuka di depan
PROF = []
def telinga():
    for n, sd in SISI:
        p = bl(sd * 38, 55, -.004); o = luar(p); up = nrm(A(sd * .42, .90, -.06)); mk = nrm(A(sd * .30, .10, 1)); t = tulang(f"telinga_{n}", "kepala", p + o * .010, up * .09, 170, 8, .2, 16); q = [p - up * .012, p + up * .022, p + up * .058, p + up * .088 + A(sd * .004, 0, -.004), p + up * .112 + A(sd * .008, 0, -.008)]
        jaring("telinga", helai(q, [.030, .035, .028, .014, .0008], [.016, .015, .011, .006, .0008], lambda _p, mk=mk: mk, 13, 9, .9), t, "bulu", garis=.0015)
        q2 = [a + mk * d for a, d in zip([p + up * .016, p + up * .034, p + up * .058, p + up * .080 + A(sd * .003, 0, -.003), p + up * .097 + A(sd * .006, 0, -.006)], (.0125, .0125, .0100, .0065, .0025))]; jaring("telinga_dalam", helai(q2, [.014, .021, .017, .009, .0006], [.0034, .0040, .0034, .0024, .0005], lambda _p, mk=mk: mk, 11, 7, .4), t, "bulu_dalam", garis=0)
EKOR = [(0, .800, -.118), (.004, .725, -.190), (.016, .620, -.262), (.038, .530, -.350), (.066, .505, -.450), (.084, .560, -.535), (.082, .650, -.560)]
def ekor():
    P_ = kurva(EKOR, 61); pj = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; pj /= pj[-1]; m = 5; pt = [P_[int(round(60 * i / m))] for i in range(m + 1)]; nm = ["ekor_0"]; tulang("ekor_0", "pinggul", pt[0])              # pangkal digerakkan pose, sisanya berayun
    for i in range(1, m): nm.append(tulang(f"ekor_{i}", nm[-1], pt[i], pt[i + 1] - pt[i], 34 - 3 * i, 3.6, .25, 34))
    def bobot_(V):
        s = pj[np.argmin(np.linalg.norm(V[:, None] - P_[None], axis=2), 1)] * m; W = satu(len(V), "ekor_0")
        for i in range(1, m): W = campur(W, satu(len(V), nm[i]), sst(s, i - .45, i + .45))
        return W
    V, T, N, u = halusi(pipa(EKOR, [.013, .0165, .0175, .0175, .0170, .0175, .0185, .0170, .0110, .0015], 46, 12)); W = bobot_(V); s = u[:, 1] / u[:, 1].max(); q = (s[T].mean(1) > .80)
    b = dict(nama="ekor", V=V, T=T, N=N, W=W, warna="ekor", uv=None, tex="kain", garis=.0015, rapat=1.0); TK.B += [ambil(b, ~q), ambil(b, q, nama="ekor_ujung", warna="bulu_dalam")]
def ikat_pinggang(bentuk):
    sabuk("obi", y=.848, lebar=.064, tebal=.009, bentuk=bentuk); th = .62; f = lambda y, g: (lambda d: A(0, y, 0) + d * (cari_luar(bentuk, A(0, y, 0), d) + g))(A(math.sin(th), 0, math.cos(th))); c = f(.848, .016); o = nrm(A(math.sin(th), 0, math.cos(th))); s = nrm(np.cross((0, 1, 0), o)); wb = lambda V: w_batang(V, .84, .905)
    padat("simpul", elips(c, (.017, .024, .013), (0, math.degrees(th), 0)), .0030, 600, wb, "obi")
    fk = kerucut(PROF); tulang_kain()                                      # dua ujung selempang rebah di atas kain dan mengikuti ayunannya
    for k, (dt, pj, w) in enumerate(((-.10, .30, .021), (.13, .235, .019))):
        t_ = [0, .10, .30, .52, .78, 1.0]; q = [f(.845, .010)] + [(lambda d, y: A(0, y, 0) + d * (cari_luar(fk, A(0, y, 0), d) + .0120))(A(math.sin(th + dt * u), 0, math.cos(th + dt * u)), .838 - pj * u) for u in t_[1:]]
        V, T, N, u = halusi(helai(q, [w * .62, w * .8, w, w * 1.1, w * 1.2, w * 1.25], [.0050] * 6, lambda _p: o, 19, 7, 1.0), 60); bb = dict(nama="selempang", V=V, T=T, N=N, W=w_kain(V), warna="obi", uv=None, tex="kain", garis=.0013, rapat=1.0); m = u[T, 1].mean(1) > .86; TK.B += [ambil(bb, ~m), ambil(bb, m, warna="obi_ujung")]
def kalung():
    f = dada_(False, .004).atau(leher, .01); L_ = keliling(f, lambda t: 1.152 - .062 * ((1 + math.cos(t)) / 2) ** 1.6, .0035, 44); wl = lambda V: campur(satu(len(V), "badan"), satu(len(V), "kepala"), sst(V[:, 1], 1.13, 1.20) * .25); jaring("kalung", kepang_tali(L_, .0030, lambda p: nrm(A(p[0], .15, p[2])), 70, 4, True), wl, "tali", garis=.0009)
    c = L_[0]; t = tulang("liontin", "badan", c, (0, -.055, .006), 30, 3.2, 1.0, 50); jaring("liontin", pipa([c + A(0, .002, .004), c + A(.002, -.016, .008), c + A(.004, -.034, .008), c + A(.001, -.052, .005)], [.0072, .0068, .0046, .0004], 14, 9), t, "taring_putih", garis=.0010); jaring("liontin_emas", putar_jaring([(0, .006), (.0085, .005), (.0095, 0), (.0085, -.006), (0, -.007)], c + A(0, -.001, .0045), 12), t, "emas", 40, garis=.0009)
    for i in (2, 4, -2, -4): p = L_[i]; jaring("manik", elip_jaring(p + nrm(A(p[0], 0, p[2])) * .002, (.0052,) * 3, None, 6, 9), wl, "permata" if abs(i) == 2 else "emas", garis=.0008)
def kelat_bahu():                                                        # gelang lengan atas khas wayang
    manset("emas", .098, .0405, .017)
    for n, sd in SISI:
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; c = b + d * .098 + o * .042; R = np.stack([np.cross(-d, o), -d, o], 1); W = lambda V, sd=sd: w_lengan(V, sd)
        for x, h, w in ((0, .030, .0095), (-.013, .021, .0075), (.013, .021, .0075)): q = [c + R @ A(x * .7, -.008, .001), c + R @ A(x, h * .45, .0035), c + R @ A(x * 1.25, h, .001)]; jaring("kelat", helai(q, [w * .8, w, .0005], [.0030, .0036, .0006], lambda _p, o=o: o, 8, 7, .8), W, "emas", garis=.0009)
        jaring("permata", elip_jaring(c + o * .0030, (.0062, .0062, .0045), R, 7, 10), W, "permata", garis=.0008)

def bentuk():
    warna(); kulit(); rambut_dasar(); rambut_jabrik(panjang=1.15, naik=1.1); poni("acak"); rambut_samping(y=1.250, tebal=.85); telinga()
    celana("celana", y_bawah=.255, longgar=.007, ujung=-.004); atasan("baju", perempuan=False, lengan=0, leher="v", longgar=.001)
    PROF[:] = [(.88, .117, .101, .008), (.82, .131, .115, .006), (.76, .159, .139, .004), (.70, .177, .158, .002), (.62, .191, .173, .002), (.54, .203, .186, .002), (.30, .236, .218, .002)]; kain_bawah("parang", lambda t: float(hem(t)), .850, PROF, gelombang=.0045)
    ikat_pinggang(dada_(False, .003).atau(kerucut([(.79, .146, .128, .005), (.82, .133, .117, .006), (.88, .119, .103, .008)]), .01))
    jaket("rompi", "dalam", y_bawah=Y_ROMPI, lengan=0, buka=(.050, .078), leher=.068, longgar=.015); sembunyikan(TK.jaket, TK.jaket_buka, ("atasan",), y_min=.94)
    for b in TK.B:                                                        # bahu baju dalam dibuang: di sana sudah ada rompi dan pangkal lengan
        if b["nama"] == "atasan": c = b["V"][b["T"]].mean(1); buang(b, (np.abs(c[:, 0]) > .080) & (c[:, 1] > .98))
    lengan_kulit(.0); kelat_bahu(); pelindung_lengan("kulit_alat", warna_lis="emas"); tangan("cakar", kuku_panjang=True); kalung(); ekor()
    pelindung_kaki("kulit_alat", y=(.105, .300), warna_lis="emas"); telapak(); sandal("sandal", "tali_sandal")

# ---------------------------------------------------------------- gerakan
_pose = GR.pose
def pose_ekor(k):
    """pangkal ekor digoyang pose; ruas berikutnya menyusul lewat pegas sehingga bergelombang"""
    W = _pose(k); e = k.get("ekor")
    if e is not None and "ekor_0" in W: W["ekor_0"] = W["ekor_0"] @ M4(ry(e[0]) @ rx(e[1]), (0, 0, 0))
    return W
def gerak():
    GR.pose = pose_ekor; klip_siap("Diam", "Jalan", "Lari", "Pukul", "Tendang", "Lompat", "Gigit", "Jurus")
    goyang = dict(Diam=(lambda t: (26 * math.sin(TAU * t / 4) , 5 * math.sin(TAU * t / 2))), Jalan=(lambda t: (16 * math.sin(TAU * t), 0)), Lari=(lambda t: (9 * math.sin(TAU * t / .56), -16)))
    for i, (n, l, f, u, e) in enumerate(TK.KLIP):
        if n in goyang: TK.KLIP[i] = (n, l, (lambda t, f=f, g=goyang[n]: {**f(t), "ekor": g(t)}), u, e)
