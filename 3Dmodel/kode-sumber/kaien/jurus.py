# jurus.py - gerakan Kaien: cabut katana, siaga, tebas, Sabit Lahar (tebasan kilat dari sarung), Gunung Meletus (pedang membara dihunjamkan ke tanah, tiga gunung api kecil menyembur ke depan), sarungkan
from gerak_pedang import *; import gerak_pedang as GP, efek_jurus as EJ, tokoh_ukuran as TU
from gerak_alat import lari_biasa
from efek_jurus import lin, PUTIH, percikan, percik_kilau, percik_sekali, lidah, sabit, gelombang, kejut, taburan, cincin, sabit_waktu, gelombang_maju, tahan
from burung import padatkan, campur_w
EFEK_SENDIRI = {}; MB, OR, KN_, MG = lin("#e8321a"), lin("#ff7a24"), lin("#ffcf6a"), lin("#9a1d12"); GP.WARNA_JEJAK[:] = [lin("#ffe9b8"), lin("#ff7a2a"), lin("#c42a18")]
bara = lambda lo=.010, hi=.024: (lambda c: EJ.bintang(c, EJ._r.uniform(lo, hi), OR if EJ._r.uniform() < .6 else KN_, 1.0, .34))

# ---------------------------------------------------------------- gunung api kecil, semburan lahar, dan batu membara (padat, bergaya kartun)
def gunung_(benih):
    g = np.random.default_rng(benih); n, prof = 40, [(.360, -.02), (.330, .03), (.262, .12), (.205, .22), (.158, .32), (.118, .42), (.098, .475), (.074, .470), (.050, .430), (.001, .415)]; fz = g.uniform(0, TAU, 6); V, C_ = [], []
    for k, (r, y) in enumerate(prof):
        for a in np.arange(n) * TAU / n:
            j = 1 + (.14 * math.sin(3 * a + fz[0] + k * .5) + .10 * math.sin(7 * a + fz[1] - k * .9) + .05 * g.uniform(-1, 1)) * (1 if k < 7 else .3); V.append((math.cos(a) * r * j, y + (.016 * math.sin(5 * a + fz[2] + k) if 0 < k < 8 else 0), math.sin(a) * r * j))
            al = abs(math.sin(1.5 * a + fz[3] + .55 * math.sin(k * .9 + fz[4]))); m = float(sst(-al, -(.10 + .034 * k), -(.05 + .022 * k))) if k < 7 else 1.0; bt = lin("#4a3a38") * (1 - .06 * k) + lin("#6a5048") * .04 * k; lv = lin("#ffb43a") * (k / 9) + lin("#f0481a") * (1 - k / 9); C_.append(bt * (1 - m) + lv * m)
    V = np.array(V); T = kisi(len(prof), n, True); return padatkan([(V, pal(V - A(0, .2, 0), T), np.array(C_))], .0055, "#1c1010", kuat_=.36)
def lahar_(benih, tinggi=1.0):
    """semburan: kolom tengah dan lengkung-lengkung lahar dengan tetesan; pangkal di titik nol"""
    g = np.random.default_rng(benih); L_ = []; J = pipa(kurva([(0, -.02, 0), (.010, .22 * tinggi, .006), (-.012, .46 * tinggi, 0), (.004, .66 * tinggi, .004)], 14), np.interp(np.linspace(0, 1, 14), [0, .25, .7, 1], [.070, .062, .046, .020]), 14, 10, halus=False); L_.append((J[0], J[1], campur_w("#ff5a1e", "#ffe28a", np.clip(J[0][:, 1] / (.66 * tinggi), 0, 1))))
    for i in range(9):
        a = TAU * i / 9 + g.uniform(-.25, .25); h, r = tinggi * g.uniform(.46, .84), g.uniform(.30, .66); d = A(math.cos(a), 0, math.sin(a)); Q = np.array([d * (r * u) + A(0, h * 4 * (.80 * u) * (1 - .80 * u), 0) for u in np.linspace(0, 1, 12)]); rr = np.interp(np.linspace(0, 1, 12), [0, .5, .9, 1], [.026, .021, .024, .010]); J = pipa(Q, rr, 12, 7, halus=False); t = np.clip(np.linalg.norm(J[0][:, [0, 2]], axis=1) / r, 0, 1); L_.append((J[0], J[1], campur_w("#ffd45e", "#e8401a", t)))
        for k in range(2): c = Q[-1] + d * g.uniform(.02, .10) + A(0, g.uniform(-.14, .02), 0); s = g.uniform(.012, .024); E_ = elip_jaring(c, (s, s * 1.25, s), None, 6, 8); L_.append((E_[0], E_[1], "#ff7a2a"))
    return padatkan(L_, .0042, "#5a140a", kuat_=.22)
