# jurus.py - gerakan Aurelia: cabut pedang, siaga, tebas, Sayap Cahaya, Cahaya Fajar, sarungkan; efek cahaya keemasan dan sayap
import gerak_pedang as GP; from gerak_pedang import *; import tokoh_ukuran as TU
EFEK_SENDIRI = {}; lin = EK.lin; _r = np.random.default_rng(29); EMAS, KUNING, GADING, BIRU, PUTIH = lin("#ffb93a"), lin("#ffe08a"), lin("#fff6d8"), lin("#6fb4ff"), lin("#ffffff"); GP.WARNA_JEJAK[:] = [lin("#ffe9b0"), lin("#ffc845"), lin("#f09a1c")]

# ---------------------------------------------------------------- bentuk efek
def bintang(c, r, w, a=1.0, kurus=.13):
    L_ = []
    for e1, e2 in ((A(1, 0, 0), A(0, 1, 0)), (A(0, 0, 1), A(0, 1, 0)), (A(1, 0, 0), A(0, 0, 1))):
        q = [A(*c)] + [A(*c) + (e1 * math.cos(i * TAU / 8) + e2 * math.sin(i * TAU / 8)) * (r if i % 2 == 0 else r * kurus) for i in range(8)]; L_.append((np.array(q), np.array([(0, 1 + i, 1 + (i + 1) % 8) for i in range(8)]), np.array([np.r_[PUTIH, a]] + [np.r_[w, a * .15] if i % 2 == 0 else np.r_[PUTIH * .4 + w * .6, a * .9] for i in range(8)])))
    return EK.gab(L_)
def lingkaran(r, w, c, a, y=.012, n=73): t = np.linspace(0, TAU, n); return EK.pita_efek(np.stack([np.cos(t) * r, 0 * t + y, np.sin(t) * r], 1), lambda p: A(0, 1, 0), np.full(n, w), c, c, np.full(n, a), 1)
def bulu(p, d, s, L_, w, c0, c1, a=.92, nv=11):
    """bulu cahaya pipih: pangkal p, arah d, sisi s (melengkung ke arah s)"""
    V, C_ = [], []
    for i in range(nv):
        v = i / (nv - 1); hw = w * min(1, .45 + 2.2 * v) * (1 - v ** 3.2) ** .6 + .0006; m = p + d * L_ * v + s * L_ * .22 * v * v
        for x, al in ((-1, .30), (0, 1.0), (1, .55)): V.append(m + s * x * hw); C_.append(np.r_[c0 * (1 - v) + c1 * v if x else PUTIH * (1 - .80 * v) + c1 * .80 * v, a * al * (1 - .55 * v)])
    return np.array(V), kisi(nv, 3), np.array(C_)
