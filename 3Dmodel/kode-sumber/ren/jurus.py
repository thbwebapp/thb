# jurus.py - gerakan Ren: Kelopak Terbang (kelopak ransel lepas, mengitari badan, lalu melesat ke sasaran dan pulang), Teratai Raksasa (menanam inti di tanah, teratai mesin raksasa tumbuh, mekar, dan memancarkan cahaya)
from gerak_alat import *; import gerak_alat as GT, efek_jurus as EJ
from efek_kartun import *; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, tiang, lingkaran
from burung import padatkan; from teratai import kelopak_mesin, gigi; from klip import KEPAL
EFEK_SENDIRI = {}; EM, KN_, TK_, PT_ = lin("#ffae2e"), lin("#ffe39a"), lin("#37d8b0"), lin("#ffffff"); NK, NG = 8, 3; sin, cos, rad = math.sin, math.cos, math.radians; SX = A(0, 0, 2.30)
def roda(r, n, w="#b98a3c", w2="#f0cd78", h=.09, d=.035, lubang=.62):
    V, T, _ = gigi(r, n, r * h, d, lubang); k = np.hypot(V[:, 0], V[:, 1]) / r; c = lin(w) * (1 - .5 * np.clip((k - .8) / .25, 0, 1))[:, None] + lin(w2) * (.5 * np.clip((k - .8) / .25, 0, 1))[:, None]; J = [(V, T, c)]
    for i in range(4): a = TAU * i / 4; q = A(cos(a), sin(a), 0) * r * .33; B = pipa([q * -.02, q, q * 2.0], r * .055, 4, 7); J.append((B[0], B[1], w))
    J.append((*putar_jaring([(0, -d * 1.2), (r * .16, -d * 1.2), (r * .18, 0), (r * .16, d * 1.2), (0, d * 1.2)], A(0, 0, 0), 14, arah(A(0, 0, 1)))[:2], w2)); return padatkan(J, .0060, "#2a1a10", kuat_=.34)
def alas():
    """alas teratai mesin: cincin kuningan bertingkat, paku, dan delapan kaki kecil"""
    J = [(*putar_jaring([(0, .10), (.30, .10), (.34, .085), (.36, .045), (.46, .040), (.50, .015), (.50, 0), (0, 0)], A(0, 0, 0), 40)[:2], "#a87a34"), (*putar_jaring([(.365, .046), (.455, .041), (.455, .052), (.365, .058)], A(0, 0, 0), 40)[:2], "#2c8f80")]
    for i in range(12): a = TAU * i / 12; J.append((*elip_jaring(A(cos(a) * .41, .058, sin(a) * .41), (.018, .012, .018), None, 6, 8)[:2], "#f0cd78"))
    return padatkan(J, .0060, "#2a1a10", kuat_=.34)
hias = lambda c: bintang(c, EJ._r.uniform(.014, .040), (EM, KN_, TK_)[EJ._r.integers(0, 3)], 1.0)
def gelang_(r=1.0, n=72):
    th = np.linspace(0, TAU, n + 1); L_ = []
    for rr, lw, w, al in ((r, .030, EM, .85), (r * .94, .010, PT_, 1.0), (r * 1.06, .010, TK_, .9)):
        for o in (lambda p: A(0, 1, 0), lambda p: nrm(A(p[0], 0, p[2]))): L_.append(EK.pita_efek(np.stack([np.cos(th) * rr, 0 * th, np.sin(th) * rr], 1), o, np.full(n + 1, lw) * (.35 + .65 * np.sin(1.5 * th) ** 2), w, w, al * (.35 + .65 * np.sin(1.5 * th) ** 2), 1))
    return EK.gab(L_ + [hias((cos(a) * r, EJ._r.uniform(-.05, .05), sin(a) * r)) for a in np.linspace(0, TAU, 19)[:-1]])
