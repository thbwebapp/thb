"""Payung geulis, payung kertas khas Tasikmalaya: kertas berlapis minyak berlukis bunga dan sulur, dua puluh rusuk bambu berengsel di mahkota,
dua puluh penopang pada cincin geser, untaian benang warna, gagang kayu bubutan berlak, dan kaki pajangan. Saat ditutup, kertas benar-benar
terlipat ke dalam di antara rusuk (panjang kertas tetap). Klip: Diam, Berputar, Menutup Membuka."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *; import panggang
_uv = panggang.uv_buka; panggang.uv_buka = lambda V, F, N=None, **k: (lambda r: (r[0], r[1], r[2] / 3))(_uv(V * 3, F, N, **k))
h = Mesin('Payung Geulis'); NR = 20; HM, R0 = .800, .0125                                  # jumlah rusuk, tinggi mahkota, jari-jari engsel
L, LK = .412, .420; FB, FT = np.radians(68), np.radians(11.5); AQ, BQ, R1 = .200, .208, .0150   # panjang rusuk dan kertas; sudut terbuka/tertutup; letak dan panjang penopang
WR = .0034; AZ = lambda i: TAU * (i + .5) / NR; ER = lambda a: np.array([np.sin(a), 0, np.cos(a)]); DR = lambda a, f: ER(a) * np.sin(f) - np.array([0, np.cos(f), 0]); UP_ = lambda a, f: ER(a) * np.cos(f) + np.array([0, np.sin(f), 0])
BG = lambda s: .013 * np.sin(np.pi * np.clip(s / LK, 0, 1)) ** 1.1                          # rusuk sedikit melengkung
def cincin(f):
    """Tinggi cincin geser untuk sudut rusuk f (batang penghubung tetap panjangnya)."""
    x, y = R0 + AQ * np.sin(f), HM - AQ * np.cos(f); return y - np.sqrt(BQ ** 2 - (x - R1) ** 2)
sA = np.pi / NR
def tepi_rusuk(f): d = R0 + LK * np.sin(f); return np.array([d * np.cos(0) , -LK * np.cos(f)])            # (radial, tinggi) ujung rusuk
def jarak_lipat(f, g):
    """Jarak ujung tepi rusuk ke ujung garis lipat bila rusuk bersudut f dan garis lipat bersudut g."""
    r, y = tepi_rusuk(f); p = np.array([r * np.cos(sA) + WR * np.sin(sA), y, r * np.sin(sA) - WR * np.cos(sA)]); q = np.array([R0 * np.cos(sA) + LK * np.sin(g), -LK * np.cos(g), 0]); return np.linalg.norm(p - q)
G0 = FB - np.radians(1.3); PJ = jarak_lipat(FB, G0)
def sudut_lipat(f):
    """Sudut garis lipat (cabang ke dalam) sehingga lebar kertas tetap."""
    a, b = np.radians(-4.), f
    for _ in range(46):
        m = (a + b) / 2
        if jarak_lipat(f, m) > PJ: a = m
        else: b = m
    return (a + b) / 2
FT_ = np.linspace(FT, FB, 60); GT_ = np.array([sudut_lipat(x) for x in FT_]); GT_ += (G0 - GT_[-1]) * ss((FT_ - (FB - .25)) / .25); LIP = PchipInterpolator(FT_, GT_)
Y1 = cincin(FB); print('cincin terbuka %.3f tertutup %.3f; lipat tertutup %.1f derajat' % (Y1, cincin(FT), np.degrees(GT_[0])))
h.tulang('akar', None, (0, 0, 0)); h.tulang('payung', 'akar', (0, .050, 0)); h.tulang('cincin', 'payung', (0, Y1, 0))
for i in range(NR): a = AZ(i); h.tulang('rusuk_%02d' % i, 'payung', ER(a) * R0 + (0, HM, 0)); h.tulang('penopang_%02d' % i, 'cincin', ER(a) * R1 + (0, Y1, 0)); h.tulang('lipat_%02d' % i, 'payung', ER(a + sA) * R0 * np.cos(sA) + (0, HM, 0))
# ---------------------------------------------------------------- bahan
hl, kh = polos('#17120f', .28, 0, .06, .02), kayu('#a8703a', '#5a3216', 1, .5, .34); em, mr = logam('#d8a93c', .25, .05), polos('#a81f1c', .24, 0, .05, .02)
def bambu_(w='#d2b06a'):
    a = lin(w)
    def f(P, N, px, info): n = len(P); r = np.hypot(P[:, 0], P[:, 2]); q = np.arctan2(P[:, 0], P[:, 2]); g = derau(np.stack([q * 260, r / .05, P[:, 1] / .05], 1), 4); v = fbm(P / .04, 3, 5); return dict(warna=np.clip(np.tile(a, (n, 1)) * (1 + .16 * g + .12 * v)[:, None], 0, 1), kasar=np.full(n, .46) + .06 * g, logam=np.zeros(n))
    return f
# ---------------------------------------------------------------- lukisan bunga pada kertas
S, EX = 1200, .412
def lukis():
    K = 2; s = S * K; u = s / 2 / EX; rg = np.random.default_rng(4); im = Image.new('RGB', (s, s), (24, 62, 142)); d = ImageDraw.Draw(im); C = lambda x, y: (s / 2 + x * u, s / 2 + y * u); mix = lambda a, b, t: tuple(int(p + (q - p) * t) for p, q in zip(a, b))
    y, x = (np.mgrid[0:s:4, 0:s:4] + 2) / u - EX; r = np.hypot(x, y); v = fbm(np.stack([x.ravel() / .05, y.ravel() / .05, 0 * x.ravel()], 1), 4, 3).reshape(r.shape); c = np.array((28, 72, 158)) * (1 - ss((r - .10) / .30))[..., None] + np.array((14, 38, 104)) * ss((r - .10) / .30)[..., None]; im = Image.fromarray(np.clip(c * (1 + .10 * v[..., None]), 0, 255).astype(np.uint8)).resize((s, s), Image.BICUBIC); d = ImageDraw.Draw(im); em_, pt, mj = (232, 184, 62), (250, 244, 232), (206, 38, 58)
    P = lambda r, a: (np.sin(a) * r, np.cos(a) * r)
    def poli(Q, w, garis=None, t=.0007): q = [C(*p) for p in Q]; d.polygon(q, fill=w); garis and d.line(q + [q[0]], fill=garis, width=max(1, int(t * u)), joint='curve')
    def kelopak(cx, cy, a, L_, W, w0, w1, garis, n=9, takik=.10):
        """Kelopak bertakik dengan gradasi dari pangkal (w0) ke tepi (w1)."""
        t = np.linspace(-1, 1, 25); e, f = np.array([np.sin(a), np.cos(a)]), np.array([np.cos(a), -np.sin(a)])
        for k in range(n):
            z = 1 - k / n * .92; b = L_ * (np.cos(t * 1.45) ** .55 * (1 - takik * np.exp(-(t / .16) ** 2))) * z; l = np.sin(t * np.pi / 2 * .98) * W * (.35 + .65 * np.cos(t * 1.3)) * 1.25 * z; Q = [(cx + e[0] * p + f[0] * q, cy + e[1] * p + f[1] * q) for p, q in zip(b, l)] + [(cx, cy)]; poli(Q, mix(w1, w0, (k / (n - 1)) ** .9), garis if k == 0 else None)
        for q in (-.35, 0, .35): p0, p1 = np.array((cx, cy)) + e * L_ * .30 + f * W * q * .3, np.array((cx, cy)) + e * L_ * .74 + f * W * q * .9; d.line([C(*p0), C(*p1)], fill=mix(w0, w1, .35), width=max(1, int(.0006 * u)))
    def bunga(cx, cy, R, rot, w0, w1, garis):
        for m, q, W, ps in ((7, 1., .46, 0.), (6, .74, .44, .45), (5, .48, .42, .2)):
            for k in range(m): kelopak(cx, cy, rot + ps + TAU * k / m, R * q, R * q * W, w0, mix(w1, (255, 255, 255), .25 * (1 - q)), garis)
        for k in range(16): a = TAU * k / 16; q = np.array(P(R * .16, a)); d.line([C(cx, cy), C(cx + q[0], cy + q[1])], fill=(246, 208, 88), width=max(1, int(.0007 * u))); o = C(cx + q[0], cy + q[1]); z = .0013 * u; d.ellipse([o[0] - z, o[1] - z, o[0] + z, o[1] + z], fill=(255, 224, 110))
        o = C(cx, cy); z = R * .075 * u; d.ellipse([o[0] - z, o[1] - z, o[0] + z, o[1] + z], fill=(150, 104, 24))
    def daun(cx, cy, a, L_, W, w0=(18, 92, 62), w1=(96, 176, 92)):
        t = np.linspace(0, 1, 15); e, f = np.array([np.sin(a), np.cos(a)]), np.array([np.cos(a), -np.sin(a)]); g = np.sin(np.pi * t ** .8) * W
        for k in range(7): z = 1 - k / 7 * .9; Q = [(cx, cy) + e * L_ * (.5 + (p - .5) * z) + f * q * z for p, q in zip(t, g)] + [(cx, cy) + e * L_ * (.5 + (p - .5) * z) - f * q * z for p, q in zip(t[::-1], g[::-1])]; poli(Q, mix(w1, w0, k / 6), (10, 50, 44) if k == 0 else None)
        d.line([C(cx, cy), C(*((cx, cy) + e * L_ * .96))], fill=(214, 232, 150), width=max(1, int(.0009 * u)))
        for p in (.3, .5, .7):
            for z in (-1, 1): o = np.array((cx, cy)) + e * L_ * p; d.line([C(*o), C(*(o + e * L_ * .14 + f * z * W * .62 * np.sin(np.pi * p ** .8)))], fill=(170, 210, 130), width=max(1, int(.0005 * u)))
    # sulur melingkar
    t = np.linspace(0, TAU, 900); q = [C(*P(.262 + .030 * np.sin(5 * a_ + .4), a_)) for a_ in t]; d.line(q, fill=(70, 150, 92), width=int(.0026 * u), joint='curve'); d.line(q, fill=(150, 206, 120), width=int(.0009 * u), joint='curve')
    for k in range(5):
        a = TAU * k / 5 + .32
        for da, r_, b, l in ((-.34, .235, 1.25, .066), (.34, .235, -1.25, .066), (-.27, .285, .55, .060), (.27, .285, -.55, .060), (-.20, .170, 2.3, .055), (.20, .170, -2.3, .055)): daun(*P(r_, a + da * .72), a + np.pi * 0 - b, l, l * .23)
    for k in range(5):
        a = TAU * k / 5 + .32; b = a + TAU / 10
        for da in (-.12, .12): daun(*P(.300, b + da), b - da * 9, .045, .011)
        bunga(*P(.305, b), .036, k * 1.3, (214, 120, 24), (255, 236, 170), (150, 84, 20)); bunga(*P(.168, b), .026, k * .7, (186, 190, 210), (255, 255, 255), (110, 120, 150)); bunga(*P(.225, a), .076, a + k, (178, 22, 62), (255, 196, 206), (120, 14, 40))
    # pita tengah dan pita tepi
    def pita(r0, r1, w, n=720): A = np.linspace(0, TAU, n); poli([P(r1, a_) for a_ in A] + [P(r0, a_) for a_ in A[::-1]], w)
    pita(0, .090, mj); pita(.090, .0935, em_); pita(.0965, .0980, em_)
    for k in range(NR): a = AZ(k); w = .0085; Q = [P(.0885, a - w / .0885), P(.0885, a + w / .0885), P(.050, a)]; poli(Q, em_); Q = [P(.0870, a - w * .55 / .087), P(.0870, a + w * .55 / .087), P(.062, a)]; poli(Q, (120, 18, 30))
    pita(.356, .412, mj); pita(.3525, .3560, em_); pita(.3480, .3495, em_); pita(.3870, .3890, em_)
    for k in range(NR * 3):
        a = TAU * (k + .5) / (NR * 3); o = C(*P(.3715, a)); z = .0052 * u
        for m in range(5): q = P(.0040, TAU * m / 5 + a); oo = (o[0] + q[0] * u, o[1] + q[1] * u); z = .0032 * u; d.ellipse([oo[0] - z, oo[1] - z, oo[0] + z, oo[1] + z], fill=pt)
        z = .0023 * u; d.ellipse([o[0] - z, o[1] - z, o[0] + z, o[1] + z], fill=em_)
    return im.resize((S, S), Image.LANCZOS)
im = lukis(); os.environ.get('LUKIS') and im.save(os.environ['LUKIS'])
bk = Bahan('kertas_lukis', '#ffffff', .42, 0., t_warna=jpeg(np.asarray(im), 86, 0))
# ---------------------------------------------------------------- kertas: tepi rusuk kaku mengikuti rusuk, garis tengah panel mengikuti tulang lipat
SJ = np.array([.004, .03, .07, .12, .17, .22, .27, .32, .36, .395, LK]); TK = .0011; V, W, F = [], [], []; nb = len(h.r.nama); ix = h.r.idx
def titik(a, f, s, t=0., dz=0.): return ER(a) * R0 + (0, HM, 0) + DR(a, f) * s + UP_(a, f) * (BG(s) + t) + np.cross((0, 1., 0), ER(a)) * dz
KOL = NR * 5
def permukaan(t):
    V, W = [], []
    for s in SJ:
        w = min(WR, s * .10 + .0008)
        for i in range(NR):
            a = AZ(i); am = a + sA; E0, E1 = titik(a, FB, s, t, w), titik(AZ(i + 1), FB, s, t, -w); Mm = ER(am) * R0 * np.cos(sA) + (0, HM, 0) + DR(am, G0) * s + UP_(am, G0) * (BG(s) + t); r_, r2, l_ = ix['rusuk_%02d' % i], ix['rusuk_%02d' % ((i + 1) % NR)], ix['lipat_%02d' % i]
            for p, bb in ((E0, {r_: 1.}), ((E0 + Mm) / 2, {r_: .5, l_: .5}), (Mm, {l_: 1.}), ((E1 + Mm) / 2, {r2: .5, l_: .5}), (E1, {r2: 1.})): q = np.zeros(nb); [q.__setitem__(k, v) for k, v in bb.items()]; V.append(p); W.append(q)
    return np.array(V), np.array(W)
def segi(nb_, balik_):
    F = []
    for j in range(nb_ - 1):
        for k in range(KOL): p, q = j * KOL + k, j * KOL + (k + 1) % KOL; F += [(p, q, q + KOL), (p, q + KOL, p + KOL)]
    F = np.array(F); return F[:, ::-1] if balik_ else F
Va, Wa = permukaan(TK); Vb, Wb = permukaan(0.); fa = segi(len(SJ), False); Na = normal_jala(Va, fa)
if Na[:, 1].mean() < 0: fa = fa[:, ::-1].copy(); Na = -Na
ja = Jala(Va, fa, Na, bk, np.stack([Va[:, 0] / EX * .5 + .5, Va[:, 2] / EX * .5 + .5], 1)); ja.J, ja.W = empat(Wa); h.jala.append(ja)
def cari(Vx, Wx):
    T = cKDTree(Vx); return lambda P: Wx[T.query(P)[1]]
fb = fa[:, ::-1]; h.b.tambah(Jala(Vb, fb.copy(), -normal_jala(Vb, fa), None), polos('#4466ae', .72, 0, .10, .05, motif=[(lambda P, info: np.hypot(P[:, 0], P[:, 2]) * -1 + .3575, '#a64048')]), tulang=cari(Vb, Wb), kepadatan=.8, bayang=False)
o = (len(SJ) - 1) * KOL; Vr = np.vstack([Va[o:], Vb[o:]]); q = np.arange(KOL); q2 = (q + 1) % KOL; Fr = np.vstack([np.stack([q, q2, q2 + KOL], 1), np.stack([q, q2 + KOL, q + KOL], 1)]); Nr = satuan_baris(Vr * (1, 0, 1)); fn = np.cross(Vr[Fr[:, 1]] - Vr[Fr[:, 0]], Vr[Fr[:, 2]] - Vr[Fr[:, 0]]); Fr = Fr if (fn * Nr[Fr[:, 0]]).sum() > 0 else Fr[:, ::-1].copy(); h.b.tambah(Jala(Vr, Fr, Nr, None), polos('#d8a93c', .35, .4), tulang=cari(Vr, np.vstack([Wa[o:], Wb[o:]])), kepadatan=1.5, bayang=False)
# ---------------------------------------------------------------- rusuk, penopang, engsel, benang
bb_, tb = bambu_(), lambda s: .0036 + .0010 * (1 - s / L)
for i in range(NR):
    a = AZ(i); nm = '%02d' % i; tg = np.cross((0, 1., 0), ER(a)); sr = np.array([-.002, .03, .08, .14, .20, .27, .34, L]); P = np.array([titik(a, FB, max(s, -.002), -.0022 - tb(s) / 2) for s in sr]); h.tambah(sapu(P, persegi(1., 1., .16, 1), skala=np.stack([np.full(len(sr), .0052), [tb(s) for s in sr]], 1), atas=UP_(a, FB)), bb_, 'rusuk_' + nm, kepadatan=.7, bayang=False)
    q0, q1 = ER(a) * R1 + (0, Y1, 0), titik(a, FB, AQ, -.0022 - tb(AQ) - BG(AQ) * 0); u_ = satuan(q1 - q0); n_ = np.cross(tg, u_); n_ = n_ if n_[1] > 0 else -n_; h.tambah(sapu([q0 - u_ * .001, q0 + u_ * .05, q0 + u_ * .13, q1 + u_ * .003], persegi(1., 1., .16, 1), skala=np.array([[.0042, .0034], [.0046, .0034], [.0046, .0032], [.0034, .0030]]), atas=n_), bambu_('#c39d57'), 'penopang_' + nm, kepadatan=.6, bayang=False)
    h.tambah(silin(q1 - tg * .0030, q1 + tg * .0030, .0022, bevel=.0004, sisi=8, n=1), mr, 'rusuk_' + nm, kepadatan=.6, bayang=False)
for s, w in ((.232, '#d7302c'), (.240, '#efe6cf'), (.248, '#e8b52e'), (.256, '#efe6cf'), (.264, '#2f8f55'), (.120, '#e8b52e'), (.127, '#d7302c')):       # benang warna membelit rusuk
    P, W = [], np.zeros((NR * 4, nb))
    for i in range(NR):                                                                   # benang ikut lipatan kertas: melintas di bawah rusuk lalu menempel di sisi dalam kertas
        a = AZ(i); am = a + sA; r_, r2, l_ = ix['rusuk_%02d' % i], ix['rusuk_%02d' % ((i + 1) % NR)], ix['lipat_%02d' % i]; m_ = ER(am) * R0 * np.cos(sA) + (0, HM, 0) + DR(am, G0) * s + UP_(am, G0) * (BG(s) - .0016); P += [titik(a, FB, s, -.0022 - tb(s) - .0009, -.0026), titik(a, FB, s, -.0022 - tb(s) - .0009, .0026), m_ + (titik(a, FB, s, -.0022) - m_) * .5, m_]; W[i * 4, r_] = W[i * 4 + 1, r_] = 1; W[i * 4 + 2, [r_, l_]] = .5; W[i * 4 + 3, l_] = 1
    P = np.array(P); h.b.tambah(sapu(P, lingkaran(.00095, 4), tutup=True, atas=(0, 1, 0)), polos(w, .8), tulang=cari(P, W), kepadatan=1.2, bayang=False)
gm = lambda P, info: np.abs(((np.arctan2(P[:, 0], P[:, 2]) / TAU * NR) % 1) - .5) * -1 + .5 - .22                                                   # celah engsel pada mahkota dan cincin
h.tambah(bubut([(.0080, HM - .016), (.0145, HM - .015), (.0150, HM - .010), (.0150, HM + .004), (.0190, HM + .006), (.0215, HM + .010), (.0205, HM + .0150), (.0140, HM + .0190), (.0095, HM + .0210), (.0085, HM + .0260), (.0120, HM + .0310), (.0130, HM + .0370), (.0100, HM + .0440), (.0045, HM + .0500), (0, HM + .0520)], 32, tajam=50), polos('#17120f', .24, 0, .05, .02, motif=[(lambda P, info: np.abs(P[:, 1] - HM - .0128) - .0016, '#d8a93c', .28, .9), (lambda P, info: np.abs(P[:, 1] - HM - .0232) - .0018, '#a81f1c'), (lambda P, info: np.maximum(gm(P, info) * .02, P[:, 1] - HM + .001), '#050403')]), 'payung', kepadatan=1.3, bayang=False)
h.tambah(bubut([(.0084, Y1 - .046), (.0130, Y1 - .045), (.0142, Y1 - .040), (.0142, Y1 - .034), (.0118, Y1 - .029), (.0118, Y1 - .014), (.0165, Y1 - .010), (.0170, Y1 - .004), (.0170, Y1 + .004), (.0150, Y1 + .008), (.0084, Y1 + .009)], 32, tajam=50), polos('#17120f', .24, 0, .05, .02, motif=[(lambda P, info: np.abs(P[:, 1] - Y1 + .0215) - .0060, '#a81f1c'), (lambda P, info: np.abs(np.abs(P[:, 1] - Y1 + .0215) - .0072) - .0010, '#d8a93c', .28, .9), (lambda P, info: np.maximum(gm(P, info) * .02, np.abs(P[:, 1] - Y1) - .0045), '#050403')]), 'cincin', kepadatan=1.3, bayang=False)
# ---------------------------------------------------------------- batang, penahan, gagang, kaki pajangan
h.tambah(silin((0, .060, 0), (0, HM + .004, 0), .0078, bevel=.001, sisi=22), kayu('#c08a4a', '#6d4320', 1, .4, .36), 'payung', kepadatan=.9, bayang=False); h.tambah([sapu([(0, Y1 - .106, .0076), (0, Y1 - .075, .0086), (0, Y1 - .0480, .0112)], persegi(.0050, .0016, .0004, 1), atas=(0, 0, 1))], bambu_('#e0c078'), 'payung', kepadatan=1., bayang=False)
yg = lambda P, info, y, w: np.abs(P[:, 1] - y) - w
h.tambah(bubut(haluskan_jalur([(.0100, .060), (.0115, .070), (.0130, .090), (.0142, .115), (.0138, .140), (.0118, .160), (.0108, .172), (.0135, .180), (.0150, .188), (.0140, .196), (.0110, .202), (.0125, .210), (.0110, .218), (.0080, .222)], 3), 30, tajam=60), polos('#8e1c1a', .20, 0, .05, .02, motif=[(lambda P, info: yg(P, info, .188, .0080), '#17120f'), (lambda P, info: np.minimum(yg(P, info, .1760, .0014), yg(P, info, .2015, .0014)), '#d8a93c', .28, .9), (lambda P, info: np.minimum(yg(P, info, .100, .0012), yg(P, info, .136, .0012)), '#d8a93c', .28, .9), (lambda P, info: np.maximum(yg(P, info, .118, .0130), np.abs(np.abs(((np.arctan2(P[:, 0], P[:, 2]) / TAU * 5 + (P[:, 1] - .118) / .026) % 1) - .5) - .25) * .017 - .0012), '#d8a93c', .28, .9)]), 'payung', kepadatan=1.4, bayang=False)
h.tambah(bubut([(0, 0), (.118, 0), (.124, .004), (.124, .012), (.116, .019), (.100, .022), (.080, .024), (.050, .030), (.032, .040), (.026, .054), (.027, .062), (.031, .068), (.030, .076), (.024, .080), (.0125, .080), (.0125, .060), (0, .058)], 56, tajam=42), kayu('#7d4a26', '#3a1e0e', 0, 1., .34, motif=[(lambda P, info: np.maximum(np.abs(np.hypot(P[:, 0], P[:, 2]) - .0900) - .0030, .015 - P[:, 1]), '#d8a93c', .28, .9), (lambda P, info: np.maximum(np.abs(P[:, 1] - .0720) - .0024, np.hypot(P[:, 0], P[:, 2]) - 1), '#d8a93c', .28, .9)]), 'akar', kepadatan=1.)
h.rakit(1024, 1024, q=84); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
def pose(f=FB, putar_=0., miring=(0., 0.), riak=None):
    """f = sudut rusuk (FB terbuka penuh, FT tertutup)."""
    R, T = {'payung': euler((miring[0], 0, miring[1])) @ roty(putar_)}, {}; y = cincin(f); T['cincin'] = np.array([0, y - Y1, 0]); g = float(LIP(f)); Q0 = np.array([R0 + AQ * np.sin(FB) - R1, HM - AQ * np.cos(FB) - Y1]); Q1 = np.array([R0 + AQ * np.sin(f) - R1, HM - AQ * np.cos(f) - y]); b = np.arctan2(Q1[0], -Q1[1]) - np.arctan2(Q0[0], -Q0[1])
    for i in range(NR):
        a = AZ(i); tg = np.cross((0, 1., 0), ER(a)); t2 = np.cross((0, 1., 0), ER(a + sA)); w = 0. if riak is None else riak(i); R['rusuk_%02d' % i] = putar(tg, FB - f - w); R['lipat_%02d' % i] = putar(t2, G0 - g - w); R['penopang_%02d' % i] = putar(tg, -b - w * .6)
    return R, T
uji = putar(np.cross((0, 1., 0), ER(0.)), .1) @ DR(0., FB); assert uji @ DR(0., FB - .1) > .99999
klip(h, 'Diam', 5., lambda t, u: pose(FB, .10 * np.sin(TAU * u), (.006 * np.sin(TAU * u + .8), .006 * np.sin(TAU * u))))
klip(h, 'Berputar', 6., lambda t, u: pose(FB, TAU * u, (.012 * np.cos(TAU * u), .012 * np.sin(TAU * u))))
AF = PchipInterpolator([0, .5, 3.0, 4.4, 6.3, 6.55, 6.9, 9.], [1, 1, 0, 0, 1.0, 1.0, 1., 1]); mul = lambda x: float(x * x * x * (x * (6 * x - 15) + 10))
def buka(t, u): x = float(AF(t)); e = max(t - 6.3, 0); w = .018 * np.exp(-e / .28) * np.sin(TAU * 3.2 * e) if t > 6.3 else 0.; return pose(FT + (FB - FT) * x, 0., (0, 0), (lambda i: w))
klip(h, 'Menutup Membuka', 8.5, buka); h.simpan('payung_geulis', 'Payung Geulis')
