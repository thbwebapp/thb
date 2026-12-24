"""Babi: badan gempal merah muda, moncong cakram, telinga lebar, ekor keriting, kuku belah, mulut bisa membuka. Klip: Diam, Jalan, Lari, Makan, Tidur, Menguik."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from ungulata import *
h = Ungulata('Babi'); h.sigma = .018
D = [(.120, .460, .315), (.140, .365, .215), (.128, .200, .252), (.124, .085, .241), (.124, .004, .298)]; B = [(.100, .490, -.340), (.144, .345, -.222), (.126, .235, -.415), (.122, .085, -.388), (.122, .004, -.328)]
TH, L = .40, .345; O = np.array([0, .592, .520]); d_, up_ = np.array([0, -np.sin(TH), np.cos(TH)]), np.array([0, np.cos(TH), np.sin(TH)]); RH = np.stack([[1., 0, 0], up_, d_], 1)
K = lambda x, u, v: O + L * (np.array([x, 0, 0]) + v * up_ + u * d_); k2 = lambda u, v: tuple(K(0, u, v)[1:])
M = h.bangun((.515, -.36), (.545, -.10), (.515, .15), [(.525, .335), (.545, .435)], (.570, .525), k2(.16, -.20), [(.590, -.505), (.600, -.530), (.600, -.552), (.592, -.570)], (.105, .565, .255), D=D, B=B, g=.0215, gb=.0205, atas=.98, atas_b=.82, telinga=tuple(K(.215, .100, .185)), belikat=.85,
    badan=[((.500, -.430), .140, .158, .165, 2.1), ((.490, -.300), .197, .190, .215, 2.2), ((.468, -.090), .236, .214, .248, 2.2), ((.460, .110), .240, .222, .242, 2.15), ((.476, .270), .210, .214, .216, 2.1), ((.500, .385), .168, .182, .182)], leher=[((.500, .290), .176, .190, .192), ((.527, .430), .154, .164, .176), ((.550, .525), .134, .138, .152)], bulat=(.115, .09), k_leher=.12, k_kaki=.12,
    otot=[((.120, .560, -.385), (.095, .080, .105), None, .09, 'pinggul'), ((.128, .372, -.262), (.070, .118, .100), (.25, 0, 0), .085, 'b'), ((.126, .240, -.414), (.0165, .024, .019), None, .020, 'b'), ((.126, .325, -.378), (.050, .088, .056), (-.40, 0, 0), .06, 'b')])
S_ = lambda q: [(k2(u, v), rx * L, ra * L, rb * L, *p) for u, v, rx, ra, rb, *p in q]
A = Moncong(h, M, S_([(.00, .000, .310, .200, .280), (.16, .020, .350, .240, .290), (.34, .000, .322, .212, .230), (.52, -.036, .272, .170, .160), (.70, -.058, .220, .150, .118), (.86, -.068, .198, .144, .100), (.955, -.072, .196, .148, .098)]),
    S_([(.20, -.225, .230, .070, .160), (.42, -.230, .196, .060, .118), (.60, -.214, .180, .052, .094), (.78, -.200, .148, .040, .076), (.895, -.192, .122, .033, .060)]), .22, .040, bulat=(.07 * L, .030 * L), bulat_b=(.05 * L, .050 * L),
    bibir_a=[tuple(K(x, u, v)) for x, u, v in ((.034, .940, -.160), (.104, .905, -.162), (.150, .820, -.165), (.176, .690, -.168), (.198, .560, -.158))], ra=np.array([.022, .024, .024, .022, .018]) * L, bibir_b=[tuple(K(x, u, v)) for x, u, v in ((.026, .914, -.188), (.086, .882, -.188), (.130, .790, -.188), (.160, .670, -.188), (.182, .570, -.176))], rb=np.array([.017, .018, .018, .018, .016]) * L, rapat=.03, kr=.012)
for (u, v, rx, ry, rz), R in (((.760, -.170, .118, .026, .150), np.eye(3)), ((.745, -.184, .112, .024, .146), A.J.R)): c = K(0, u, v); c = c if R is not A.J.R else np.asarray(A.J(c)); e = elips(c, (rx * L, ry * L, rz * L), R @ RH); M.kurang(e, A.s * .3); A.rongga.tambah(e)
A.ada = True; E = lambda x, u, v, rx, rv, ru, k_=.03, tg='kepala', Rx=None: M.tambah(elips(K(x, u, v), (rx * L, rv * L, ru * L), RH if Rx is None else RH @ Rx), k_ * L, tg)
MX, MU, MV, MR = .262, .365, .085, .056
def _sisi(sg):
    E(sg * .200, .20, -.150, .120, .165, .200, .08); E(sg * .150, .42, -.165, .078, .105, .180, .06); E(sg * (MX - MR * 1.05), MU, MV, MR * 1.25, MR * 1.30, MR * 1.7, .045); E(sg * (MX - MR * .75), MU + MR * .1, MV + MR * 1.05, MR * 1.0, MR * .45, MR * 1.35, .03)
    M.kurang(elips(K(sg * (MX + MR * .12), MU, MV), (MR * 1.02 * L, MR * .94 * L, MR * 1.12 * L), RH), .010 * L)
dua(_sisi); E(0, .992, -.070, .218, .168, .036, .024); dua(lambda sg: M.kurang(elips(K(sg * .076, 1.026, -.064), (.035 * L, .049 * L, .038 * L), RH @ rotz(sg * .25)), .012 * L))                                       # cakram moncong
h.mt = (MX, MU, MV, MR); h.L, h.RK, h.OK, h.k3 = L, RH, O, K
kl, tr, tu = lin('#e3a598'), lin('#f1d3c6'), lin('#c9786f')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .14, 3, 3); g = fbm(P / .03, 3, 8); w = campur(np.tile(kl, (n, 1)) * (1 + .08 * v)[:, None], tr, np.clip(ss((N[:, 1] - .05) / .9) * .60 + .18 * g, 0, .8)); w = campur(w, tu, np.clip(ss((-N[:, 1] - .25 + .15 * v) / .5) * .35, 0, .4)); w = campur(w, lin('#8b6a58'), ss((.150 + .03 * v - y) / .10) * .42 * (.7 + .5 * g))
    X, U, V = h.uv_kepala(P); kp = (z > .50) & (y > .36); ck = ss((U - .955) / .018) * kp; w = campur(w, lin('#d5857d'), ck * .85); w = campur(w, tu, ss((U - .70) / .25) * kp * (1 - ck) * .30); e = np.hypot((np.abs(X) - .076) / .038, (V + .064) / .053); w = campur(w, lin('#4a1c1b'), ss((1.06 - e) / .22) * ss((U - .92) / .02) * kp * .94); w = campur(w, tu * .9, np.exp(-(((np.abs(X) - MX) / .07) ** 2 + ((U - MU) / .10) ** 2 + ((V - MV) / .09) ** 2)) * kp * .45); w = campur(w, tu, np.exp(-(((np.abs(X) - .20) / .10) ** 2 + ((U - .42) / .13) ** 2 + ((V + .10) / .08) ** 2)) * kp * .35)
    return A.cat(P, N, dict(warna=w, kasar=np.where(ck > .5, .46, .66), bulu=1 - ck), dalam='#a8454a', bibir='#a5615a', tebal_bibir=.45)
cat, tg = kat_bulu(warna, sk=.0022, kontras=.14, kaki=lambda P: ss((.36 - P[:, 1]) / .07), panjang=9, relief=.0005, bercak=.06); lipat = lambda P: -.0014 * np.exp(-(derau(P * (1, .28, 1) / .062, 6) / .20) ** 2) * ss((P[:, 2] - .36) / .05) * ss((.56 - P[:, 2]) / .05); h.kulit(M, .0062, 15000, cat, lambda P: tg(P) + lipat(P), halus_bobot=9, fokus=[(K(0, .6, -.05), .26, 1.7), (K(0, 1.0, -.07), .085, 2.0)], sisa=.003)
h.kuku(.036, .040, .034, .052, .010, '#7a5f52'); pasang_telinga(h, tuple(K(.215, .075, .165)), (.72, .78, .30), .165, [(0, .052), (.25, .106), (.55, .104), (.82, .056), (1, .006)], [(0, 2.9), (.35, 1.7), (1, .7)], (.10, -.45, 1), .0065, '#dc9c90', '#cf7f78', lentik=.24, sk=.0028)
# ekor keriting: satu lilitan, mengikuti rantai tulang
a = np.linspace(0, 1, 40); P_ = np.stack([.021 * np.sin(TAU * 1.35 * a) * ss(a / .25), .590 + .016 * a + .024 * (1 - np.cos(TAU * 1.35 * a)) * ss(a / .25) * .9, -.488 - .100 * a], 1); h.lentur(sapu(P_, lingkaran(1., 10), skala=.0125 * (1 - .62 * a), tajam=80, bulat_ujung=.6), kat_bulu(lambda P, N, px, info: np.tile(kl * .96, (len(P), 1)), sk=.002, kontras=.14)[0], h.ne, (0, .585, -.590))
h.mata_kuku(iris='#4a2c17', pupil='bulat', kelopak='#cf8d83', arah=(.80, .10, .52), tutup=.34, bawah=.24, tepi_iris=.4, tepi='#4a2622')
A.lidah([(k2(.62, -.196), .030, .006, .009), (k2(.74, -.190), .032, .006, .009), (k2(.84, -.186), .026, .005, .007)], '#c96a6c', bulat=(.012, .012)); h.rakit(1536, 1024)
def kib(t, u, R, T): R['ekor1'] = R.get('ekor1', np.eye(3)) @ euler((.10 * np.sin(TAU * 3 * t), .25 * np.sin(TAU * 1.5 * t), 0))
h.klip_diam(4., napas=.004, ekor=.10, toleh=.16, kepala=(.05, .07), telinga=.35, extra=kib); jl = dict(depan=(.30, .85, .8), belakang=(.34, .55, .6))
h.klip_jalan(1.1, .36, .042, naik=.006, goyang=.05, angguk=.08, ekor=.10, guling=.035, extra=lambda t, u, R, T: R.update(gab(R, {'telinga_kiri': rotx(-.10 * np.sin(TAU * 2 * u)), 'telinga_kanan': rotx(-.10 * np.sin(TAU * 2 * u))})), **jl)
h.klip_jalan(.5, .46, .075, 'derap', naik=.024, goyang=0, angguk=.16, ekor=.10, lentur=.12, nama='Lari', depan=(.45, .85, .8), belakang=(.45, .65, .6), dasar={'leher1': (.04, 0, 0)}, turun=.012, extra=lambda t, u, R, T: R.update(gab(R, {'telinga_kiri': rotx(-.25 + .22 * np.sin(TAU * u)), 'telinga_kanan': rotx(-.25 + .22 * np.sin(TAU * u))})))
# makan: moncong menyentuh tanah, mengendus kiri-kanan, rahang mengunyah
mc = K(0, 1.0, -.16); ds = {'dada': (.10, 0, 0), 'T:pinggul': (0, -.010, 0), 'K:dk': (.035, 0, -.06, 0), 'K:dn': (-.030, 0, .06, 0)}; b = [h.tunduk(mc, y, .42, (.5, .5), ds, p) for y, p in ((.030, -.10), (.045, .16), (.028, .05), (.042, -.18), (.030, -.10))]
def makan(t, u, R, T): k = .5 - .5 * np.cos(TAU * 2.2 * t); R['rahang'] = h.mulut(.62 * k)['rahang']; R['kepala'] = R['kepala'] @ euler((.05 * np.sin(TAU * 2.2 * t + .8), 0, 0)); kib(t, u, R, T); R.update(gab(R, {'telinga_kiri': rotx(-.12 * k), 'telinga_kanan': rotx(-.12 * k)}))
h.klip_kunci('Makan', 5., [(5. * i / 4, p) for i, p in enumerate(b)], extra=makan, periodik=True)
# tidur: rebah pada sisi kanan, kaki terjulur, napas pelan, mata terpejam
def tidur(t):
    n = np.sin(TAU * t / 4.); R = {'pinggul': rotz(1.42) @ rotx(.02), 'punggung': euler((0, .03, .02)), 'dada': euler((-.03, .02 + .012 * n, .03)), 'leher1': euler((.10, -.20, .06)), 'leher2': euler((.08, -.16, .04)), 'kepala': euler((.06, -.10 + .006 * n, .04)), 'rahang': h.mulut(.10 + .10 * max(n, 0))['rahang'], 'telinga_kiri': euler((0, 0, -.55 + .05 * n)), 'telinga_kanan': euler((0, 0, .10))}; T = {'pinggul': np.array([.02, -.515 + .196 + .004 * n, 0]), 'dada': np.array([.005 * n, 0, 0])}
    for q, a in (('kiri', 1.), ('kanan', .35)):
        k = 1 if q == 'kiri' else -1; R['bahu_' + q] = euler((0, 0, -.10 * a * k)); D1, B1 = [x % q for x in h.nd], [x % q for x in h.nb]; g = .015 * n
        for nm, v in zip(D1, ((-.42 * a - .10, 0, (-.36 if q == 'kiri' else .02) + g), (.35 * a + .1, 0, 0), (.45, 0, 0), (.30, 0, 0))): R[nm] = euler(v)
        for nm, v in zip(B1, ((-.30 * a, 0, (-.34 if q == 'kiri' else .02) + g), (.30 * a, 0, 0), (-.18, 0, 0), (.30, 0, 0))): R[nm] = euler(v)
    R.update({'kelopak_atas_' + q: putar(h.kedip_[q], 1.40) for q in SISI}); R.update({'kelopak_bawah_' + q: putar(h.kedip_[q], -.74) for q in SISI}); R['ekor1'] = euler((-.5, -.3, 0)); return h.fk(R, T)
h.tambah_klip('Tidur', 4., tidur)
def uik(t, u, R, T): e = max(jendela(t, .25, 1.05, .12), jendela(t, 1.15, 1.85, .12)); R['rahang'] = h.mulut(1.55 * e * (1 + .08 * np.sin(TAU * 9 * t)))['rahang']; kib(t, u, R, T)
tl = {'telinga_kiri': (-.35, 0, 0), 'telinga_kanan': (-.35, 0, 0)}
h.klip_kunci('Menguik', 2.2, [(0, {}), (.35, {'leher1': -.10, 'leher2': -.10, 'kepala': -.30, **tl}), (1.05, {'leher1': -.08, 'leher2': (-.08, .10, 0), 'kepala': (-.22, .06, 0), **tl}), (1.3, {'leher1': -.10, 'leher2': (-.10, -.06, 0), 'kepala': -.32, **tl}), (2.2, {})], extra=uik); h.simpan('babi')