def jalur_tanah():
    """jalur menyala bersiku di tanah dari z 0 ke z 1"""
    L_ = []
    for x0, w, c, K in ((0, .016, EM, [(0, 0), (0, .30), (.10, .42), (.10, .66), (0, .78), (0, 1)]), (-.09, .010, TK_, [(0, .04), (0, .36), (-.07, .46), (-.07, .74), (.04, .88), (.07, 1)]), (.09, .010, TK_, [(0, .04), (0, .20), (.12, .36), (.12, .72), (-.02, .88), (-.05, 1)])):
        P_ = np.concatenate([np.linspace(A(x0 + a[0], .016, a[1]), A(x0 + b[0], .016, b[1]), 5)[:-1] for a, b in zip(K[:-1], K[1:])] + [[A(x0 + K[-1][0], .016, K[-1][1])]])
        for lw, cc, al in ((w * 2.6, c, .40), (w, c, .95), (w * .4, PT_, 1.0)): L_.append(EK.pita_efek(P_, lambda p: A(0, 1, 0), np.full(len(P_), lw), cc, cc, np.full(len(P_), al), 1, 0))
    return EK.gab(L_)
LAPIS = [(8, 78, 1.0, 0), (7, 52, .84, 25), (5, 27, .66, 12)]
def bangun_efek():
    EJ.benih(417); E_ = EFEK_SENDIRI; KL = kelopak_mesin(.34, .095, tebal=.010, garis=.0042)
    for i in range(NK): E_[f"efek_padat_kelopak_{i + 1}"] = KL
    k = 0; W_ = (("#b98a3c", "#f2cf78", "#2c8f80", "#86e6c6"), ("#b07a38", "#f2cf78", "#c9705c", "#ffd0b0"), ("#b98a3c", "#fff0b8", "#3fd6b4", "#e6fff2"))
    for lp, (m, *_x) in enumerate(LAPIS):
        J = kelopak_mesin(.62, .190, W_[lp], .016, .0070)
        for _ in range(m): k += 1; E_[f"efek_padat_bunga_{k}"] = J
    G_ = roda(.34, 14)
    for i in range(NG): E_[f"efek_padat_gigi_{i + 1}"] = G_
    E_["efek_padat_alas"] = alas(); E_["efek_gelang"] = gelang_(); E_["efek_jalur"] = jalur_tanah(); E_["efek_tiang"] = tiang(PT_, KN_, EM, 3.6); E_["efek_kejut"] = kejut(EM, KN_, hias, 26); E_["efek_cahaya"] = EK.gab([EK.halo(A(0, 0, 0), .62, TK_, .45, 8, 20), EK.halo(A(0, 0, 0), .26, KN_, .85, 8, 16), bintang((0, 0, 0), .34, KN_, 1.0, .09)])
    E_["efek_inti"] = EK.gab([EK.halo(A(0, 0, 0), .17, TK_, .55, 7, 16), EK.halo(A(0, 0, 0), .07, PT_, 1.0, 7, 14), bintang((0, 0, 0), .11, KN_, 1.0)])
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias, 16, (.03, .28), EM, .12)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(hias, 38, 1.1, (.1, 2.3), (-.8, .9))
bangun_efek()
TB_ = (.03, .06, .02)
def L(n, a, b, c, s, j=TB_, **x): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j, **{f"{k}_{n}": v for k, v in x.items()}}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x); dua = lambda *a, **x: {**L("kanan", *a, **x), **L("kiri", *a, **x)}
def bz(a, b, c, t): return a * (1 - t) ** 2 + b * 2 * t * (1 - t) + c * t * t
def kelopak_terbang():
    """merunduk sambil menyilangkan lengan, membuka lengan: kelopak lepas dan mengitari badan; menarik lengan kanan, menyorongkan telapak: kelopak melesat satu per satu, lalu dipanggil pulang"""
    T = 3.7; a0 = T_((0, -.120, -.020), (6, 0, 0), (20, 0, 0), kn=KN(-.060, toleh=-20), kr=KR(.090), pd=(.8, 0, 4), **dua(44, -34, 30, 92, KEPAL)); b0 = T_((0, -.030, .010), (-2, 0, 0), (-12, 0, 0), kn=KN(-.060, toleh=-24), kr=KR(.090), pd=(1, 0, -4), rahang=10, **dua(20, 74, 0, 16)); b1 = {**b0, "geser": (0, -.040, .010), **ka(34, 70, 0, 30), **ki(24, 78, 0, 20)}
    c0 = T_((-.008, -.110, -.060), (4, -34, 0), (4, -28, 0), kn=KN(-.190, toleh=-36), kr=KR(.110), pd=(1, 0, 2), **ka(-26, 40, 0, 96, (.3, .4, .3)), **ki(78, 2, 10, 18)); d0 = T_((.004, -.130, .120), (6, 24, 0), (10, 22, 0), kn=KN(-.190, toleh=-18, jin=28), kr=KR(.260), pd=(1, 0, 0), rahang=12, tangan_kanan=(-24, 0, 0), **ka(88, 0, 10, 6), **ki(-16, 38, 0, 70, KEPAL)); d1 = {**d0, "geser": (.004, -.138, .128), "badan": (12, 25, 0)}
    e0 = T_((0, -.060, .050), (2, 6, 0), (-4, 6, 0), kn=KN(-.140, toleh=-20, jin=8), kr=KR(.200), pd=(1, 0, -6), **ka(70, 20, 10, 78, KEPAL), **ki(6, 30, 0, 40)); K = [(0, D0), (.34, a0), (.48, {**a0, "geser": (0, -.134, -.024)}), (.66, b0), (1.20, b1), (1.52, c0), (1.64, {**c0, "geser": (-.008, -.118, -.068)}), (1.80, d0), (1.94, d1), (2.30, d1), (2.66, e0), (2.98, {**e0, "geser": (0, -.050, .046)}), (T, D0)]; Kv = Kurva(K, T)
    QW = lambda W: W["roda_teratai"][:3, 3] + W["badan"][:3, :3] @ A(0, .10, -.08)
    def kl(i):
        t0 = .52 + .022 * i; t1 = 1.76 + .055 * i; t2 = t1 + .24; t3 = t2 + .66 + .02 * i; am = TAU * i / NK; tj = A(.36 * cos(am), 1.02 + .34 * sin(am), 2.75)
        a2 = (am + math.pi) % TAU - math.pi
        def orb(t): q = math.pi + a2 * naik_(t, t0 + .04, t0 + .66) + 4.4 * (t - t0); r = .24 + .62 * naik_(t, t0, t0 + .42); return A(sin(q) * r, .98 + .10 * sin(2 * q + i), .05 + cos(q) * r - .10 * (1 - naik_(t, t0, t0 + .42))), q
        def f(t, W):
            if not t0 < t < t3: return NOL
            if t < t1:
                u = naik_(t, t0, t0 + .20); p, q = orb(t); p = QW(W) * (1 - u) + p * u; y = nrm(A(cos(q), .10, -sin(q))); z = nrm(A(sin(q), 0, cos(q))); x = nrm(np.cross(y, z)); return p, np.stack([x, y, np.cross(x, y)], 1) @ ry(40 * sin(5 * t + i)), .62 + .50 * u
            if t < t2: u = ((t - t1) / (t2 - t1)) ** 1.35; p = orb(t1)[0] * (1 - u) + tj * u; d = nrm(tj - orb(t1)[0]); return p, rangka_y(d) @ ry(1500 * (t - t1)), 1.12
            u = (t - t2) / (t3 - t2); u = u * u * (3 - 2 * u); sd = 1 if cos(am) >= 0 else -1; p = bz(tj, A(sd * (1.5 + .3 * sin(am)), 1.7 + .3 * sin(am), 1.2), QW(W), u); return p, rx(70) @ rz(900 * (t - t2)), 1.12 - .50 * u ** 2
        return f
    def gl(t, W): q = hidup(t, .62, .95, 1.66, 1.92); return (A(0, .98, .05), ry(-260 * t), .84 * (.55 + .45 * q) + .25 * naik_(t, 1.7, 1.92) + 0 * q) if q > .03 else NOL
    def inti(t, W): q = hidup(t, .40, .55, 2.0, 2.3) + hidup(t, 2.9, 3.05, 3.15, 3.4); return (QW(W), np.eye(3), 1.5 * q) if q > .03 else NOL
    TK.FPS["Kelopak_Terbang"] = 60; klip("Kelopak_Terbang", T, lambda t: {**Kv(t), "hunus": 1.0 if .58 < t < 2.86 else 0.0}, efek_sendiri={**{f"efek_padat_kelopak_{i + 1}": kl(i) for i in range(NK)}, "efek_gelang": gl, "efek_inti": inti, "efek_kejut": cincin([(.60, 0, 1.2), (1.80, .30, .9), (2.06, 2.70, 1.3), (2.32, 2.70, 1.5)], .5), **percik_sekali(lambda W: A(0, 1.02, 2.72), [(2.00, 2.2, 1.7), (2.16, 2.6, 2.0), (2.34, 2.8, 2.2)], jatuh=.16)})
