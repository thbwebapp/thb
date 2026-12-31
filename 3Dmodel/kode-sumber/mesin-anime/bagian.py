# bagian.py - bagian tubuh anime: kepala & wajah, rambut, tangan berjari, kaki, sandal, sepatu
from dasar import *
def bagian(nama, V, T, N, W, warna, uv=None, tex="kain", garis=.0016, rapat=1.0, **x):
    """Daftarkan satu bagian. warna = nama cat (lihat lukis.py: cat_polos / cat_kanvas / cat_fungsi). garis = tebal garis tepi (0 = tanpa). rapat = kerapatan tekstur."""
    TK.B.append(dict(nama=nama, V=V, T=np.asarray(T), N=N, W=W / W.sum(1, keepdims=True), warna=warna, uv=uv, tex=tex, garis=garis, rapat=rapat, **x)); return TK.B[-1]
def jaring(nama, J, W, warna, sudut=180, **x):
    """J = hasil helai/pipa/elip_jaring/putar_jaring/gabung; W = nama tulang, fungsi(V) -> bobot, atau larik"""
    if x.get("uv2") is not None: J = (J[0], J[1], np.asarray(x.pop("uv2"), float)); x["uv2"] = True          # uv2 = koordinat (u, v) per titik untuk cat_fungsi (b["uvp"])
    V, T, N, u = halusi(J, sudut); W = satu(len(V), W) if isinstance(W, str) else W(V) if callable(W) else W
    if x.get("uv2") is True: x["uv2"] = u
    return bagian(nama, V, T, N, W, warna, **x)
def padat(nama, b, h, nt, W, warna, maks=None, **x):
    """b = bentuk SDF -> permukaan halus. h = kisi (m), nt = jumlah segitiga, maks = panjang sisi terbesar (isi .022 untuk bagian yang menekuk)"""
    V, T, N = sdf(b, h, nt, maks); W = satu(len(V), W) if isinstance(W, str) else W(V) if callable(W) else W; return bagian(nama, V, T, N, W, warna, **x)
def ambil(b, m, **x):
    """bagian baru berisi segitiga terpilih (m = bool per segitiga)"""
    T = b["T"][m]; u, r = np.unique(T, return_inverse=True); q = {**b, **x}; q.update(V=b["V"][u], N=b["N"][u], W=b["W"][u], T=r.reshape(-1, 3), uv=None if b["uv"] is None or x.get("tex") == "kain" else b["uv"][u]); q.pop("dalam", None)
    if b.get("uv2") is not None: q["uv2"] = b["uv2"][u]
    return q
def buang(b, m): q = ambil(b, ~m); b.update({k: q[k] for k in ("V", "T", "N", "W", "uv", "uv2") if k in q})
def kerucut(prof, zc=None, k=0):
    """badan lonjong: prof = [(y, a, b[, zc])...]"""
    Y = [p[0] for p in prof]; a_, b_ = [p[1] for p in prof], [p[2] for p in prof]; z_ = [p[3] if len(p) > 3 else 0 for p in prof]; m = max(a_ + b_) + .02
    def f(P):
        y = P[..., 1]; s = y.shape; y = np.clip(y, min(Y), max(Y)).ravel(); a, b, z = (interp(y, Y, q).reshape(s) for q in (a_, b_, z_)); x, w = P[..., 0], P[..., 2] - z; q = np.hypot(x / a, w / b); g = np.hypot(x / a ** 2, w / b ** 2); d = np.where(q < 1e-6, -np.minimum(a, b), q * (q - 1) / np.maximum(g, 1e-9)); return np.maximum(d, np.maximum(P[..., 1] - max(Y), min(Y) - P[..., 1]))
    return Bentuk(f, (-m, min(Y), -m), (m, max(Y), m))
def medan(f, lo, hi): return Bentuk(f, lo, hi)


# ================================================================= badan baku (dipakai baju dan kulit)
TORSO = [(.78, .128, .108, .004), (.86, .114, .098, .008), (.905, .112, .098, .010), (.97, .114, .100, .012), (1.03, .121, .106, .013), (1.08, .122, .098, .008), (1.115, .108, .082, .002), (1.145, .072, .064, -.004), (1.175, .055, .056, -.008), (1.215, .056, .058, -.010)]
torso = kerucut(TORSO)
def bahu_(r, x=.112, y=1.104): return kapsul((-x, y, -.002), (x, y, -.002), r)
def dada_(perempuan=True, longgar=0.0, bahu=.050, datar=False):
    """bentuk badan atas untuk baju; perempuan=False: dada rata dan bahu lebih bidang"""
    x, y, r = (.102, 1.090, bahu - .005) if perempuan else (.110, 1.086, bahu - .002)                     # bahu landai; datar = bahu kimono
    d = torso.atau(bahu_(bahu), .045) if datar else torso.atau(kapsul((0, 1.108, -.004), (-x, y, -.002), r), .04).atau(kapsul((0, 1.108, -.004), (x, y, -.002), r), .04)
    if perempuan:
        for sd in (-1, 1): d = d.atau(elips((sd * .044, 1.030, .068), (.052, .046, .044)), .05)
    else: d = d.atau(elips((0, 1.045, .040), (.105, .060, .068)), .05)
    return d.tebal(longgar) if longgar else d

