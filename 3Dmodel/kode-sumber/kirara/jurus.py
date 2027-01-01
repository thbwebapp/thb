# jurus.py - gerakan Kirara: cabut, siaga, tebas, sarungkan; Kawanan Branjangan (dua tebasan lalu putaran, kawanan burung cahaya terbang ke depan), Menembus Awan (melesat naik berputar menembus cincin awan, sayap cahaya membuka, menukik menebas)
import gerak_pedang as GP; from gerak_pedang import *; import tokoh_ukuran as TU, efek_jurus as EJ
from efek_kartun import hidup, naik_, rangka_y; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, tiang, pusaran, sabit, sabit_waktu, bulu
from burung import padatkan
EFEK_SENDIRI = {}; lin = EK.lin; BR, LG, EM, GD = lin("#3aa2ff"), lin("#a9e0ff"), lin("#ffcf5a"), lin("#ffffff"); GP.WARNA_JEJAK[:] = [lin("#ffffff"), lin("#8fd2ff"), lin("#2f86e8")]; NB, NA = 6, 9; sin, cos, rad = math.sin, math.cos, math.radians; SX = A(0, 0, 1.15)
def bulu_kecil(c, s=1.0):
    R = EJ.Racak(); return bulu(A(*c) - R[:, 1] * .05 * s, R[:, 1], R[:, 0], .11 * s, .020 * s, LG, BR if EJ._r.uniform() < .6 else EM, .95, 7)
hias = lambda c: bulu_kecil(c, EJ._r.uniform(.6, 1.1)) if EJ._r.uniform() < .55 else bintang(c, EJ._r.uniform(.016, .038), LG if EJ._r.uniform() < .6 else EM, 1.0)
def burung_cahaya():
    """branjangan dari cahaya: badan (muka ke +Z) dan dua sayap terpisah supaya bisa mengepak; bentang +-.5 m"""
    u = np.linspace(0, 1, 18); P_ = np.stack([0 * u, .010 * np.sin(u * math.pi), .17 - .40 * u], 1); lb = np.interp(u, [0, .08, .26, .55, .74, 1], [.002, .026, .046, .034, .016, .046]); B_ = []
    for o in (A(0, 1, 0), A(1, 0, 0)): k = 1 if o[1] else .62; B_ += [EK.pita_efek(P_, lambda p, o=o: o, lb * 1.35 * k + .001, BR, BR, .60 * np.ones(18), 1), EK.pita_efek(P_, lambda p, o=o: o, lb * .8 * k, LG, GD, np.ones(18), 1)]
    B_.append(EK.halo(A(0, 0, .02), .15, BR, .30, 6, 12)); S_ = {}
    for n, sd in SISI:
        L_ = []
        for i, (a, l, w) in enumerate(((16, .46, .038), (-4, .44, .040), (-24, .37, .040), (-44, .28, .038), (-64, .20, .034))): d = A(sd * cos(rad(a)), 0, sin(rad(a))); s = A(sd * sin(rad(a)), 0, -cos(rad(a))); L_.append(bulu(A(sd * .010, 0, .050 - .018 * i), d, s, l, w, GD if i < 2 else LG, BR, .96, 9))
        L_.append(EK.pita_efek(np.array([A(sd * .44 * t, 0, .055 + .075 * sin(t * 2.2)) for t in np.linspace(0, 1, 12)]), lambda p: A(0, 1, 0), np.linspace(.022, .004, 12), GD, LG, np.linspace(1, .7, 12), 1)); S_[n] = EK.gab(L_)
    return EK.gab(B_), S_
def awan_padat(benih):
    """gumpalan awan kartun: bola-bola putih bertumpuk, bawahnya kebiruan"""
    g = np.random.default_rng(benih); J = []
    for i in range(6): a = TAU * i / 6 + g.uniform(-.3, .3); c = A(cos(a) * .15, g.uniform(-.02, .03), sin(a) * .11); r = g.uniform(.085, .120); V, T, _ = elip_jaring(c, (r, r * .86, r), None, 9, 12); k = sst(V[:, 1], -.08, .09)[:, None]; J.append((V, T, lin("#b9daf2") * (1 - k) + lin("#ffffff") * k))
    V, T, _ = elip_jaring(A(0, .055, 0), (.15, .125, .13), None, 10, 14); k = sst(V[:, 1], -.06, .12)[:, None]; J.append((V, T, lin("#b9daf2") * (1 - k) + lin("#ffffff") * k)); return padatkan(J, .0075, "#5f97c8", kuat_=.14)