def teratai_raksasa():
    """berlutut menekan inti ke tanah; jalur cahaya merambat; bangkit sambil mengangkat kedua lengan: teratai mesin tumbuh dan mekar; mengepalkan tangan: pancaran cahaya"""
    T = 5.4; a0 = T_((0, -.060, .010), (4, -8, 0), (10, -8, 0), kn=KN(-.080, toleh=-20), kr=KR(.100), pd=(.9, -6, 12), **ka(52, -8, 20, 86, (.5, .6, .5)), **ki(8, 20, 0, 30)); b0 = T_((.010, -.345, .060), (26, 6, 0), (34, 8, 0), kn=KN(-.170, toleh=-16, jin=52), kr=KR(.200, toleh=14), pd=(.9, 0, 26), lutut_kanan=12, lutut_kiri=14, **ka(66, 2, 0, 6, (.08, .10, .10)), **ki(20, 34, 0, 62, (.4, .5, .3))); b1 = {**b0, "geser": (.010, -.352, .064)}
    c0 = T_((0, -.150, .050), (10, 0, 0), (12, 0, 0), kn=KN(-.120, toleh=-20, jin=16), kr=KR(.170), pd=(1, 0, 0), **dua(40, 20, 0, 40)); d0 = T_((0, .006, .030), (-4, 0, 0), (-14, 0, 0), kn=KN(-.090, toleh=-22), kr=KR(.130), pd=(1, 0, -12), rahang=14, **dua(138, 40, 0, 22)); d1 = {**d0, "geser": (0, -.004, .026), **dua(132, 46, 0, 26)}
    e0 = T_((0, -.080, .020), (2, -12, 0), (2, -14, 0), kn=KN(-.140, toleh=-28), kr=KR(.150), pd=(1, 0, -4), **ka(20, 40, 0, 104, KEPAL), **ki(50, 20, 0, 60, KEPAL)); f0 = T_((.004, -.110, .070), (4, 14, 0), (6, 16, 0), kn=KN(-.160, toleh=-20, jin=14), kr=KR(.210), pd=(1, 0, -6), rahang=16, **ka(96, 12, 0, 10, KEPAL), **ki(-10, 36, 0, 66, KEPAL)); f1 = {**f0, "geser": (.004, -.116, .074)}
    K = [(0, D0), (.42, a0), (.56, {**a0, "geser": (0, -.066, .012)}), (.84, b0), (1.16, b1), (1.48, c0), (1.96, d0), (2.60, d1), (2.84, e0), (2.94, {**e0, "geser": (0, -.086, .016)}), (3.08, f0), (3.20, f1), (4.05, f1), (4.60, T_((0, -.030, .030), (0, 0, 0), (0, 0, 0), kn=KN(-.070, toleh=-18), kr=KR(.100), pd=(1, 0, 0), **dua(6, 26, 0, 30))), (T, D0)]
    def inti(t, W):
        h = (W["tangan_kanan"][:3, 3] + W["tangan_kanan"][:3, :3] @ (ARAH["kanan"] * .07)); q = hidup(t, .22, .40, .98, 1.12); return (h, ry(200 * t), .8 * q) if q > .03 else NOL
    def jl(t, W): p = naik_(t, .88, 1.24); q = hidup(t, .86, .92, 3.9, 4.4); return (A(0, .0, .52), np.eye(3), A(max(.02, q), 1, max(.02, p * (SX[2] - .55)))) if p > .01 and q > .02 else NOL
    sk = lambda t: 1.28 * hidup(t, 1.34, 1.92, 4.50, 4.90); bk = lambda t: naik_(t, 1.92, 2.56) * (1 - naik_(t, 4.02, 4.50)) + .04 * sin(6 * t) * hidup(t, 2.5, 2.7, 3.9, 4.1)
    letak = lambda t, W: (SX + A(0, .12 + .05 * hidup(t, 2.9, 3.1, 3.8, 4.1) * abs(sin(16 * t)), 0), ry(26 * max(0, t - 1.3)))
    al = lambda t, W: (SX, ry(-40 * t), A(1, max(.03, hidup(t, 1.18, 1.42, 4.70, 5.00)), 1) * max(.03, hidup(t, 1.14, 1.40, 4.72, 5.04)) * 1.2) if 1.15 < t < 5.03 else NOL
    def gg(i):
        def f(t, W): q = hidup(t, 1.50 + .10 * i, 1.90 + .10 * i, 4.24, 4.66); a = rad((52, 180, -52)[i]); r = .60 + .255 * q; return (SX + A(sin(a) * r, .07, cos(a) * r), rx(-90) @ rz((-150, -150, -150)[i] * t), .78 * q) if q > .03 else NOL
        return f
    def chy(t, W): q = hidup(t, 2.10, 2.60, 3.9, 4.3); return (SX + A(0, .62, 0), ry(60 * t), (.55 + .50 * hidup(t, 2.95, 3.10, 3.8, 4.1)) * q * (1 + .07 * sin(30 * t))) if q > .03 else NOL
    def tg(t, W): q = hidup(t, 3.06, 3.16, 3.84, 4.14); return (SX + A(0, .25, 0), ry(200 * t), A(.3 + 1.05 * q + .08 * sin(44 * t) * q, .92, .3 + 1.05 * q + .08 * sin(44 * t) * q)) if q > .02 else NOL
    TK.FPS["Teratai_Raksasa"] = 60; klip("Teratai_Raksasa", T, Kurva(K, T), efek_sendiri={"efek_inti": inti, "efek_jalur": jl, "efek_padat_alas": al, **gerak_bunga("efek_padat_bunga_", LAPIS, letak, bk, sk), **{f"efek_padat_gigi_{i + 1}": gg(i) for i in range(NG)}, "efek_cahaya": chy, "efek_tiang": tg, "efek_kejut": cincin([(.86, .50, .8), (1.34, SX[2], 1.2), (2.20, SX[2], 1.5), (3.08, SX[2], 1.7), (3.44, SX[2], 1.8), (3.78, SX[2], 1.5)], .55), **percik_sekali(lambda W: SX + A(0, .75, 0), [(2.20, 3.4, 2.4), (3.10, 4.4, 2.8), (3.48, 4.6, 2.8)], jatuh=-.25), **hujan(2.3, 4.6, SX[2])})
def gerak():
    for i in range(8): TK.SKALA[f"kelopak_luar_{i + 1}"] = lambda h: h < .5
    TK.PANDANG.update(Kelopak_Terbang=(1.05, 1.70), Teratai_Raksasa=(1.10, 1.95)); klip_siap("Diam", "Siaga", "Jalan", "Lari", "Lompat", "Pukul", "Tendang", "Melambai", "Bicara", "Kena"); lari_biasa(38, 80, 20); kelopak_terbang(); teratai_raksasa()
