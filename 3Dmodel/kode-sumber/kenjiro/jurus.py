# jurus.py - gerakan Kenjiro: golok ditarik mendatar dari belakang pinggang, tebasan satu tangan, tiga pisau lempar, dan Tebasan Bara (golok membara, putaran melompat, ledakan api)
from gerak_pedang import *; import gerak_pedang as GP, efek_jurus as EJ, gerak_alat as GA
from efek_jurus import lin, PUTIH, percikan, percik_kilau, lidah, sabit, gelombang, kejut, taburan, cincin, sabit_waktu, gelombang_maju, tahan, garis3
EFEK_SENDIRI = {}; MB, OR, KN_ = lin("#ff3a22"), lin("#ff8a2a"), lin("#ffd27a"); GP.WARNA_JEJAK[:] = [lin("#fff0d8"), lin("#ff9a4a"), lin("#d8301f")]
bara = lambda lo=.010, hi=.024: (lambda c: EJ.bintang(c, EJ._r.uniform(lo, hi), OR if EJ._r.uniform() < .6 else MB, 1.0, .34))
def api(n, r, h, w, y=0.0): return EK.gab([lidah((math.cos(b) * r * EJ._r.uniform(.8, 1.15), y, math.sin(b) * r * EJ._r.uniform(.8, 1.15)), h * EJ._r.uniform(.55, 1.1), w * EJ._r.uniform(.7, 1.2), KN_, MB, .9, (math.cos(b) * r * .35, math.sin(b) * r * .35)) for b in np.arange(n) * TAU / n])
def bangun_efek():
    EJ.benih(97)
    for i in range(3): EFEK_SENDIRI[f"efek_percik_{i + 1}"] = percikan(bara(.014, .034), 13, (.02, .20), OR, .11)
    # api yang menyelimuti bilah: sumbu +Y dari pangkal ke ujung
    L_ = []
    for k in range(13): y = .10 + .42 * k / 12; q = lidah((0, 0, 0), .10 + .05 * EJ._r.uniform(), .026, KN_, MB, .85, (.02 * EJ._r.normal(), .02 * EJ._r.normal())); R = rx(-62 + 124 * (k % 2)) if 0 else rx(28 * (1 if k % 2 else -1)); L_.append((q[0] @ R.T + A(0, y, 0), q[1], q[2]))
    u = np.linspace(0, 1, 16); P_ = np.stack([0 * u, .09 + .46 * u, 0 * u], 1); f = np.sin(np.pi * np.clip(u * .86 + .10, 0, 1)) ** .6; L_ += [EK.pita_efek(P_, lambda p, o=o: o, .040 * f, KN_, MB, .55 * f, 2) for o in (A(1, 0, 0), A(0, 0, 1))]; EFEK_SENDIRI["efek_api_golok"] = EK.gab(L_)
    EFEK_SENDIRI["efek_sabit"] = sabit(OR, MB, KN_, bara(.014, .034)); EFEK_SENDIRI["efek_gelombang"] = gelombang(OR, MB, KN_, bara(.020, .044)); EFEK_SENDIRI["efek_kejut"] = kejut(OR, MB, bara(.016, .034), 24); EFEK_SENDIRI["efek_cincin_api"] = EK.gab([api(17, .95, .42, .10), api(11, .60, .30, .085)]); EFEK_SENDIRI["efek_kolom_api"] = EK.gab([api(9, .16, .95, .16), api(7, .07, 1.35, .14)])
    for i in (1, 2): EFEK_SENDIRI[f"efek_hujan_{i}"] = taburan(bara(.008, .020), 40, .95, (.0, 1.5), (-.6, 1.1))
    # retak tanah membara
    L_ = []
    for b in np.arange(9) * TAU / 9:
        p = A(0, .012, 0); P_ = [p]; a = b + EJ._r.uniform(-.2, .2)
        for k in range(6): a += EJ._r.uniform(-.45, .45); P_.append(P_[-1] + A(math.cos(a), 0, math.sin(a)) * .17 * EJ._r.uniform(.7, 1.2))
        P_ = np.array(P_); L_ += [EK.pita_efek(P_, lambda p: A(0, 1, 0), np.linspace(.045, .004, 7), OR, MB, np.linspace(.85, .4, 7), 1), EK.pita_efek(P_ + A(0, .003, 0), lambda p: A(0, 1, 0), np.linspace(.016, .002, 7), KN_, OR, np.linspace(1, .6, 7), 1)]
    EFEK_SENDIRI["efek_retak"] = EK.gab(L_)
    # pisau lempar yang terbang (padat), ujung ke +Z
    V, T, C_ = [], [], []; n = 0
    for J, w in ((helai([A(0, 0, .0), A(0, 0, .022), A(0, 0, .058), A(0, 0, .118)], [.0062, .0110, .0088, .0005], [.0034, .0040, .0030, .0005], lambda p: A(0, 1, 0), 10, 6, 1.0), "#aeb4c0"), (helai([A(0, 0, -.052), A(0, 0, -.024), A(0, 0, .002)], [.0048, .0060, .0056], [.0048, .0054, .0050], lambda p: A(0, 1, 0), 7, 6, 1.0), "#3a3b42"), (pipa([A(math.cos(a) * .0085, 0, -.062 + math.sin(a) * .0085) for a in np.linspace(0, TAU, 12, endpoint=False)], .0026, m=5, acuan=lambda _: A(0, 1, 0), tutup=True, halus=False), "#6c6e77")): V.append(J[0]); T.append(np.asarray(J[1]) + n); n += len(J[0]); C_.append(np.tile(np.r_[lin(w), 1.0], (len(J[0]), 1)) * np.r_[np.ones(3), 1])
    for i in range(3): EFEK_SENDIRI[f"efek_padat_pisau_{i + 1}"] = (np.vstack(V), np.vstack(T), np.vstack(C_))
    u = np.linspace(0, 1, 8); P_ = np.stack([0 * u, 0 * u, -.07 - .50 * u], 1)
    for i in range(3): EFEK_SENDIRI[f"efek_jejak_pisau_{i + 1}"] = EK.gab([EK.pita_efek(P_, lambda p, o=o: o, .011 * (1 - u) + .0008, KN_, MB, .8 * (1 - u), 1) for o in (A(1, 0, 0), A(0, 1, 0))])