def batu_(benih):
    g = np.random.default_rng(benih); J = elip_jaring((0, 0, 0), (.052, .044, .048), None, 8, 11); V = J[0] * (1 + .16 * np.sin(J[0] @ A(70, 45, -60) + g.uniform(0, 6)) + .10 * np.sin(J[0] @ A(-90, 80, 50)))[:, None]; m = sst(-np.abs(np.sin(V @ A(62, 40, 55) + g.uniform(0, 6))), -.24, -.10); return padatkan([(V, J[1], lin("#4a3a38") * (1 - m)[:, None] + lin("#ff8a2a") * m[:, None])], .0042, "#1c1010", kuat_=.34)
def bangun_efek():
    EJ.benih(163)
    for i in range(3): EFEK_SENDIRI[f"efek_percik_{i + 1}"] = percikan(bara(.014, .034), 14, (.02, .22), OR, .11)
    L_ = []                                                                 # lahar yang menyelimuti bilah: sumbu +Y dari pangkal ke ujung
    for k in range(15): y = .12 + .56 * k / 14; q = lidah((0, 0, 0), .09 + .06 * EJ._r.uniform(), .024, KN_, MB, .85, (.02 * EJ._r.normal(), .02 * EJ._r.normal())); R = rx(26 * (1 if k % 2 else -1)); L_.append((q[0] @ R.T + A(0, y, 0), q[1], q[2]))
    u = np.linspace(0, 1, 18); P_ = np.stack([0 * u, .10 + .62 * u, 0 * u], 1); f = np.sin(np.pi * np.clip(u * .86 + .10, 0, 1)) ** .6; L_ += [EK.pita_efek(P_, lambda p, o=o: o, .038 * f, KN_, MB, .55 * f, 2) for o in (A(1, 0, 0), A(0, 0, 1))]; EFEK_SENDIRI["efek_api_pedang"] = EK.gab(L_)
    EFEK_SENDIRI["efek_sabit"] = sabit(OR, MB, KN_, bara(.016, .038), lebar=.170); EFEK_SENDIRI["efek_gelombang"] = gelombang(OR, MB, KN_, bara(.020, .044)); EFEK_SENDIRI["efek_kejut"] = kejut(OR, MB, bara(.016, .034), 24)
    for i in (1, 2): EFEK_SENDIRI[f"efek_hujan_{i}"] = taburan(bara(.008, .021), 44, 1.05, (.0, 1.7), (-.6, 1.9))
    L_ = []                                                                 # retak tanah menyala: satu alur besar ke depan dan cabang ke segala arah
    for b, n, pj, w in [(math.pi / 2, 13, .20, .075)] + [(x, 6, .15, .040) for x in np.radians((20, 55, 125, 160, 205, 250, 290, 335))]:
        a = b; P_ = [A(0, .012, 0)]
        for k in range(n): a = b + EJ._r.uniform(-.55, .55) * (.6 if n > 8 else 1); P_.append(P_[-1] + A(math.cos(a), 0, math.sin(a)) * pj * EJ._r.uniform(.8, 1.2))
        P_ = np.array(P_); m = len(P_); L_ += [EK.pita_efek(P_, lambda p: A(0, 1, 0), np.linspace(w, .006, m), MB, MG, np.linspace(.9, .5, m), 1), EK.pita_efek(P_ + A(0, .003, 0), lambda p: A(0, 1, 0), np.linspace(w * .45, .003, m), KN_, OR, np.linspace(1, .7, m), 1)]
    EFEK_SENDIRI["efek_retak"] = EK.gab(L_); G_, H_ = gunung_(4), [lahar_(6, 1.0), lahar_(9, 1.15)]; B_ = [batu_(2), batu_(5)]
    for i in range(3): EFEK_SENDIRI[f"efek_padat_gunung_{i + 1}"] = G_; EFEK_SENDIRI[f"efek_padat_lahar_{i + 1}"] = H_[i % 2]
    for i in range(6): EFEK_SENDIRI[f"efek_padat_batu_{i + 1}"] = B_[i % 2]
    EFEK_SENDIRI["efek_cahaya"] = EK.gab([EK.halo(A(0, .35, 0), .62, OR, .30, 8, 20), EK.halo(A(0, .22, 0), .30, KN_, .40, 8, 16)])
