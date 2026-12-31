# efek_kartun.py - benda efek padat bergaya kartun yang bergerak per bagian: rantai ruas (sulur, naga, cambuk), bunga raksasa berkelopak, kepalan baja, lempeng baja, tiang suara
# Pakai: from efek_kartun import *; isi EFEK_SENDIRI["efek_padat_..."], lalu gerak_rantai(...) dan kawan-kawannya mengembalikan kamus untuk efek_sendiri
from dasar import *; import efek as EK, efek_jurus as EJ; from burung import padatkan, campur_w
from efek_jurus import lin, NOL
from scipy.interpolate import PchipInterpolator
def kunci(K, kali=False):
    """kurva halus lewat [(t, nilai)]; nilai angka atau vektor"""
    t = [k[0] for k in K]; v = np.array([np.atleast_1d(k[1]) for k in K], float); f = PchipInterpolator(t, v, axis=0); g = lambda x: f(min(max(x, t[0]), t[-1])); return (lambda x: float(g(x)[0])) if v.shape[1] == 1 else g
naik_ = lambda t, a, b: float(sst(t, a, b))
def hidup(t, a, b, c, d): return naik_(t, a, b) * (1 - naik_(t, c, d))       # 0-1-0: muncul a-b, hilang c-d
def rangka_y(y, z=(0, 0, 1)): y = nrm(A(*y)); z = A(*z); z = z if abs(y @ nrm(z)) < .97 else A(1, 0, 0); x = nrm(np.cross(y, z)); return np.stack([x, y, np.cross(x, y)], 1)

# ================================================================= rantai ruas
def ruas_sulur(r=.020, w0="#4f7a3a", w1="#7fae58", duri_=True, pj=.12):
    """ruas batang sulur: panjang pj ke +Y, tengah di titik nol"""
    J = pipa([(0, -pj * .58, 0), (.003, -pj * .2, 0), (-.003, pj * .2, 0), (0, pj * .58, 0)], [r * .92, r, r * .96, r * .92], 7, 8, halus=False); L_ = [(J[0], J[1], campur_w(w0, w1, np.clip(.5 + J[0][:, 2] / r * .4, 0, 1)))]
    if duri_: q = helai([(r * .7, 0, 0), (r * 1.6, .008, 0), (r * 2.2, .020, 0)], [.010, .006, .0006], [.007, .005, .0006], lambda _: A(0, 0, 1), 6, 5, 1.0); L_.append((q[0], q[1], "#a9c56e"))
    return padatkan(L_, .0040, "#17301c", kuat_=.34)
def daun_padat(p=.12, w=.045, warna=("#5f9a45", "#a9d66a"), lengkung_=.18):
    """sehelai daun: pangkal di titik nol, ujung ke +Y, muka ke +Z"""
    J = helai([(0, 0, 0), (0, p * .30, p * lengkung_ * .6), (0, p * .68, p * lengkung_), (0, p, p * lengkung_ * .4)], [w * .16, w, w * .84, .0008], [.0045, .0060, .0046, .0008], lambda _: A(0, 0, 1), 12, 7, 1.0); u, v = J[2].T; t = np.clip(v * .8 + .3 * np.abs(u - .5), 0, 1); c = campur_w(warna[0], warna[1], t); c = c * (1 - .38 * np.clip(1.3 - np.abs(u - .5) / .06, 0, 1))[:, None]; return padatkan([(J[0], J[1], c)], .0032, "#17301c", kuat_=.26)
def gerak_rantai(awalan, n, kurva_, tebal=None, pj=.12, muka=(0, 0, 1)):
    """n ruas mengikuti kurva_(t, W) -> titik (m, 3) atau None. tebal(t, u) = pengali tebal pada u 0-1 (0 = tersembunyi). Mengembalikan {awalan + nomor: fungsi}"""
    S_ = {}
    def titik(t, W):
        if S_.get("t") != t:
            P_ = kurva_(t, W); S_["t"] = t; S_["P"] = None if P_ is None else (lambda P_, s: np.stack([np.interp(np.linspace(0, s[-1], n + 1), s, P_[:, q]) for q in range(3)], 1))(np.asarray(P_, float), np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(P_, axis=0), axis=1), 1e-7))])
        return S_["P"]
    def f(i):
        def g(t, W):
            P_ = titik(t, W)
            if P_ is None: return NOL
            d = P_[i + 1] - P_[i]; L_ = float(np.linalg.norm(d)); w = 1.0 if tebal is None else float(tebal(t, (i + .5) / n))
            if w < .02 or L_ < 1e-4: return NOL
            return (P_[i] + P_[i + 1]) / 2, rangka_y(d, muka), A(w, max(.02, L_ / pj), w)
        return g
    return {f"{awalan}{i + 1}": f(i) for i in range(n)}