# ================================================================= kepala
C0 = A(0, 1.365, -.012)
tengkorak = elips(C0, (.101, .110, .114)).atau(elips((0, 1.283, .016), (.077, .080, .080)), .05).atau(elips((0, 1.216, .052), (.030, .022, .032)), .045).atau(elips((0, 1.345, .062), (.070, .050, .036)), .04)
muka_ = tengkorak.atau(elips((0, 1.2845, .1005), (.0065, .0085, .0110)), .016)
for sd in (-1, 1): muka_ = muka_.atau(elips((sd * .098, 1.312, -.026), (.010, .026, .018), (0, sd * 18, sd * -8)), .008).kurang(elips((sd * .110, 1.313, -.019), (.008, .016, .010)))
leher = kapsul((0, 1.12, -.004), (0, 1.25, -.006), .040, .037).atau(elips((0, 1.105, .012), (.070, .045, .060)), .03)
def permukaan_z(b, x, y, z0=.2):
    """z permukaan depan bentuk b pada titik (x, y)"""
    P = np.array([[x, y, z0]])
    for _ in range(60): P[0, 2] -= max(-.01, min(.02, float(b(P)[0]))) * .8
    return P[0, 2]
def kulit(topeng=False, seg=6000):
    """Kepala + leher. topeng=True: wajah bawah dicekungkan gelap (untuk topeng yang rahangnya membuka)."""
    TK.topeng = topeng
    if topeng: f = lambda P: np.maximum(np.maximum(.030 - P[..., 2], P[..., 1] - 1.268), 1.150 - P[..., 1]); ro = medan(f, (-.12, 1.15, .03), (.12, 1.268, .2)).dan(tengkorak.tebal(.02)); k = muka_.kurang(ro).atau(elips((0, 1.262, .022), (.066, .054, .060)).dan(tengkorak.tebal(-.006)), 0).atau(leher, .02)
    else: from muka import bentuk_kepala; k = bentuk_kepala().atau(leher, .010)
    TK.kulit = k; V, T, N = sdf(k, .0030 if topeng else .0021, seg if topeng else int(seg * 1.7)); b = dict(nama="kulit", V=V, T=T, N=N, W=w_leher(V), warna="kulit", uv=None, tex="wajah", garis=.0015, rapat=1.0, skala_garis=lambda V: 1 - .50 * np.exp(-(V[:, 0] / .012) ** 2) * sst(V[:, 1], 1.262, 1.272) * sst(-V[:, 1], -1.318, -1.300) * (V[:, 2] > .05)); c = V[T].mean(1)
    if topeng: m = (tengkorak(c) < -.004) & (c[:, 1] < 1.2755) & (c[:, 2] > -.01); TK.B.append(ambil(b, m, nama="rongga", warna="rongga", tex="kain", garis=0)); b = ambil(b, ~m); c = b["V"][b["T"]].mean(1)
    bl_ = c[:, 2] < -.004
    if not topeng: from muka import normal_wajah, bawah_rahang; bl_ = bawah_rahang(c); b["N"] = normal_wajah(b["V"], b["N"])
    for q, s in ((ambil(b, ~bl_), 0), (ambil(b, bl_, nama="kulit_blk"), 1)): V = q["V"]; q["uv"] = np.stack([(V[:, 0] + .13) / .26 if not s else np.full(len(V), .02), (1.435 - np.clip(V[:, 1], 1.157, 1.433)) / .28], 1); TK.B.append(q)      # tekstur wajah diproyeksikan dari depan

# ================================================================= rambut: helai-helai pipih bertumpuk
rng = np.random.default_rng(7); CR = A(0, 1.366, -.010); RR = A(.1145, .1235, .1235)                              # rambut menempel dekat tengkorak supaya kepala tidak seperti helm
def bl(az, el, off=0.0):                                               # titik di atas kepala; az 0 = depan, + = kiri tokoh (+X)
    a, e = math.radians(az), math.radians(el); return CR + (RR + off) * A(math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e))
def luar(p): q = (p - (CR + A(0, min(0, p[1] - CR[1]), 0))) / RR ** 2; return q / np.linalg.norm(q)
def rambut(nama, titik, w, d, n=12, m=7, garis=.0014, bobot_=None, acuan=luar, lipat=.4, **x):
    """Satu helai besar. titik = jalur (pakai bl(az, el, off) untuk titik di kepala, lalu titik bebas (x, y, z)); w = daftar setengah lebar; d = daftar tebal; ujung lancip = nilai kecil di akhir."""
    V, T, uv = helai(titik, w, d, acuan, n, m, lipat); V, T, N, _ = normal_halus(V, T); bagian(nama, V, T, N, (bobot_ or w_rambut)(V), "rambut", uv=uv, tex="rambut", garis=garis, **x)
kep = lambda V: satu(len(V), "kepala")
def w_rambut_panjang(V): tulang_rambut_panjang(); W = w_rambut(V); k = sst(V[:, 0], -.05, .05); return campur(W, bobot(len(V), rambut_ujung_kiri=k, rambut_ujung_kanan=1 - k), sst(-V[:, 1], -1.19, -1.03) * .92)
def rambut_dasar(garis_rambut=(24, 16, -8, -30, -46, -50)):
    """kulit kepala berambut; garis_rambut = elevasi tepi pada azimut 0, 35, 60, 85, 110, 180"""
    nu, nv = 13, 28; V = []
    for i in range(nu):
        for j in range(nv): az = 360 * j / nv; a_ = abs((az + 180) % 360 - 180); eb = np.interp(a_, [0, 35, 60, 85, 110, 180], garis_rambut); el = 90 + (eb - 90) * i / (nu - 1); V.append(bl(az, el, -.006 + .0165 * float(sst(el, 62, 84))))
    V = np.array(V); T = pal(V - CR, kisi(nu, nv, True)); T = T[[len(set(map(tuple, np.round(V[t], 7)))) == 3 for t in T]]; V, T, N, _ = normal_halus(V, T); bagian("rambut_dasar", V, T, N, kep(V), "rambut", uv=np.zeros((len(V), 2)), tex="rambut", garis=0)