bangun_efek(); GP.percik = lambda di, waktu, s=1.0, tahan=.05: percik_kilau(di, waktu, s, tahan)

def sabit_lahar():
    Rl = rangka_lokal("kanan")[0]; pas = lambda W: (W["pedang_tangan"][:3, 3], W["pedang_tangan"][:3, :3] @ Rl)
    def ef(tk):
        def nyala(t, W): q = float(sst(t, 1.16, 1.24) * (1 - sst(t, 1.95, 2.30))); p_, R = pas(W); return (p_, R @ ry(90 * int(t / .07)), A(1, .7 + .3 * q, 1) * q * (1 + .10 * math.sin(55 * t))) if q > .02 else NOL
        return {**GP.percik(mulut_sarung, [(.56, 1.05, .55), (1.26, 1.7, 1.2), (tk - .01, tk + .4, .55)]), "efek_api_pedang": nyala, "efek_sabit": sabit_waktu(1.225, .62, 1.06, .32, -7, 1.24), "efek_gelombang": gelombang_maju(1.36, .80, .95, 3.6, 1.0, 74), "efek_kejut": cincin([(.62, .0, .60), (1.24, .40, 1.15)]), **EJ.hujan(1.30, 3.2, .2, turun=-.30)}
    tebasan_cepat("Sabit_Lahar", ef)
