# gerak_perisai.py - pedang satu tangan (kanan) dan perisai di lengan bawah kiri: cabut, siaga, tebas, tangkis, hantam perisai, sikap bertahan, sarungkan, jalan dan lari
# Pakai: tokoh_ukuran.py berisi perisai_lokal() -> (pusat perisai terhadap pergelangan kiri, rangka [samping, atas, luar]); di jurus.py: from gerak_perisai import *
from gerak_pedang import *; import gerak_pedang as GP
_c0, _RL = TU.perisai_lokal(); _LO, _HI = LO[:5], HI[:5]
PS = ((.250, -.330, .150), (.92, .02, .40)); PJ = ((.110, -.135, .335), (.10, .04, 1)); PT = ((.045, .000, .385), (-.06, .16, 1)); PD = ((.010, -.080, .470), (-.02, .02, 1)); PB = ((.300, -.250, .090), (.86, .10, .50))      # letak pusat perisai terhadap tengah bahu dan arah muka: samping, siaga, tangkis, dorong, belakang
def cari_perisai(Wb, p, n, x0, awal=False):
    """sudut lengan kiri supaya pusat perisai di p dan mukanya searah n; perisai tetap tegak"""
    n = nrm(A(*n))
    def f(x): M = fk_lengan(Wb, "kiri", np.r_[x, 0, 0, 0, 0]); return np.concatenate([(M[:3, :3] @ _c0 + M[:3, 3] - p) * 60, (M[:3, :3] @ _RL[:, 2] - n) * 9, (x - x0) * (.010 if not awal else .002), (x - A(40, 20, 0, 80, 0)) * .012])
    S = [x0] if not awal else [x0, A(50, 20, 10, 90, 0), A(70, 40, 40, 95, 0), A(20, 30, -20, 60, 0)]; r = min((least_squares(f, np.clip(s, _LO + .01, _HI - .01), bounds=(_LO, _HI), max_nfev=50, x_scale=30.0) for s in S), key=lambda r: r.cost); return r.x
def tameng(K, lagi=None):
    """fungsi 'tambah' untuk susun(): K = [(t, (letak, arah muka), bobot)]; bobot 0 = lengan kiri mengikuti pose"""
    fp, fn, fw = pch([(k[0], k[1][0]) for k in K]), pch([(k[0], k[1][1]) for k in K]), halus([(k[0], k[2]) for k in K]); X = {}
    def g(t, k):
        lagi and lagi(t, k); w = fw(t)
        if w < 1e-3: return
        W = pose_pedang(k); c = (W["badan"] @ np.append((POS["lengan_atas_kanan"] + POS["lengan_atas_kiri"]) / 2 - POS["badan"], 1))[:3]; q = min(X, key=lambda a: abs(a - t)) if X else None; x = cari_perisai(W["badan"], c + fp(t), fn(t), X[q] if X else A(50, 20, 10, 90, 0), awal=not X); X[t] = x; y = ambil_x(k, "kiri"); isi_x(k, "kiri", y * (1 - w) + np.r_[x, 0, 0, 0, y[8]] * w); k["jari_kiri"] = tuple(np.array(k["jari_kiri"], float) * (1 - w) + np.array(GEN) * w)
    return g
