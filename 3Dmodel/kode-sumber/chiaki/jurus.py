# jurus.py - gerakan Chiaki: Bilah Hologram (dua bilah cahaya keluar dari sarung lengan, tiga tebasan berantai lalu tebasan silang), Satelit Biru (layar hologram di lengan kiri, lempeng segi enam berkumpul di langit, berkas cahaya menyorot sasaran di depan)
from gerak_alat import *; import gerak_alat as GT, efek_jurus as EJ
from efek_kartun import *; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, sabit, sabit_waktu, tiang, lembaran
from klip import KEPAL
EFEK_SENDIRI = {}; TS, TM, NL, PT_ = lin("#1fc4d2"), lin("#9ff3f6"), lin("#5f74ff"), lin("#ffffff"); NS, NK = 12, 4; sin, cos, rad = math.sin, math.cos, math.radians
def data(c): r = EJ._r.uniform(.010, .026); return lembaran(r, EJ.Racak(), c, [(-1, -1), (1, -1), (1, 1), (-1, 1)], PT_ if EJ._r.uniform() < .4 else TM, TS, .95, 0) if EJ._r.uniform() < .65 else bintang(c, EJ._r.uniform(.014, .034), TS if EJ._r.uniform() < .7 else NL, 1.0)
def isi_(P_, w, a): P_ = np.array([A(*p) for p in P_]); c = P_.mean(0); n = len(P_); return np.vstack([c, P_]), np.array([(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]), np.tile(np.r_[w, a], (n + 1, 1))
def tepi_(P_, l, w, a=1.0, o=(0, 0, 1)): P_ = np.array([A(*p) for p in list(P_) + [P_[0]]]); q = np.concatenate([np.linspace(P_[i], P_[i + 1], 3)[:-1] for i in range(len(P_) - 1)] + [P_[-1:]]); return EK.pita_efek(q, lambda p: A(*o), np.full(len(q), l), w, w, np.full(len(q), a), 1)
def bilah_cahaya(pj=.60):
    """bilah energi dari pergelangan ke +Y, sisi tajam ke +-X, muka ke +-Z"""
    u = np.linspace(0, 1, 26); lb = np.interp(u, [0, .05, .16, .80, 1], [.018, .034, .038, .030, .001]); P_ = np.stack([.016 * u ** 2, -.02 + pj * u, 0 * u], 1); L_ = []
    for o, k in ((A(0, 0, 1), 1.0), (A(1, 0, 0), .34)): L_ += [EK.pita_efek(P_, lambda p, o=o: o, lb * 1.55 * k + .002, TS, TS, .30 * (1 - .4 * u), 1, 0), EK.pita_efek(P_, lambda p, o=o: o, lb * k + .001, TS, TM, .92 * (1 - .15 * u), 1, 0), EK.pita_efek(P_, lambda p, o=o: o, lb * .38 * k + .0008, PT_, PT_, 1.0 * np.ones(26), 1, 0)]
    return EK.gab(L_)
def segi(r): return [(r * sin(rad(60 * i)), r * cos(rad(60 * i)), 0) for i in range(6)]
def lempeng_segi(): return EK.gab([isi_(segi(.150), TS, .30), tepi_(segi(.158), .0085, TM), tepi_(segi(.118), .0035, PT_, .9), tepi_(segi(.060), .0040, TS, .9), bintang((0, 0, 0), .050, TM, 1.0)])
def layar():
    """layar hologram .44 x .28 m pada bidang XY, muka ke +Z"""
    a, b, c = .22, .14, .030; K = [(-a + c, -b, 0), (a, -b, 0), (a, b - c, 0), (a - c, b, 0), (-a, b, 0), (-a, -b + c, 0)]; L_ = [isi_(K, TS, .26), tepi_(K, .0042, TM), tepi_([(x * 1.045, y * 1.07, -.002) for x, y, _ in K], .0016, TS, .8)]; lk = lambda x, y, r, w, l=.0028: tepi_([(x + r * cos(t), y + r * sin(t), .003) for t in np.linspace(0, TAU, 20, endpoint=False)], l, w, .95)
    L_ += [lk(-.105, .012, .072, TM), lk(-.105, .012, .048, TS), lk(-.105, .012, .018, PT_, .0036), tepi_([(-.185, .012, .003), (-.025, .012, .003)], .0014, TS, .8), tepi_([(-.105, -.068, .003), (-.105, .092, .003)], .0014, TS, .8)]
    for i, h in enumerate((.030, .058, .042, .074, .052, .084, .036)): x = .012 + .026 * i; L_.append(isi_([(x, -.100, .003), (x + .016, -.100, .003), (x + .016, -.100 + h, .003), (x, -.100 + h, .003)], TM if i % 2 else TS, .85))
    for i, l in enumerate((.150, .110, .170, .080)): y = .100 - .022 * i; L_.append(isi_([(.010, y - .0035, .003), (.010 + l, y - .0035, .003), (.010 + l, y + .0035, .003), (.010, y + .0035, .003)], PT_ if i == 0 else TM, .85))
    return EK.gab(L_)
def bangun_efek():
    EJ.benih(907); E_ = EFEK_SENDIRI; B_ = bilah_cahaya(); S_ = sabit(TS, TM, NL, data, lebar=.120); H_ = lempeng_segi()
    for n in ("kanan", "kiri"): E_[f"efek_bilah_{n}"] = B_
    for i in range(NK): E_[f"efek_sabit_{i + 1}"] = S_
    for i in range(NS): E_[f"efek_segi_{i + 1}"] = H_
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(data, 16, (.03, .28), TS, .12)
    E_["efek_layar"] = layar(); E_["efek_berkas"] = tiang(PT_, TM, TS, 3.6); E_["efek_kejut"] = kejut(TS, TM, data, 26); E_["efek_cahaya"] = EK.gab([EK.halo(A(0, 0, 0), .95, TS, .42, 8, 22), EK.halo(A(0, 0, 0), .42, TM, .7, 8, 18)])
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(data, 36, 1.0, (.1, 2.2), (-.8, .9))
bangun_efek()
TB_ = (.03, .06, .02); TUNJUK = (.02, 1.0, .75)
def L(n, a, b, c, s, j=KEPAL, **x): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j, **{f"{k}_{n}": v for k, v in x.items()}}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x); dua = lambda *a, **x: {**L("kanan", *a, **x), **L("kiri", *a, **x)}
def bilah_hologram():
    """merendah sambil menyalakan bilah; tebasan kiri keluar, tebasan kanan miring turun, lalu melompat maju menebas silang dengan kedua bilah"""
    T = 3.1; a0 = T_((0, -.100, -.030), (4, -24, 0), (10, -26, 0), kn=KN(-.150, toleh=-30), kr=KR(.110), pd=(1, 0, 2), **ka(-16, 30, 0, 62), **ki(56, -24, 30, 88)); s1 = T_((.004, -.100, .060), (5, 20, 0), (8, 24, 0), kn=KN(-.150, toleh=-16, jin=18), kr=KR(.230), pd=(1, 0, 2), **ka(-20, 34, 0, 74), **ki(86, 44, 0, 8)); s1b = {**s1, **ki(78, 74, 0, 12), "badan": (8, 32, 0)}
    a2 = T_((-.004, -.080, .070), (2, -12, 0), (2, -26, -4), kn=KN(-.130, toleh=-26, jin=6), kr=KR(.230), pd=(1, 0, 0), **ka(138, 46, 0, 62), **ki(40, 40, 0, 50)); s2 = T_((.006, -.130, .120), (8, 24, 0), (18, 26, 4), kn=KN(-.140, toleh=-6, jin=34), kr=KR(.240), pd=(1, 0, 4), **ka(66, -10, 0, 8), **ki(-10, 40, 0, 46)); s2b = {**s2, **ka(38, -28, 0, 14), "badan": (21, 34, 5)}
    a3 = T_((0, -.170, .060), (8, 0, 0), (14, 0, 0), kn=KN(-.080, toleh=-16), kr=KR(.150), pd=(1, 0, 0), **dua(-18, 34, 0, 60)); lo = T_((0, .140, .180), (2, 0, 0), (-8, 0, 0), kn=(-.03, .200, .10, -4, 0, 24, 1), kr=(.03, .290, .24, 4, 0, 10, 1), pd=(1, 0, 6), lutut_kanan=10, lutut_kiri=14, **dua(150, 36, 0, 46)); s3 = T_((0, -.150, .330), (10, 0, 0), (22, 0, 0), kn=KN(.030, toleh=-10, jin=36), kr=KR(.480), pd=(1, 0, 4), rahang=12, **dua(64, -14, 0, 8)); s3b = {**s3, "geser": (0, -.168, .340), "badan": (25, 0, 0), **dua(24, 26, 0, 16)}
    K = [(0, D0), (.30, a0), (.46, {**a0, "geser": (0, -.108, -.040)}), (.60, s1), (.70, s1b), (.96, a2), (1.08, {**a2, "badan": (0, -30, -5)}), (1.20, s2), (1.30, s2b), (1.56, a3), (1.66, {**a3, "geser": (0, -.180, .066)}), (1.84, lo), (2.00, s3), (2.10, s3b), (2.44, {**s3b, "geser": (0, -.158, .336)}), (2.76, T_((0, -.060, .130), (4, 0, 0), (6, 0, 0), kn=KN(-.030, y=.016, toleh=-14, jin=10), kr=KR(.230, y=.006), **dua(14, 26, 4, 36, (.4, .5, .3)))), (T, D0)]
    def bl(n):
        o, d = NORM[n], ARAH[n]; R0 = np.stack([Z_, d, np.cross(Z_, d)], 1)
        def f(t, W): q = hidup(t, .26, .42, 2.36, 2.60); M = W[f"lengan_bawah_{n}"][:3, :3]; return (W[f"tangan_{n}"][:3, 3] + M @ (o * .040 - d * .030), M @ R0, A(.6 + .4 * q, max(.02, q) * (1 + .02 * sin(70 * t)), 1)) if q > .02 else NOL
        return f
    def sil(t0, m, z=.55, y=1.0): f = sabit_waktu(t0, .36, y, z, m, .86); return f
    depan_ = lambda W: W["badan"][:3, 3] + A(0, .02, .85)
    TK.FPS["Bilah_Hologram"] = 60; klip("Bilah_Hologram", T, Kurva(K, T), efek_sendiri={**{f"efek_bilah_{n}": bl(n) for n in ("kanan", "kiri")}, "efek_sabit_1": sil(.52, -6, .18, 1.20), "efek_sabit_2": sil(1.13, 38, .34, .92), "efek_sabit_3": sil(1.93, 44, .58, .92), "efek_sabit_4": sil(1.95, -44, .58, .92), "efek_kejut": cincin([(.34, 0, .7), (1.20, .25, .9), (2.00, .45, 1.5)], .5), **percik_sekali(depan_, [(.58, 1.0, 1.0), (1.20, 1.6, 1.2), (1.99, 2.5, 1.9)], jatuh=.16)})