def rambut_atas(n=17, dari=58, sampai=302, ujung=-14):
    """lapisan atas dari ubun-ubun menyelimuti samping dan belakang"""
    for i, az in enumerate(np.linspace(dari, sampai, n)):
        j = rng.uniform(-1, 1, 2); rambut("rambut_ats", [bl(az * .9 + 18, 87, .0110), bl(az + 6, 76, .0115), bl(az + 3 * j[0], 60, .0100), bl(az, 37, .0085), bl(az, 12, .0055), bl(az, ujung, -.004)], [.004, .012, .022, .027, .027, .020], [.002, .006, .008, .010, .009, .0015], 19, bobot_=kep)
def rambut_belakang(y=1.196, n=17, dari=84, sampai=276, lentik=1.0, acak=.012):
    """lapisan bawah belakang. y = tinggi ujung: 1.24 pendek, 1.196 sebahu, 0.95 punggung, 0.75 pinggang (otomatis memakai tulang rambut panjang)"""
    pj = y < 1.12
    for i, az in enumerate(np.linspace(dari, sampai, n)):
        j = rng.uniform(-1, 1, 4); a = math.radians(az); b = math.radians(az + 7 * j[0]); r = lambda y, k, a=a: A(math.sin(a) * .1165 * k, y, -.010 + math.cos(a) * .124 * k); ye = y + acak * j[1] + acak * abs(math.sin(a))
        if not pj: rambut("rambut_blk", [bl(az, 28, -.002), bl(az, 4, .002), r(min(1.305, ye + .06), 1.03), r(max(min(1.250, ye + .045), ye + .02), 1.00 + .03 * j[2], b), r(ye + .012, .93 + .05 * j[2], b), r(ye - .006, .97 + .10 * lentik * j[3], b)], [.016, .026, .028, .026, .017, .0008], [.006, .011, .013, .012, .008, .0008], 13)
        else:                                                             # rambut panjang: turun di belakang bahu
            sx = math.sin(b); pt = [bl(az, 28, -.002), bl(az, 4, .002), r(1.290, 1.02), A(sx * .112, 1.215, -.052 - .062 * abs(math.cos(b)))]
            for t in (.33, .66, .93, 1.0): yy = 1.215 + (ye - 1.215) * t; pt.append(A(sx * (.112 + .030 * t) + (.006 * j[2] if t > .9 else 0), yy, -.128 - .026 * t - .016 * abs(math.cos(b)) + (.012 * lentik * j[3] if t == 1 else 0)))
            rambut("rambut_blk", pt, [.016, .026, .028, .028, .028, .026, .015, .0008], [.006, .011, .013, .013, .013, .011, .007, .0008], 20, bobot_=w_rambut_panjang)
PONI = dict(                                                             # (azimut akar, azimut tengah, x ujung, y ujung, setengah lebar); + = kiri tokoh
    samping=[(-46, -52, -.0769, 1.3403, .0135), (-33, -30, -.0466, 1.3385, .0170), (-19, -20, -.0158, 1.3349, .0165), (-7, -3, -.0059, 1.3213, .0150), (7, 6, .0095, 1.3222, .0150), (19, 15, .0240, 1.3385, .0165), (32, 40, .0760, 1.3295, .0140), (46, 50, .0846, 1.2987, .0150)],
    rata=[(-50, -54, -.0850, 1.3180, .0140), (-36, -36, -.0650, 1.3330, .0165), (-22, -22, -.0410, 1.3370, .0165), (-7, -7, -.0140, 1.3385, .0165), (7, 7, .0140, 1.3385, .0165), (22, 22, .0410, 1.3370, .0165), (36, 36, .0650, 1.3330, .0165), (50, 54, .0850, 1.3180, .0140)],
    belah=[(-40, -56, -.0900, 1.3000, .0150), (-28, -46, -.0800, 1.3200, .0165), (-15, -34, -.0640, 1.3380, .0160), (15, 34, .0640, 1.3380, .0160), (28, 46, .0800, 1.3200, .0165), (40, 56, .0900, 1.3000, .0150)],
    acak=[(-50, -58, -.0940, 1.3270, .0135), (-34, -42, -.0720, 1.3420, .0165), (-20, -27, -.0430, 1.3520, .0170), (-6, -12, -.0170, 1.3330, .0170), (8, 6, .0120, 1.3500, .0165), (22, 26, .0410, 1.3440, .0170), (36, 44, .0720, 1.3400, .0165), (50, 58, .0940, 1.3250, .0135)])