DP = P(lengan_kanan=(4, 25, 6), lengan_kiri=(6, 30, 2), siku_kiri=24); KR = lambda dz, dx=.018, y=0, toleh=4, naik=0, jin=0, gt=0: (dx, y, dz, toleh, naik, jin, gt)
SP = dict(g=(0, -.060, .010), pg=(3, -14, 0), bd=(5, -10, 0), kn=(-.024, 0, -.165, -24, 0, 18, 0), kr=KR(.150))                        # siaga: kaki kiri (sisi perisai) di depan
def sp(**x): return T_(**{**SP, **x})
C1 = ((-.250, -.190, .250), (.16, .62, .77), (.05, -.78, .62))                # pedang satu tangan di sisi kanan, ujung ke depan atas
def cabut_p(nama="Cabut_Pedang"):
    K = [(0, DP), (.22, T_((.010, -.030, 0), (2, 6, 0), (3, 4, 0), kr=(.018, .016, -.050, 14, 0, 10, 0), lengan_kanan=(30, 12, 20), siku_kanan=60, lengan_kiri=(6, 34, 0), siku_kiri=26)), (.40, T_((-.006, -.070, .0), (5, 16, 0), (8, 14, 0), kr=(.020, 0, -.150, 22, 0, 14, 0))), (.62, T_((-.004, -.090, .010), (6, 20, 0), (9, 18, 0), kn=(-.018, .020, .040, -6, 6, 0, 0), kr=(.020, 0, -.160, 24, 0, 16, 0))),
         (.84, T_((0, -.105, .050), (6, 16, 0), (9, 28, 0), kn=TK_K(.190, -.018), kr=(.020, 0, -.165, 24, 0, 24, 0))), (1.00, T_((.004, -.110, .060), (5, -10, 0), (6, -16, 0), kn=TK_K(.190, -.018), kr=(.020, 0, -.165, 22, 0, 26, 0))), (1.22, T_((.004, -.100, .050), (4, -14, 0), (5, -20, 0), kn=TK_K(.185, -.018), kr=(.020, 0, -.165, 20, 0, 24, 0))),
         (1.50, T_((0, -.060, .010), (3, -14, 0), (4, -14, 0), kn=(-.020, .030, .010, -12, 0, 10, 0), kr=(.020, 0, -.150, 16, 0, 14, 0))), (1.72, T_((0, -.055, -.006), (3, -14, 0), (4, -12, 0), kn=(-.024, 0, -.165, -24, 0, 6, 0), kr=(.018, .030, .010, 8, 0, 4, 0))), (2.0, sp(g=(0, -.068, .014))), (2.3, sp())]
    p = [S(.40, 0), S(.56, .035), S(.66, .07), S(.86, TU.BIL - .005), B(.92, (.02, -.10, .50), (.98, .02, -.05), (.05, 0, 1)), B(.98, (-.10, -.06, .50), (.35, .10, .95), (-1, 0, .3)), B(1.05, (-.30, .02, .36), (-.72, .30, .62), (-.6, 0, -.8)), B(1.20, (-.38, .05, .24), (-.80, .46, .30), (-.3, -.2, -.9)), B(1.60, (-.30, -.10, .28), (-.20, .80, .56), (-.2, -.6, .76)), B(2.0, *C1), B(2.3, *C1)]
    susun(nama, 2.3, K, p, [(.06, 0), (.36, 1), (2.3, 1)], [(.56, 2.3)], sarung=[(.16, (0, 0)), (.50, (.45, .0)), (.68, (.6, .02)), (.88, (.7, .10)), (1.05, (.5, .05)), (1.45, (0, 0))], jejak=[jj(.885, 1.07)], tambah=tameng([(.05, PS, 0), (.40, PB, 1), (1.05, PB, 1), (1.55, PS, 1), (2.0, PJ, 1), (2.3, PJ, 1)]), efek_sendiri=GP.percik(mulut_sarung, [(.55, .80, .35)]))
def siaga_p(nama="Siaga_Pedang"):
    n = lambda t: sp(g=(.003 * math.cos(TAU * t / 2.6), -.060 - .006 * math.sin(TAU * t / 2.6), .010), bd=(5 + 1.2 * math.sin(TAU * t / 2.6), -10, 0)); T = [0, .65, 1.3, 1.95, 2.6]; s = [0, 1, 0, -1, 0]; q = lambda b: ((C1[0][0], C1[0][1] - .008 * b, C1[0][2]), (.16, .62 + .02 * b, .77), C1[2])
    susun(nama, 2.6, [(t, n(t)) for t in T], [B(t, *q(b)) for t, b in zip(T, s)], [(0, 1)], [(0, 9)], tambah=tameng([(t, ((PJ[0][0], PJ[0][1] - .007 * b, PJ[0][2]), PJ[1]), 1) for t, b in zip(T, s)]), ulang=True, fps=30)