def bangun_efek():
    EJ.benih(733); E_ = EFEK_SENDIRI; B_, S_ = burung_cahaya()
    for i in range(NB): E_[f"efek_burung_{i + 1}"] = B_; E_[f"efek_kepak_kanan_{i + 1}"] = S_["kanan"]; E_[f"efek_kepak_kiri_{i + 1}"] = S_["kiri"]
    W_ = [awan_padat(k) for k in (3, 8, 15)]
    for i in range(NA): E_[f"efek_padat_awan_{i + 1}"] = W_[i % 3]
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias, 13, (.03, .24), BR, .12)
    for n, sd in SISI:                                                      # sayap cahaya lebar di punggung: tiga lapis bulu
        L_ = []
        for lp, (k, l0, l1, w, c0, c1, dz) in enumerate(((10, 1.10, .46, .070, LG, BR, 0), (8, .70, .32, .060, GD, LG, .015), (6, .40, .20, .050, GD, EM, .030))):
            for i in range(k): t = i / (k - 1); an = rad(66 - 112 * t); d = nrm(A(sd * cos(an), sin(an), -.20)); s = nrm(np.cross(A(0, 0, sd), d)); s = s if s[1] > 0 else -s; L_.append(bulu(A(sd * (.03 + .15 * (1 - t) * (lp == 0)), .05 * (1 - t) * (lp == 0), dz), d, s, l0 + (l1 - l0) * t, w, c0, c1, .92 - .08 * lp, 11))
        E_[f"efek_sayap_{n}"] = EK.gab(L_)
    E_["efek_sabit"] = sabit(BR, LG, EM, hias, lebar=.13); E_["efek_pusar"] = pusaran((BR, GD, LG), hias, 2.2, .62, .34, 1.9, 100, 16); E_["efek_kejut"] = kejut(BR, LG, hias, 24); E_["efek_tiang"] = tiang(GD, LG, BR, 3.4)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(lambda c: bulu_kecil(c, EJ._r.uniform(.8, 1.4)) if EJ._r.uniform() < .75 else hias(c), 34, 1.1, (.1, 2.3), (-.8, 1.0))
