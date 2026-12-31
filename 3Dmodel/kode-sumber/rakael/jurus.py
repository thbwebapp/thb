# jurus.py - gerakan Rakael: pedang bersarung dua tangan; Tebasan Angin = tebasan kilat berpusar angin; Elang Badai = elang dari cahaya angin yang menukik mengikuti bacokan
from gerak_pedang import *; import gerak_pedang as GP, efek_jurus as EJ
from efek_jurus import lin, PUTIH, bintang, lingkaran, kejut, percikan, percik_kilau, percik_sekali, pusaran, sabit, taburan, cincin, hujan, sabit_waktu, tahan, bulu, garis3
from gerak_alat import lari_biasa
EFEK_SENDIRI = {}; HJ, TK_, KN_, MD = lin("#45d98a"), lin("#38b8a8"), lin("#ffe39a"), lin("#b8ffd8"); GP.WARNA_JEJAK[:] = [lin("#ffffff"), lin("#7fe8b0"), lin("#2fa878")]
DN = [(0, -.95), (.20, -.45), (.30, .10), (.20, .60), (0, 1.0), (-.20, .60), (-.30, .10), (-.20, -.45)]
hias = lambda lo=.018, hi=.040: (lambda c: EJ.lembaran(EJ._r.uniform(lo, hi), EJ.Racak(), c, DN, MD, HJ, .95) if EJ._r.uniform() < .7 else bintang(c, EJ._r.uniform(.012, .026), KN_, 1.0))
def bangun_efek():
    EJ.benih(83)
    for i in range(3): EFEK_SENDIRI[f"efek_percik_{i + 1}"] = percikan(hias(.016, .034), 10, (.03, .20), HJ, .10)
    EFEK_SENDIRI["efek_sabit"] = sabit(HJ, TK_, MD, hias(), lebar=.170); EFEK_SENDIRI["efek_kejut"] = kejut(HJ, TK_, hias(.018, .034), 20); EFEK_SENDIRI["efek_pusaran"] = pusaran((HJ, TK_, MD), hias(.018, .038), per=13)
    for i in (1, 2): EFEK_SENDIRI[f"efek_hujan_{i}"] = taburan(hias(.014, .030), 28, 1.0, (.1, 2.0), (-.8, 1.1))
    # elang angin: terbang ke +Z, bentang sayap sepanjang X; sayap terpisah supaya mengepak
    def pt(P_, w, c0, c1, a, ac): u = np.linspace(0, 1, 14); q = kurva(P_, 14); return EK.pita_efek(q, lambda p: A(*ac), np.interp(u, np.linspace(0, 1, len(w)), w), c0, c1, np.full(14, a), 2)
    L_ = [pt([(0, .02, -.34), (0, .03, -.10), (0, .04, .12), (0, .05, .26)], [.020, .085, .075, .030], PUTIH, HJ, .85, ac) for ac in ((1, 0, 0), (0, 1, 0))] + [EK.halo(A(0, .06, .29), .060, MD, .7, 6, 14), EK.halo(A(0, .03, .02), .15, HJ, .22, 7, 16), pt([(0, .055, .30), (0, .045, .36), (0, .015, .395)], [.022, .015, .001], KN_, KN_, 1.0, (1, 0, 0)), pt([(0, .055, .30), (0, .045, .36), (0, .015, .395)], [.020, .013, .001], KN_, KN_, 1.0, (0, 1, 0))] + [bintang((s * .026, .072, .315), .022, KN_, 1.0, .3) for s in (-1, 1)]
    for b in (-34, -20, -7, 7, 20, 34): L_.append(bulu(A(0, .02, -.28), nrm(A(math.sin(math.radians(b)), .02, -math.cos(math.radians(b)))), nrm(A(math.cos(math.radians(b)), 0, math.sin(math.radians(b)))) * (1 if b > 0 else -1), .34, .034, MD, TK_, .85))
    EFEK_SENDIRI["efek_elang"] = EK.gab(L_)
    for n, s in (("kanan", -1), ("kiri", 1)):
        L_ = [pt([(0, 0, .05), (s * .22, .05, .13), (s * .46, .05, .10), (s * .70, .01, -.04)], [.060, .070, .055, .010], PUTIH, HJ, .85, (0, .2, -1)), pt([(0, 0, .0), (s * .24, .04, .03), (s * .44, .03, .0)], [.080, .090, .050], MD, TK_, .6, (0, .1, -1))]
        for i in range(9): u = i / 8; p = A(s * (.10 + .56 * u), .035 * (1 - u), .03 - .05 * u * u); b = math.radians(8 + 70 * u ** 1.5); d = nrm(A(s * math.sin(b), -.02, -math.cos(b))); L_.append(bulu(p, d, nrm(A(s * math.cos(b), 0, math.sin(b))) * .8, .30 + .16 * u, .040, MD, HJ if i % 2 else TK_, .88))
        EFEK_SENDIRI[f"efek_sayap_{n}"] = EK.gab(L_)