def bangun_efek():
    E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = EK.gab([bintang(d * _r.uniform(.03, .20), _r.uniform(.035, .085), (EMAS, KUNING, BIRU)[k % 3]) for k, d in enumerate(nrm(_r.normal(size=3)) for _ in range(9))] + [EK.halo(A(0, 0, 0), .13, KUNING, .55, 6, 12)])
    for n, sd in SISI:                                                      # sayap cahaya di punggung: tiga lapis bulu
        L_ = []
        for lp, (k, l0, l1, w, c0, c1, dz) in enumerate(((9, 1.05, .50, .075, KUNING, EMAS, 0), (8, .66, .34, .062, EMAS, lin("#ff9c1a"), .015), (6, .38, .22, .050, EMAS, KUNING, .030))):
            for i in range(k): t = i / (k - 1); an = math.radians(72 - 108 * t); d = nrm(A(sd * math.cos(an), math.sin(an), -.22)); s = nrm(np.cross(A(0, 0, sd), d)); s = s if s[1] > 0 else -s; L_.append(bulu(A(sd * (.03 + .16 * (1 - t) * (lp == 0)), .05 * (1 - t) * (lp == 0), dz), d, s, l0 + (l1 - l0) * t, w, c0, c1, .90 - .10 * lp))
        P_ = np.array([A(sd * (.02 + .30 * u), .02 + .26 * u ** .7, .035) for u in np.linspace(0, 1, 14)]); L_.append(EK.pita_efek(P_, lambda p: A(0, 0, 1), np.linspace(.050, .012, 14), PUTIH, KUNING, np.linspace(.95, .5, 14), 1)); E_[f"efek_sayap_{n}"] = EK.gab(L_)
    a = np.radians(np.linspace(-86, 86, 56)); u = np.linspace(0, 1, 56); L_ = []                         # gelombang tegak: sabit cahaya yang melaju ke depan
    for r, w, c0, c1, al, gr in ((1.0, .230, KUNING, EMAS, .78, 4), (1.13, .050, PUTIH, PUTIH, 1.0, 1), (.82, .030, BIRU, KUNING, .8, 1), (1.24, .014, KUNING, GADING, .85, 1)): P_ = np.stack([0 * a, r * np.sin(a), r * np.cos(a) - .55], 1); f = np.sin(np.pi * u) ** .75; L_.append(EK.pita_efek(P_, lambda p: A(1, 0, 0), w * f + .001, c0, c1, al * f ** .5, gr, .12)); L_.append(EK.pita_efek(P_ * A(1, 1, .97), lambda p: nrm(A(0, p[1], p[2] + .55)), w * .45 * f + .001, c0, c1, al * .5 * f ** .5, 1))
    for _ in range(16): b = math.radians(_r.uniform(-75, 75)); r = _r.uniform(.8, 1.15); L_.append(bintang((_r.normal(0, .07), r * math.sin(b), r * math.cos(b) - .55), _r.uniform(.06, .14), (EMAS, KUNING, BIRU)[_r.integers(0, 3)]))
    E_["efek_gelombang"] = EK.gab(L_)
    t = np.linspace(0, 1, 9); L_ = []                                       # tiang cahaya
    for r, c, al in ((.16, PUTIH, .85), (.30, KUNING, .45), (.48, EMAS, .20)):
        for k in range(4): e = A(math.cos(k * math.pi / 4), 0, math.sin(k * math.pi / 4)); P_ = np.stack([0 * t, 3.4 * t, 0 * t], 1); L_.append(EK.pita_efek(P_, lambda p, e=e: nrm(np.cross(e, A(0, 1, 0))), np.full(9, r), c, c, al * (1 - t) ** .7, 1))
    E_["efek_tiang"] = EK.gab(L_)
    L_ = [lingkaran(1.0, .040, EMAS, .7), lingkaran(1.0, .012, PUTIH, .95), lingkaran(.88, .008, KUNING, .8), lingkaran(.42, .010, KUNING, .85)]          # lambang di tanah: bintang empat dan sulur
    for k in range(8):
        b = TAU * k / 8; q = A(math.cos(b), 0, math.sin(b)); r1 = .86 if k % 2 == 0 else .56; P_ = np.array([q * x + A(0, .014, 0) for x in np.linspace(.10, r1, 12)]); w = np.interp(np.linspace(0, 1, 12), [0, .35, 1], [.010, .075 if k % 2 == 0 else .045, .001]); L_.append(EK.pita_efek(P_, lambda p: A(0, 1, 0), w, KUNING, EMAS, np.full(12, .85), 1))
        th = np.linspace(b + .12, b + TAU / 8 - .12, 12); L_.append(EK.pita_efek(np.stack([np.cos(th) * .70, 0 * th + .014, np.sin(th) * .70], 1), lambda p: A(0, 1, 0), np.full(12, .010), KUNING, KUNING, np.sin(np.linspace(.1, math.pi - .1, 12)), 1))
    E_["efek_lambang"] = EK.gab(L_); E_["efek_kejut"] = EK.gab([lingkaran(1.0, .055, EMAS, .6), lingkaran(1.0, .016, PUTIH, .95), lingkaran(.72, .022, KUNING, .6)] + [bintang((math.cos(b) * _r.uniform(.8, 1.05), _r.uniform(.06, .22), math.sin(b) * _r.uniform(.8, 1.05)), _r.uniform(.07, .13), (EMAS, KUNING, BIRU)[k % 3]) for k, b in enumerate(np.arange(14) * TAU / 14)])
    E_["efek_butir"] = EK.gab([bintang((_r.uniform(-.7, .7), _r.uniform(0, 1.9), _r.uniform(-.6, .6)), _r.uniform(.020, .055), (EMAS, KUNING, GADING, BIRU)[k % 4]) for k in range(46)]); E_["efek_silau"] = EK.gab([bintang((0, 0, 0), .55, KUNING, 1.0, .07), EK.halo(A(0, 0, 0), .34, KUNING, .75, 8, 18)])