def poni(gaya="samping", isian=True):
    """gaya = nama di PONI atau daftar sendiri. Ujung di y 1.32-1.345 (alis di 1.345, mata di 1.315)."""
    for k, (a0, a1, x, y, w) in enumerate(PONI[gaya] if isinstance(gaya, str) else gaya):
        z = -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .002; up = .0005 + .0030 * (k % 2)
        rambut("poni", [bl(a0 * .5, 86, .0095), bl(a0 * .75, 74, up + .0055), bl(a0 * .9, 60, up + .0055), bl(a0, 40, up + .007), bl((a0 + a1) / 2, 18, up + .006), (x * 1.02, y + .020, z + .004), (x, y, z - .001)], [.004, w * .6, w * .95, w * 1.18, w * 1.15, w * .72, .0006], [.002, .006, .008, .010, .009, .006, .0006], 20, bobot_=kep)
    if isian and gaya == "samping":
        for a0, x, y in ((-60, -.0611, 1.3326), (12, -.0294, 1.3281), (24, .0321, 1.3322)): z = .106 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) + .004; rambut("poni", [bl(a0 * .8, 66, .010), bl(a0, 40, .015), (x * 1.05, y + .035, z + .008), (x, y, z)], [.003, .008, .007, .0005], [.003, .006, .005, .0005], 11, bobot_=kep)
def rambut_samping(y=1.178, tebal=1.0):
    """dua helai di tiap sisi wajah, di depan telinga"""
    for n, sd in SISI:
        for (az, x1, z1, x2, z2, dy, w) in ((60, .104, .062, .086, .072, 0, .0165 * tebal), (73, .111, .040, .101, .050, .022, .0150 * tebal)):
            ye = y + dy; f = (1.318 - ye) / .140; rambut("rambut_smp", [bl(sd * az * .7, 72, .006), bl(sd * az * .95, 46, .014), bl(sd * az, 16, .013), (sd * x1, 1.318, z1), (sd * (x1 - .002), 1.318 - .053 * f, z1 + .006), (sd * x2, 1.318 - .103 * f, z2), (sd * (x2 + (.004 if az == 60 else -.012)), ye, z2 - .004)], [.005, .018, .022, w * 1.12, w * 1.05, w * .75, .0006], [.003, .009, .011, .010, .009, .007, .0006], 25)
def rambut_ikal(y=1.236):
    """helai luar bergelombang di samping, ujung melentik ke luar"""
    for n, sd in SISI:
        for (z0, dx, dy, w) in ((-.018, .018, 0, .0120), (-.052, .010, -.014, .0135)): rambut("rambut_smp", [bl(sd * 96, 26, .006), (sd * .121, 1.356, z0), (sd * (.119 + dx * .3), 1.318, z0 - .004), (sd * (.128 + dx), 1.280, z0 - .006), (sd * (.122 + dx * .7), 1.250, z0 - .004), (sd * (.140 + dx), y + dy, z0 - .010)], [.010, .015, .013, w, w * .8, .0006], [.004, .008, .009, .009, .007, .0006], 16)
def rambut_kepang(ekor=True):
    """kepang dari pelipis melingkar ke belakang"""
    for n, sd in SISI:
        J = []; K = 13
        for i in range(K):
            t = i / (K - 1); az = sd * (74 + 88 * t); el = 11 - 15 * t; p = bl(az, el, .0165); q = bl(sd * (74 + 88 * t + 5), el - 1, .0165); tg = q - p; tg /= np.linalg.norm(tg); o = luar(p); sm = np.cross(o, tg); k = 1 if i % 2 else -1; ar = tg * .82 + sm * k * .57 * sd; ar /= np.linalg.norm(ar); s2 = np.cross(ar, o); R = np.stack([s2 / np.linalg.norm(s2), ar, np.cross(s2 / np.linalg.norm(s2), ar)], 1); f = 1 - .25 * t
            J.append(elip_jaring(p + sm * k * .0066 * sd, (.0108 * f, .0205 * f, .0105 * f), R, 7, 8))
        V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("kepang", V, T, N, kep(V), "rambut", uv=u, tex="rambut", garis=.0013)
        if ekor: p = bl(sd * 166, -8, .010); rambut("rambut_blk", [bl(sd * 150, -4, .006), p, p + A(sd * -.006, -.040, -.004), p + A(sd * .010, -.078, -.002), p + A(sd * .006, -.108, .004), p + A(sd * .026, -.130, -.002)], [.008, .013, .014, .012, .009, .0006], [.006, .010, .010, .009, .006, .0006], 15)
def rambut_jabrik(panjang=1.0, naik=1.0, belakang=1.252):
    """rambut pendek runcing: helai besar mengikuti kepala lalu ujungnya mencuat. panjang = panjang ujung, naik = seberapa ke atas (0 = rebah). Pakai menggantikan rambut_atas + rambut_belakang."""
    for i, az in enumerate(np.linspace(66, 294, 13)): j = rng.uniform(-1, 1, 3); a = math.radians(az + 5 * j[0]); y = belakang + .012 * j[1]; c = lambda k, y: A(math.sin(a) * .1165 * k, y, -.010 + math.cos(a) * .124 * k); rambut("rambut_blk", [bl(az, 40, .002), bl(az, 14, .006), bl(az + 3 * j[0], -12, .006), c(1.00, y + .020), c(1.10, y - .010)], [.014, .025, .026, .016, .0007], [.006, .011, .012, .009, .0007], 12)
    for el0, el1, n, dl, ku in ((66, 6, 11, .062, .0), (78, 30, 9, .076, .35), (84, 54, 7, .080, 1.0)):      # tiga lapis: samping, tengah, puncak
        for i in range(n):
            j = rng.uniform(-1, 1, 4); az = 62 + 236 * (i + .5) / n + 7 * j[0] if el0 < 86 else 360 * (i + .5) / n; L_ = dl * panjang * (1 + .22 * j[1]); p, q = bl(az, el1 + 14, .016), bl(az + 3 * j[2], el1, .018); o = luar(q); t = nrm(q - p); w = 1.0 if el0 < 86 else .86; e = nrm(t + o * (.34 + .16 * ku) + A(.10 * j[3], naik * ku * .55, -.10 * ku))
            rambut("rambut_ats", [bl(az, min(89, el0 + 10), .008), bl(az, el0, .013), bl(az, (el0 + el1 + 14) / 2, .017), p, q, q + nrm(t + o * .10) * L_ * .45, q + nrm(t + o * .10) * L_ * .45 + e * L_ * .55], [.004, .014 * w, .026 * w, .031 * w, .030 * w, .021 * w, .0006], [.003, .008, .012, .014, .014, .011, .0006], 16, bobot_=kep)