bangun_efek()
b_ = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x)
kk = lambda dz, y=0, tl=-4, jin=0, nk=0, gt=0: (-.018, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=16, jin=0, nk=0, gt=0: (.022, y, dz, tl, nk, jin, gt); KR2 = (.020, 0, -.165, 22, 0, 36, 0)
def kawanan():
    """tebasan miring turun, balik mendatar, lalu satu putaran penuh dengan pedang terentang; enam burung cahaya lepas beruntun ke depan"""
    T = 3.3; K = [(0, sg()), (.24, sg(g=(-.008, -.050, -.020), pg=(1, -14, 0), bd=(-2, -12, -2), kn=TK_K(.130, toleh=-8))), (.34, sg(g=(-.004, -.060, .020), pg=(3, -6, 0), bd=(3, -8, 0), kn=(-.016, .030, .210, -4, 8, 0, 0))), (.44, sg(g=(.006, -.115, .110), pg=(8, 18, 0), bd=(16, 14, 3), kn=TK_K(.270), kr=(.020, 0, -.165, 22, 0, 34, 0))), (.58, sg(g=(.008, -.122, .118), pg=(8, 24, 0), bd=(17, 18, 3), kn=TK_K(.270), kr=KR2)),
         (.76, sg(g=(.006, -.110, .112), pg=(6, 6, 0), bd=(9, 4, 0), kn=TK_K(.270), kr=(.022, 0, -.160, 20, 0, 34, 0))), (.86, sg(g=(-.004, -.115, .115), pg=(6, -20, 0), bd=(8, -24, 0), kn=TK_K(.270, toleh=-8), kr=(.024, 0, -.150, 14, 0, 38, 0))), (1.04, sg(g=(-.004, -.150, .110), pg=(8, -24, 0), bd=(10, -26, 0), kn=TK_K(.250, toleh=-8), kr=(.024, 0, -.120, 12, 0, 36, 0))),
         (1.18, b_((0, -.010, .110), (0, 0, 0), (-2, -6, 0), kk(.190, .030, -6, 34, 0, .4), ki(-.060, .030, 12, 40, 0, .4))), (1.34, b_((0, .130, .120), (0, 0, 0), (-3, 0, 0), kk(.140, .175, 0, 0, 0, 1), ki(.060, .215, 8, 0, 0, 1), lutut_kiri=12)), (1.56, b_((0, .110, .130), (0, 0, 0), (0, 0, 0), kk(.150, .150, 0, 0, 0, 1), ki(.050, .180, 8, 0, 0, 1), lutut_kiri=12)), (1.72, b_((0, -.060, .130), (5, 6, 0), (8, 6, 0), kk(.250, .004, -2, 0, 4, .1), ki(-.060, .020, 14, 30, 0, .2))), (1.84, sg(g=(.006, -.175, .150), pg=(9, 16, 0), bd=(14, 18, 0), kn=TK_K(.310), kr=(.022, 0, -.160, 20, 0, 42, 0))), (2.40, sg(g=(.006, -.168, .150), pg=(9, 14, 0), bd=(13, 15, 0), kn=TK_K(.310), kr=(.022, 0, -.160, 20, 0, 40, 0))), (2.74, sg(g=(.002, -.090, .070), kn=(-.016, .016, .210, -4, 4, 0, 0))), (3.0, sg(g=(0, -.066, .020), kn=TK_K(.155))), (T, sg())]
    p = [B(0, *CH), B(.15, (-.10, -.02, .24), (-.06, .97, .22), (0, -.2, .97)), B(.28, (-.17, .08, .08), (-.22, .82, -.52), (.1, .5, .86)), B(.38, (-.08, .07, .34), (-.10, .72, .68), (.35, -.6, .7)), B(.435, (.02, -.12, .43), (.30, .02, .95), (.55, -.82, -.1)), B(.49, (.13, -.33, .32), (.72, -.52, .46), (.2, -.6, -.75)), B(.60, (.15, -.36, .27), (.78, -.55, .28), (.1, -.35, -.93)),
         B(.74, (.13, -.24, .26), (.97, -.10, .20), (-.15, .1, .98)), B(.805, (-.02, -.15, .46), (.25, .02, .97), (-.97, 0, .25)), B(.87, (-.28, -.10, .38), (-.78, .10, .60), (-.6, .05, -.8)), B(.98, (-.37, -.05, .22), (-.92, .22, .30), (-.28, 0, -.95)), B(1.20, (-.38, -.03, .22), (-.93, .18, .32), (-.28, 0, -.95)), B(1.62, (-.38, -.04, .22), (-.94, .12, .32), (-.28, 0, -.95)), B(1.74, (-.20, -.10, .42), (-.55, .06, .83), (-.8, 0, -.5)), B(1.84, (-.02, -.16, .46), (.10, .04, .99), (-.97, 0, .1)), B(2.40, (-.02, -.18, .45), (.08, .06, .99), (-.5, -.8, .1)), B(2.95, *CH), B(T, *CH)]
    def brg(i):
        t0 = (.44, .86, 1.66, 1.74, 1.82, 1.90)[i]; a = rad((-9, 9, 0, 16, -16, 4)[i]); y1 = (1.12, 1.18, 1.15, 1.35, 1.32, 1.58)[i]; lm = 1.05; s0 = (.95, .95, 1.30, 1.0, 1.0, .85)[i]
        def at(t): u = (t - t0) / lm; z = .70 + 3.3 * u ** .9; return A(sin(a) * z, .98 + (y1 - .98) * u + .07 * sin(u * 9 + i), cos(a) * z)
        def st(t):
            u = (t - t0) / lm
            if not 0 < u < 1: return None
            d = nrm(at(min(t + .02, t0 + lm)) - at(t - .0)); x = nrm(np.cross(A(0, 1, 0), d)); R = np.stack([x, np.cross(d, x), d], 1); return at(t), R @ rz(14 * sin(u * 7 + i)), s0 * min(1, u / .14) * (1 if u < .80 else max(.01, (1 - u) / .20))
        def bd(t, W): q = st(t); return q if q else NOL
        def sy(sd): return lambda t, W: (lambda q: (q[0], q[1] @ rz(sd * (12 + 34 * sin(21 * t + i * 1.3))), q[2]) if q else NOL)(st(t))
        return {f"efek_burung_{i + 1}": bd, f"efek_kepak_kanan_{i + 1}": sy(-1), f"efek_kepak_kiri_{i + 1}": sy(1)}
    H = {}; [H.update(brg(i)) for i in range(NB)]; TK.FPS["Kawanan_Branjangan"] = 60
    susun("Kawanan_Branjangan", T, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1), (.66, 1), (.75, 0), (1.80, 0), (2.10, 1), (T, 1)], arah=[(1.10, 0), (1.34, 120), (1.62, 262), (1.84, 360), (T, 360)], jejak=[jj(.31, .50), jj(.735, .89), jj(1.20, 1.78)], efek_sendiri={**H, "efek_sabit": sabit_waktu(1.34, .46, 1.02, .05, 0, 1.0), "efek_kejut": cincin([(.44, .35, .8), (1.20, .05, .9), (1.84, .45, 1.4)], .55), **percik_sekali(lambda W: ujung_pedang(W, .55), [(.44, .9, .8), (.84, 1.3, .8), (1.70, 2.6, 1.3)], jatuh=.12)})