def tebas_p(nama="Tebas"):
    """dua tebasan satu tangan (miring turun, mendatar balik) lalu tusukan, perisai menjaga badan"""
    K = [(0, sp()), (.24, sp(g=(-.010, -.052, -.028), pg=(1, -22, 0), bd=(-2, -20, -2))), (.36, sp(g=(-.002, -.070, .030), pg=(4, -8, 0), bd=(5, -4, 0), kn=(-.022, .030, .020, -14, 6, 10, 0))), (.48, sp(g=(.006, -.115, .110), pg=(8, 16, 0), bd=(15, 18, 3), kn=(-.018, 0, .300, -6, 0, 0, 0), kr=KR(.100, toleh=16, jin=20))), (.62, sp(g=(.008, -.122, .118), pg=(8, 22, 0), bd=(16, 22, 3), kn=(-.018, 0, .300, -6, 0, 0, 0), kr=KR(.100, toleh=16, jin=24))),
         (.80, sp(g=(.006, -.110, .112), pg=(6, 8, 0), bd=(9, 8, 0), kn=(-.018, 0, .300, -6, 0, 0, 0), kr=KR(.100, toleh=16, jin=24))), (.92, sp(g=(-.004, -.115, .115), pg=(6, -16, 0), bd=(8, -22, 0), kn=(-.018, 0, .300, -8, 0, 0, 0), kr=KR(.100, toleh=12, jin=28))), (1.10, sp(g=(-.004, -.100, .130), pg=(4, -22, 0), bd=(5, -26, 0), kn=(-.018, 0, .300, -8, 0, 0, 0), kr=KR(.110, .020, .012, 10, 0, 30, .1))),
         (1.28, sp(g=(0, -.070, .190), pg=(2, -20, 0), bd=(2, -22, 0), kn=(-.018, 0, .300, -10, 0, 8, 0), kr=KR(.330, .020, .030, 6, 6, 4, .1))), (1.42, sp(g=(.004, -.140, .290), pg=(8, 8, 0), bd=(14, 14, 0), kn=(-.020, 0, .300, -16, 0, 34, 0), kr=KR(.500, .020))), (1.66, sp(g=(.004, -.140, .292), pg=(8, 8, 0), bd=(13, 13, 0), kn=(-.020, 0, .300, -16, 0, 34, 0), kr=KR(.500, .020))),
         (1.90, sp(g=(.002, -.090, .150), pg=(4, -8, 0), bd=(6, -6, 0), kn=(-.022, .035, .070, -20, 4, 10, .1), kr=KR(.490, .020, 0, 6, 6, 0, 0))), (2.12, sp(g=(0, -.070, .040), kn=(-.024, 0, -.165, -24, 0, 10, 0), kr=KR(.250, .018, .030, 4, 8, 0, 0))), (2.4, sp())]
    p = [B(0, *C1), B(.16, (-.26, -.02, .10), (-.10, .96, -.05), (.1, .1, .97)), B(.28, (-.24, .10, .02), (-.20, .70, -.68), (.15, .6, .75)), B(.40, (-.14, .08, .34), (-.10, .72, .68), (.35, -.6, .7)), B(.46, (-.02, -.10, .46), (.30, .02, .95), (.55, -.82, -.1)), B(.52, (.10, -.28, .40), (.74, -.46, .48), (.2, -.6, -.75)), B(.62, (.13, -.31, .36), (.82, -.48, .30), (.1, -.35, -.93)),
         B(.80, (.12, -.20, .38), (.97, -.10, .22), (-.15, .1, .98)), B(.865, (-.02, -.13, .50), (.25, .02, .97), (-.97, 0, .25)), B(.93, (-.30, -.08, .40), (-.78, .10, .60), (-.6, .05, -.8)), B(1.05, (-.42, -.04, .20), (-.92, .20, .28), (-.28, 0, -.95)), B(1.28, (-.28, -.14, .04), (.02, .10, .99), (0, -.99, .1)), B(1.34, (-.26, -.13, .16), (.03, .05, .99), (0, -.99, .05)), B(1.42, (-.06, -.08, .56), (.04, .03, .99), (0, -.99, .03)), B(1.66, (-.07, -.09, .55), (.04, .03, .99), (0, -.99, .03)), B(1.92, (-.22, -.16, .30), (.10, .50, .86), (.05, -.86, .5)), B(2.15, *C1), B(2.4, *C1)]
    susun(nama, 2.4, K, p, [(0, 1)], [(0, 9)], jejak=[jj(.34, .54), jj(.795, .96), jj(1.33, 1.44)], tambah=tameng([(0, PJ, 1), (.30, PJ, 1), (.55, PS, 1), (1.05, PS, 1), (1.30, PJ, 1), (1.45, PB, 1), (1.70, PB, 1), (2.1, PJ, 1), (2.4, PJ, 1)]), efek_sendiri=GP.percik(lambda W: ujung_pedang(W, .52), [(.45, .60, .55), (.88, 1.0, .55), (1.40, 1.62, .8)]))