def rambut_kuncir(az=180, el=34, panjang=.34, n=9, tebal=1.0, nama="kuncir", warna_ikat="ikat_rambut"):
    """ekor kuda / kuncir dua (panggil dua kali dengan az=+-118). Dua tulang berpegas."""
    a = bl(az, el, .012); o = luar(a); q = a + o * .035; tulang(f"{nama}_1", "kepala", a + o * .010, o * .05 + A(0, -.13, 0), 70, 6.0, .8, 44); tulang(f"{nama}_2", f"{nama}_1", q + o * .020 + A(0, -panjang * .42, 0), (0, -panjang * .45, 0), 46, 5.0, .8, 26)
    def w(V): u = sst(-(V[:, 1] - a[1]), .01, .07); return campur(campur(kep(V), satu(len(V), f"{nama}_1"), sst((V - a) @ o, .002, .020)), satu(len(V), f"{nama}_2"), sst(-(V[:, 1] - a[1]), panjang * .32, panjang * .62))
    s = nrm(np.cross((0, 1, 0), o))
    for i in range(n): t = TAU * i / n; j = rng.uniform(-1, 1, 3); c = s * math.cos(t) + np.cross(o, s) * math.sin(t); e = s * math.cos(t) + o * math.sin(t); rambut("kuncir", [a + c * .012, a + o * .014 + c * .010 * tebal, q + c * .020 * tebal + A(0, -.004, 0), q + o * .022 + e * .030 * tebal + A(0, -panjang * .28, 0), q + o * .016 + e * .032 * tebal + A(0, -panjang * .62, 0), q + o * .006 + e * .016 * tebal + A(0, -panjang * (.95 + .05 * j[0]), 0)], [.009, .010, .018 * tebal, .022 * tebal, .019 * tebal, .0007], [.005, .006, .012 * tebal, .014 * tebal, .011 * tebal, .0007], 15, bobot_=w, acuan=lambda p, e=e: nrm(e + o * .3))
    P = [a + o * .013 + (s * math.cos(t) + np.cross(o, s) * math.sin(t)) * .0135 * tebal for t in np.linspace(0, TAU, 14, endpoint=False)]; jaring("ikat_rambut", pipa(P, .0052, m=7, acuan=lambda p: o, tutup=True), f"{nama}_1", warna_ikat, garis=.0010)
def bingkai(o, atas=(0, 1, 0)):
    """matriks yang menempelkan hiasan pada permukaan berarah luar o"""
    s = np.cross(atas, o); s /= np.linalg.norm(s); return np.stack([s, np.cross(o, s), o], 1)