bangun_efek(); GP.percik = lambda di, waktu, s=1.0, tahan=.05: percik_kilau(di, waktu, s, tahan)
KP = (.95, 1, .92); TJ = lambda a, b, c, s, j=KP: dict(lengan_kiri=(a, b, c), siku_kiri=s, jari_kiri=j)
GD = TJ(48, 10, 30, 104); C1 = ((-.215, -.215, .260), (-.10, .46, .88), (0, -.88, .46))                # siaga: golok rendah di kanan depan, kepalan kiri menjaga dagu
SG2 = dict(g=(0, -.080, .010), pg=(4, 14, 0), bd=(9, 8, 0), kn=TK_K(-.150, -.026, toleh=-30, jin=14), kr=(.022, 0, .150, 4, 0, 0, 0), **GD)
def s2(**x): return T_(**{**SG2, **x})
def diam():
    Diam(); n, l, f, u, e = TK.KLIP.pop()
    def f2(t):
        k = f(t); b = math.sin(TAU * t / 4)
        for n_ in ("kanan", "kiri"): k[f"lengan_{n_}"] = (2 + 1.2 * b, 27 + b, 10); k[f"siku_{n_}"] = 30 + 1.5 * b; k[f"jari_{n_}"] = (.42, .52, .30)
        k["pandang"] = (.6, 0, 1); return k
    klip("Diam", l, f2, True)