pusat_perisai = lambda W, d=.05: (lambda M: M[:3, 3] + M[:3, :3] @ (_c0 + POS["tangan_kiri"] - POS["lengan_bawah_kiri"] + _RL[:, 2] * d))(W["lengan_bawah_kiri"])
def tangkis(nama="Tangkis"):
    """menahan dua pukulan di perisai: tubuh menyerap, kaki belakang menahan"""
    a = sp(g=(0, -.105, .000), pg=(6, -18, 0), bd=(11, -14, 0), kn=(-.024, 0, -.185, -26, 0, 24, 0), kr=KR(.165)); b = sp(g=(0, -.120, -.050), pg=(3, -20, 0), bd=(2, -18, 0), kn=(-.024, 0, -.185, -26, 0, 14, 0), kr=KR(.165), pd=(1, 0, 6)); K = [(0, sp()), (.20, a), (.34, a), (.40, b), (.62, a), (.90, a), (.96, b), (1.20, a), (1.48, sp()), (1.60, sp())]; ps = lambda g, f=PT: ((f[0][0] + g[0], f[0][1] + g[1], f[0][2] + g[2]), f[1])
    q = (( -.300, -.150, .080), (-.10, .86, .50), (0, -.5, .86)); p = [B(0, *C1), B(.24, *q), B(1.20, *q), B(1.48, *C1), B(1.6, *C1)]
    susun(nama, 1.6, K, p, [(0, 1)], [(0, 9)], tambah=tameng([(0, PJ, 1), (.20, PT, 1), (.34, PT, 1), (.40, ps((.01, -.02, -.055)), 1), (.62, PT, 1), (.90, PT, 1), (.96, ps((-.01, .012, -.060)), 1), (1.20, PT, 1), (1.46, PJ, 1), (1.6, PJ, 1)]), efek_sendiri=GP.percik(pusat_perisai, [(.355, .55, 1.0), (.915, 1.12, 1.15)]))