bangun_efek()

def kilau(di, waktu, s=1.0, tahan=.07):
    def f(i):
        def g(t, W):
            for a, b, z in waktu:
                if a <= t <= b: k = int((t - a) / tahan); return (di(W), acak_R(k * 5 + i), z * s * (1.1 - .7 * (t - a) / max(b - a, .01))) if k % 3 == i else NOL
            return NOL
        return g
    return {f"efek_percik_{i + 1}": f(i) for i in range(3)}
GP.percik = kilau
def sayap(waktu, besar=1.0):
    """sayap cahaya menempel di punggung: membuka pada t0-t1, mengepak, memudar pada t2-t3"""
    def f(sd):
        def g(t, W):
            t0, t1, t2, t3 = waktu
            if not t0 < t < t3: return NOL
            q = float(sst(t, t0, t1)); h = 1 - float(sst(t, t2, t3)); M = W["badan"]; kp = 62 * (1 - q) + 9 * math.sin(5.2 * (t - t0)) * q; return M[:3, 3] + M[:3, :3] @ A(sd * .03, .20, -.145), M[:3, :3] @ ry(sd * (kp + 14)) @ rz(sd * (-30 * (1 - q))), besar * (.25 + .75 * q) * max(h, .02)
        return g
    return dict(efek_sayap_kanan=f(-1), efek_sayap_kiri=f(1))
def cincin(daftar):
    def f(t, W):
        for a, z, s in daftar:
            u = (t - a) / .60
            if 0 <= u <= 1: return A(0, .02, z), ry(50 * u), A(.2 + s * u ** .6, .6 + .8 * u, .2 + s * u ** .6) * (1 if u < .65 else max(.001, (1 - u) / .35))
        return NOL
    return f
def gelombang(t0, lama=.75, z0=.55, z1=3.4, s=1.0):
    def f(t, W): u = (t - t0) / lama; return (A(0, .78 * s, z0 + (z1 - z0) * u ** .85), rz(-8), s * (.55 + .55 * min(1, u * 3)) * (1 if u < .7 else max(.001, (1 - u) / .3))) if 0 <= u <= 1 else NOL
    return f
