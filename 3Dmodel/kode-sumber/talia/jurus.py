# jurus.py - gerakan Talia: pedang satu tangan dan perisai. Benteng Cahaya = dinding cahaya bergambar lambang perisai; Hantam Perisai = dorongan bercincin cahaya
from gerak_perisai import *; import efek_jurus as EJ; from efek_jurus import bintang, lingkaran, garis3, kejut, percikan, percik_kilau, cincin, tahan, bulu, lin, PUTIH
from gerak_alat import lari_biasa
EFEK_SENDIRI = {}; BR_, TR, UN_ = lin("#6f8cff"), lin("#a9c4ff"), lin("#8a6cf0"); GP.WARNA_JEJAK[:] = [lin("#ffffff"), lin("#9fb6ff"), lin("#4f66e0")]
kilau = lambda p: bintang(p, EJ._r.uniform(.020, .045), TR if EJ._r.uniform() < .6 else UN_, 1.0)
def putar_(J, R): return J[0] @ np.asarray(R).T, J[1], J[2]
def bangun_efek():
    EJ.benih(41)
    for i in range(3): EFEK_SENDIRI[f"efek_percik_{i + 1}"] = percikan(kilau, 11, (.03, .20), TR, .11)
    # dinding cahaya: bidang XY, jari-jari 1, menghadap +Z
    L_ = [putar_(lingkaran(r, w, c, a, 0), rx(90)) for r, w, c, a in ((1.0, .030, PUTIH, 1.0), (.955, .075, BR_, .75), (.62, .012, TR, .95), (.30, .016, PUTIH, .95), (.27, .050, UN_, .6))]
    for k in range(4):
        a = k * TAU / 4; d, s = A(math.sin(a), math.cos(a), 0), A(math.cos(a), -math.sin(a), 0); V = [d * .30, d * .62 + s * .060, d * .93, d * .62 - s * .060]; L_.append((np.array([d * .60] + V), np.array([(0, 1 + i, 1 + (i + 1) % 4) for i in range(4)] + [(0, 1 + (i + 1) % 4, 1 + i) for i in range(4)]), np.array([np.r_[PUTIH, 1]] + [np.r_[TR, .55]] * 4)))
        for q in (-1, 1): b = np.linspace(-.2, 1.25 * math.pi, 22); c = d * .66 + s * q * .19; P_ = np.array([c + (s * -q * math.cos(x) + d * math.sin(x)) * (.135 - .055 * (x + .2) / 4.1) for x in b]); L_.append(EK.pita_efek(P_, lambda p, c=c: nrm(p - c), np.full(22, .013), TR, BR_, np.linspace(1, .5, 22), 1))
        a += TAU / 8; d, s = A(math.sin(a), math.cos(a), 0), A(math.cos(a), -math.sin(a), 0); V = [d * .36, d * .58 + s * .030, d * .86, d * .58 - s * .030]; L_.append((np.array([d * .56] + V), np.array([(0, 1 + i, 1 + (i + 1) % 4) for i in range(4)] + [(0, 1 + (i + 1) % 4, 1 + i) for i in range(4)]), np.array([np.r_[PUTIH, .9]] + [np.r_[UN_, .4]] * 4)))
    L_.append(putar_(bintang((0, 0, 0), .26, TR, 1.0, .32, 5, ((A(1, 0, 0), A(0, 1, 0)),)), np.eye(3))); EFEK_SENDIRI["efek_benteng"] = EK.gab(L_)
    n = 48; a = np.linspace(0, TAU, n + 1); V = np.vstack([[0, 0, 0], np.stack([np.sin(a), np.cos(a), 0 * a], 1)]); T = np.array([(0, i + 1, i + 2) for i in range(n)]); EFEK_SENDIRI["efek_kaca"] = (np.vstack([V, V]), np.vstack([T, T[:, ::-1] + n + 2]), np.vstack([np.r_[lin("#5f7dff"), .02], np.tile(np.r_[lin("#4a5cff"), .15], (n + 1, 1))] * 2))
    EFEK_SENDIRI["efek_kejut"] = kejut(BR_, UN_, kilau); EFEK_SENDIRI["efek_dorong"] = EK.gab([putar_(lingkaran(r, w, c, a, 0), rx(90)) for r, w, c, a in ((1.0, .060, BR_, .85), (1.0, .018, PUTIH, 1.0), (.74, .030, UN_, .7), (.50, .016, TR, .9))])
    EFEK_SENDIRI["efek_sayap"] = EK.gab([bulu(A(sd * .10, .02 * i, 0), nrm(A(sd * math.cos(math.radians(b)), math.sin(math.radians(b)), -.12)), nrm(A(-sd * math.sin(math.radians(b)), math.cos(math.radians(b)), 0)) * .9, .98 - .085 * i, .072, TR, BR_ if i % 2 else UN_) for sd in (-1, 1) for i, b in enumerate((74, 58, 43, 28, 13, -2, -16))])
    EFEK_SENDIRI["efek_kilau"] = EK.gab([kilau((EJ._r.uniform(-1.1, 1.1), EJ._r.uniform(0, 1.8), EJ._r.uniform(-.1, .5))) for _ in range(26)])