def cabut_g():
    """tangan kanan ke belakang, golok ditarik mendatar ke kanan, berputar ke depan"""
    K = [(0, D0), (.26, T_((.010, -.036, 0), (3, -8, 0), (5, -14, 2), kn=TK_K(-.050, toleh=-20), kr=(.018, 0, .060, 8, 0, 0, 0), **TJ(20, 18, 16, 66, (.6, .7, .5)))), (.46, T_((.012, -.060, 0), (5, -12, 0), (8, -22, 3), kn=TK_K(-.060, toleh=-22), kr=(.020, 0, .080, 6, 0, 0, 0), **TJ(34, 14, 24, 86))), (.62, T_((.010, -.074, 0), (6, -8, 0), (10, -20, 3), kn=TK_K(-.080, toleh=-24, jin=4), kr=(.020, .010, .100, 6, 4, 0, 0), **TJ(44, 12, 26, 98))),
         (.84, T_((-.006, -.080, .010), (6, 6, 0), (9, -14, 0), kn=TK_K(-.120, toleh=-26, jin=8), kr=(.022, 0, .150, 4, 0, 0, 0), **GD)), (1.05, T_((-.004, -.090, .016), (5, 16, 0), (9, 6, 0), kn=TK_K(-.150, -.026, toleh=-30, jin=16), kr=(.022, 0, .150, 4, 0, 0, 0), **GD)), (1.30, s2(g=(0, -.088, .014))), (1.6, s2())]
    p = [S(.46, 0), S(.54, .02), S(.70, .20), B(.80, (-.44, -.16, -.02), (-.70, .10, -.70), (-.6, -.5, .5)), B(.92, (-.42, -.06, .16), (-.92, .34, .10), (.1, -.35, .93)), B(1.06, (-.30, -.08, .34), (-.56, .56, .60), (.4, -.4, .8)), B(1.24, (-.21, -.21, .28), (-.10, .40, .91), (0, -.91, .40)), B(1.6, *C1)]
    susun("Cabut_Golok", 1.6, K, p, [(.06, 0), (.40, 1), (1.6, 1)], [(.52, 1.6)], jejak=[jj(.74, .98)], efek_sendiri=GP.percik(lambda W: ujung_pedang(W, .3), [(.64, .86, .45)]))
def siaga_g():
    n = lambda t: s2(g=(.003 * math.cos(TAU * t / 2.4), -.080 - .007 * math.sin(TAU * t / 2.4), .010), bd=(9 + 1.4 * math.sin(TAU * t / 2.4), 8, 0)); T = [0, .6, 1.2, 1.8, 2.4]; s = [0, 1, 0, -1, 0]
    susun("Siaga_Golok", 2.4, [(t, n(t)) for t in T], [B(t, (C1[0][0], C1[0][1] - .008 * b, C1[0][2]), (-.10, .46 + .02 * b, .88), C1[2]) for t, b in zip(T, s)], [(0, 1)], [(0, 9)], ulang=True, fps=30)
