# jurus.py - gerakan Selene: busur dijinjing di tangan kiri; Tembak Panah, Panah Bulan (sabit bulan raksasa melesat), Hujan Bintang (panah cahaya ditembakkan ke langit lalu jatuh berhamburan)
from gerak_busur import *; import efek_jurus as EJ, gerak_alat as GA, gerak_busur as GB
from efek_jurus import lin, PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, tahan, garis3
from burung import padatkan, campur_w
EFEK_SENDIRI = {}; BR_, UN_, KN_ = lin("#7f9dff"), lin("#b79cf7"), lin("#f0f3ff"); NJ = 10
kilau = lambda lo=.012, hi=.030: (lambda c: bintang(c, EJ._r.uniform(lo, hi), BR_ if EJ._r.uniform() < .6 else UN_, 1.0, .16))
def sabit_(r=1.0, t=.30, pipih=.34, a0=36, a1=324):
    """bulan sabit pejal berjari-jari r pada bidang XY, terbuka ke +X"""
    a = np.radians(np.linspace(a0, a1, 40)); u = np.linspace(0, 1, 40); return pipa([(math.cos(q) * r, math.sin(q) * r, 0) for q in a], t * np.sin(np.pi * u) ** .8 + .004, 40, 12, halus=False, acuan=lambda _: A(0, 0, 1), pipih=pipih)
def bangun_efek():
    EJ.benih(211); E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(kilau(.014, .036), 13, (.03, .24), BR_, .11)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(kilau(.008, .022), 40, 1.15, (.1, 2.1), (-.7, 1.6))
    E_["efek_kejut"] = kejut(BR_, UN_, kilau(.018, .040), 22)
    W_ = dict(batang_panah="#b9bfd6", mata_panah="#eef1ff", bulu_panah="#dfe5ff"); E_["efek_padat_panah"] = padatkan([(J[0] - A(0, 0, PJG_PANAH * .5), J[1], W_[n]) for n, J in panah_jaring()], .0022, "#262b4a", kuat_=.25)
    u = np.linspace(0, 1, 14); P_ = np.stack([0 * u, 0 * u, -.10 - 1.15 * u], 1); E_["efek_jejak_panah"] = EK.gab([EK.pita_efek(P_, lambda p, o=o: o, .030 * (1 - u) + .001, KN_, BR_, .80 * (1 - u) ** .7, 2) for o in (A(1, 0, 0), A(0, 1, 0))])
    P_ = np.stack([0 * u, 0 * u, -.04 + .66 * u], 1); f = np.sin(np.pi * np.clip(.06 + .90 * u, 0, 1)) ** .6; E_["efek_cahaya_panah"] = EK.gab([EK.pita_efek(P_, lambda p, o=o: o, .040 * f + .002, KN_, BR_, .55 * f, 2) for o in (A(1, 0, 0), A(0, 1, 0))] + [bintang((0, 0, PJG_PANAH), .10, BR_, .95, .12), EK.halo(A(0, 0, PJG_PANAH), .10, UN_, .5, 6, 12)])
    J = sabit_(); t = np.clip((J[0][:, 0] + 1) / 1.7, 0, 1); c = campur_w("#f6f7ff", "#8fa2f2", t); E_["efek_padat_bulan"] = padatkan([(J[0], J[1], c)], .014, "#39407a", kuat_=.20); E_["efek_padat_bulan_terbang"] = E_["efek_padat_bulan"]
    u = np.linspace(0, 1, 60); th = TAU * u; E_["efek_cahaya_bulan"] = EK.gab([EK.halo(A(0, 0, 0), 1.45, BR_, .30, 8, 28), *[EK.pita_efek(np.stack([r * np.cos(th), r * np.sin(th), 0 * th], 1), lambda p: A(0, 0, 1), np.full(60, w), c_, c_, np.full(60, al), 1) for r, w, c_, al in ((1.36, .016, KN_, .8), (1.50, .030, BR_, .45))], *[bintang((math.cos(b) * 1.43, math.sin(b) * 1.43, 0), .075 if k % 2 else .12, UN_ if k % 2 else BR_, 1.0) for k, b in enumerate(np.arange(12) * TAU / 12)]])
    L_ = [EK.pita_efek(np.stack([x + 0 * u, y + 0 * u, -.05 - (1.5 - abs(y)) * u], 1), lambda p: A(1, 0, 0), .040 * (1 - u) + .001, KN_, BR_, .55 * (1 - u), 1) for x, y in ((0, -.95), (0, -.5), (0, 0), (0, .5), (0, .95))]; E_["efek_ekor_bulan"] = EK.gab(L_)
    # panah cahaya yang jatuh: ujung ke bawah (-Y), ekor cahaya ke atas
    u = np.linspace(0, 1, 12); P_ = np.stack([0 * u, 1.05 * u, 0 * u], 1); f = np.minimum(1, u / .08) * (1 - u) ** .8; jt_ = EK.gab([EK.pita_efek(P_, lambda p, o=o: o, .060 * f + .001, KN_, BR_, .95 * (1 - u) ** .5, 2) for o in (A(1, 0, 0), A(0, 0, 1))] + [bintang((0, .05, 0), .130, UN_, 1.0, .16)]); cc = EK.gab([EJ.lingkaran(1.0, .070, BR_, .75), EJ.lingkaran(1.0, .018, PUTIH, 1.0), EJ.lingkaran(.62, .030, UN_, .7)] + [kilau(.05, .10)((math.cos(b) * 1.05, .10, math.sin(b) * 1.05)) for b in np.arange(7) * TAU / 7])
    pj = padatkan([(J[0] @ rx(90).T * A(1.5, .62, 1.5) + A(0, PJG_PANAH * .62, 0), J[1], W_[n]) for n, J in panah_jaring(k=1.25)], .0030, "#2f3766", kuat_=.20)
    for i in range(NJ): E_[f"efek_jatuh_{i + 1}"] = jt_; E_[f"efek_riak_{i + 1}"] = cc; E_[f"efek_padat_jatuh_{i + 1}"] = pj
    E_["efek_ledak"] = EK.gab([bintang((0, 0, 0), .62, BR_, 1.0, .10, 4), bintang((0, 0, 0), .42, UN_, 1.0, .10, 5), EK.halo(A(0, 0, 0), .55, KN_, .6, 8, 18)] + [kilau(.03, .07)(EJ.arah_acak() * EJ._r.uniform(.35, .85)) for _ in range(24)])