def cambuk(pangkal, arah_t, panjang, lambat=.16, n=22):
    """kurva cambuk alami: tiap titik mengikuti arah pangkal dengan keterlambatan makin ke ujung. pangkal(W) -> titik, arah_t(t) -> arah, panjang(t)"""
    def k(t, W):
        L_ = panjang(t)
        if L_ < .02: return None
        P_ = [np.asarray(pangkal(W), float)]
        for i in range(n): P_.append(P_[-1] + nrm(arah_t(t - lambat * (i / n) ** 1.1)) * L_ / n)
        return np.array(P_)
    return k

# ================================================================= bunga raksasa
def kelopak_padat(p=.55, w=.20, warna=("#7a4fb0", "#c9a4ec"), lengkung_=.30):
    J = helai([(0, 0, 0), (0, p * .28, p * lengkung_ * .30), (0, p * .66, p * lengkung_ * .34), (0, p, -p * lengkung_ * .16)], [w * .20, w * .86, w, .002], [.012, .016, .013, .002], lambda _: A(0, 0, 1), 15, 9, .9); u, v = J[2].T; c = campur_w(warna[0], warna[1], np.clip(v * 1.05, 0, 1)); c = c * (1 - .30 * np.clip(1.3 - np.abs(u - .5) / .05, 0, 1) * (v < .9))[:, None]; return padatkan([(J[0], J[1], c)], .0075, "#2a1840", kuat_=.26)
def gerak_bunga(nama, daftar, letak, buka, skala):
    """kelopak bernama nama + nomor. daftar = [(jumlah, sudut mekar akhir dari tegak (derajat), pengali ukuran, geser sudut)] lapis luar ke dalam; letak(t, W) -> (pusat, rangka: y = arah bunga); buka(t) 0 kuncup - 1 mekar; skala(t)"""
    H = {}; k = 0
    for m, a1, s, gs in daftar:
        for i in range(m):
            def f(t, W, az=360 * i / m + gs, a1=a1, s=s, dl=.06 * (i % 3)):
                z = skala(t)
                if z < .01: return NOL
                c, R = letak(t, W); q = max(0, min(1, buka(t) * (1 + dl) - dl)); a = 6 + (a1 - 6) * q; return c + R @ ry(az) @ A(0, 0, .03 * z), R @ ry(az) @ rx(a), z * s
            k += 1; H[f"{nama}{k}"] = f
    return H

# ================================================================= kepalan dan lempeng
def kepalan(w="#8b8f98", w2="#565a64", aksen="#ff9a3c", garis=.0075):
    """kepalan baja kiri-kanan simetris: jari menghadap +Z (arah pukul), punggung tangan +Y, ukuran kira-kira 1 x .8 x 1 m"""
    L_ = []; B = lambda c, h, e=.05, r=None: (lambda k: k)(_balok(c, h, e, r)); 
    L_.append((*B((0, 0, -.12), (.42, .30, .34), .10), w))
    for i in range(4): x = -.315 + .21 * i; L_ += [(*B((x, .05, .28), (.098, .19, .16), .05), w), (*B((x, -.17, .22), (.094, .12, .17), .05), w2), (*_bola((x, .20, .36), (.062, .050, .062)), aksen)]
    L_ += [(*B((.40, -.10, .14), (.10, .13, .26), .06, ry(-14)), w2), (*B((0, .315, -.12), (.30, .035, .22), .025), w2), (*B((0, 0, -.56), (.33, .27, .12), .05), w2), (*B((0, 0, -.72), (.40, .33, .08), .05), w)]; L_ += [(*_bola((x, .36, z), (.032, .022, .032)), aksen) for x in (-.22, .22) for z in (-.26, .02)]; return padatkan(L_, garis, "#15171d", kuat_=.40)