def gunung_meletus():
    """pedang diangkat dan membara, lompat, bilah dihunjamkan lurus ke tanah; retakan lahar menjalar dan tiga gunung api kecil menyembur berurutan ke depan"""
    b_ = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x); kk = lambda dz, y=0, tl=-6, jin=0, nk=0, gt=0: (-.022, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=14, jin=0, nk=0, gt=0: (.024, y, dz, tl, nk, jin, gt); tm = 2.20
    K = [(0, sg()), (.35, sg(g=(0, -.105, -.010), pg=(6, 6, 0), bd=(12, 0, 0))), (.72, b_((0, -.018, -.010), (-1, 0, 0), (-8, 0, 0), kk(.120), ki(-.130, jin=12), pd=(1, 0, -14))), (1.22, b_((0, -.022, -.012), (-1, 0, 0), (-9, 0, 0), kk(.120), ki(-.130, jin=14), pd=(1, 0, -12))), (1.44, b_((0, -.175, .000), (12, 0, 0), (14, 0, 0), kk(.120), ki(-.130, jin=26), pd=(1, 0, 2))), (1.56, b_((0, .000, .040), (4, 0, 0), (0, 0, 0), kk(.110, .05, 0, 40, 0, .4), ki(-.090, .03, 12, 46, 0, .3))), (1.76, b_((0, .360, .120), (-2, 0, 0), (-10, 0, 0), kk(.160, .48, 0, 0, 0, 1), ki(-.020, .36, 8, 0, 0, 1))),
         (1.94, b_((0, .450, .180), (0, 0, 0), (-8, 0, 0), kk(.230, .60, 0, 0, 0, 1), ki(-.010, .46, 8, 0, 0, 1), pd=(1, 0, 10))), (2.06, b_((0, .300, .210), (8, 0, 0), (10, 0, 0), kk(.280, .38, 0, 0, 0, .9), ki(-.040, .28, 8, 0, 0, 1), pd=(1, 0, 14))), (2.15, b_((0, .000, .230), (12, 0, 0), (18, 0, 0), kk(.340, .06, -2, 0, 4, .3), ki(-.080, .06, 12, 24, 0, .6), pd=(1, 0, 14))), (2.21, b_((0, -.225, .235), (14, 0, 0), (26, 0, 0), kk(.360), ki(-.110, 0, 14, 48), pd=(1, 0, 10))), (2.32, b_((0, -.290, .238), (14, 0, 0), (29, 0, 0), kk(.360), ki(-.110, 0, 14, 58), pd=(1, 0, 10))),
         (3.35, b_((0, -.278, .236), (13, 0, 0), (26, 0, 0), kk(.360), ki(-.110, 0, 14, 56), pd=(1, 0, -4))), (3.78, b_((0, -.120, .150), (5, 2, 0), (9, -2, 0), kk(.310, .014, -4, 6), ki(-.130, 0, 16, 28))), (4.10, sg(g=(0, -.070, .030), kn=TK_K(.190))), (4.4, sg())]
    ATAS = ((-.02, .33, .17), (0, 1, .06), (0, -.06, 1)); TB = lambda y, z: ((0, y, z), (.02, -.50, .86), (0, -.86, -.50))
    p = [B(0, *CH), B(.35, (-.02, -.29, .34), (.03, .50, .86), (0, -.86, .50)), B(.72, *ATAS), B(1.26, *ATAS), B(1.50, (-.02, .26, .20), (0, .98, .16), (0, -.16, .98)), B(1.76, *JODAN), B(1.96, (-.02, .20, .06), (.0, .46, -.88), (0, .88, .46)), B(2.05, (-.02, .16, .32), (0, .86, .50), (0, -.5, .86)), B(2.125, (-.01, -.02, .46), (.01, .30, .95), (0, -.95, .3)), B(2.20, (0, -.32, .40), (.02, -.38, .92), (0, -.92, -.38)), B(2.32, *TB(-.41, .335)), B(3.36, *TB(-.40, .335)), B(3.66, (-.01, -.30, .36), (.02, .05, 1), (0, -1, .05)), B(3.98, *CH), B(4.4, *CH)]
    Rl = rangka_lokal("kanan")[0]; pas = lambda W: (W["pedang_tangan"][:3, 3], W["pedang_tangan"][:3, :3] @ Rl); uj = lambda W: ujung_pedang(W, .55); C0 = A(0, 0, 1.12); GN = [(.52, .10, .72), (1.18, .30, .98), (2.00, .54, 1.30)]
    def nyala(t, W): q = float(sst(t, .70, 1.10) * (1 - sst(t, 3.30, 3.65))); p_, R = pas(W); return (p_, R @ ry(90 * int(t / .07)), A(1, .55 + .45 * q, 1) * q * (1 + .10 * math.sin(55 * t))) if q > .02 else NOL
    def gn(i):
        z, dt, s = GN[i]; t0 = tm + .04 + dt
        def f(t, W): u = (t - t0) / .20; h = (1 - (1 - min(1, max(0, u))) ** 2.4) * (1 + .10 * math.exp(-5 * max(0, u - 1)) * math.sin(13 * max(0, u - 1))); v = float(1 - sst(t, 3.52 + .06 * i, 3.86 + .06 * i)); return (C0 + A((-.10, .13, 0)[i], -.03 - .42 * s * (1 - v), z), ry(70 * i), A(.55 + .45 * min(1, h), max(.01, h), .55 + .45 * min(1, h)) * s * (.35 + .65 * v)) if u > 0 and v > .01 else NOL
        return f
    def lh(i):
        z, dt, s = GN[i]; t0 = tm + .15 + dt
        def f(t, W): u = t - t0; q = float(sst(u, 0, .16) * (1 - sst(t, 3.05 + .08 * i, 3.45 + .08 * i))); dn = 1 + .09 * math.sin(17 * u + i) + .05 * math.sin(31 * u); return (C0 + A((-.10, .13, 0)[i], .42 * s - .03, z), ry(55 * u + 90 * i), A((.55 + .45 * q) * (2 - dn), q * dn, (.55 + .45 * q) * (2 - dn)) * s) if u > 0 and q > .02 else NOL
        return f
    g_r = np.random.default_rng(8); LB = [(i % 3, g_r.uniform(-.9, .9), g_r.uniform(2.6, 3.6), g_r.uniform(-.4, .9), g_r.uniform(.0, .22), g_r.uniform(.8, 1.35)) for i in range(6)]
    def bt(i):
        k, vx, vy, vz, d2, s = LB[i]; z, dt, sg_ = GN[k]; t0 = tm + .17 + dt + d2
        def f(t, W): u = t - t0; y = .40 * sg_ + vy * u - 4.9 * u * u; return (C0 + A((-.10, .13, 0)[k] + vx * u, y, z + vz * u), rx(420 * u) @ rz(260 * u + 60 * i), s * (1 if y > .02 else 0)) if 0 < u < 1.4 and y > .02 else NOL
        return f
    rt = lambda t, W: (C0, np.eye(3), A(1, 1, 1) * (.2 + .8 * float(sst(t, tm, tm + .40))) * (1 if t < 3.5 else max(.01, (3.85 - t) / .35))) if tm < t < 3.85 else NOL
    def chy(t, W): q = float(sst(t, tm, tm + .15) * (1 - sst(t, 2.9, 3.5))); return (C0 + A(0, 0, .9 * float(sst(t, tm, tm + .7))), np.eye(3), .35 + .65 * q) if q > .02 else NOL
    susun("Gunung_Meletus", 4.4, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], jejak=[jj(1.96, 2.12), jj(2.10, 2.24)], efek_sendiri={"efek_api_pedang": nyala, **{f"efek_padat_gunung_{i + 1}": gn(i) for i in range(3)}, **{f"efek_padat_lahar_{i + 1}": lh(i) for i in range(3)}, **{f"efek_padat_batu_{i + 1}": bt(i) for i in range(6)}, "efek_retak": rt, "efek_cahaya": chy, "efek_kejut": cincin([(.80, .0, .80), (1.54, .04, .60), (tm, 1.12, 1.35), (tm + .34, 2.3, 1.3)], .75), **EJ.hujan(.95, 4.1, .5, turun=-.26), **GP.percik(uj, [(.75, 1.25, .8), (tm, tm + .5, 1.7)])})
def pose_kaien(k):
    """pelindung bahu mengikuti lengan sebagian"""
    W = pose_pedang(k); W["zirah_bahu_kiri"] = M4(campur_putar(W["bahu_kiri"][:3, :3], W["lengan_atas_kiri"][:3, :3], .55), W["zirah_bahu_kiri"][:3, 3]); return W
def gerak():
    from tokoh import PR_, UKURAN
    siap_pedang(PR_, {}, UKURAN["kaki"], UKURAN["badan"]); GR.pose = pose_kaien; TK.PINDAH.update(("Cabut_Pedang", "Sarungkan")); TK.PANDANG.update(Gunung_Meletus=(1.05, 1.62)); diam_(); jalan_lari(); lari_biasa(38, 74, 20, kecuali=("kiri",)); cabut(); siaga(); tebas(); sabit_lahar(); gunung_meletus(); sarungkan()