b_ = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x)
kk = lambda dz, y=0, tl=-4, jin=0, nk=0, gt=0: (-.018, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=16, jin=0, nk=0, gt=0: (.022, y, dz, tl, nk, jin, gt)

def sayap_cahaya():
    """melompat dengan sayap cahaya, melayang sejenak dengan pedang terangkat, lalu menukik menebas"""
    K = [(0, sg()), (.34, b_((0, -.215, -.010), (13, 6, 0), (19, 2, 0), kk(.170, tl=0), ki(-.150, tl=18, jin=26), pd=(1, 0, -6))), (.46, b_((0, -.020, .030), (3, 2, 0), (0, 0, 0), kk(.160, .05, 0, 40, 0, .4), ki(-.100, .03, 14, 46, 0, .3))), (.66, b_((0, .400, .060), (0, 0, 0), (-8, 0, 0), kk(.180, .52, 0, 0, 0, 1), ki(-.060, .38, 8, 0, 0, 1), lutut_kanan=10)), (.92, b_((0, .560, .080), (-5, 0, 0), (-12, 0, 0), kk(.200, .74, 0, 0, 0, 1), ki(-.080, .58, 8, 0, 0, 1), pd=(1, 0, 10))), (1.24, b_((0, .555, .090), (-4, 0, 0), (-10, 0, 0), kk(.200, .72, 0, 0, 0, 1), ki(-.090, .57, 8, 0, 0, 1), pd=(1, 0, 14))),
         (1.38, b_((0, .400, .110), (6, 0, 0), (4, 0, 0), kk(.240, .50, 0, 0, 0, .9), ki(-.100, .42, 8, 0, 0, 1))), (1.50, b_((0, .060, .150), (14, 2, 0), (18, 0, 0), kk(.330, .10, -2, 0, 4, .3), ki(-.120, .09, 12, 20, 0, .6))), (1.57, b_((0, -.210, .160), (14, 6, 0), (24, -2, 0), kk(.360), ki(-.150, 0, 14, 46), pd=(1, 0, 6))), (1.70, b_((0, -.290, .165), (13, 8, 0), (25, -2, 0), kk(.360), ki(-.150, 0, 14, 55), pd=(1, 0, 6))), (2.30, b_((0, -.280, .165), (12, 8, 0), (23, -2, 0), kk(.360), ki(-.150, 0, 14, 53), pd=(1, 0, 3))), (2.62, b_((0, -.120, .110), (5, 2, 0), (8, -4, 0), kk(.300, .016, -4, 4), ki(-.150, 0, 16, 28))), (2.86, sg(g=(0, -.070, .030), kn=TK_K(.190))), (3.2, sg())]
    p = [B(0, *CH), B(.30, (-.05, -.28, .30), (-.10, .20, .97), (0, -.98, .2)), B(.55, (-.02, -.02, .42), (0, .80, .60), (0, -.60, .80)), B(.80, *JODAN), B(1.28, *JODAN), B(1.40, (-.02, .20, .10), (0, .62, -.78), (0, .78, .62)), B(1.48, (-.01, .10, .42), (0, .70, .70), (0, -.7, .7)), B(1.56, (0, -.30, .40), (.01, -.30, .95), (0, -.95, -.3)), B(1.70, (0, -.42, .32), (.01, -.36, .93), (0, -.93, -.36)), B(2.30, (0, -.41, .32), (.01, -.33, .94), (0, -.94, -.33)), B(2.80, *CH), B(3.2, *CH)]
    titik = A(0, 0, .98); uj = lambda W: ujung_pedang(W, .55)
    def lambang(t, W): u = t - 1.55; return (titik, ry(40 * u), .30 + .85 * float(sst(u, 0, .30)) if u < .75 else 1.15 * max(.001, 1 - float(sst(u, .75, 1.10)))) if 0 <= u <= 1.1 else NOL
    susun("Sayap_Cahaya", 3.2, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], jejak=[jj(1.40, 1.57)], efek_sendiri={**kilau(uj, [(.70, 1.30, .9), (1.55, 2.1, 1.3)]), **sayap((.40, .74, 1.75, 2.25), 1.05), "efek_kejut": cincin([(.44, .05, .75), (1.555, .98, 1.45)]), "efek_gelombang": gelombang(1.555, .75, .9, 3.6, .95), "efek_lambang": lambang})