def _balok(c, h, e=.03, R=None, n=5):
    """balok bersudut bulat ringan: (V, T)"""
    J = elip_jaring((0, 0, 0), (1, 1, 1), None, n * 2 + 1, n * 4); V = J[0]; p = 5.0; r = (np.abs(V) ** p).sum(1) ** (-1 / p); V = V * r[:, None] * A(*h); V = V if R is None else V @ np.asarray(R).T; return V + A(*c), J[1]
def _bola(c, r): J = elip_jaring(c, r, None, 6, 9); return J[0], J[1]
def lempeng_baja(a=.24, b=.62, t=.05, w="#8b8f98", w2="#5b5f69", aksen="#ff9a3c"):
    """lempeng baja berdiri: pangkal di y = 0, muka ke +Z"""
    L_ = [(*_balok((0, b, 0), (a, b, t)), w), (*_balok((0, b, t * .8), (a * .72, b * .80, t * .5)), w2), (*_balok((0, b, t * 1.25), (a * .10, b * .66, t * .25)), aksen)]; L_ += [(*_bola((sx * a * .84, y, t * 1.0), (.028, .028, .018)), "#c9ccd4") for sx in (-1, 1) for y in (b * .22, b, b * 1.78)]; return padatkan(L_, .0070, "#15171d", kuat_=.38)
def balok_suara(w0="#e8489a", w1="#7fe6ff"):
    """batang ekualiser 1 m: pangkal y = 0, terdiri dari kotak bertumpuk"""
    L_ = []
    for i in range(8): V, T = _balok((0, (i + .5) / 8, 0), (.058, .050, .058), .02, None, 4); L_.append((V, T, np.tile(lin(w0) * (1 - i / 7) + lin(w1) * (i / 7), (len(V), 1))))
    return padatkan(L_, .0045, "#2a1636", kuat_=.22)

# ================================================================= petir dan naga petir
def petir_(p0, p1, benih=1, n=9, liar=.12, w=.030, w0="#ffc62e", w1="#fffbe6", cabang=2):
    """kilat patah-patah dari p0 ke p1: pita kuning, inti putih, beberapa cabang. Buat 3-4 benih lalu tampilkan bergantian (lihat kedip_petir)"""
    g = np.random.default_rng(benih); p0, p1 = A(*p0), A(*p1); L_ = []; C0, C1 = lin(w0), lin(w1)
    def jalur(a, b, m, am):
        d = b - a; pj = np.linalg.norm(d); e1 = nrm(np.cross(d, A(.3, 1, .2))); e2 = nrm(np.cross(d, e1)); P_ = [a]
        for i in range(1, m): u = i / m; k = am * pj * math.sin(math.pi * u) ** .5; P_.append(a + d * (u + g.uniform(-.25, .25) / m) + e1 * g.uniform(-1, 1) * k + e2 * g.uniform(-1, 1) * k)
        return np.array(P_ + [b])
    def pita(P_, w_):
        q = np.concatenate([np.linspace(P_[i], P_[i + 1], 4)[:-1] for i in range(len(P_) - 1)] + [P_[-1:]]); u = np.linspace(0, 1, len(q)); t = np.minimum(1, np.minimum(u / .12, (1 - u) / .25)) * .85 + .15; d = nrm(P_[-1] - P_[0])
        for ac in (nrm(np.cross(d, A(.2, 1, .3))), nrm(np.cross(d, np.cross(d, A(.2, 1, .3))))):
            for k, c, al in ((2.4, C0, .28), (1.0, C0, .95), (.45, C1, 1.0)): L_.append(EK.pita_efek(q, lambda p, ac=ac: ac, w_ * k * t, c, c, np.full(len(q), al), 1, 0))
    P_ = jalur(p0, p1, n, liar); pita(P_, w)
    for _ in range(cabang): i = int(g.integers(1, max(2, n - 2))); d = p1 - p0; b = P_[i] + d * g.uniform(.16, .30) + nrm(g.normal(size=3)) * np.linalg.norm(d) * g.uniform(.10, .20); pita(jalur(P_[i], b, 4, liar * 1.2), w * .55)
    return EK.gab(L_)