bangun_efek()

# ---------------------------------------------------------------- sikap
PTR = 30
JK = dict(lengan_kiri=(7, 25, 2), siku_kiri=20, puntir_kiri=PTR, jari_kiri=GEN); PKN = lambda t: {}
def tb(g=(0, -.016, 0), pg=(0, 6, 0), bd=(3, -4, 0), kn=KN(-.045, -.016, toleh=-16), kr=KR(.050, .016), pd=(0, 0, 0), **x): return T_(g, pg, bd, kn=kn, kr=kr, pd=pd, **{**JK, **x})
AR = dict(g=(0, -.040, .000), pg=(1, -54, 0), bd=(-1, -20, 0), kn=KN(-.150, .020, toleh=-78), kr=KR(.150, -.030, toleh=-22), pd=(1, 0, 0))          # berdiri menyamping, bahu kiri ke sasaran
ar = lambda **x: tb(**{**AR, **x}); SKN = lambda t0, t1, t2, t3: {"kanan": [(0, 0, (-.30, .02, -.16)), (t0, 0, (-.30, .02, -.16)), (t1, 14, (-.20, .085, -.24)), (t2, 14, (-.22, .085, -.25)), (t3, 0, (-.26, .02, -.20))]}
def ambil_pasang(d=0.0):
    """kunci tubuh, busur, dan tangan kanan dari sikap jinjing sampai ekor panah terpasang di tali (t 0 - .98 + d)"""
    K = [(0, tb()), (.22, tb(g=(-.004, -.026, .0), pg=(1, 0, 0), bd=(3, -6, -2), pd=(.8, -4, 4))), (.42, tb(g=(-.006, -.032, .0), pg=(2, -8, 0), bd=(3, -12, -3), pd=(1, -8, 8), kr=KR(.070, .010))), (.66, tb(g=(-.004, -.030, .0), pg=(1, -20, 0), bd=(1, -10, 0), pd=(1, -4, 4), kr=KR(.100, .002, y=.012, toleh=0), kn=KN(-.080, .000, toleh=-36))), (.98 + d, ar(g=(0, -.034, .0), pg=(1, -42, 0), bd=(1, -16, 0), pd=(1, -2, 8), kr=KR(.140, -.022, toleh=-14), kn=KN(-.130, .014, toleh=-64)))]
    b = [Kb(0), Kb(.16), Kb(.44, (.200, -.260, .260), (.25, -.55, .80), (.42, .74, .50)), Kb(.72, (.110, -.110, .400), (.02, -.22, 1), (.42, 1, .10)), Kb(.98 + d, (.045, -.080, .360), (.10, -.14, 1), (.34, 1, .10))]
    k = [Kn(0, di_tempat(0), w=0), Kn(.10, di_tempat(0), w=0), Kn(.38, di_tempat(0)), Kn(.46, di_tempat(0)), Kn(.66, di_tempat(.36)), Kn(.82, (-.200, -.050, .130), (.45, -.25, 1), (.10, 1, .1))]
    return K, b, k
