# jurus.py - gerakan Chika: Gelombang Suara (dua meriam lengan menembakkan cincin suara, tiga hentakan), Konser Gema (menari dikelilingi batang ekualiser, cincin nada, dan not musik)
from gerak_alat import *; import gerak_alat as GA, efek_jurus as EJ, klip as KL
from efek_kartun import *; from efek_kartun import _balok, _bola
from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan
EFEK_SENDIRI = {}; Z_ = A(0, 0, 1); MJ, MT, BR, PT_ = lin("#ff4fa8"), lin("#ffd3ee"), lin("#4cc9ff"), lin("#ffffff"); NC, NQ, NN = 9, 13, 8; sin, cos, rad = math.sin, math.cos, math.radians
hias = lambda lo=.014, hi=.032: (lambda c: bintang(c, EJ._r.uniform(lo, hi) * 1.3, [MJ, BR, MT][int(EJ._r.integers(3))], 1.0))
def cincin_suara(w0, w1, r=1.0, n=64, lb=.085):
    """gelang suara tegak menghadap +Z, jari-jari 1 m: pita terang, garis tepi, dan gelombang kecil"""
    th = np.linspace(0, TAU, n + 1); L_ = []
    for rr, lw, al, z, w in ((r, lb, .95, 0, w0), (r * .86, lb * .34, .70, -.05, w1), (r * 1.12, lb * .22, .55, .06, w1)): q = rr * (1 + .018 * np.sin(14 * th)); L_.append(EK.pita_efek(np.stack([np.cos(th) * q, np.sin(th) * q, 0 * th + z], 1), lambda p: A(0, 0, 1), np.full(n + 1, lw), w, w, np.full(n + 1, al), 1)); L_.append(EK.pita_efek(np.stack([np.cos(th) * q, np.sin(th) * q, 0 * th + z], 1), lambda p: nrm(A(p[0], p[1], 0)), np.full(n + 1, lw * .55), w, w, np.full(n + 1, al * .8), 1))
    return EK.gab(L_)
def not_musik(w, ganda=False):
    """not balok padat setinggi kira-kira .30 m"""
    L_ = []; ka = elip_jaring((0, 0, 0), (.058, .043, .030), rz(24), 7, 12); g2 = lambda V, d: V + A(*d)
    for x in ((0, .17) if ganda else (0,)): L_ += [(g2(ka[0], (x, 0, 0)), ka[1], w), (*_balok((x + .048, .130, 0), (.0095, .135, .0095), .004), w)]
    if ganda: L_ += [(*_balok((.133, .262, 0), (.0945, .020, .0110), .005, rz(7)), w), (*_balok((.133, .215, 0), (.0900, .012, .0100), .004, rz(7)), w)]
    else: L_ += [(*helai([(.046, .262, 0), (.080, .222, 0), (.105, .180, 0), (.096, .130, 0)], [.004, .016, .012, .001], [.007, .008, .006, .001], lambda _: Z_, 12, 8)[:2], w)]
    return padatkan(L_, .0062, "#2a1636", kuat_=.25)