def tebas_g():
    """tebasan miring naik, balik mendatar, lalu bacokan turun sambil melangkah"""
    K = [(0, s2()), (.22, s2(g=(-.010, -.100, -.020), pg=(4, -18, 0), bd=(9, -28, 0), **TJ(56, 6, 30, 100))), (.32, s2(g=(-.004, -.090, .030), pg=(5, -4, 0), bd=(9, -10, 0), kn=TK_K(-.020, y=.030, toleh=-16, jin=10), **TJ(40, 18, 20, 96))), (.42, s2(g=(.006, -.105, .110), pg=(7, 20, 0), bd=(11, 24, 0), kn=TK_K(.260, toleh=-6), kr=(.022, 0, .080, 14, 0, 26, 0), **TJ(-10, 34, 0, 70))), (.56, s2(g=(.008, -.100, .116), pg=(6, 26, 0), bd=(6, 34, 0), kn=TK_K(.260, toleh=-6), kr=(.022, 0, .080, 14, 0, 30, 0), **TJ(-20, 40, 0, 60))),
         (.74, s2(g=(.004, -.115, .116), pg=(7, 6, 0), bd=(12, 4, 0), kn=TK_K(.260, toleh=-6), kr=(.022, 0, .080, 14, 0, 32, 0), **TJ(-6, 34, 0, 76))), (.84, s2(g=(-.004, -.110, .120), pg=(6, -20, 0), bd=(10, -26, 0), kn=TK_K(.260, toleh=-10), kr=(.024, 0, .080, 10, 0, 36, 0), **TJ(40, 14, 24, 100))), (1.00, s2(g=(-.006, -.085, .130), pg=(3, -26, 0), bd=(4, -32, 0), kn=TK_K(.260, toleh=-10), kr=(.024, .008, .100, 8, 0, 40, .1), **TJ(56, 8, 28, 104))),
         (1.18, s2(g=(-.002, -.030, .180), pg=(-2, -10, 0), bd=(-10, -14, 0), kn=TK_K(.260, toleh=-8), kr=(.024, .050, .280, 6, 8, 0, .3), **TJ(84, 10, 20, 70, (.3, .4, .2)))), (1.34, s2(g=(.004, -.185, .300), pg=(12, 12, 0), bd=(25, 14, 0), kn=TK_K(.260, toleh=-8, jin=40), kr=(.024, 0, .500, 4, 0, 0, 0), **TJ(-24, 36, 0, 66))), (1.62, s2(g=(.004, -.186, .302), pg=(12, 12, 0), bd=(24, 14, 0), kn=TK_K(.260, toleh=-8, jin=40), kr=(.024, 0, .500, 4, 0, 0, 0), **TJ(-26, 38, 0, 62))), (1.92, s2(g=(0, -.100, .160), kn=TK_K(.150, y=.024, toleh=-16, jin=20), kr=(.024, 0, .490, 4, 4, 0, 0))), (2.12, s2(g=(0, -.084, .050), kn=TK_K(-.060, toleh=-24, jin=16), kr=(.022, .026, .300, 4, 6, 0, 0))), (2.35, s2())]
    p = [B(0, *C1), B(.20, (-.36, -.34, .02), (-.52, -.44, -.73), (-.1, -.85, .5)), B(.32, (-.33, -.34, .22), (-.50, -.60, .62), (.7, -.7, -.1)), B(.40, (-.06, -.10, .50), (.28, .10, .95), (.95, .1, -.3)), B(.48, (.13, .06, .38), (.84, .50, .20), (.1, .5, -.86)), B(.60, (.14, .10, .30), (.84, .52, -.14), (.0, .4, -.9)), B(.74, (.12, .00, .36), (.96, .14, .24), (-.2, .1, .97)), B(.80, (-.06, -.08, .50), (.20, .04, .98), (-.97, 0, .2)), B(.87, (-.34, -.10, .38), (-.80, .02, .60), (-.6, .0, -.8)), B(1.00, (-.46, -.06, .14), (-.92, .16, -.20), (.1, 0, -.98)), B(1.18, (-.18, .22, .10), (-.06, .60, -.80), (0, .8, .6)), B(1.25, (-.12, .20, .30), (0, .90, .42), (0, -.42, .9)), B(1.31, (-.06, -.04, .50), (.03, .05, 1), (0, -1, .05)), B(1.37, (-.03, -.32, .38), (.05, -.54, .84), (0, -.84, -.54)), B(1.62, (-.03, -.32, .37), (.05, -.50, .86), (0, -.86, -.5)), B(1.95, (-.17, -.25, .30), (-.04, .20, .97), (0, -.97, .2)), B(2.15, *C1), B(2.35, *C1)]
    susun("Tebas", 2.35, K, p, [(0, 1)], [(0, 9)], jejak=[jj(.27, .50), jj(.72, .92), jj(1.20, 1.38)], efek_sendiri=GP.percik(lambda W: ujung_pedang(W, .50), [(.38, .56, .6), (.80, .98, .6), (1.31, 1.60, .9)]))