def hantam(nama="Hantam_Perisai", efek=None):
    """menarik perisai, melangkah, menghantam ke depan; efek(t0) -> efek_sendiri"""
    K = [(0, sp()), (.28, sp(g=(0, -.100, -.050), pg=(4, -28, 0), bd=(8, -30, 0), kn=(-.026, 0, -.180, -28, 0, 14, 0), kr=KR(.130, y=.012, naik=6))), (.40, sp(g=(0, -.095, .040), pg=(6, -20, 0), bd=(12, -22, 0), kn=(-.026, 0, -.180, -26, 0, 30, 0), kr=KR(.260, y=.035, naik=10))), (.50, sp(g=(.002, -.120, .200), pg=(8, 4, 0), bd=(16, 10, 0), kn=(-.026, 0, -.180, -20, 0, 48, 0), kr=KR(.420))), (.80, sp(g=(.002, -.122, .206), pg=(8, 4, 0), bd=(15, 9, 0), kn=(-.026, 0, -.180, -20, 0, 48, 0), kr=KR(.420))), (1.08, sp(g=(0, -.080, .110), kr=KR(.410, naik=4))), (1.30, sp(g=(0, -.066, .030), kn=(-.024, 0, -.165, -24, 0, 22, 0), kr=KR(.260, y=.028, naik=8))), (1.55, sp())]
    q = ((-.330, -.200, -.020), (-.30, .72, .62), (0, -.6, .8)); p = [B(0, *C1), B(.30, (-.300, -.160, .060), (-.15, .85, .50), (0, -.5, .86)), B(.52, *q), B(.85, *q), B(1.30, *C1), B(1.55, *C1)]; t0 = .47; D0 = ((.120, -.140, .240), (.25, .05, .97))
    susun(nama, 1.55, K, p, [(0, 1)], [(0, 9)], tambah=tameng([(0, PJ, 1), (.28, D0, 1), (.40, D0, 1), (.50, PD, 1), (.80, PD, 1), (1.20, PJ, 1), (1.55, PJ, 1)]), efek_sendiri=(efek(t0) if efek else GP.percik(pusat_perisai, [(t0, t0 + .3, 1.6)])))
def bertahan(nama, buat, lama=3.4):
    """kuda-kuda rendah, perisai di depan, pedang di belakang: dasar jurus pelindung. buat() -> efek_sendiri; perisai menghentak pada t .78"""
    a = sp(g=(0, -.150, .020), pg=(7, -16, 0), bd=(10, -12, 0), kn=(-.030, 0, -.210, -30, 0, 34, 0), kr=KR(.180)); n = lambda b: sp(g=(0, -.150 - .004 * b, .020), pg=(7, -16, 0), bd=(10 + b, -12, 0), kn=(-.030, 0, -.210, -30, 0, 34, 0), kr=KR(.180)); K = [(0, sp()), (.40, sp(g=(0, -.040, -.020), pg=(1, -18, 0), bd=(-5, -14, 0), pd=(1, 0, -6))), (.62, sp(g=(0, -.050, -.010), pg=(1, -16, 0), bd=(-4, -12, 0), pd=(1, 0, -4)))] + [(.80, a), (1.10, n(0)), (1.50, n(1)), (1.90, n(-1)), (2.30, n(1)), (2.60, a), (3.05, sp(g=(0, -.080, .010))), (lama, sp())]
    q = ((-.340, -.160, -.020), (-.42, .80, -.42), (-.3, .3, .9)); p = [B(0, *C1), B(.45, (-.24, .06, .20), (-.05, .98, .15), (0, -.15, .98)), B(.62, (-.24, .06, .20), (-.05, .98, .15), (0, -.15, .98)), B(.85, *q), B(2.55, *q), B(3.0, *C1), B(lama, *C1)]; H = ((.100, .080, .300), (.05, .42, .90))
    susun(nama, lama, K, p, [(0, 1)], [(0, 9)], tambah=tameng([(0, PJ, 1), (.42, H, 1), (.62, H, 1), (.79, PD, 1), (2.60, PD, 1), (3.05, PJ, 1), (lama, PJ, 1)]), efek_sendiri=buat())