def panah_terbang(t0, naik=0.0, v=11.0, lama=.42):
    """anak panah padat dan jejaknya melesat dari busur sesudah dilepas"""
    S_ = {}
    def awal(t, W):
        if "R" not in S_: S_["R"] = W["busur"][:3, :3] @ RB; S_["p"] = W["busur"][:3, 3] + S_["R"] @ A(0, 0, .16)
        return S_["p"], S_["R"]
    def f(t, W): u = t - t0; p, R = awal(t, W) if u >= 0 else (0, 0); return (p + R[:, 2] * v * u, R @ rz(500 * u), 1.0 if u < lama - .06 else max(.01, (lama - u) / .06)) if 0 <= u < lama else NOL
    def j(t, W): u = t - t0; p, R = awal(t, W) if u >= 0 else (0, 0); return (p + R[:, 2] * v * u, R, A(1, 1, min(1, .15 + u * 8)) * (1 if u < lama - .12 else max(.01, (lama - u) / .12))) if 0 <= u < lama else NOL
    return {"efek_padat_panah": f, "efek_jejak_panah": j}
pusat_tali = lambda W: W["tali_busur"][:3, 3]; muka_busur = lambda W: W["busur"][:3, 3] + W["busur"][:3, :3] @ RB[:, 2] * .12
KP = lambda dz=.0: ((.020, .070, .555 + dz), (.125, .0, 1), (.12, 1, 0))
def tembak():
    K, b, k = ambil_pasang(); tl = 1.98; p, z, y = KP()
    K += [(1.22, ar(g=(0, -.036, .0), pd=(1, 0, 4))), (1.62, ar(bd=(-3, -22, 0))), (tl, ar(bd=(-3, -22, 0), g=(0, -.041, -.002))), (tl + .06, ar(bd=(-4, -25, 0), g=(0, -.040, -.006))), (tl + .32, ar(bd=(-2, -22, 0), g=(0, -.038, .0))), (2.72, tb(g=(0, -.030, 0), pg=(1, -20, 0), bd=(2, -8, 0), pd=(.7, 0, 0), kr=KR(.100, -.004, y=.014, toleh=-4), kn=KN(-.090, .000, toleh=-40))), (3.05, tb(kn=KN(-.045, -.016, toleh=-16, y=.004))), (3.2, tb())]
    b += [Kb(1.22, (.040, .020, .430), (.12, -.02, 1), (.22, 1, .02)), Kb(1.62, p, z, y), Kb(tl, p, z, y), Kb(tl + .07, (.020, .066, .562), (.125, -.05, 1), (.12, 1, .06)), Kb(tl + .30, (.030, .050, .545), (.12, -.20, 1), (.14, 1, .2)), Kb(2.62, (.130, -.180, .340), (.10, -.70, .72), (.30, .66, .70)), Kb(3.0), Kb(3.2)]
    k += [Kn(tl + .07, (-.090, .085, -.050), (.20, .05, 1), (.0, 1, 0)), Kn(tl + .30, (-.150, .080, -.110), (.35, .0, 1), (.0, 1, .1)), Kn(2.70, (-.22, -.12, -.02), (.2, -.5, .8), (.0, .8, .5), 0), Kn(3.2, di_tempat(0), w=0)]
    susun_busur("Tembak_Panah", 3.2, K, b, k, [(0, 0), (1.04, 0), (1.62, 1), *getar_tali(tl)], .98, tl, .42, siku=SKN(.98, 1.55, tl + .2, 2.6), efek_sendiri={**panah_terbang(tl), **percik_sekali(muka_busur, [(tl, tl + .5, .9)], jatuh=.05), "efek_kejut": cincin([(tl, .30, .55)], .5)})