def bara_():
    """golok membara: tarikan rendah, lompatan berputar, bacokan yang meledakkan api dari tanah, gelombang bara ke depan"""
    b_ = lambda g, pg, bd, kn, kr, l=(48, 10, 30, 104), **x: T_(g, pg, bd, kn=kn, kr=kr, **TJ(*l), **x); kk = lambda dz, y=0, tl=-10, jin=0, nk=0, gt=0: (-.022, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=10, jin=0, nk=0, gt=0: (.022, y, dz, tl, nk, jin, gt)
    K = [(0, s2()), (.36, b_((-.010, -.140, -.030), (8, -22, 0), (15, -30, 0), kk(-.180, tl=-34, jin=16), ki(.140, tl=2), (64, 4, 30, 92))), (.95, b_((-.012, -.160, -.034), (9, -26, 0), (17, -34, 0), kk(-.180, tl=-36, jin=18), ki(.140, tl=2), (68, 4, 30, 90), pd=(1, 0, 2))), (1.12, b_((0, -.030, .040), (3, -10, 0), (4, -12, 0), kk(-.110, .040, -14, 44, 0, .4), ki(.120, .030, 10, 46, 0, .3), (80, 20, 10, 60))), (1.30, b_((0, .330, .110), (2, 0, 0), (0, 0, 0), kk(.060, .40, 0, 0, 0, 1), ki(.060, .34, 8, 0, 0, 1), (60, 60, 0, 40))), (1.52, b_((0, .480, .160), (-4, 0, 0), (-12, 0, 0), kk(.120, .62, 0, 0, 0, 1), ki(.020, .52, 8, 0, 0, 1), (120, 30, 0, 40))),
         (1.66, b_((0, .420, .200), (4, 0, 0), (4, 0, 0), kk(.180, .54, 0, 0, 0, .9), ki(.000, .44, 8, 0, 0, 1), (110, 24, 0, 40))), (1.80, b_((0, .070, .250), (14, 4, 0), (20, 6, 0), kk(.340, .11, -2, 0, 4, .3), ki(-.020, .10, 12, 20, 0, .6), (10, 40, 0, 50))), (1.88, b_((0, -.215, .270), (14, 10, 0), (27, 10, 0), kk(.410), ki(-.050, 0, 14, 46), (-34, 44, 0, 40), pd=(1, 0, 6))), (2.02, b_((0, -.290, .275), (13, 12, 0), (28, 10, 0), kk(.410), ki(-.050, 0, 14, 54), (-40, 48, 0, 34), pd=(1, 0, 6))), (2.75, b_((0, -.280, .275), (12, 12, 0), (26, 10, 0), kk(.410), ki(-.050, 0, 14, 52), (-36, 46, 0, 38), pd=(1, 0, 3))), (3.10, b_((0, -.130, .180), (6, 12, 0), (12, 8, 0), kk(.390, .010, -6, 6), ki(-.020, .018, 12, 24))), (3.32, b_((0, -.090, .070), (5, 14, 0), (9, 8, 0), kk(.130, .030, -20, 12, 0, .2), ki(.120, 0, 6))), (3.6, s2())]
    p = [B(0, *C1), B(.34, (-.32, -.30, .06), (-.54, -.30, -.78), (-.1, -.93, .35)), B(.95, (-.34, -.30, .02), (-.56, -.28, -.78), (-.1, -.93, .35)), B(1.12, (-.38, -.16, .22), (-.90, .04, .30), (-.3, 0, -.95)), B(1.40, (-.36, -.04, .26), (-.92, .16, .30), (-.33, 0, -.94)), B(1.58, (-.14, .24, .06), (-.02, .56, -.83), (0, .83, .56)), B(1.72, (-.10, .22, .20), (0, .84, .54), (0, -.54, .84)), B(1.80, (-.07, .06, .46), (.02, .40, .92), (0, -.92, .4)), B(1.88, (-.04, -.30, .40), (.03, -.40, .92), (0, -.92, -.4)), B(2.02, (-.03, -.40, .32), (.04, -.46, .89), (0, -.89, -.46)), B(2.75, (-.03, -.39, .32), (.04, -.42, .90), (0, -.9, -.42)), B(3.12, (-.18, -.26, .28), (-.06, .16, .98), (0, -.98, .16)), B(3.38, *C1), B(3.6, *C1)]
    Rl, tm, titik = rangka_lokal("kanan")[0], 1.86, A(-.02, 0, .98); pas = lambda W: (W["pedang_tangan"][:3, 3], W["pedang_tangan"][:3, :3] @ Rl); uj = lambda W: ujung_pedang(W, .50)
    def nyala_(t, W): q = float(sst(t, .42, .85) * (1 - sst(t, 2.35, 2.75))); p_, R = pas(W); return (p_, R @ ry(90 * int(t / .07)), A(1, .55 + .45 * q, 1) * q * (1 + .10 * math.sin(55 * t))) if q > .02 else NOL
    def kolom(t, W): u = (t - tm) / 1.05; return (titik, ry(200 * u), A(.9 + .3 * u, (float(sst(u, 0, .18)) * (1 - .75 * float(sst(u, .35, 1)))) + .01, .9 + .3 * u)) if 0 <= u <= 1 else NOL
    def lingkar_(t, W): u = (t - tm - .04) / 1.0; return (titik, ry(60 * u), A(.15 + .95 * u ** .5, max(.02, 1 - u) * 1.05, .15 + .95 * u ** .5) * (1 if u < .75 else max(.02, (1 - u) / .25))) if 0 <= u <= 1 else NOL
    def retak(t, W): u = (t - tm) / 1.5; return (titik, np.eye(3), A(1, 1, 1) * (.3 + .7 * float(sst(u, 0, .12))) * (1 if u < .7 else max(.02, (1 - u) / .3))) if 0 <= u <= 1 else NOL
    susun("Tebasan_Bara", 3.6, K, p, [(0, 1)], [(0, 9)], arah=[(1.14, 0), (1.62, -360), (3.6, -360)], jejak=[jj(1.12, 1.32), jj(1.30, 1.50), jj(1.68, 1.89)], efek_sendiri={"efek_api_golok": nyala_, "efek_kolom_api": kolom, "efek_cincin_api": lingkar_, "efek_retak": retak, "efek_kejut": cincin([(1.16, .02, .55), (tm, .98, 1.25)], .7), "efek_gelombang": gelombang_maju(tm + .02, .80, 1.05, 3.5, .95, 0), **EJ.hujan(tm, 3.3, .7, turun=-.36), **GP.percik(uj, [(.50, .95, .7), (tm, tm + .5, 1.6)])})
def lempar():
    """mencabut tiga pisau dari sabuk kiri dengan tangan kanan lalu melemparnya menyilang"""
    b = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x); TP = (.80, .95, .85); BK = (.15, .30, .12)
    def R_(a, b_, c, s, j=TP, pu=0): return dict(lengan_kanan=(a, b_, c), siku_kanan=s, jari_kanan=j, puntir_kanan=pu)
    K = [(0, D0), (.32, b((.004, -.050, 0), (4, 14, 0), (9, 20, 0), TK_K(-.060, toleh=-20), (.020, 0, .080, 6, 0, 0, 0), **TJ(14, 26, 6, 50, (.5, .6, .4)), **R_(24, -16, 62, 74, (.3, .5, .3)))), (.46, b((.004, -.060, 0), (5, 18, 0), (11, 26, 0), TK_K(-.070, toleh=-22), (.020, 0, .090, 6, 0, 0, 0), **TJ(16, 28, 4, 52, (.5, .6, .4)), **R_(22, -18, 66, 76))), (.62, b((.0, -.075, -.010), (5, 20, 0), (9, 30, 0), TK_K(-.110, toleh=-26, jin=8), (.022, .012, .130, 4, 6, 0, 0), **TJ(46, 16, 20, 70, (.2, .3, .2)), **R_(62, -8, 60, 108))), (.74, b((-.002, -.085, .070), (6, 2, 0), (10, -4, 0), TK_K(-.150, -.026, toleh=-26, jin=26), (.022, 0, .260, 2, 0, 0, 0), **TJ(20, 34, 0, 60), **R_(78, 22, 20, 62))), (.82, b((-.004, -.095, .100), (7, -10, 0), (12, -20, 0), TK_K(-.150, -.026, toleh=-24, jin=34), (.022, 0, .260, 2, 0, 0, 0), **TJ(-14, 38, 0, 62), **R_(82, 50, 0, 16, BK))),
         (1.02, b((-.004, -.100, .106), (7, -16, 0), (13, -28, 0), TK_K(-.150, -.026, toleh=-24, jin=36), (.022, 0, .260, 2, 0, 0, 0), **TJ(-20, 40, 0, 60), **R_(74, 60, 0, 14, BK))), (1.35, b((-.002, -.085, .080), (5, -8, 0), (9, -14, 0), TK_K(-.140, -.024, toleh=-24, jin=26), (.022, 0, .260, 2, 0, 0, 0), **TJ(4, 28, 4, 56), **R_(30, 34, 0, 36, (.3, .4, .25)))), (1.62, b((0, -.045, .020), (2, 0, 0), (5, -6, 0), TK_K(-.070, toleh=-18, jin=6), (.020, .022, .160, 6, 6, 0, 0), **TJ(6, 22, 6, 40, (.42, .52, .3)), **R_(8, 26, 8, 34, (.42, .52, .3)))), (1.9, D0)]
    t0 = .775; tgn = lambda W: GR.ujung_tangan(W, "kanan", .075, .010); sim = {}
    def pisau(i, jejak_=False):
        a = (-9, 0, 9)[i]; dr = nrm(A(math.sin(math.radians(a)), .010 * (i - 1), math.cos(math.radians(a)))); s_ = nrm(np.cross(A(0, 1, 0), dr)); R0_ = np.stack([s_, np.cross(dr, s_), dr], 1)
        def f(t, W):
            if t0 <= t <= t0 + .62:
                sim.setdefault("p", tgn(W)); u = t - t0; q = min(1, u / .05); return sim["p"] + dr * 6.2 * u + A(0, -.35 * u * u, 0), R0_ @ rz(0), A(1, 1, 1 if not jejak_ else min(1, u / .08) + .01) * (1 if u < .54 else max(.01, (.62 - u) / .08))
            if not jejak_ and .46 <= t < t0:                                # di sela jari sebelum dilempar
                M = W["tangan_kanan"][:3, :3]; d_, pn_ = M @ ARAH["kanan"], M @ JARI["kanan"]["pn"]; z_ = nrm(M @ A(0, 0, 1) * .55 + d_ * .80 + (i - 1) * .22 * pn_); x_ = nrm(np.cross(pn_, z_)); return tgn(W) + pn_ * (i - 1) * .012 - z_ * .02, np.stack([x_, np.cross(z_, x_), z_], 1), .92
            return NOL
        return f
    klip("Lempar_Pisau", 1.9, Kurva(K, 1.9), efek_sendiri={**{f"efek_padat_pisau_{i + 1}": pisau(i) for i in range(3)}, **{f"efek_jejak_pisau_{i + 1}": pisau(i, True) for i in range(3)}, **percik_kilau(tgn, [(.74, .95, .6)])})
