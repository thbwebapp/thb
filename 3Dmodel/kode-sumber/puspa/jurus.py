# jurus.py - gerakan Puspa: cabut pedang, siaga, tebas, Tebasan Kelopak, Tarian Peoni, sarungkan; semua efek berupa kelopak bunga
import gerak_pedang as GP; from gerak_pedang import *; import tokoh_ukuran as TU
EFEK_SENDIRI = {}; lin = EK.lin; _r = np.random.default_rng(17); MAWAR, MUDA, PUCAT, PERSIK, PUTIH = lin("#f0628e"), lin("#ff9fba"), lin("#ffdbe3"), lin("#ffbf8f"), lin("#ffffff"); GP.WARNA_JEJAK[:] = [lin("#ffd0dc"), lin("#ff7ba4"), lin("#e8437c")]

# ---------------------------------------------------------------- bentuk efek
def kelopak_(c, R, p=.045, l=.032, w0=MAWAR, w1=PUCAT, a=1.0, nu=5, nv=6, lekuk=.35, bulat=False):
    """satu kelopak melengkung; sumbu +Y lokal = ujung berlekuk"""
    V, C_ = [], []
    for i in range(nv):
        v = i / (nv - 1); hw = l * .5 * (math.sin(math.pi * (.10 + .60 * v)) ** .75 if bulat else math.sin(math.pi * min(1, .12 + .80 * v ** .8)) ** .8)
        for j in range(nu): x = 2 * j / (nu - 1) - 1; y = p * (v - (.13 * (1 - abs(x)) ** 1.5 if i == nv - 1 and not bulat else 0) - (.10 * abs(x) ** 2.5 * v ** 3 + .030 * v ** 6 * (1 - math.cos(9 * x)) if bulat else 0)); V.append((x * hw, y, p * lekuk * ((v - .3) ** 2 + .35 * x * x * v))); C_.append(np.r_[w0 * (1 - v) + w1 * v, a])
    return np.array(V) @ np.asarray(R).T + A(*c), kisi(nv, nu), np.array(C_)