# ================================================================= tangan berjari
def tangan(warna_kuku=None, kuku_panjang=False, warna="kulit_tubuh"):
    """tangan lima jari: tiap kelompok jari tiga ruas, ibu jari dua ruas, jadi bisa benar-benar melingkari gagang"""
    for n, sd in SISI:
        b1, b2, b3 = SENDI[n]; d, pn, z = ARAH[n], JARI[n]["pn"], A(0, 0, 1); R = np.stack([pn, d, np.cross(pn, d)], 1); Q = lambda a, b, c: b3 + d * a * TG + z * b * TG + pn * c * TG      # a sepanjang tangan, b ke arah ibu jari, c ke telapak
        TP = elips(Q(.27, .01, .015), (.0128, .0385, .0290), R); f = kapsul(b3 - d * .10, b3 + d * .004, .0250, .0180).atau(TP, .018).atau(elips(Q(.17, .125, .05), (.0112, .0270, .0125), R), .012).atau(elips(Q(.17, -.12, .035), (.0100, .0260, .0110), R), .010)          # telapak, pangkal ibu jari, sisi kelingking
        KUKU = []; FJ = []
        for i, (a0, b, pj, r) in enumerate(((.440, .165, .455, .0070), (.450, .055, .505, .0073), (.430, -.055, .465, .0070), (.390, -.160, .370, .0062))):
            p0, p1, p2, p3 = Q(a0, b, .008), Q(a0 + pj * .47, b * 1.06, .024), Q(a0 + pj * .77, b * 1.08, .045), Q(a0 + pj, b * 1.08, .070); g = kapsul(p0, p1, r, r * .95).atau(kapsul(p1, p2, r * .95, r * .88), .0025).atau(kapsul(p2, p3, r * .88, r * .68), .0025); f = f.atau(g, .0036); FJ.append((g, "telunjuk" if i < 2 else "manis")); KUKU.append((p3, (p3 - p2) / np.linalg.norm(p3 - p2), r * .72, f"{'telunjuk' if i < 2 else 'manis'}3_{n}"))
        q0, q1, q2 = Q(*IBU_[0]), Q(*IBU_[1]), Q(.565, .390, .145); g = kapsul(q0, q1, .0100, .0080).atau(kapsul(q1, q2, .0080, .0060), .003); f = f.atau(g, .010); KUKU.append((q2, (q2 - q1) / np.linalg.norm(q2 - q1), .0054, f"ibu_jari2_{n}")); ibu = g
        V, T, N = sdf(f, .0025, 5200); s = (V - b3) @ d / TG; W = campur(satu(len(V), f"lengan_bawah_{n}"), satu(len(V), f"tangan_{n}"), sst(s, -.10, .12)); dF = np.stack([g(V) for g, _ in FJ], 1); im = dF.argmin(1); jr = np.array(["telunjuk", "telunjuk", "manis", "manis"])[im]
        for g in ("telunjuk", "manis"):
            q = jr == g; w = W
            for k, (lo, hi) in enumerate(((-.075, .070), (-.045, .045), (-.036, .036))): a = BUKU[g][k][0]; w = campur(w, satu(len(V), f"{g}{k + 1}_{n}"), sst(s, a + lo, a + hi))
            W[q] = w[q]
        e = (q2 - q0) / np.linalg.norm(q2 - q0); ti = sst(-(ibu(V) - np.minimum(dF.min(1), TP(V))), .0, .006) * sst((V - q0) @ e, .000, .018); e2 = (q2 - q1) / np.linalg.norm(q2 - q1); wi = campur(satu(len(V), f"ibu_jari_{n}"), satu(len(V), f"ibu_jari2_{n}"), sst((V - q1) @ e2, -.007, .007)); W = campur(W, wi, ti); bagian("tangan", V, T, N, rapikan(W, T, 2), warna, garis=.0010, rapat=.9)
        if not warna_kuku: continue
        pk = 1.0 if kuku_panjang else .55
        J = []; WK = []
        for p, a_, r, t in KUKU: e = helai([p - a_ * .0072 - pn * .0024, p + a_ * .001 - pn * .0026, p + a_ * .0088 * pk - pn * .0008], [r * .85, r, r * .55, .0004], [.0014, .0017, .0014, .0004], np.tile(-pn, (6, 1)), 6, 5, .8); J.append(e); WK.append(satu(len(e[0]), t))
        V, T, u = gabung(*J); W = np.concatenate(WK); V, T, N, as_ = normal_halus(V, T); bagian("kuku", V, T, N, W, warna_kuku, garis=.0006, rapat=.8)

# ================================================================= kaki
def w_kaki(V, sd): n = "kanan" if sd < 0 else "kiri"; y = V[:, 1]; N = len(V); W = campur(satu(N, f"betis_{n}"), satu(N, f"paha_{n}"), sst(y, YL - .034, YL + .034)); W = campur(satu(N, f"kaki_{n}"), W, sst(y, YA - .002, YA + .030)); return campur(W, satu(N, "pinggul"), sst(y, .67, .75) * .8)
def kaki(warna="ketat", y_bawah=.20, warna_pinggul=None):
    """kaki telanjang / kaus kaki panjang / celana ketat di bawah rok, sampai y_bawah. Pangkal paha dirampingkan dan diberi celana pendek sebahan (warna_pinggul), supaya tidak menembus rok saat paha diangkat."""
    for n, sd in SISI:
        X = titik_kaki(sd); k = kapsul(X(-.012, .700, 0), X(-.004, .600, .002), .040, .056).atau(kapsul(X(-.004, .600, .002), X(0, .50, .004), .056, .056), .02).atau(bentuk_kaki(sd).kurang(medan(lambda P: .52 - P[..., 1], (-1, .52, -1), (1, 1, 1))), .03); padat("kaki", k.kurang(medan(lambda P: P[..., 1] - y_bawah, (-1, -1, -1), (1, y_bawah, 1))), .0050, 1500, lambda V, sd=sd: w_kaki(V, sd), warna, maks=.024, rapat=.7)
    padat("pinggul", kerucut([(.785, .092, .078, .004), (.74, .108, .094, .002), (.68, .112, .092, 0), (.645, .080, .070, 0)]), .0060, 700, "pinggul", warna_pinggul or warna, garis=0, rapat=.5)
def titik_kaki(sd): x = sd * LP; return lambda dx, y, z: A(x + sd * dx, y, z)          # dx + = ke luar
def bentuk_kaki(sd):
    X = titik_kaki(sd)
    return kapsul(X(-.004, .72, 0), X(0, .53, .004), .066, .058).atau(kapsul(X(0, .53, .004), X(0, .40, .006), .058, .0445), .03).atau(elips(X(0, .388, .016), (.038, .036, .034)), .02).atau(kapsul(X(0, .39, .002), X(.002, .29, -.010), .0425, .0440), .02).atau(kapsul(X(.002, .29, -.010), X(0, .10, -.004), .0430, .025), .03)