def sarungkan_g():
    K = [(0, s2()), (.30, T_((-.004, -.066, .010), (4, 4, 0), (6, -6, 0), kn=TK_K(-.140, toleh=-28, jin=10), kr=(.022, 0, .150, 4, 0, 0, 0), **TJ(34, 16, 22, 84))), (.62, T_((.008, -.064, 0), (5, -10, 0), (9, -20, 3), kn=TK_K(-.100, toleh=-24, jin=4), kr=(.020, .014, .100, 6, 4, 0, 0), pd=(.8, -10, 6), **TJ(24, 18, 18, 72, (.6, .7, .5)))), (.96, T_((.010, -.058, 0), (4, -12, 0), (8, -22, 3), kn=TK_K(-.060, toleh=-22), kr=(.020, 0, .070, 8, 0, 0, 0), pd=(.8, -14, 8), **TJ(16, 20, 14, 60, (.5, .6, .4)))), (1.24, T_((.004, -.040, 0), (2, -4, 0), (5, -14, 1), kn=TK_K(-.050, toleh=-18), kr=(.018, 0, .056, 10, 0, 0, 0), pd=(.5, 0, 2), **TJ(8, 20, 10, 40, (.42, .5, .3)))), (1.6, D0)]
    p = [B(0, *C1), B(.18, (-.32, -.06, .30), (-.62, .52, .58), (.4, -.4, .8)), B(.38, (-.42, -.08, .10), (-.90, .30, -.20), (0, -.4, .9)), B(.56, (-.42, -.18, -.06), (-.40, .06, -.90), (-.3, -.9, .1)), S(.74, .22), S(.92, .03), S(1.00, 0)]
    susun("Sarungkan", 1.6, K, p, [(0, 1), (1.04, 1), (1.42, 0)], [(0, 1.0)], mundur=True, efek_sendiri=GP.percik(lambda W: ujung_pedang(W, .1), [(.98, 1.12, .3)]))
def gerak():
    from tokoh import UKURAN
    siap_pedang(); TK.PINDAH.update(("Cabut_Golok", "Sarungkan")); diam(); klip_siap("Jalan", "Lari", "Pukul", "Tendang", "Lompat"); GA.lari_biasa(38, 78, 20); import pedang as PD; PD.SIKU[0] = 60; cabut_g(); PD.SIKU[0] = 0; siaga_g(); tebas_g(); bara_(); lempar(); PD.SIKU[0] = 60; sarungkan_g(); PD.SIKU[0] = 0