def Racak(): return ry(_r.uniform(0, 360)) @ rx(_r.uniform(0, 360)) @ rz(_r.uniform(0, 360))
def pasangan(): return ((MAWAR, PUCAT), (MUDA, PUTIH), (PERSIK, PUCAT))[_r.integers(0, 3)]
def bangun_efek():
    E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = EK.gab([kelopak_(d * _r.uniform(.06, .24), Racak(), _r.uniform(.030, .055), _r.uniform(.022, .038), *pasangan()) for d in (nrm(_r.normal(size=3)) for _ in range(15))] + [EK.halo(A(0, 0, 0), .11, MUDA, .45, 6, 12)])
    a = np.radians(np.linspace(-88, 96, 60)); u = np.linspace(0, 1, 60); Lb = []                          # sabit tebasan mendatar berkelopak
    for r, w, c0, c1, al, gr in ((1.10, .155, PUCAT, MAWAR, .80, 4), (1.18, .026, PUTIH, PUTIH, 1.0, 1), (.97, .020, PERSIK, MUDA, .8, 1), (1.26, .010, MUDA, PUCAT, .8, 1)): P_ = np.stack([-r * np.sin(a), .05 * np.sin(a * 1.5), r * np.cos(a)], 1); f = np.sin(np.pi * u) ** .8; Lb.append(EK.pita_efek(P_, lambda p: nrm(A(p[0] * .25, 1, p[2] * .25)), w * f + .0008, c0, c1, al * f ** .6, gr, .15))
    for _ in range(46): b = math.radians(_r.uniform(-80, 88)); r = _r.normal(1.12, .11); Lb.append(kelopak_((-r * math.sin(b), _r.normal(0, .055), r * math.cos(b)), Racak(), _r.uniform(.035, .070), _r.uniform(.026, .046), *pasangan()))
    E_["efek_sabit"] = EK.gab(Lb); t = np.linspace(0, TAU, 61); Lb = [EK.pita_efek(np.stack([np.cos(t) * r, 0 * t + .012, np.sin(t) * r], 1), lambda p: A(0, 1, 0), np.full(61, w), c, c, np.full(61, al), 1) for r, w, c, al in ((1.0, .050, MAWAR, .55), (1.0, .014, PUTIH, .95), (.74, .020, MUDA, .6))]
    for k in range(30): b = TAU * k / 30 + _r.uniform(-.1, .1); r = _r.uniform(.82, 1.12); Lb.append(kelopak_((math.cos(b) * r, _r.uniform(.03, .16), math.sin(b) * r), Racak(), _r.uniform(.045, .080), _r.uniform(.034, .055), *pasangan()))
    E_["efek_kejut"] = EK.gab(Lb)
    for k in range(2):                                                      # hujan kelopak lembut
        E_[f"efek_hujan_{k + 1}"] = EK.gab([kelopak_((_r.uniform(-1.0, 1.0), _r.uniform(.1, 2.0), _r.uniform(-.7, 1.2)), Racak(), _r.uniform(.030, .050), _r.uniform(.022, .036), *pasangan()) for _ in range(34)])
    n = 90; u = np.linspace(0, 1, n); Lb = []                              # pusaran kelopak: tiga pita melilit naik
    for i in range(3):
        th = TAU * (i / 3 + 1.5 * u); r = .66 - .16 * u + .04 * np.sin(7 * u + i); P_ = np.stack([r * np.sin(th), .06 + 1.62 * u, r * np.cos(th)], 1); w_ = np.sin(np.pi * u) ** .7; Lb.append(EK.pita_efek(P_, lambda p: nrm(A(p[0], 0, p[2])), .055 * w_ + .003, (MAWAR, MUDA, PERSIK)[i], PUCAT, .75 * w_, 3)); Lb.append(EK.pita_efek(P_ * A(1.10, 1, 1.10) + A(0, .10, 0), lambda p: nrm(A(p[0], 0, p[2])), .008 * w_ + .001, PUTIH, MUDA, .95 * w_, 1))
        for _ in range(20): q = _r.uniform(.05, .97); j = int(q * (n - 1)); d = nrm(A(P_[j][0], 0, P_[j][2])); Lb.append(kelopak_(P_[j] + d * _r.normal(.03, .06) + A(0, _r.normal(0, .06), 0), Racak(), _r.uniform(.040, .075), _r.uniform(.030, .050), *pasangan()))
    E_["efek_pusaran_kelopak"] = EK.gab(Lb)
    def mahkota(lapis):                                                     # peoni raksasa: lapisan kelopak dari luar ke dalam; mekar dengan memperlebar skala mendatar
        L_ = []
        for m, (n_, r0, pj, lb, mir, w0, w1) in enumerate(lapis):
            for i in range(n_): az = 360 * i / n_ + 23 * m; R = ry(az) @ rx(90 - mir); L_.append(kelopak_(ry(az) @ A(0, .015 + .012 * m, r0), R @ rx(0), pj, lb, w0 * (.90 if (i + m) % 2 else 1.0), np.clip(w1 * (.93 if (i + m) % 2 else 1.05), 0, 1), .97, 9, 9, -.45, True))
        return L_
    G0, G1 = lin("#e2487a"), lin("#f7a0ae"); Lp = mahkota(((11, .05, .82, .56, 14, G0, lin("#ffd3d6")), (10, .05, .70, .50, 30, G0, lin("#ffc3cb")), (9, .04, .58, .44, 46, G0, G1), (8, .03, .46, .36, 60, G0, lin("#f58ba0")), (6, .02, .32, .26, 74, G0, lin("#f2748f")))); E_["efek_peoni"] = EK.gab(Lp + [EK.bola_(A(0, .10, 0), .075, lin("#ffc95e"), 1.0, 8, 12)] + [EK.bola_(A(math.cos(b) * .085, .16, math.sin(b) * .085), .018, lin("#fff0a8"), 1.0, 5, 7) for b in np.arange(11) * TAU / 11])
    E_["efek_cahaya_peoni"] = EK.gab([EK.halo(A(0, .30, 0), .95, MUDA, .50, 8, 24), EK.halo(A(0, .18, 0), .45, lin("#ffe2a0"), .65, 8, 18)])
bangun_efek()

# ---------------------------------------------------------------- hamburan kelopak menggantikan percikan
def percik_kelopak(di, waktu, s=1.0, tahan=None):
    def f(i):
        simpan = {}
        def g(t, W):
            for q, (a, b, z) in enumerate(waktu):
                b2 = max(b, a + .55)
                if q % 3 == i and a <= t <= b2:
                    if q not in simpan: simpan[q] = di(W)
                    u = (t - a) / (b2 - a); return simpan[q] + A(0, -.10 * u * u, .04 * u), ry(70 * u + 50 * q) @ rx(40 * u), z * s * 1.5 * (.30 + .90 * u ** .5) * (1 if u < .6 else (1 - u) / .4 + .001)
            return NOL
        return g
    return {f"efek_percik_{i + 1}": f(i) for i in range(3)}
GP.percik = percik_kelopak; percik = percik_kelopak
def hujan(t0, t1, z=0.0):
    def f(k):
        def g(t, W): q = float(sst(t, t0, t0 + .5) * (1 - sst(t, t1 - .5, t1))); return (A(.05 * math.sin(2 * t + k), .25 - .34 * (t - t0) - .10 * k, z), ry((26 if k else -20) * (t - t0) + 60 * k), .35 + .65 * q) if t0 < t < t1 and q > .01 else NOL
        return g
    return {f"efek_hujan_{k + 1}": f(k) for k in range(2)}