def bangun_efek():
    EJ.benih(417); E_ = EFEK_SENDIRI; A1, B1 = cincin_suara(MJ, MT), cincin_suara(BR, PT_)
    for i in range(NC): E_[f"efek_cincin_{i + 1}"] = A1 if i % 2 == 0 else B1
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias(), 13, (.03, .22), MJ, .11)
    E_["efek_kejut"] = kejut(MJ, BR, hias(.018, .034), 24); Q_ = balok_suara(); N1, N2, N3 = not_musik("#ff62b0"), not_musik("#58cdf6", True), not_musik("#b48cff")
    for i in range(NQ): E_[f"efek_padat_balok_{i + 1}"] = Q_
    for i in range(NN): E_[f"efek_padat_not_{i + 1}"] = (N1, N2, N3)[i % 3]
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(hias(.012, .026), 32, 1.1, (.1, 2.0), (-.7, 1.4))
bangun_efek()
GN, BK_ = (.95, 1, .92), (.02, .06, .02)
def L(n, a, b, c, s, j=BK_): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x); dua = lambda *a: {**L("kanan", *a), **L("kiri", *a)}
def gelombang_suara():
    """kedua meriam disilangkan di dada, diarahkan ke depan, tiga hentakan; tiap hentakan melepas tiga cincin suara"""
    sl = T_((0, -.060, -.018), (3, 0, 0), (9, 0, 0), kn=KN(-.090, toleh=-22), kr=KR(.080), pd=(1, 0, 6), **dua(66, -30, 40, 104, GN)); bd = lambda dz=0, dy=0, bb=9, sk=10: T_((0, -.105 + dy, .030 + dz), (7, 0, 0), (bb, 0, 0), kn=KN(-.180, toleh=-30, jin=16), kr=KR(.190), pd=(1, 0, 2), **dua(84, 2, 12, sk, GN), rahang=6)
    T0 = (.72, 1.14, 1.56); K = [(0, D0), (.34, sl), (.48, sl), (.66, bd(.016))]
    for i, t in enumerate(T0): K += [(t + .06, bd(-.050, -.012, 2, 30)), (t + .30, bd(.012, .0, 10, 10))]
    K += [(2.05, bd(.0)), (2.40, T_((0, -.045, .012), (3, 0, 0), (4, 0, 0), kn=KN(-.110, toleh=-20, jin=8), kr=KR(.110, y=.012), **dua(34, 24, 6, 44))), (2.8, D0)]
    def cn(i):
        t0 = T0[i // 3] + .075 * (i % 3)
        def f(t, W):
            q = (t - t0) / .95
            if q < 0 or q > 1: return NOL
            z = .62 + 2.9 * (1 - (1 - q) ** 1.5); s = (.13 + .62 * q ** .75) * (1 - .26 * (i % 3)); k = min(1, q / .08) * (1 - naik_(q, .72, 1.0)); return A(0, 1.06 + .03 * sin(9 * q), z), rz(60 * q * (1 if i % 2 else -1)), A(s, s, .8) * (.25 + .75 * k) * (1 if q < .97 else .01)
        return f
    nt = lambda i: (lambda t, W: (lambda q: NOL if q < 0 or q > 1 else (A((-.45, .5, -.2, .32, -.6, .62)[i] * (.5 + q), 1.15 + (.45, .30, .6, .5, .15, .2)[i] * q + .08 * sin(8 * q + i), .8 + 1.5 * q), rz(16 * sin(7 * q + i)) @ ry(20 * sin(5 * q)), .95 * naik_(q, 0, .15) * (1 - naik_(q, .75, 1))))((t - .80 - .21 * i) / 1.1))
    TK.FPS["Gelombang_Suara"] = 60; klip("Gelombang_Suara", 2.8, Kurva(K, 2.8), efek_sendiri={**{f"efek_cincin_{i + 1}": cn(i) for i in range(NC)}, **{f"efek_padat_not_{i + 1}": nt(i) for i in range(6)}, "efek_kejut": cincin([(t, .30, .75) for t in T0], .42), **percik_sekali(lambda W: A(0, 1.06, .66), [(t, 1.7, 1.2) for t in T0], jatuh=.12)})
def konser_gema():
    """menari delapan ketukan (120 bpm): ayun kiri-kanan, tunjuk langit, putar tangan, pose akhir; batang ekualiser naik turun mengikuti ketukan"""
    b = .5; ay = lambda s, dy=0: T_((.052 * s, -.055 + dy, .0), (3, 6 * s, 7 * s), (4, 10 * s, -8 * s), kn=KN(-.010, -.070, toleh=-24, jin=0 if s < 0 else 26), kr=KR(-.010, .070, toleh=24, jin=0 if s > 0 else 26), pd=(1, 0, 0), rahang=12, **(ka(150, 34, 0, 34) if s < 0 else ka(36, 40, 10, 92, GN)), **(ki(150, 34, 0, 34) if s > 0 else ki(36, 40, 10, 92, GN)))
    tg = lambda dy=0: T_((0, -.020 + dy, 0), (0, 0, 0), (-5, 0, 0), kn=KN(-.010, -.080, toleh=-26), kr=KR(-.010, .080, toleh=26), pd=(1, 0, -8), rahang=16, **dua(164, 26, 0, 16)); jk = lambda dy=0: T_((0, -.150 + dy, -.010), (12, 0, 0), (14, 0, 0), kn=KN(-.010, -.080, toleh=-28), kr=KR(-.010, .080, toleh=28), pd=(1, 0, 0), rahang=8, **dua(70, 40, 20, 110, GN)); ak = lambda dy=0: T_((-.040, -.045 + dy, 0), (2, -14, -8), (0, -14, 8), kn=KN(-.030, -.060, toleh=-20), kr=KR(.060, .090, toleh=30, y=.0), pd=(1, 0, -4), rahang=15, **ka(20, 44, -20, 88, GN), **ki(146, 62, 0, 8))
    K = [(0, D0), (.36, jk()), (.5, jk(.010)), (.74, ay(1)), (1.0, ay(1, -.018)), (1.24, ay(-1)), (1.5, ay(-1, -.018)), (1.74, ay(1)), (2.0, ay(1, -.018)), (2.24, ay(-1)), (2.5, ay(-1, -.018)), (2.72, jk()), (2.98, tg()), (3.24, tg(-.016)), (3.44, jk(.03)), (3.72, ak()), (4.40, ak(-.006)), (5.0, D0)]
    rg = np.random.default_rng(6); F = rg.uniform(2.0, 4.0, (NQ, 2)); H = rg.uniform(0, TAU, (NQ, 2)); nd = lambda t: math.exp(-5.5 * ((t - .24) % b)) if t > .24 else 0
    def bl_(i):
        a = -122 + 244 * i / (NQ - 1); th = rad(180 + a * .98); p = A(1.02 * sin(th), 0, 1.02 * cos(th) + .05)
        def f(t, W):
            e = naik_(t, .30 + .018 * abs(i - NQ // 2), .62 + .018 * abs(i - NQ // 2)) * (1 - naik_(t, 4.35, 4.75)); h = .34 + .30 * nd(t) + .20 * abs(sin(F[i, 0] * t * 2 + H[i, 0])) + .16 * abs(sin(F[i, 1] * t * 3.1 + H[i, 1])) + .34 * hidup(t, 2.86, 3.02, 3.3, 3.5) + .30 * hidup(t, 3.62, 3.76, 4.2, 4.4); return (p, ry(180 + a * .98 + 180), A(1.15, max(.02, h * 1.15 * e), 1.15)) if e > .02 else NOL
        return f
    def nt(i):
        a0, r0, y0, v = 360 * i / NN, .62 + .16 * (i % 3), .70 + .16 * (i % 4), .9 + .1 * (i % 2)
        def f(t, W): e = naik_(t, .9 + .10 * i, 1.2 + .10 * i) * (1 - naik_(t, 4.2 + .02 * i, 4.6 + .02 * i)); a = rad(a0 + 62 * t); return (A(r0 * sin(a), y0 + .20 * sin(2.4 * t + i) + .09 * nd(t), r0 * cos(a)), rz(14 * sin(TAU * t + i)), v * e * (1 + .18 * nd(t))) if e > .02 else NOL
        return f
    cn = lambda i: (lambda t, W: (lambda q: NOL if q < 0 or q > 1 else (A(0, .04 + .02 * i, 0), rx(-90), A(.30 + 1.15 * q, .30 + 1.15 * q, .5) * (1 - naik_(q, .7, 1) * .97)))((t - (.5 + .5 * i)) / .62))
    klip("Konser_Gema", 5.0, Kurva(K, 5.0), efek_sendiri={**{f"efek_padat_balok_{i + 1}": bl_(i) for i in range(NQ)}, **{f"efek_padat_not_{i + 1}": nt(i) for i in range(NN)}, **{f"efek_cincin_{i + 1}": cn(i) for i in range(8)}, "efek_kejut": cincin([(2.96, .0, 1.5), (3.70, .0, 1.7)], .7), **percik_sekali(lambda W: A(0, 1.75, .1), [(2.98, 2.6, 2.0), (3.72, 3.0, 2.4)], jatuh=.2), **hujan(2.9, 4.7, .1, turun=.25)})
def gerak():
    from tokoh import UKURAN
    TK.PANDANG.update(Gelombang_Suara=(.75, 1.50), Konser_Gema=(0, 1.35)); klip_siap("Diam", "Jalan", "Lari", "Lompat", "Melambai"); lari_biasa(36, 76, 24); ubah_klip("Melambai", lambda t, k, lama: k.update(rahang=16 * hidup(t, .15, .45, lama - .5, lama - .15))); gelombang_suara(); konser_gema()