def sarungkan_p(nama="Sarungkan"):
    K = [(0, sp()), (.22, sp(g=(0, -.050, .0), kn=(-.024, 0, -.165, -24, 0, 6, 0), kr=KR(.030, y=.030))), (.42, T_((0, -.050, -.010), (2, -6, 0), (3, -8, 0), kn=(-.022, .026, -.030, -14, 4, 0, 0), kr=(.020, 0, -.120, 18, 0, 6, 0))), (.66, sg(g=(0, -.060, 0), pg=(3, -4, 0), bd=(5, -8, 0))), (1.0, sg(g=(-.004, -.072, .008), pg=(5, 14, 0), bd=(7, 14, 0))), (1.20, sg(g=(-.004, -.078, .012), pg=(5, 20, 0), bd=(8, 30, 0), pd=(1, 10, 10))), (1.62, sg(g=(-.004, -.072, .006), pg=(4, 14, 0), bd=(6, 10, 0), pd=(1, 8, 10))), (1.86, sg(g=(0, -.060, 0), pg=(3, 10, 0), bd=(4, 6, 0), pd=(1, 2, 5))), (2.12, T_((0, -.040, 0), (2, 8, 0), (3, 0, 0), kn=TK_K(.120, toleh=-8), kr=(.018, .022, -.050, 14, 0, 12, 0), pd=(.6, 0, 2))), (2.34, T_((0, -.026, 0), (1, 7, 0), (3, -3, 0), kn=(-.016, .016, .020, -14, 0, 6, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(.3, 0, 1))), (2.6, DP)]
    Q = kunci_noto(0, C1, 1.0); b = TU.BIL - .005; Q = [S(q[0], min(q[2], b)) if q[1] == "S" else q for q in Q]
    susun(nama, 2.6, K, [B(0, *C1)] + Q, [(0, 1), (1.96, 1), (2.45, 0)], [(0, 1.86)], sarung=[(.50, (0, 0)), (.95, (.6, .06)), (1.20, (.7, .10)), (1.62, (.5, .03)), (1.86, (.3, 0)), (2.3, (0, 0))], tambah=tameng([(0, PJ, 1), (.55, PS, 1), (.90, PB, 1), (1.90, PB, 1), (2.45, PS, 0)]), efek_sendiri=GP.percik(mulut_sarung, [(1.85, 2.0, .30)]))
def jalan_lari_p():
    """lengan kiri membawa perisai di sisi badan, ikut sedikit berayun"""
    klip_siap("Jalan", "Lari")
    for n, dz in (("Jalan", .035), ("Lari", .050)):
        i = next(i for i, k in enumerate(TK.KLIP) if k[0] == n); _, l, f, u, e = TK.KLIP.pop(i); T = np.linspace(0, l, 9); K = [(t, ((PS[0][0], PS[0][1] + (.10 if n == "Lari" else .02), PS[0][2] + (.06 if n == "Lari" else 0) + dz * math.sin(TAU * t / l)), PS[1]), 1) for t in T]; h = tameng(K); N = round(l * 30) + 1; X = []
        for t in np.linspace(0, l, N): k = f(t); k["lengan_kanan"] = tuple(np.array(k["lengan_kanan"]) + (0, 8, 0)); h(t, k); X.append(ambil_x(k, "kiri"))
        X[-1] = X[0]; X = np.array(X)
        def f2(t, f=f, X=X, l=l, N=N): k = f(t); k["lengan_kanan"] = tuple(np.array(k["lengan_kanan"]) + (0, 8, 0)); u = min(t / l * (N - 1), N - 1.0001); i = int(u); isi_x(k, "kiri", X[i] * (1 - u + i) + X[i + 1] * (u - i)); k["jari_kiri"] = GEN; k["sarung"] = (.20, 0); return k
        klip(n, l, f2, u, **e)
def diam_p():
    Diam(); n, l, f, u, e = TK.KLIP.pop()
    def f2(t): k = f(t); b = math.sin(TAU * t / 4); k["lengan_kanan"] = tuple(np.array(DP["lengan_kanan"], float) + (1.2 * b, b, 0)); k["lengan_kiri"] = tuple(np.array(DP["lengan_kiri"], float) + (1.0 * b, .8 * b, 0)); k["siku_kiri"] = DP["siku_kiri"]; k["jari_kiri"] = GEN; return k
    klip("Diam", l, f2, True)