def panah_bulan():
    """bulan sabit terbit di belakang, cahaya mengumpul di anak panah, lalu melesat sebagai sabit bulan raksasa"""
    K, b, k = ambil_pasang(); tl = 2.86; p, z, y = KP()
    K += [(1.22, ar(g=(0, -.040, .0), pd=(1, 0, 4))), (1.66, ar(bd=(-3, -22, 0), g=(0, -.055, .0))), (tl - .1, ar(bd=(-4, -23, 0), g=(0, -.075, -.004), kr=KR(.175, -.030, toleh=-22), kn=KN(-.170, .020, toleh=-78))), (tl, ar(bd=(-4, -23, 0), g=(0, -.075, -.004), kr=KR(.175, -.030, toleh=-22), kn=KN(-.170, .020, toleh=-78))), (tl + .06, ar(bd=(-7, -28, 0), g=(0, -.080, -.022), kr=KR(.175, -.030, toleh=-22), kn=KN(-.170, .020, toleh=-78))), (tl + .50, ar(bd=(-3, -23, 0), g=(0, -.060, -.004), kr=KR(.175, -.030, toleh=-22), kn=KN(-.170, .020, toleh=-78))), (3.98, tb(g=(0, -.034, 0), pg=(1, -20, 0), bd=(2, -8, 0), pd=(.7, 0, 0), kr=KR(.100, -.004, y=.014, toleh=-4), kn=KN(-.090, .000, toleh=-40))), (4.35, tb(kn=KN(-.045, -.016, toleh=-16, y=.004))), (4.5, tb())]
    b += [Kb(1.22, (.040, .020, .430), (.12, -.02, 1), (.22, 1, .02)), Kb(1.66, p, z, y), Kb(tl, p, z, y), Kb(tl + .06, (.020, .074, .560), (.125, .03, 1), (.12, 1, -.04)), Kb(tl + .40, (.030, .060, .550), (.12, -.10, 1), (.14, 1, .1)), Kb(3.90, (.130, -.180, .340), (.10, -.70, .72), (.30, .66, .70)), Kb(4.28), Kb(4.5)]
    k += [Kn(tl + .06, (-.110, .085, -.070), (.20, .05, 1), (.0, 1, 0)), Kn(tl + .45, (-.170, .080, -.130), (.35, .0, 1), (.0, 1, .1)), Kn(3.95, (-.22, -.12, -.02), (.2, -.5, .8), (.0, .8, .5), 0), Kn(4.5, di_tempat(0), w=0)]
    q = lambda t, a, b_, c, d: float(sst(t, a, b_) * (1 - sst(t, c, d))); S_ = {}
    def bln(t, W): v = q(t, 1.30, 1.95, tl - .02, tl + .22); return (A(0, 1.22 + .10 * float(sst(t, 1.3, 2.0)), -.62), rz(-28 + 14 * (t - 1.3)), .62 * v * (1 + .02 * math.sin(6 * t))) if v > .02 else NOL
    def cbl(t, W): v = q(t, 1.40, 2.10, tl - .02, tl + .30); return (A(0, 1.32, -.66), rz(20 * (t - 1.4)), .64 * v * (1 + .02 * math.sin(6 * t + 1))) if v > .02 else NOL
    def ch(t, W): v = q(t, 1.60, 2.5, tl - .01, tl); return (W["panah_tangan"][:3, 3], W["panah_tangan"][:3, :3] @ RB @ rz(90 * int(t / .06)), A(1, 1, 1) * v * (1 + .06 * math.sin(40 * t))) if v > .02 and t < tl else NOL
    def trb(ek=False):
        def f(t, W):
            u = (t - tl) / .95
            if not 0 <= u <= 1: return NOL
            if "p" not in S_: S_["p"] = muka_busur(W)
            s = (.26 + .52 * float(sst(u, 0, .35))) * (1 if u < .78 else max(.01, (1 - u) / .22)); c = S_["p"] * A(1 - u, 1, 1) + A(0, -.10 * u, .10 + 4.3 * u ** .9); return c, rz(-14) if ek else rz(-14) @ ry(90), A(1, 1, 1.2) * s if ek else s
        return f
    susun_busur("Panah_Bulan", 4.5, K, b, k, [(0, 0), (1.04, 0), (1.70, .92), (tl - .1, 1), *getar_tali(tl)], .98, tl, .42, siku=SKN(.98, 1.55, tl + .2, 3.8), efek_sendiri={"efek_padat_bulan": bln, "efek_cahaya_bulan": cbl, "efek_cahaya_panah": ch, "efek_padat_bulan_terbang": trb(), "efek_ekor_bulan": trb(True), **percik_sekali(muka_busur, [(1.72, 2.4, .8), (tl, tl + .7, 1.7), (tl + .08, tl + .8, 1.2)], jatuh=.05), "efek_kejut": cincin([(1.45, .0, .80), (tl, .35, 1.20)], .75), **hujan(1.3, 4.1, .1, turun=-.14)})