def kedip_petir(awalan, n, letak, cepat=22.0):
    """n ragam kilat ditampilkan bergantian; letak(t, W) -> (titik, putaran, skala) atau NOL"""
    def f(i):
        def g(t, W):
            k = int(math.floor(t * cepat)); return letak(t, W) if (k * 7 + k // 3) % n == i else NOL
        return g
    return {f"{awalan}{i + 1}": f(i) for i in range(n)}
def kepala_naga(w0="#e8a81e", w1="#fff0a8", w2="#b8631a", mata="#ff4a2a", garis=.0080):
    """kepala naga timur menghadap +Z, kira-kira .7 m: moncong, rahang terbuka, taring, tanduk bercabang, surai, sungut"""
    L_ = []; e = lambda c, r_, R=None: elip_jaring(c, r_, R, 9, 14)[:2]; ku = lambda P_, r0, r1, n=16: pipa(np.array(kurva(P_, n)), np.linspace(r0, r1, n), n, 8, halus=False)[:2]
    L_ += [(*e((0, .06, -.06), (.165, .150, .200)), w0), (*e((0, .055, .160), (.115, .075, .200), rx(6)), w0), (*e((0, .105, .300), (.085, .050, .070)), w1), (*e((0, -.085, .120), (.095, .040, .190), rx(20)), w0), (*e((0, -.045, .130), (.075, .020, .150), rx(14)), "#a8281e")]
    for s in (-1, 1):
        L_ += [(*e((s * .100, .130, .070), (.050, .038, .052)), w1), (*e((s * .118, .134, .096), (.026, .024, .024)), mata), (*e((s * .110, .170, .060), (.060, .022, .070), rz(s * -22)), w2), (*e((s * .045, .150, .345), (.026, .022, .026)), w2)]
        L_ += [(*ku([(s * .085, .180, -.060), (s * .140, .290, -.170), (s * .170, .350, -.330), (s * .150, .440, -.420)], .036, .003), w1), (*ku([(s * .148, .300, -.190), (s * .230, .350, -.230), (s * .280, .420, -.260)], .022, .002, 10), w1), (*ku([(s * .080, .080, .310), (s * .190, .110, .360), (s * .300, .030, .230), (s * .380, .080, .040)], .012, .002), w1)]
        L_ += [(*helai([(s * x0, y0, -.10), (s * (x0 + .10), y0 + dy, -.24), (s * (x0 + .13), y0 + dy * 1.7, -.42)], [.020, .050, .002], [.016, .020, .002], lambda _, s=s: A(s, .2, 0), 10, 8)[:2], c) for x0, y0, dy, c in ((.120, .110, .060, w2), (.140, .030, .000, w1), (.110, -.060, -.060, w2))]
        L_ += [(*putar_jaring([(.016, 0), (.010, .030), (.001, .062), (0, .063)], (s * x, y, z), 8, arah(A(0, ay, .15)))[:2], "#fffdf0") for x, y, z, ay in ((.062, .010, .270, -1), (.080, .005, .180, -1), (.052, -.095, .235, 1), (.066, -.075, .150, 1))]
    return padatkan(L_, garis, "#4a2208", kuat_=.30)
def ruas_naga(r=.115, w0="#e8a81e", w1="#fff0a8", w2="#b8631a", pj=.12, garis=.0060):
    """satu ruas badan naga sepanjang sumbu Y: sisik, perut pucat (+Z), sirip punggung (-Z)"""
    a = pipa(np.array([(0, y, 0) for y in np.linspace(-pj * .62, pj * .62, 7)]), r * np.array([.90, 1.0, 1.06, 1.04, 1.0, .96, .90]), 7, 14, halus=False); th = a[0][:, 2]; L_ = [(a[0], a[1], campur_w(w0, w1, sst(th, r * .25, r * .55))), (*helai([(0, -pj * .3, -r * .8), (0, pj * .02, -r * 1.35), (0, pj * .55, -r * 1.85)], [r * .10, r * .16, .002], [r * .5, r * .42, .002], lambda _: A(1, 0, 0), 8, 6)[:2], w2)]
    return padatkan(L_, garis, "#4a2208", kuat_=.30)