bangun_efek(); GP.percik = lambda di, waktu, s=1.0, tahan=.05: percik_kilau(di, waktu, s, tahan)
def tebasan_angin():
    ef = lambda tk: {**GP.percik(mulut_sarung, [(.56, 1.0, .5), (tk - .01, tk + .4, .5)]), "efek_sabit": sabit_waktu(1.225, .55, 1.06, .32, -7, 1.20), "efek_kejut": cincin([(.62, .0, .55), (1.24, .40, 1.05)]), "efek_pusaran": tahan(.45, .95, 1.10, 1.30, lambda W, t: A(0, -.03, .02), lambda t: ry(-420 * t), .72), **hujan(1.30, 3.2, .35)}; tebasan_cepat("Tebasan_Angin", ef)
def elang_badai():
    """pedang diangkat, elang angin turun mengitari, lalu lompat membacok dan elang menukik ke depan"""
    b_ = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x); kk = lambda dz, y=0, tl=-6, jin=0, nk=0, gt=0: (-.020, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=14, jin=0, nk=0, gt=0: (.022, y, dz, tl, nk, jin, gt)
    K = [(0, sg()), (.35, sg(g=(0, -.100, -.010), pg=(6, 6, 0), bd=(12, 0, 0))), (.70, b_((0, -.020, -.010), (-1, 0, 0), (-7, 0, 0), kk(.110), ki(-.120, jin=12), pd=(1, 0, -16))), (1.65, b_((0, -.016, -.012), (-1, 0, 0), (-8, 0, 0), kk(.110), ki(-.120, jin=14), pd=(1, 0, -14))), (1.95, b_((0, -.170, .010), (12, 0, 0), (12, 0, 0), kk(.130), ki(-.130, jin=26), pd=(1, 0, 2))), (2.08, b_((0, .0, .060), (4, 0, 0), (0, 0, 0), kk(.140, .05, 0, 40, 0, .4), ki(-.080, .03, 12, 46, 0, .3))), (2.26, b_((0, .330, .180), (0, 0, 0), (-6, 0, 0), kk(.260, .44, 0, 0, 0, 1), ki(.020, .34, 8, 0, 0, 1))), (2.44, b_((0, .400, .300), (-2, 0, 0), (-10, 0, 0), kk(.420, .56, 0, 0, 0, 1), ki(.080, .42, 8, 0, 0, 1))),
         (2.56, b_((0, .330, .360), (8, 0, 0), (8, 0, 0), kk(.500, .46, 0, 0, 0, .9), ki(.120, .34, 8, 0, 0, 1))), (2.70, b_((0, .050, .420), (14, 4, 0), (20, 0, 0), kk(.580, .09, -2, 0, 4, .3), ki(.160, .08, 12, 20, 0, .6))), (2.78, b_((0, -.210, .430), (14, 8, 0), (25, -2, 0), kk(.630), ki(.130, 0, 14, 46), pd=(1, 0, 4))), (2.90, b_((0, -.270, .435), (13, 10, 0), (25, -2, 0), kk(.630), ki(.130, 0, 14, 54), pd=(1, 0, 4))), (3.55, b_((0, -.262, .435), (12, 10, 0), (23, -2, 0), kk(.630), ki(.130, 0, 14, 52), pd=(1, 0, 0))), (3.95, b_((0, -.110, .300), (5, 4, 0), (8, -4, 0), kk(.560, .012, -4, 6), ki(.120, 0, 16, 26))), (4.25, sg(g=(0, -.070, .080), kn=TK_K(.300, y=.020), kr=(.022, .012, .000, 18, 0, 20, .1))), (4.6, sg())]
    ATAS = ((-.02, .35, .17), (0, 1, .06), (0, -.06, 1)); p = [B(0, *CH), B(.35, (-.02, -.30, .34), (.03, .52, .85), (0, -.85, .52)), B(.72, *ATAS), B(1.70, *ATAS), B(2.00, (-.03, -.10, .34), (0, .92, .38), (0, -.38, .92)), B(2.26, *JODAN), B(2.50, (-.02, .20, .06), (.0, .50, -.86), (0, .86, .50)), B(2.62, (-.02, .16, .32), (0, .86, .50), (0, -.5, .86)), B(2.70, (-.01, -.02, .46), (.01, .30, .95), (0, -.95, .3)), B(2.78, (0, -.32, .40), (.02, -.34, .94), (0, -.94, -.34)), B(2.90, (0, -.41, .33), (.02, -.40, .92), (0, -.92, -.4)), B(3.55, (0, -.40, .33), (.02, -.36, .93), (0, -.93, -.36)), B(4.10, *CH), B(4.6, *CH)]
    from scipy.interpolate import PchipInterpolator as Pc
    # lintasan elang: turun dari kiri atas, mengitari kepala, hinggap di atas pedang, naik saat lompat, menukik ke depan
    Q = [(.55, (1.5, 2.6, -1.2)), (.85, (1.0, 2.15, .2)), (1.10, (.0, 1.95, .85)), (1.35, (-.95, 1.95, .1)), (1.60, (-.30, 2.05, -.75)), (1.85, (.45, 2.15, -.55)), (2.10, (.25, 2.25, -.45)), (2.40, (0, 2.20, -.25)), (2.62, (0, 1.75, .35)), (2.80, (0, .95, 1.10)), (3.00, (0, .72, 1.9)), (3.30, (0, 1.05, 3.1)), (3.60, (0, 1.9, 4.4))]; fp = Pc([q[0] for q in Q], np.array([q[1] for q in Q])); fv = fp.derivative()
    def rangka_e(t): d = nrm(fv(t) + 1e-6); a = fv(min(t + .06, 3.6)) - fv(max(t - .06, .55)); up = nrm(A(0, 1, 0) + a * .06); x = nrm(np.cross(up, d)); return np.stack([x, np.cross(d, x), d], 1)
    def skl(t): return .92 * float(sst(t, .55, .90) * (1 - sst(t, 3.25, 3.6))) * (1 + .45 * float(sst(t, 2.5, 2.8)))
    def badan(t, W): return (fp(t), rangka_e(t), skl(t)) if .56 < t < 3.59 else NOL
    def say(s):
        def f(t, W):
            if not .56 < t < 3.59: return NOL
            k = float(sst(t, 2.45, 2.70)); a = (24 * math.sin(TAU * 2.3 * t) + 8) * (1 - k) + 6 * k; lp = 34 * k * (1 - float(sst(t, 2.95, 3.2))); R = rangka_e(t); return fp(t) + R @ A(s * .045, .03, .02) * skl(t), R @ rz(s * a) @ ry(s * lp), skl(t)
        return f
    uj = lambda W: ujung_pedang(W, .55); tm = 2.77
    susun("Elang_Badai", 4.6, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], jejak=[jj(2.02, 2.24), jj(2.56, 2.80)], efek_sendiri={"efek_elang": badan, "efek_sayap_kanan": say(-1), "efek_sayap_kiri": say(1), "efek_pusaran": tahan(.60, 1.15, 1.80, 2.10, lambda W, t: A(0, -.03, .02), lambda t: ry(-300 * t), .95), "efek_kejut": cincin([(.70, .0, .75), (2.04, .06, .60), (tm, .95, 1.45)], .75), **hujan(1.0, 4.1, .3), **GP.percik(uj, [(.72, 1.6, .7), (tm, tm + .5, 1.6)])})
def pose_rakael(k):
    """kain di kedua bahu mengikuti lengan sebagian"""
    W = pose_pedang(k)
    for n, _ in SISI: W[f"zirah_bahu_{n}"] = M4(campur_putar(W[f"bahu_{n}"][:3, :3], W[f"lengan_atas_{n}"][:3, :3], .55), W[f"zirah_bahu_{n}"][:3, 3])
    return W
def gerak():
    from tokoh import PB_, UKURAN
    siap_pedang(PB_, {}, UKURAN["kaki"], UKURAN["badan"]); GR.pose = pose_rakael; TK.PINDAH.update(("Cabut_Pedang", "Sarungkan")); diam_(); jalan_lari(); lari_biasa(38, 74, 20, kecuali=("kiri",)); cabut(); siaga(); tebas(); tebasan_angin(); elang_badai(); sarungkan()