def hujan_bintang():
    """membidik ke langit; bintang meledak di atas lalu panah cahaya jatuh berhamburan di depan"""
    K, b, k = ambil_pasang(); tl = 2.16; el = 52; zt = A(.04, math.sin(math.radians(el)), math.cos(math.radians(el))); yt = A(.10, math.cos(math.radians(el)), -math.sin(math.radians(el))); p = (.020, .335, .405)
    U_ = dict(pg=(-2, -52, 0), bd=(-15, -20, 0), g=(0, -.040, -.020), pd=(1, 0, -36)); K += [(1.20, ar(g=(0, -.036, .0), pd=(1, 0, -6))), (1.68, ar(**U_)), (tl, ar(**U_)), (tl + .06, ar(**{**U_, "bd": (-18, -23, 0)})), (tl + .55, ar(**{**U_, "bd": (-12, -18, 0), "pd": (1, 0, -30)})), (3.10, ar(g=(0, -.036, 0), pg=(1, -36, 0), bd=(0, -12, 0), pd=(1, 0, -4))), (3.75, tb(g=(0, -.030, 0), pg=(1, -20, 0), bd=(2, -8, 0), pd=(.7, 0, 2), kr=KR(.100, -.004, y=.014, toleh=-4), kn=KN(-.090, .000, toleh=-40))), (4.15, tb(kn=KN(-.045, -.016, toleh=-16, y=.004))), (4.3, tb())]
    b += [Kb(1.20, (.040, .060, .430), (.10, .10, 1), (.20, 1, -.05)), Kb(1.68, p, zt, yt), Kb(tl, p, zt, yt), Kb(tl + .06, (.020, .345, .408), zt + A(0, .05, 0), yt), Kb(tl + .50, (.030, .310, .430), (.06, .60, .80), (.12, .80, -.60)), Kb(3.05, (.060, .020, .480), (.10, -.20, 1), (.20, 1, .2)), Kb(3.65, (.130, -.180, .340), (.10, -.70, .72), (.30, .66, .70)), Kb(4.08), Kb(4.3)]
    k += [Kn(tl + .06, (-.100, -.040, -.050), zt, yt), Kn(tl + .45, (-.170, -.030, -.110), (.3, .3, 1), (.0, 1, -.2)), Kn(3.0, (-.22, -.12, -.02), (.2, -.5, .8), (.0, .8, .5), 0), Kn(4.3, di_tempat(0), w=0)]
    q = lambda t, a, b_, c, d: float(sst(t, a, b_) * (1 - sst(t, c, d))); te = tl + .30; pe = A(.05, 2.72, 1.35); g = np.random.default_rng(12); J_ = [(te + .16 + .038 * i, g.uniform(-1.15, 1.15), g.uniform(.70, 2.45)) for i in range(3 * NJ)]
    def ch(t, W): v = q(t, 1.45, 2.0, tl - .01, tl); return (W["panah_tangan"][:3, 3], W["panah_tangan"][:3, :3] @ RB @ rz(90 * int(t / .06)), A(1, 1, 1) * v) if v > .02 and t < tl else NOL
    def lp(t, W): u = (t - te) / .85; return (pe, rz(40 * u) @ ry(30 * u), (.25 + 1.0 * float(sst(u, 0, .25))) * (1 if u < .5 else max(.01, (1 - u) / .5))) if 0 <= u <= 1 else NOL
    def jth(i):
        def f(t, W):
            for t0, x, z in J_[i::NJ]:
                u = (t - t0) / .24
                if 0 <= u <= 1.25: y = 2.55 * (1 - u); return (A(x * (.35 + .65 * min(u, 1)), max(.0, y), 1.25 + (z - 1.25) * (.35 + .65 * min(u, 1))), np.eye(3), A(1, 1, 1) * (1 if u < 1 else max(.01, (1.25 - u) / .25)))
            return NOL
        return f
    def jpd(i):
        """panah padat: menancap sebentar di tanah lalu mengecil"""
        def f(t, W):
            for t0, x, z in J_[i::NJ]:
                u = (t - t0) / .24
                if 0 <= u <= 2.1: q = min(u, 1); y = 2.55 * (1 - q) - .05 * (u >= 1); return A(x * (.35 + .65 * q), y, 1.25 + (z - 1.25) * (.35 + .65 * q)), ry(40 * i) @ rx(3 * math.sin(40 * u) * (u > 1) * max(0, 2 - u)), 1.0 if u < 1.7 else max(.01, (2.1 - u) / .4)
            return NOL
        return f
    def ria(i):
        def f(t, W):
            for t0, x, z in J_[i::NJ]:
                u = (t - t0 - .24) / .38
                if 0 <= u <= 1: return A(x, .012, z), ry(60 * u + 40 * i), A(.05 + .24 * u ** .6, .3 * (1 - u) + .05, .05 + .24 * u ** .6) * (1 if u < .6 else max(.01, (1 - u) / .4))
            return NOL
        return f
    susun_busur("Hujan_Bintang", 4.3, K, b, k, [(0, 0), (1.04, 0), (1.70, 1), *getar_tali(tl)], .98, tl, .42, siku={"kanan": [(0, 0, (-.30, .02, -.16)), (.98, 0, (-.30, .02, -.16)), (1.62, 12, (-.22, -.06, -.22)), (tl + .2, 12, (-.24, -.06, -.23)), (2.9, 0, (-.26, .0, -.20))]}, efek_sendiri={"efek_cahaya_panah": ch, **panah_terbang(tl, v=7.5, lama=.32), "efek_ledak": lp, **{f"efek_jatuh_{i + 1}": jth(i) for i in range(NJ)}, **{f"efek_padat_jatuh_{i + 1}": jpd(i) for i in range(NJ)}, **{f"efek_riak_{i + 1}": ria(i) for i in range(NJ)}, **percik_sekali(muka_busur, [(tl, tl + .5, 1.0)], jatuh=.05), "efek_kejut": cincin([(1.60, .0, .70)], .7), **hujan(2.2, 4.0, .5)})
def pose_selene(k):
    """kain selendang di bahu ikut lengan"""
    return pose_busur(k)
def gerak():
    from tokoh import PR_, UKURAN, QA, QB, QN
    siap_busur((QA + QN * .10 - (QA + QB) / 2, QN), 40, UKURAN["kepala"]); luar_rok(PR_, UKURAN["kaki"], UKURAN["badan"], bintang_gantung=.022); TK.PANDANG.update(Tembak_Panah=(.25, 1.30), Panah_Bulan=(.55, 1.55), Hujan_Bintang=(.75, 1.62)); klip_siap("Diam", "Jalan", "Lari", "Lompat"); lari_biasa(34, 74, 20); jinjing("Diam", "Jalan", "Lari", "Lompat", angkat=7, buka=25, putar=2, puntir=PTR); tembak(); panah_bulan(); hujan_bintang()