bangun_efek(); GP.percik = lambda di, waktu, s=1.0, tahan=.05: percik_kilau(di, waktu, s, tahan)
def ef_hantam(t0):
    def dorong(q):
        def f(t, W): u = (t - t0 - .07 * q) / .42; return ((A(.02, .98 - .10 * q, .56 + .95 * u ** .7), np.eye(3), A(1, 1, 1) * (.16 + (.52 - .10 * q) * u ** .6) * (1 if u < .6 else max(.001, (1 - u) / .4))) if 0 <= u <= 1 else NOL)
        return f
    EFEK_SENDIRI.setdefault("efek_dorong_2", EFEK_SENDIRI["efek_dorong"]); return {"efek_dorong": dorong(0), "efek_dorong_2": dorong(1), "efek_kejut": cincin([(t0 + .02, .35, .75)], .5), **GP.percik(pusat_perisai, [(t0, t0 + .32, 1.7)])}
def ef_benteng():
    c = lambda W, t: A(.0, 1.02, .74); den = lambda t: 1 + .015 * math.sin(9 * t); R = lambda t: rz(-10 * max(0, 1 - (t - .78) / .5) ** 2 * 6)
    q = lambda t: float(sst(t, .78, 1.02) * (1 - sst(t, 2.55, 2.85)))
    return {"efek_benteng": lambda t, W: (c(W, t), R(t), .88 * q(t) * den(t)) if q(t) > .01 else NOL, "efek_kaca": lambda t, W: (c(W, t) - A(0, 0, .012), np.eye(3), .87 * q(t) * den(t)) if q(t) > .01 else NOL, "efek_kejut": cincin([(.80, .45, 1.15), (1.65, .45, .95)], .8), "efek_kilau": lambda t, W: (A(0, -.10 + .16 * (t - .9), .45), np.eye(3), q(t)) if .9 < t < 2.8 and q(t) > .02 else NOL,
            "efek_sayap": lambda t, W: (lambda s: (W["badan"][:3, 3] + A(0, .10, -.16), rx(-6), A(s, .35 + .65 * s, s)) if s > .02 else NOL)(float(sst(t, .86, 1.25) * (1 - sst(t, 2.45, 2.75)))), **GP.percik(pusat_perisai, [(.78, 1.05, 1.5)])}
def pose_talia(k):
    """pelindung bahu mengikuti lengan sebagian"""
    W = pose_pedang(k)
    for n, _ in SISI: W[f"zirah_bahu_{n}"] = M4(campur_putar(W[f"bahu_{n}"][:3, :3], W[f"lengan_atas_{n}"][:3, :3], .55), W[f"zirah_bahu_{n}"][:3, 3])
    return W
def gerak():
    from tokoh import PB_, UKURAN
    siap_pedang(PB_, {}, UKURAN["kaki"], UKURAN["badan"]); GR.pose = pose_talia; TK.PINDAH.update(("Cabut_Pedang", "Sarungkan")); diam_p(); jalan_lari_p(); lari_biasa(36, 74, 20, kecuali=("kiri",)); cabut_p(); siaga_p(); tebas_p(); tangkis(); hantam(efek=ef_hantam); bertahan("Benteng_Cahaya", ef_benteng); sarungkan_p()