def cincin(daftar):
    def f(t, W):
        for a, z, s in daftar:
            u = (t - a) / .60
            if 0 <= u <= 1: return A(0, .02, z), ry(60 * u), A(.2 + s * u ** .6, .6 + .8 * u, .2 + s * u ** .6) * (1 if u < .65 else max(.001, (1 - u) / .35))
        return NOL
    return f

def tebasan_kelopak():
    def ef(tk):
        def sabit(t, W):
            if not 1.225 <= t <= 1.75: return NOL
            u = (t - 1.225) / .525; s = (.45 + .72 * float(sst(t, 1.22, 1.34))) * (1 + .14 * u); return A(0, 1.06 - .05 * u, .32), rx(4) @ rz(-7), A(s, s * max(.15, 1 - u ** 2), s) * (1 if u < .72 else max(.001, (1 - u) / .28))
        return {**percik(mulut_sarung, [(.56, 1.0, .35), (1.26, 1.8, .9), (tk - .01, tk + .5, .35)]), "efek_sabit": sabit, "efek_kejut": cincin([(1.24, .40, 1.05)]), **hujan(1.32, 3.3, .35)}
    tebasan_cepat("Tebasan_Kelopak", ef)
def tarian_peoni():
    """dari sikap siaga: putaran rendah dengan pedang terentang, putaran melompat di dalam pusaran kelopak, tebasan turun, lalu peoni raksasa mekar"""
    b_ = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x); kk = lambda dz, y=0, tl=-4, jin=0, nk=0, gt=0: (-.018, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=16, jin=0, nk=0, gt=0: (.022, y, dz, tl, nk, jin, gt)
    d = 1.16; K = [(0, sg()), (.16, sg(g=(-.004, -.075, .000), pg=(4, -6, 0), bd=(6, -14, 0))), (.32, b_((-.006, -.125, .000), (7, -14, 0), (10, -26, 0), kk(.150), ki(-.165, jin=22, tl=18))), (.42, b_((0, -.030, .020), (3, -4, 0), (4, -12, 0), kk(.130, .02, -4, 34, 0, .2), ki(-.120, .03, 14, 40, 0, .3))), (.54, b_((0, .110, .030), (1, 0, 0), (2, -8, 0), kk(.070, .15, 0, 0, 0, .9), ki(-.050, .13, 8, 0, 0, 1))), (.68, b_((0, .020, .040), (4, 4, 0), (6, 0, 0), kk(.110, .05, 0, 20, 0, .3), ki(-.110, .05, 12, 20, 0, .4))), (.77, b_((0, -.130, .060), (8, 12, 0), (13, 12, 0), kk(.190), ki(-.150, jin=30))), (.90, b_((0, -.150, .066), (9, 18, 0), (15, 16, 0), kk(.190), ki(-.150, jin=32)))]
    L0 = [(2.16, b_((0, -.205, .070), (13, 18, 0), (19, 8, 0), kk(.190, tl=2), ki(-.150, tl=20, jin=30))), (2.30, b_((0, -.020, .080), (3, 10, 0), (2, 0, 0), kk(.180, .06, 0, 40, 0, .4), ki(-.090, .03, 14, 46, 0, .3))), (2.50, b_((0, .330, .100), (2, 0, 0), (-2, 0, 0), kk(.160, .42, 0, 0, 0, 1), ki(.000, .34, 8, 0, 0, 1), lutut_kanan=10)), (2.72, b_((0, .470, .120), (-4, 0, 0), (-10, 0, 0), kk(.220, .66, 0, 0, 0, 1), ki(-.040, .52, 8, 0, 0, 1))),
         (2.86, b_((0, .400, .130), (4, 0, 0), (2, 0, 0), kk(.240, .52, 0, 0, 0, .9), ki(-.080, .42, 8, 0, 0, 1))), (3.00, b_((0, .060, .150), (14, 4, 0), (18, 0, 0), kk(.330, .10, -2, 0, 4, .3), ki(-.120, .09, 12, 20, 0, .6))), (3.07, b_((0, -.210, .160), (14, 8, 0), (24, -2, 0), kk(.360), ki(-.150, 0, 14, 46), pd=(1, 0, 6))), (3.18, b_((0, -.300, .165), (13, 10, 0), (26, -2, 0), kk(.360), ki(-.150, 0, 14, 56), pd=(1, 0, 8))),
         (3.90, b_((0, -.290, .165), (12, 10, 0), (24, -2, 0), kk(.360), ki(-.150, 0, 14, 54), pd=(1, 0, 4))), (4.25, b_((0, -.120, .110), (5, 2, 0), (8, -4, 0), kk(.300, .016, -4, 4), ki(-.150, 0, 16, 28)))]
    K += [(t - d, k) for t, k in L0] + [(3.42, sg(g=(0, -.070, .030), kn=TK_K(.190))), (3.75, sg())]
    p = [B(0, *CH), B(.14, (-.16, -.12, .30), (-.40, .60, .66), (-.3, -.6, .7)), B(.30, (-.33, -.13, .20), (-.93, .06, -.10), (.1, 0, 1)), B(.42, (-.35, -.07, .24), (-.93, .06, .34), (-.36, 0, -.93)), B(.70, (-.35, -.07, .24), (-.93, .04, .34), (-.36, 0, -.93)), B(.78, (-.28, -.10, .34), (-.78, .06, .62), (-.62, 0, -.78)), B(.84, (-.02, -.15, .46), (.10, .02, .99), (-.99, 0, .1)), B(.90, (.12, -.18, .32), (.86, -.02, .44), (-.44, 0, .86)), B(1.00, (.10, -.24, .28), (.92, -.14, .30), (-.2, .1, .97))] + \
        [B(t - d, *x) for t, *x in ((2.32, (-.30, -.06, .34), (-.88, .10, .44), (-.45, 0, -.88)), (2.52, (-.34, .0, .28), (-.92, .16, .34), (-.36, 0, -.93)), (2.72, *JODAN), (2.90, (-.02, .20, .10), (0, .62, -.78), (0, .78, .62)), (2.98, (-.01, .10, .42), (0, .70, .70), (0, -.7, .7)), (3.06, (0, -.30, .40), (.01, -.30, .95), (0, -.95, -.3)), (3.18, (0, -.42, .32), (.01, -.36, .93), (0, -.93, -.36)), (3.90, (0, -.41, .32), (.01, -.33, .94), (0, -.94, -.33)))] + [B(3.38, *CH), B(3.75, *CH)]
    uj = lambda W: ujung_pedang(W, .55); tm = 3.05 - d; titik = A(0, .0, 1.02)
    def pusaran(t, W):
        t0, t1 = 2.18 - d, 3.02 - d
        if not t0 <= t <= t1: return NOL
        u = (t - t0) / (t1 - t0); q = float(sst(t, t0, t0 + .28)); h = 1 - float(sst(t, t1 - .16, t1)); return A(0, -.18 + .26 * u, .12) * h + titik * (1 - h), ry(-560 * u), A(.60 + .50 * q, max(.05, q) * (.9 + .25 * u), .60 + .50 * q) * max(h, .02)
    def peoni(t, W):
        u = t - tm
        if not 0 <= u <= 1.45: return NOL
        q = float(sst(u, 0, .42)); k = 1 + .10 * math.sin(math.pi * min(1, u / .42)); h = 1 - float(sst(u, 1.10, 1.45)); return titik, ry(50 * u), A(.16 + .64 * q * k, .45 + .42 * float(sst(u, 0, .22)) - .10 * q, .16 + .64 * q * k) * max(h, .02)
    def cahaya(t, W): u = t - tm; q = float(sst(u, 0, .25) * (1 - sst(u, .85, 1.4))); return (titik, np.eye(3), .4 + .55 * q) if q > .01 else NOL
    susun("Tarian_Peoni", 3.75, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1), (.10, 1), (.22, 0), (2.72 - d - .16, 0), (2.72 - d, 1), (3.75, 1)], arah=[(.40, 0), (.72, -360), (2.20 - d, -360), (2.68 - d, -720), (3.75, -720)], jejak=[jj(.40, .56), jj(.54, .72), jj(.74, .92), jj(2.24 - d, 2.42 - d), jj(2.40 - d, 2.62 - d), jj(2.93 - d, 3.08 - d)],
          efek_sendiri={**percik(uj, [(.46, .9, .8), (.62, 1.1, .8), (.80, 1.3, .8), (1.40, 1.9, .8), (tm, tm + .7, 1.3)]), **hujan(.55, 3.55, .25), "efek_pusaran_kelopak": pusaran, "efek_peoni": peoni, "efek_cahaya_peoni": cahaya, "efek_kejut": cincin([(.72, .05, .62), (2.24 - d, .15, .60), (tm, 1.02, 1.35)])})
def gerak():
    from tokoh import PR_, UKURAN
    siap_pedang(PR_, {f"gantungan_{n}": .02 for n in ("sarung", "tangan")}, UKURAN["kaki"], UKURAN["badan"]); TK.PINDAH.update(("Cabut_Pedang", "Sarungkan")); diam_(); jalan_lari(); cabut(); siaga(); tebas(); tebasan_kelopak(); tarian_peoni(); sarungkan()