def telapak(warna="kulit_tubuh"):
    """kaki telanjang dengan jari (berdiri di atas sol setinggi 2,9 cm)"""
    global TELAPAK; TELAPAK = {}
    for n, sd in SISI:
        x = sd * LP; X = titik_kaki(sd)
        y0 = .0290; f = kapsul(X(0, .150, -.004), X(0, .085, -.008), .0265, .0255).atau(elips(X(0, y0 + .024, -.030), (.0255, .026, .030)), .02).atau(elips(X(0, y0 + .026, .018), (.0275, .026, .048), (14, 0, 0)), .025).atau(elips(X(.001, y0 + .0135, .058), (.0355, .0150, .030)), .02)
        for i, (dx, zz, r) in enumerate(((-.0225, .098, .0118), (-.0035, .098, .0088), (.0100, .093, .0082), (.0215, .086, .0076), (.0315, .076, .0070))): f = f.atau(kapsul(X(dx * .92, y0 + r + .002, zz - .026), X(dx, y0 + r, zz), r * .95, r), .006 if i else .008)
        f = f.dan(medan(lambda P: y0 - P[..., 1], (-1, y0, -1), (1, 1, 1))); V, T, N = sdf(f, .0030, 2200); TELAPAK[n] = f; bagian("telapak", V, T, N, w_kaki(V, sd), warna, garis=.0011, rapat=.7)
def sandal(warna_sol="sandal", warna_tali="tali_sandal"):
    """sandal jepit bersol tebal; panggil telapak() lebih dulu"""
    y0 = .0290
    for n, sd in SISI:
        x = sd * LP; X = titik_kaki(sd)
        sol = poli2(halus2([(-.030, -.066), (.030, -.066), (.038, -.030), (.040, .030), (.0475, .070), (.036, .108), (.004, .121), (-.030, .114), (-.0440, .080), (-.0400, .030), (-.036, -.030)], 3))
        def sl(P, x=x, sd=sd): u, y, z = (P[..., 0] - x) * sd, P[..., 1], P[..., 2]; q = sol(u, z) + .004; v = np.abs(y - .0150) - .0140 + .004; d = np.minimum(np.maximum(q, v), 0) + np.hypot(np.maximum(q, 0), np.maximum(v, 0)) - .004; t = kotak((0, 0, .016), (.2, .0105, .020), .006)(np.stack([u, y, z], -1)); return mx(d, -t)
        V, T, N = sdf(medan(sl, X(0, 0, 0) - A(.055, 0, .075), X(0, 0, 0) + A(.055, .03, .130)), .0030, 1300); bagian("sandal", V, T, N, satu(len(V), f"kaki_{n}"), warna_sol, garis=.0014, rapat=.7)
        J = []; dep = X(-.013, y0 + .021, .080); kaki_sdf = TELAPAK[n]
        def atasan(p, g=.0035):
            q = A(*p); 
            for _ in range(40): e = float(kaki_sdf(q[None])[0]) - g; q = q + A(0, 1, 0) * max(-.004, min(.004, -e * .8)) if abs(p[0] - x) < .030 else q + A(np.sign(p[0] - x), 0, 0) * max(-.004, min(.004, -e * .8))
            return q
        for ex, wz in ((-.036, .0), (.040, -.004)): q = [X(-.0130, y0 - .002, .083), X(-.0130, y0 + .026, .076), atasan(X(-.013 + (ex + .013) * .35, y0 + .045, .058)), atasan(X(-.013 + (ex + .013) * .72, y0 + .040, .034), .004), X(ex, y0 + .014, .010 + wz), X(ex * 1.0, y0 - .004, -.004 + wz)]; J.append(pipa(q, [.0040, .0050, .0070, .0072, .0066, .0050], 16, 8, pipih=.62, acuan=lambda p: A((p[0] - x) * 1.2, .035, .0)))
        V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_sandal", V, T, N, satu(len(V), f"kaki_{n}"), warna_tali, garis=.0010, rapat=.7)
def sepatu(tinggi=.10, warna="sepatu", warna_sol="sol", warna_lis=None, longgar=.004):
    """sepatu / bot: tinggi = tinggi leher sepatu (0.10 sepatu pendek, 0.20 bot sedang, 0.33 bot lutut)"""
    for n, sd in SISI:
        x = sd * LP; X = titik_kaki(sd); y0 = .024; g = longgar
        f = kapsul(X(0, .14, -.004), X(0, .080, -.010), .0290 + g, .0300 + g).atau(elips(X(0, y0 + .028, -.030), (.0300 + g, .032, .036)), .02).atau(elips(X(0, y0 + .026, .025), (.0330 + g, .030, .062), (12, 0, 0)), .03).atau(elips(X(.001, y0 + .018, .070), (.0390 + g, .0230, .040)), .025)
        if tinggi > .12: f = f.atau(kapsul(X(0, .12, -.004), X(.002, tinggi + .03, -.009 if tinggi > .2 else -.006), .0300 + g, float(np.interp(tinggi, [.12, .20, .30], [.0330, .0430, .0500])) + g), .025)
        pt = medan(lambda P: mx(P[..., 1] - tinggi, y0 - .002 - P[..., 1]), (-1, y0 - .01, -1), (1, tinggi, 1)); padat("sepatu", f.dan(pt), .0036, 2600, lambda V, sd=sd: w_kaki(V, sd), warna, rapat=.8)
        if warna_lis and tinggi > .12: a = np.linspace(0, TAU, 22, endpoint=False); P = []; ct = X(.002, tinggi - .008, -.007)
        if warna_lis and tinggi > .12:
            for t in a:
                d = A(math.sin(t), 0, math.cos(t)); lo, hi = .01, .10
                for _ in range(22): md = (lo + hi) / 2; lo, hi = (md, hi) if f((ct + d * md)[None])[0] < 0 else (lo, md)
                P.append(ct + d * (lo + .0015))
            jaring("lis_sepatu", pipa(P, .0062, m=7, acuan=lambda p, ct=ct: nrm(p - ct), tutup=True), lambda V, sd=sd: w_kaki(V, sd), warna_lis, garis=.0012)
        so = poli2(halus2([(-.033, -.070), (.033, -.070), (.041, -.030), (.041, .030), (.0480, .070), (.038, .108), (.004, .122), (-.032, .114), (-.0460, .080), (-.0410, .030), (-.039, -.030)], 3)); sl = lambda P, x=x, sd=sd: (lambda q, v: np.minimum(np.maximum(q, v), 0) + np.hypot(np.maximum(q, 0), np.maximum(v, 0)) - .005)(so((P[..., 0] - x) * sd, P[..., 2]) + .003, np.abs(P[..., 1] - .0135) - .0135 + .005)
        padat("sol", medan(sl, X(0, 0, 0) - A(.058, 0, .080), X(0, 0, 0) + A(.058, .030, .132)), .0034, 1100, f"kaki_{n}", warna_sol, rapat=.6)