Z_ = A(0, 0, 1)
def satelit_biru():
    """membuka layar di lengan kiri, mengetik perintah, lempeng segi enam naik membentuk cincin di langit, menunjuk ke atas lalu ke depan; berkas cahaya turun"""
    T = 4.9; LY = dict(lengan_kiri=(46, 2, 34), siku_kiri=92, tangan_kiri=(0, 0, 0), puntir_kiri=0, jari_kiri=KEPAL); by = lambda dy=0, bd=5: T_((.004, -.050 + dy, 0), (2, 4, 0), (bd, -2, 0), kn=KN(-.090, toleh=-24), kr=KR(.070, toleh=12), kepala=(13, 4, 0)); kt = lambda s=0: dict(lengan_kanan=(50 + 2 * s, 2, 22 + 3 * s), siku_kanan=100 - 7 * s, tangan_kanan=(4 * s, 0, 0), jari_kanan=(.10 + .22 * max(0, s), .55 - .35 * max(0, -s), .35))
    at_ = T_((0, -.030, -.010), (-2, 0, 0), (-7, -8, 2), kn=KN(-.090, toleh=-24), kr=KR(.080, toleh=14), pd=(1, 0, -30), **ka(166, 12, 0, 5, TUNJUK), **ki(10, 30, 0, 66)); tj = lambda dy=0, bb=13: T_((0, -.120 + dy, .090), (7, 16, 0), (bb, 18, 0), kn=KN(-.190, toleh=-14, jin=30), kr=KR(.230), pd=(1, 0, 0), rahang=12, **ka(92, 20, 0, 4, TUNJUK), **ki(-24, 34, 0, 58))
    K = [(0, D0), (.42, {**by(), **LY, **ka(20, 22, 4, 60, TB_)}), (.74, {**by(-.006), **LY, **kt(0)}), (1.95, {**by(-.002), **LY, **kt(0)}), (2.10, {**by(-.020, 9), **LY, **ka(30, 26, 0, 96, TUNJUK)}), (2.46, at_), (2.86, {**at_, "geser": (0, -.022, -.016)}), (3.04, tj()), (3.14, tj(-.014, 16)), (3.90, tj(.004, 12)), (4.40, T_((0, -.045, .030), (3, 2, 0), (4, 0, 0), kn=KN(-.080, toleh=-20, jin=8), kr=KR(.120, y=.010), **dua(20, 24, 4, 40, (.3, .4, .2)))), (T, D0)]
    k0 = Kurva(K, T)
    def f(t):
        k = dict(k0(t)); q = hidup(t, .80, .92, 1.80, 1.94)
        if q > 0: s = sin(TAU * 4.2 * (t - .8)); b = kt(s); [k.__setitem__(n, (np.array(k[n], float) * (1 - q) + np.array(b[n], float) * q) if np.ndim(k[n]) else k[n] * (1 - q) + b[n] * q) for n in ("lengan_kanan", "siku_kanan", "tangan_kanan", "jari_kanan")]; k["lengan_kanan"] = np.array(k["lengan_kanan"]) + A(0, 2.5 * sin(TAU * .9 * t), 2 * cos(TAU * .9 * t)) * q
        return k
    def ly(t, W):
        q = hidup(t, .46, .72, 2.02, 2.24)
        if q < .02: return NOL
        m = (W["tangan_kiri"][:3, 3] + W["lengan_bawah_kiri"][:3, 3]) / 2; p = m + A(-.05, .115, .215); hd = W["kepala"][:3, 3] + A(0, .12, .06); z = nrm(hd - p); x = nrm(np.cross(A(0, 1, 0), z)); return p, np.stack([x, np.cross(z, x), z], 1), A(q, max(.03, naik_(t, .56, .78)) * (1 - .9 * naik_(t, 2.06, 2.24)), 1) * .84
    SX = A(0, 2.75, 2.15)
    def sg(i):
        a0 = TAU * i / NS
        def g(t, W):
            t0 = .95 + .075 * i; q = naik_(t, t0, t0 + .22) * (1 - naik_(t, 4.05 + .02 * i, 4.35 + .02 * i))
            if q < .02: return NOL
            a = a0 + .55 * (t - 1); u = naik_(t, 2.10 + .035 * i, 2.66 + .035 * i); c0 = A(1.02 * sin(a), .55 + .50 * (i % 3) + .05 * sin(3 * t + i), 1.02 * cos(a)); b = a0 - 1.1 * (t - 2.6); c1 = SX + A(.62 * sin(b), .0, .62 * cos(b)); h = c0 + (c1 - c0) * u + A(0, .55 * sin(math.pi * u), 0); d0 = nrm(c0 * A(1, 0, 1)); d = nrm(d0 * (1 - u) + A(0, -1, .001) * u); x = nrm(np.cross(A(0, 1, .01), d)); return h, np.stack([x, np.cross(d, x), d], 1) @ rz(90 * t * u), q * (1 + .55 * u)
        return g
    def br(t, W): q = hidup(t, 3.04, 3.14, 3.80, 4.10); return (A(0, .0, SX[2]), ry(160 * t), A(.35 + 1.25 * q + .10 * sin(40 * t) * q, .82, .35 + 1.25 * q + .10 * sin(40 * t) * q)) if q > .02 else NOL
    def ch(t, W):
        a, b = hidup(t, .46, .80, 2.0, 2.2), hidup(t, 3.02, 3.14, 3.8, 4.1)
        return (A(0, .45, SX[2]), np.eye(3), 1.0 * b) if b > .02 else (W["tangan_kiri"][:3, 3] + A(0, .04, .10), np.eye(3), .16 * a) if a > .02 else NOL
    TK.FPS["Satelit_Biru"] = 60; klip("Satelit_Biru", T, f, efek_sendiri={"efek_layar": ly, **{f"efek_segi_{i + 1}": sg(i) for i in range(NS)}, "efek_berkas": br, "efek_cahaya": ch, "efek_kejut": cincin([(.50, 0, .8), (2.14, 0, 1.2), (3.08, SX[2], 1.5), (3.42, SX[2], 1.7), (3.76, SX[2], 1.3)], .5), **percik_sekali(lambda W: A(0, .35, SX[2]), [(3.08, 4.0, 2.6), (3.50, 4.2, 2.4)], jatuh=-.35), **hujan(3.05, 4.3, SX[2])})
def gerak():
    TK.PANDANG.update(Bilah_Hologram=(.30, 1.35), Satelit_Biru=(.95, 1.85)); klip_siap("Diam", "Siaga", "Jalan", "Lari", "Lompat", "Pukul", "Tendang", "Melambai", "Bicara", "Kena"); lari_biasa(36, 80, 20); bilah_hologram(); satelit_biru()