def cahaya_fajar():
    """pedang diangkat ke langit, cahaya fajar berkumpul, sayap membuka, lalu satu tebasan tegak melepaskan gelombang cahaya"""
    J2 = lambda y, m: ((-.02, y, .27), (0, .985, .17), (0, -.17, .985)) if m else None; naik = ((-.020, .165, .270), (0, .985, .170), (0, -.170, .985)); naik2 = ((-.020, .185, .260), (0, .990, .140), (0, -.140, .990))
    K = [(0, sg()), (.30, sg(g=(0, -.085, .000), pg=(4, 4, 0), bd=(8, -2, 0))), (.70, b_((0, -.030, .000), (-1, 2, 0), (-6, 0, 0), kk(.130, tl=-8), ki(-.120, tl=20, jin=6), pd=(1, 0, -24))), (1.90, b_((0, -.022, .004), (-2, 2, 0), (-8, 0, 0), kk(.130, tl=-8), ki(-.120, tl=20, jin=6), pd=(1, 0, -26))), (2.10, b_((0, -.060, -.020), (-1, -2, 0), (-9, -2, 0), kk(.130, tl=-6), ki(-.130, tl=20, jin=10), pd=(1, 0, -6))),
         (2.22, sg(g=(.004, -.050, .120), pg=(0, 4, 0), bd=(-4, 0, 0), kn=(-.016, 0, .130, -6, 0, 24, 0), kr=(.026, .045, .120, 8, 6, 6, .2))), (2.36, sg(g=(.004, -.150, .180), pg=(10, 10, 0), bd=(19, -2, 0), kn=(-.016, 0, .130, -6, 0, 40, 0), kr=(.026, 0, .360, 6, 0, 0, 0))), (2.95, sg(g=(.004, -.150, .182), pg=(10, 10, 0), bd=(18, -2, 0), kn=(-.016, 0, .130, -6, 0, 42, 0), kr=(.026, 0, .360, 6, 0, 0, 0))), (3.20, sg(g=(.002, -.090, .080), kn=(-.016, 0, .135, -6, 0, 18, 0), kr=(.024, .035, .120, 12, 4, 10, .1))), (3.42, sg(g=(0, -.066, .020), kn=TK_K(.145))), (3.7, sg())]
    p = [B(0, *CH), B(.28, (-.04, -.24, .32), (-.06, .72, .69), (0, -.69, .72)), B(.70, *naik), B(1.90, *naik2), B(2.08, *JODAN), B(2.16, *JODAN), B(2.24, (-.02, .20, .16), (0, .85, -.52), (0, .5, .85)), B(2.30, (-.01, .06, .43), (0, .62, .78), (0, -.78, .62)), B(2.36, (0, -.26, .42), (.02, -.10, .99), (0, -.99, -.1)), B(2.46, (0, -.36, .37), (.02, -.22, .97), (0, -.97, -.22)), B(2.95, (0, -.36, .36), (.02, -.20, .97), (0, -.97, -.2)), B(3.40, *CH), B(3.7, *CH)]
    uj = lambda W: ujung_pedang(W, UJ)
    def tiang(t, W): q = float(sst(t, .75, 1.10) * (1 - sst(t, 2.02, 2.24))); return (uj(W) - A(0, .30 * q, 0), ry(50 * t), A(.25 + .60 * q, .2 + .8 * q, .25 + .60 * q) * (1 + .05 * math.sin(26 * t))) if q > .01 else NOL
    def lambang(t, W): q = float(sst(t, .45, 1.0) * (1 - sst(t, 2.20, 2.55))); return (A(0, 0, .05), ry(35 * t), .15 + .95 * q) if q > .01 else NOL
    def butir(t, W): q = float(sst(t, .50, .95) * (1 - sst(t, 2.05, 2.35))); return (A(0, -.35 + .32 * (t - .5), .05), ry(30 * t), .55 + .45 * q) if q > .01 else NOL
    def silau(t, W): q = float(sst(t, .70, 1.0) * (1 - sst(t, 2.05, 2.25))); return (uj(W), rz(40 * t), .35 + .85 * q * (1 + .10 * math.sin(22 * t))) if q > .01 else NOL
    susun("Cahaya_Fajar", 3.7, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], jejak=[jj(2.22, 2.38)], efek_sendiri={**kilau(lambda W: ujung_pedang(W, .55), [(2.34, 2.95, 1.2)]), **sayap((.95, 1.45, 2.65, 3.15), 1.2), "efek_tiang": tiang, "efek_lambang": lambang, "efek_butir": butir, "efek_silau": silau, "efek_gelombang": gelombang(2.33, .85, .7, 4.0, 1.25), "efek_kejut": cincin([(.68, .05, .95), (2.345, .75, 1.25)])})

_pose_dasar = pose_pedang
def pose_aurelia(k):
    """pelindung bahu mengikuti lengan sebagian"""
    W = _pose_dasar(k)
    for n, _ in SISI: W[f"zirah_bahu_{n}"] = M4(campur_putar(W[f"bahu_{n}"][:3, :3], W[f"lengan_atas_{n}"][:3, :3], .55), W[f"zirah_bahu_{n}"][:3, 3])
    return W
def gerak():
    from tokoh import PB_, UKURAN
    siap_pedang(PB_, {}, UKURAN["kaki"], UKURAN["badan"]); GR.pose = pose_aurelia; TK.PINDAH.update(("Cabut_Pedang", "Sarungkan")); diam_(); jalan_lari(); cabut(); siaga(); tebas(); sayap_cahaya(); cahaya_fajar(); sarungkan()