def lengan_kulit(dari=.06, sisi=("kanan", "kiri"), warna="kulit_tubuh"):
    """lengan telanjang di antara ujung lengan baju dan tangan (untuk baju lengan pendek / tanpa lengan)"""
    for n, sd in SISI:
        if n in sisi: b1, d = SENDI[n][0], ARAH[n]; padat("lengan", kapsul(b1 + d * dari, b1 + d * LA, .0370, .0305).atau(kapsul(b1 + d * LA, b1 + d * (LA + LB - .090), .0305, .0250), .02).atau(elips(b1 + d * (LA + .055), (.0325, .055, .0320), arah(d)), .02), .0040, 1500, lambda V, sd=sd: w_lengan(V, sd), warna, maks=.022, garis=.0011)

def papan(nama, f, nu, nv, tebal, W, warna, sudut=40, garis=.0013, **x):
    """lempeng melengkung (zirah, pelindung, kain kaku) dari pemetaan f(u, v) -> (titik, normal luar); u -1..1 melintang, v 0..1 atas ke bawah. uv2 = (u, v) dipakai cat_fungsi lewat b["uvp"]."""
    if RINGAN: nu, nv = max(4, round(nu * .7)), max(3, round(nv * .7))
    U = [(u, v) for v in np.linspace(0, 1, nv) for u in np.linspace(-1, 1, nu)]; Q = [f(u, v) for u, v in U]; P = np.array([q[0] for q in Q], float); M = np.array([nrm(np.asarray(q[1], float)) for q in Q]); V = np.concatenate([P + M * tebal / 2, P - M * tebal / 2]); T = kisi(nv, nu); n0 = nu * nv
    if np.einsum("ij,ij->i", np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), M[T[:, 0]]).sum() < 0: T = T[:, ::-1]
    E1 = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); q = np.sort(E1, 1); _, iv, ct = np.unique(q, axis=0, return_inverse=True, return_counts=True); e = E1[ct[iv.ravel()] == 1]; T = np.concatenate([T, T[:, ::-1] + n0, np.stack([e[:, 1], e[:, 0], e[:, 0] + n0], 1), np.stack([e[:, 1], e[:, 0] + n0, e[:, 1] + n0], 1)])
    ar = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1); T = T[ar > 1e-10]; uv = np.array(U + U, float); V2, T2, N, as_ = normal_halus(V, T, sudut); W = satu(len(V2), W) if isinstance(W, str) else W(V2) if callable(W) else W; return bagian(nama, V2, T2, N, W, warna, uv2=uv[as_], garis=garis, **x)

def lembar(nama, G, tebal, W, warna, sudut=70, garis=.0015, **x):
    """selembar kain tertutup (jubah, selendang, tudung) dari kisi titik G[baris, kolom, 3]; baris = atas ke bawah. b["uvp"] = (kolom 0-1, baris 0-1) + 2 pada baris untuk sisi balik. Sisi depan = arah normal kisi (dibalik dengan membalik urutan kolom)."""
    G = np.asarray(G, float)
    if RINGAN: G = G[::2] if len(G) % 2 and len(G) > 12 else G; G = G[:, ::2] if G.shape[1] % 2 and G.shape[1] > 16 else G
    n, m = G.shape[:2]; P = G.reshape(-1, 3); T = kisi(n, m); _, _, N, _ = normal_halus(P, T); V = np.concatenate([P + N * tebal / 2, P - N * tebal / 2]); k = n * m; E1 = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); q = np.sort(E1, 1); _, iv, ct = np.unique(q, axis=0, return_inverse=True, return_counts=True); e = E1[ct[iv.ravel()] == 1]
    T = np.concatenate([T, T[:, ::-1] + k, np.stack([e[:, 1], e[:, 0], e[:, 0] + k], 1), np.stack([e[:, 1], e[:, 0] + k, e[:, 1] + k], 1)]); u, v = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, n)); uv = np.stack([u.ravel(), v.ravel()], 1); return jaring(nama, (V, T, np.zeros((2 * k, 2))), W, warna, sudut, garis=garis, uv2=np.concatenate([uv, uv + [0, 2]]), **x)
def keluarkan(p, f, g, n=40):
    """geser titik p keluar dari bentuk f sampai berjarak g dari permukaannya (kain atau syal yang bersandar pada badan)"""
    p = A(*p); E_ = np.eye(3) * 1e-3
    for _ in range(n):
        d = g - float(f(p[None])[0])
        if d <= 1e-4: break
        p = p + nrm(np.array([float(f((p + e)[None])[0] - f((p - e)[None])[0]) for e in E_])) * min(d, .006)
    return p