def menembus_awan():
    """merunduk, melesat naik sambil berputar, menembus cincin awan; melayang dengan sayap cahaya dan pedang terangkat; menukik dan menebas"""
    T = 4.3; J1 = ((-.02, .150, .285), (0, .98, .20), (0, -.20, .98)); J2 = ((-.02, .175, .270), (0, .985, .17), (0, -.17, .985)); H1 = 1.10
    K = [(0, sg()), (.40, b_((0, -.225, -.010), (13, 6, 0), (20, 2, 0), kk(.160, tl=0), ki(-.150, tl=18, jin=28), pd=(1, 0, -4))), (.54, b_((0, -.240, -.006), (14, 6, 0), (21, 2, 0), kk(.160, tl=0), ki(-.150, tl=18, jin=30), pd=(1, 0, -8))), (.66, b_((0, -.020, .030), (2, 2, 0), (-2, 0, 0), kk(.140, .05, 0, 40, 0, .4), ki(-.090, .04, 14, 46, 0, .3), pd=(1, 0, -18))), (.84, b_((0, .420, .030), (0, 0, 0), (-5, 0, 0), kk(.050, .470, 0, 0, 0, 1), ki(-.020, .440, 8, 0, 0, 1), pd=(1, 0, -22))), (1.14, b_((0, .940, .030), (0, 0, 0), (-5, 0, 0), kk(.060, 1.010, 0, 0, 0, 1), ki(-.030, .960, 8, 0, 0, 1), pd=(1, 0, -18))), (1.44, b_((0, H1, .030), (-3, 0, 0), (-8, 0, 0), kk(.130, H1 + .140, 0, 0, 0, 1), ki(-.060, H1 + .020, 8, 0, 0, 1), pd=(1, 0, 4), lutut_kanan=10)),
         (1.90, b_((0, H1 + .020, .030), (-4, 0, 0), (-10, 0, 0), kk(.170, H1 + .190, 0, 0, 0, 1), ki(-.070, H1 + .030, 8, 0, 0, 1), pd=(1, 0, 14), lutut_kanan=12)), (2.28, b_((0, H1 + .005, .030), (-4, 0, 0), (-11, 0, 0), kk(.180, H1 + .190, 0, 0, 0, 1), ki(-.080, H1 + .020, 8, 0, 0, 1), pd=(1, 0, 18), lutut_kanan=12)), (2.42, b_((0, H1 - .130, .050), (8, 0, 0), (4, 0, 0), kk(.220, H1 - .050, 0, 0, 0, 1), ki(-.120, H1 - .090, 8, 0, 0, 1), pd=(1, 0, 20))), (2.58, b_((0, .300, .100), (16, 0, 0), (14, 0, 0), kk(.300, .360, 0, 0, 0, 1), ki(-.150, .340, 8, 10, 0, 1), pd=(1, 0, 14))), (2.67, b_((0, .020, .140), (15, 2, 0), (19, 0, 0), kk(.340, .060, -2, 0, 4, .4), ki(-.130, .060, 12, 20, 0, .5))), (2.74, b_((0, -.220, .160), (14, 6, 0), (24, -2, 0), kk(.360), ki(-.150, 0, 14, 46), pd=(1, 0, 6))), (2.86, b_((0, -.295, .165), (13, 8, 0), (25, -2, 0), kk(.360), ki(-.150, 0, 14, 55), pd=(1, 0, 6))), (3.40, b_((0, -.285, .165), (12, 8, 0), (23, -2, 0), kk(.360), ki(-.150, 0, 14, 53), pd=(1, 0, 3))), (3.72, b_((0, -.120, .110), (5, 2, 0), (8, -4, 0), kk(.300, .016, -4, 4), ki(-.150, 0, 16, 28))), (3.98, sg(g=(0, -.070, .030), kn=TK_K(.190))), (T, sg())]
    p = [B(0, *CH), B(.36, (-.05, -.28, .30), (-.10, .20, .97), (0, -.98, .2)), B(.56, (-.05, -.28, .31), (-.08, .30, .95), (0, -.95, .3)), B(.72, (-.02, .02, .40), (0, .88, .47), (0, -.47, .88)), B(.90, *J1), B(1.44, *J2), B(1.90, *J2), B(2.20, *JODAN), B(2.46, *JODAN), B(2.56, (-.02, .20, .10), (0, .62, -.78), (0, .78, .62)), B(2.64, (-.01, .10, .42), (0, .70, .70), (0, -.7, .7)), B(2.72, (0, -.30, .40), (.01, -.30, .95), (0, -.95, -.3)), B(2.86, (0, -.42, .32), (.01, -.36, .93), (0, -.93, -.36)), B(3.40, (0, -.41, .32), (.01, -.33, .94), (0, -.94, -.33)), B(3.92, *CH), B(T, *CH)]
    def awn(i):
        a = TAU * i / NA
        def f(t, W):
            if .84 < t < 2.5: q = hidup(t, .84, 1.02, 2.05, 2.45); r = .40 + .62 * naik_(t, 1.06, 1.60) + .10 * (t - 1.0); return A(sin(a) * r, 2.02 + .04 * sin(3 * t + i) - .05 * (t - 1), cos(a) * r), ry(math.degrees(a)), A(1.05, .95, 1.05) * max(.02, q)
            if 2.72 < t < 3.9: u = (t - 2.72) / 1.18; r = .30 + 1.05 * u ** .5; return SX + A(sin(a) * r, .10 + .16 * u, cos(a) * r), ry(math.degrees(a) + 30 * u), max(.02, .95 * min(1, u / .10) * (1 if u < .45 else max(.02, 1 - (u - .45) / .55)))
            return NOL
        return f
    def syp(sd):
        def g(t, W):
            t0, t1, t2, t3 = 1.20, 1.56, 2.80, 3.30
            if not t0 < t < t3: return NOL
            q = float(sst(t, t0, t1)); h = 1 - float(sst(t, t2, t3)); lp = float(sst(t, 2.34, 2.52)); M = W["badan"]; kp = 62 * (1 - q) + 13 * sin(7.5 * (t - t0)) * q * (1 - lp) + 34 * lp; return M[:3, 3] + M[:3, :3] @ A(sd * .03, .22, -.150), M[:3, :3] @ ry(sd * (kp + 12)) @ rz(sd * (-30 * (1 - q) + 22 * lp)), (.25 + .80 * q) * max(h, .02)
        return g
    def psr(t, W): q = hidup(t, .58, .76, 1.36, 1.66); y = W["pinggul"][1, 3]; return (A(0, max(0, y - 1.15), .03), ry(-760 * t), A(.55 + .45 * q, max(.02, q), .55 + .45 * q)) if q > .02 else NOL
    def tg(t, W): q = hidup(t, 2.72, 2.80, 3.02, 3.42); return (SX, ry(160 * t), A(.25 + .85 * q, .9, .25 + .85 * q)) if q > .02 else NOL
    uj = lambda W: ujung_pedang(W, UJ); TK.FPS["Menembus_Awan"] = 60
    susun("Menembus_Awan", T, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], arah=[(.64, 0), (1.36, 1080), (T, 1080)], jejak=[jj(2.56, 2.74)], efek_sendiri={**{f"efek_padat_awan_{i + 1}": awn(i) for i in range(NA)}, "efek_sayap_kanan": syp(-1), "efek_sayap_kiri": syp(1), "efek_pusar": psr, "efek_tiang": tg, "efek_kejut": cincin([(.60, .03, 1.0), (2.73, SX[2], 1.7), (2.95, SX[2], 1.5)], .6), **percik_sekali(uj, [(1.08, 1.9, 1.5), (1.95, 2.4, .9), (2.73, 3.6, 2.0)], jatuh=.14), **hujan(2.7, 4.2, .6)})

_pose_dasar = pose_pedang
def pose_kirara(k):
    """pelindung bahu bulu mengikuti lengan sebagian"""
    W = _pose_dasar(k)
    for n, _ in SISI: W[f"zirah_bahu_{n}"] = M4(campur_putar(W[f"bahu_{n}"][:3, :3], W[f"lengan_atas_{n}"][:3, :3], .55), W[f"zirah_bahu_{n}"][:3, 3])
    return W
def gerak():
    from tokoh import PB_, UKURAN
    siap_pedang(PB_, {"rumbai_sarung": .02, "selempang_1_1": .008, "selempang_1_2": .008, "selempang_2_1": .010, "selempang_2_2": .010}, UKURAN["kaki"], UKURAN["badan"]); GR.pose = pose_kirara; TK.PINDAH.update(("Cabut_Pedang", "Sarungkan")); TK.PANDANG.update(Kawanan_Branjangan=(1.0, 1.65), Menembus_Awan=(.35, 1.75)); diam_(); jalan_lari(); klip_siap("Lompat", "Melambai", "Bicara", "Kena"); cabut(); siaga(); tebas(); kawanan(); menembus_awan(); sarungkan()
