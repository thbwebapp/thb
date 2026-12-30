# jurus.py - gerakan Narumi: cabut pedang, siaga, tebas, tebasan kilat, naga kilat, sarungkan
from pedang import *; import efek as EK
UJ, PK = TU.TSU + TU.BIL, .22
def jj(t0, t1): return dict(tangan="kanan", tulang="pedang_tangan", warna=(EK.lin("#d9bcff"), EK.lin("#9a5cff"), EK.lin("#5a2be0")), ujung=UJ, pangkal=PK, miring=TU.MIRING, t0=t0, t1=t1)
def B(t, p, y, z): return (t, "B", p, y, z)
def S(t, s): return (t, "S", s)
# arah pedang (dunia, menghadap +Z; kanan tokoh = -X): posisi genggaman terhadap tengah bahu, arah ujung, arah mata
CH = ((-.02, -.27, .34), (.03, .40, .92), (0, -.92, .40))
JODAN = ((-.02, .17, .10), (.0, .58, -.82), (0, .82, .58))

# ---------------------------------------------------------------- sikap tubuh
TK_K = lambda dz, dx=-.016, y=0, toleh=-4, jin=0, naik=0, gt=0: (dx, y, dz, toleh, naik, jin, gt)
def T_(g=(0, 0, 0), pg=(0, 0, 0), bd=(0, 0, 0), kn=(-.016, 0, -.045, -16, 0, 0, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(1, 0, 2), **x): return P(geser=g, pinggul=pg, badan=bd, pandang=pd, tapak_kanan=kn, tapak_kiri=kr, **x)
D1 = P(lengan_kanan=(4, 25, 6), lengan_kiri=(2, 25, 4))                       # berdiri: lengan sedikit terbuka supaya lengan panjang dan sarung bebas
SG = dict(g=(0, -.060, .012), pg=(3, 6, 0), bd=(5, -3, 0), kn=TK_K(.150), kr=(.020, 0, -.165, 20, 0, 18, 0))           # siaga: kaki kanan di depan
def sg(**x): return T_(**{**SG, **x})
def diam_():
    Diam(); n, l, f, u, e = TK.KLIP.pop()
    def f2(t):
        k = f(t); b = math.sin(TAU * t / 4)
        for n_ in ("kanan", "kiri"): a = np.array(D1[f"lengan_{n_}"], float); k[f"lengan_{n_}"] = tuple(a + (1.2 * b, 1.0 * b, 0))
        return k
    klip("Diam", l, f2, True)

# ---------------------------------------------------------------- efek petir
EFEK_SENDIRI = {}
_r = np.random.default_rng(23); lin = EK.lin; UNGU, MUDA, PUTIH, BIRU = lin("#a45cf0"), lin("#e2b8ff"), lin("#ffffff"), lin("#7a86ff")
def zig(a, b, n=4, g=.16):
    P_ = [A(*a), A(*b)]
    for i in range(n):
        Q = [P_[0]]
        for p, q in zip(P_[:-1], P_[1:]): L_ = np.linalg.norm(q - p); Q += [(p + q) / 2 + _r.normal(size=3) * L_ * g * (1.0 if i < 2 else .75), q]
        P_ = Q
    return np.array(P_)
def baut(P_, w, alfa=1.0, runcing=True):
    """kilat: dua pita bersilang (terlihat dari segala arah), pendar lebar dan inti putih"""
    n = len(P_); u = np.linspace(0, 1, n); k = (1 - u) ** .5 * .8 + .2 if runcing else np.sin(np.pi * np.clip(u * .96 + .02, 0, 1)) ** .4; L_ = []; t = nrm(P_[-1] - P_[0]); e1 = nrm(np.cross(t, A(.3, .9, .2) if abs(t[1]) < .9 else A(1, 0, .2))); e2 = np.cross(t, e1)
    for e in (e1, e2):
        for hw, c, a in ((3.4, UNGU, .38), (1.0, PUTIH, 1.0)):
            V = np.concatenate([P_ + e * (w * hw * k)[:, None], P_, P_ - e * (w * hw * k)[:, None]]); C_ = np.concatenate([np.column_stack([np.tile(c if hw < 2 else UNGU, (n, 1)), np.zeros(n) if hw > 2 else np.full(n, a * alfa * .8)]), np.column_stack([np.tile(MUDA if hw > 2 else PUTIH, (n, 1)), np.full(n, a * alfa)]), np.column_stack([np.tile(c, (n, 1)), np.zeros(n) if hw > 2 else np.full(n, a * alfa * .8)])]); L_.append((V, kisi(3, n), C_))
    return EK.gab(L_)
def bercabang(a, b, w, cabang=3, n=4, g=.16):
    M = zig(a, b, n, g); L_ = [baut(M, w)]
    for _ in range(cabang): i = int(len(M) * _r.uniform(.2, .75)); d = nrm(nrm(A(*b) - A(*a)) + _r.normal(size=3) * .8); L_.append(baut(zig(M[i], M[i] + d * np.linalg.norm(A(*b) - A(*a)) * _r.uniform(.2, .38), 3, g), w * .6, .9))
    return EK.gab(L_)
def bangun_efek():
    E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = EK.gab([bercabang(d * .02, d * _r.uniform(.16, .30), .0032, 1, 3, .2) for d in (nrm(_r.normal(size=3)) for _ in range(6))] + [EK.halo(A(0, 0, 0), .12, MUDA, .35, 8, 14)])
    for i in range(3): E_[f"efek_sambar_{i + 1}"] = EK.gab([bercabang((_r.uniform(-.25, .25), 2.7, _r.uniform(-.2, .2)), (0, 0, 0), .0105, 5, 5, .13), bercabang((_r.uniform(-.5, .5), 2.3, _r.uniform(-.4, .4)), (_r.uniform(-.3, .3), 0, _r.uniform(-.2, .2)), .0055, 3, 5, .15)])
    # sabit tebasan mendatar: busur besar di depan tubuh, inti putih, tepi ungu, dan kilat di sepanjangnya
    a = np.radians(np.linspace(-88, 96, 60)); u = np.linspace(0, 1, 60); Lb = []
    for r, w, c0, c1, al, gr in ((1.10, .150, MUDA, UNGU, .85, 4), (1.17, .030, PUTIH, PUTIH, 1.0, 1), (.98, .020, BIRU, UNGU, .8, 1), (1.25, .010, UNGU, MUDA, .8, 1)): P_ = np.stack([-r * np.sin(a), .05 * np.sin(a * 1.5), r * np.cos(a)], 1); f = np.sin(np.pi * np.clip(u, .0, 1)) ** .8; Lb.append(EK.pita_efek(P_, lambda p: nrm(A(p[0] * .25, 1, p[2] * .25)), w * f + .0008, c0, c1, al * f ** .6, gr, .15))
    for k in range(5): i, j = sorted(_r.choice(np.arange(6, 54), 2, replace=False)); j = max(j, i + 9); p = lambda q: A(-1.15 * math.sin(a[min(q, 59)]), _r.uniform(-.06, .06), 1.15 * math.cos(a[min(q, 59)])); Lb.append(baut(zig(p(i), p(j), 4, .14), .0050, .95, False))
    E_["efek_sabit"] = EK.gab(Lb)
    # cincin kejut + retakan petir di tanah
    t = np.linspace(0, TAU, 61); Lb = [EK.pita_efek(np.stack([np.cos(t) * r, 0 * t + .012, np.sin(t) * r], 1), lambda p: A(0, 1, 0), np.full(61, w), c, c, np.full(61, al), 1) for r, w, c, al in ((1.0, .045, UNGU, .6), (1.0, .014, PUTIH, .95), (.72, .020, MUDA, .6))]
    E_["efek_kejut"] = EK.gab(Lb); Lb = []
    for i in range(9): b = TAU * i / 9 + _r.uniform(-.2, .2); M = zig((0, .015, 0), (math.cos(b) * _r.uniform(.8, 1.25), .015, math.sin(b) * _r.uniform(.8, 1.25)), 4, .15); M[:, 1] = .015 + .02 * np.abs(np.sin(np.arange(len(M)))); Lb.append(baut(M, .0085))
    E_["efek_retak"] = EK.gab(Lb + [EK.halo(A(0, .06, 0), .55, UNGU, .55, 8, 24)])
    # naga petir: tubuh bersisik melilit naik, sirip punggung, kepala bertanduk, sungut, surai
    n = 120; u = np.linspace(0, 1, n); th = TAU * 1.75 * u + .3; r = .64 - .13 * u + .05 * sst(u, .86, 1.0); P_ = np.stack([r * np.sin(th), .08 + 1.86 * u ** .95 + .030 * np.sin(22 * u) + .10 * sst(u, .88, 1.0), r * np.cos(th)], 1); q_ = np.gradient(P_, axis=0); q_ /= np.linalg.norm(q_, axis=1)[:, None]; luar = np.stack([np.sin(th), 0 * th, np.cos(th)], 1); s_ = np.cross(q_, luar); s_ *= np.sign(s_[:, 1])[:, None]; s_ /= np.linalg.norm(s_, axis=1)[:, None]; o_ = np.cross(s_, q_); o_ *= np.sign((o_ * luar).sum(1))[:, None]
    GELAP, SISIK, TERANG = lin("#4a22b8"), lin("#8f5cf5"), lin("#efe2ff"); rb = np.interp(u, [0, .06, .30, .62, .86, 1], [.004, .020, .056, .066, .056, .054])
    def tabung(P_, r, up, m=12, warna=None, pipih=1.0):
        """pipa berwarna: up = arah punggung tiap titik; warna(sudut dari punggung 0-1, bagian 0-1) -> rgb"""
        P_ = np.asarray(P_, float); k_ = len(P_); t = np.gradient(P_, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; up = np.broadcast_to(np.asarray(up, float), P_.shape); a_ = up - t * (up * t).sum(1)[:, None]; a_ /= np.linalg.norm(a_, axis=1)[:, None]; b_ = np.cross(t, a_); c = np.linspace(0, TAU, m, endpoint=False); r = np.broadcast_to(r, k_); V = (P_[:, None] + a_[:, None] * (np.cos(c)[None, :] * r[:, None])[..., None] + b_[:, None] * (np.sin(c)[None, :] * r[:, None] * pipih)[..., None]).reshape(-1, 3); T = kisi(k_, m, True); d = (1 - np.cos(c)) / 2; C_ = np.stack([[warna(x, y) for x in d] for y in np.linspace(0, 1, k_)]).reshape(-1, 3); return pal_c(V, T, C_, P_, k_, m)
    def pal_c(V, T, C_, P_, k_, m):
        f = V[T]; nn = np.cross(f[:, 1] - f[:, 0], f[:, 2] - f[:, 0]); ct = np.repeat(P_, m, 0)[T].mean(1); T = T if (nn * (f.mean(1) - ct)).sum() > 0 else T[:, ::-1]; return V, T, np.column_stack([np.clip(C_, 0, 1), np.ones(len(V))])
    sisik = lambda d, y: (GELAP * (1 - sst(d, .10, .55)) + SISIK * sst(d, .10, .55)) * (1.0 if int(round(y * 119)) % 3 else 1.75) * (1 - sst(d, .62, .80)) + TERANG * (1.0 if int(round(y * 119)) % 3 else .62) * sst(d, .62, .80)
    polos = lambda a_, b_: (lambda d, y: a_ * (1 - y) + b_ * y); Lp = [tabung(P_, rb, s_, 14, sisik, .86)]
    for i in range(10, n - 4, 3): h = rb[i] * 1.15 + .010; Lp.append(tabung(np.array([P_[i] + s_[i] * rb[i] * .8, P_[i] + s_[i] * (rb[i] + h * .6) - q_[i] * h * .35, P_[i] + s_[i] * (rb[i] + h) - q_[i] * h * .95]), [rb[i] * .34, rb[i] * .20, .001], o_[i], 5, polos(SISIK, TERANG), .45))                     # sirip punggung
    q, up = nrm(q_[-1] * A(1, .35, 1)), None; up = nrm(A(0, 1, 0) - q * q[1]); o = np.cross(up, q); h = P_[-1]; HS = 1.55; tt = lambda pts: np.array([h + (q * a_ + up * b_ + o * c_) * HS for a_, b_, c_ in pts]); kv = lambda pts, k_=12: kurva(tt(pts), k_)
    kpl = lambda d, y: (GELAP * (1 - sst(d, .15, .60)) + SISIK * sst(d, .15, .60)) * (1 - .55 * sst(y, .55, 1.0)) + TERANG * .55 * sst(y, .55, 1.0)
    Lp += [tabung(kv([(-.03, .0, 0), (.04, .022, 0), (.10, .024, 0), (.16, .012, 0), (.215, .010, 0), (.250, .004, 0)], 18), np.interp(np.linspace(0, 1, 18), [0, .25, .45, .62, .80, .92, 1], [.036, .058, .052, .036, .034, .030, .006]) * HS, up, 14, kpl, 1.02), tabung(kv([(.02, -.030, 0), (.09, -.058, 0), (.15, -.088, 0), (.205, -.104, 0)], 12), np.interp(np.linspace(0, 1, 12), [0, .4, .85, 1], [.030, .026, .018, .004]) * HS, up, 10, polos(SISIK, TERANG), 1.25)]
    for sd in (-1, 1):
        Lp += [tabung(kv([(.02, .050, sd * .028), (-.05, .110, sd * .050), (-.15, .150, sd * .070), (-.25, .150, sd * .085)], 14), np.linspace(.015, .001, 14) * HS, up, 7, polos(SISIK, TERANG)), tabung(kv([(-.10, .132, sd * .060), (-.13, .185, sd * .080), (-.19, .215, sd * .090)], 8), np.linspace(.009, .001, 8) * HS, up, 6, polos(SISIK, TERANG))]                       # tanduk bercabang
        Lp.append(tabung(kv([(.20, .000, sd * .030), (.26, -.020, sd * .100), (.20, -.080, sd * .170), (.06, -.060, sd * .200), (-.08, -.100, sd * .190)], 18), np.linspace(.0070, .0008, 18) * HS, up, 6, polos(TERANG, SISIK)))                                         # sungut
        Lp.append(tabung(kv([(.055, .056, sd * .040), (.095, .062, sd * .043), (.135, .044, sd * .034)], 7), A(.004, .010, .013, .012, .010, .006, .002) * HS, up, 6, polos(GELAP, SISIK)))                                                                                   # alis
        e_ = elip_jaring(h + (q * .098 + up * .040 + o * sd * .046) * HS, (.0200, .0200, .0200), None, 7, 9); Lp.append((e_[0], e_[1], np.tile(np.r_[1.0, .93, .55, 1], (len(e_[0]), 1))))                                                                                    # mata
        for a_ in (.135, .175, .215): Lp.append(tabung(tt([(a_, -.012, sd * .026), (a_ + .004, -.030, sd * .025), (a_ - .002, -.048, sd * .022)]), A(.0075, .0045, .0006) * HS, q, 5, polos(TERANG, PUTIH)))                                                                     # taring atas
        for a_, b_, c_ in ((.00, .02, .046), (-.01, -.02, .050), (.02, -.05, .040)): Lp.append(tabung(kv([(a_, b_, sd * c_), (a_ - .08, b_ * 1.6 + .01, sd * (c_ + .040)), (a_ - .19, b_ * 1.9 - .01, sd * (c_ + .055))], 9), np.linspace(.018, .001, 9) * HS, up, 6, polos(SISIK, TERANG), .55))                    # surai
    E_["efek_padat_naga"] = EK.gab(Lp); J = P_ + _r.normal(size=(n, 3)) * .030 + luar * .035; Lb = [baut(J[8:], .0045, .9, False), EK.halo(h + q * .15, .42, UNGU, .40, 8, 16)] + [baut(zig(P_[i] + s_[i] * .05, P_[i] + nrm(_r.normal(size=3) + luar[i]) * .20, 3, .2), .0040, .9) for i in range(12, n, 9)]; E_["efek_naga"] = EK.gab(Lb)
bangun_efek()
NOL = (A(0, 0, 0), np.eye(3), 0)
def acak_R(i): g = np.random.default_rng(int(i)); return ry(g.uniform(0, 360)) @ rx(g.uniform(0, 360))
def percik(di, waktu, s=1.0, tahan=.045):
    """percikan petir berkedip di titik di(W): tiga bentuk bergantian. waktu = [(t0, t1, ukuran)]"""
    def f(i):
        def g(t, W):
            for a, b, z in waktu:
                if a <= t <= b: k = int((t - a) / tahan); return (di(W), acak_R(k * 7 + i), z * s * (1 - .5 * (t - a) / max(b - a, .01))) if k % 3 == i else NOL
            return NOL
        return g
    return {f"efek_percik_{i + 1}": f(i) for i in range(3)}
def sambar(daftar):
    """sambaran dari langit: [(t, x, z, ukuran)]"""
    def f(i):
        def g(t, W):
            for q, (a, x, z, s) in enumerate(daftar):
                if a <= t < a + .26: k = int((t - a) / .04); return (A(x, 0, z), ry(97 * k + 40 * q), A(s, s, s) * (1 - .6 * max(0, (t - a - .1) / .16))) if (k + q) % 3 == i else NOL
            return NOL
        return g
    return {f"efek_sambar_{i + 1}": f(i) for i in range(3)}

# ---------------------------------------------------------------- gerakan
IAI = dict(g=(-.010, -.165, .010), pg=(10, 24, 0), bd=(14, 14, 0), kn=TK_K(.190, -.020, toleh=2), kr=(.030, 0, -.190, 34, 0, 20, 0), pd=(1, 0, 4))          # kuda-kuda cabut: tubuh menggulung ke arah sarung
def cabut():
    K = [(0, D1), (.22, T_((.010, -.030, 0), (2, 6, 0), (3, 4, 0), kr=(.018, .016, -.050, 14, 0, 10, 0), lengan_kanan=(30, 12, 20), siku_kanan=60)), (.40, T_((-.006, -.070, .0), (5, 16, 0), (8, 12, 0), kr=(.020, 0, -.150, 22, 0, 14, 0))), (.62, T_((-.004, -.090, .010), (6, 20, 0), (9, 16, 0), kn=(-.018, .020, .040, -6, 6, 0, 0), kr=(.020, 0, -.160, 24, 0, 16, 0))),
         (.84, T_((0, -.105, .050), (6, 16, 0), (9, 28, 0), kn=TK_K(.190, -.018), kr=(.020, 0, -.165, 24, 0, 24, 0))), (1.00, T_((.004, -.110, .060), (5, -10, 0), (6, -16, 0), kn=TK_K(.190, -.018), kr=(.020, 0, -.165, 22, 0, 26, 0))), (1.22, T_((.004, -.100, .050), (4, -14, 0), (5, -20, 0), kn=TK_K(.185, -.018), kr=(.020, 0, -.165, 20, 0, 24, 0))), (1.60, sg(g=(0, -.070, .020), kn=TK_K(.165))), (2.1, sg())]
    p = [S(.40, 0), S(.56, .035), S(.66, .07), S(.86, .60), B(.92, (.02, -.10, .50), (.98, .02, -.05), (.05, 0, 1)), B(.98, (-.10, -.06, .50), (.35, .10, .95), (-1, 0, .3)), B(1.05, (-.30, .02, .36), (-.72, .30, .62), (-.6, 0, -.8)), B(1.20, (-.38, .05, .24), (-.80, .46, .30), (-.3, -.2, -.9)), B(1.50, (-.16, -.08, .32), (-.20, .80, .56), (-.2, -.6, .76)), B(1.82, *CH), B(2.1, *CH)]
    susun("Cabut_Pedang", 2.1, K, p, [(.06, 0), (.36, 1), (2.1, 1)], [(.56, 2.1)], kiri_sarung=[(.02, 0), (.30, 1), (1.02, 1), (1.24, 0)], kiri_gagang=[(1.34, 0), (1.72, 1), (2.1, 1)], sarung=[(.16, (0, 0)), (.50, (.55, .02)), (.68, (.9, .05)), (.88, (1, .21)), (1.05, (.9, .10)), (1.45, (0, 0))], jejak=[jj(.885, 1.07)], efek_sendiri=percik(lambda W: pedang_di_sarung(W, 0)[0] + pedang_di_sarung(W, 0)[1][:, 1] * TU.TSU, [(.55, .80, .35)]))
def siaga():
    def n(t): b = math.sin(TAU * t / 2.6); return sg(g=(.003 * math.cos(TAU * t / 2.6), -.060 - .006 * b, .012), bd=(5 + 1.2 * b, -3, 0))
    q = lambda b: ((CH[0][0], CH[0][1] - .008 * b, CH[0][2]), (.03, .40 + .02 * b, .92), CH[2]); T = [0, .65, 1.3, 1.95, 2.6]; s = [0, 1, 0, -1, 0]
    susun("Siaga_Pedang", 2.6, [(t, n(t)) for t in T], [B(t, *q(b)) for t, b in zip(T, s)], [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], ulang=True, fps=30)
def tebas():
    K = [(0, sg()), (.26, sg(g=(-.008, -.050, -.020), pg=(1, -14, 0), bd=(-2, -12, -2), kn=TK_K(.130, toleh=-8))), (.36, sg(g=(-.004, -.060, .020), pg=(3, -6, 0), bd=(3, -8, 0), kn=(-.016, .030, .210, -4, 8, 0, 0))), (.46, sg(g=(.006, -.115, .110), pg=(8, 18, 0), bd=(16, 14, 3), kn=TK_K(.270), kr=(.020, 0, -.165, 22, 0, 34, 0))), (.60, sg(g=(.008, -.122, .118), pg=(8, 24, 0), bd=(17, 18, 3), kn=TK_K(.270), kr=(.020, 0, -.165, 22, 0, 36, 0))),
         (.80, sg(g=(.006, -.110, .112), pg=(6, 6, 0), bd=(9, 4, 0), kn=TK_K(.270), kr=(.022, 0, -.160, 20, 0, 34, 0))), (.90, sg(g=(-.004, -.115, .115), pg=(6, -20, 0), bd=(8, -24, 0), kn=TK_K(.270, toleh=-8), kr=(.024, 0, -.150, 14, 0, 38, 0))), (1.06, sg(g=(-.004, -.100, .120), pg=(4, -22, 0), bd=(5, -24, 0), kn=TK_K(.270, toleh=-8), kr=(.024, .010, -.120, 12, 0, 40, .1))),
         (1.26, sg(g=(.004, -.050, .150), pg=(0, 4, 0), bd=(-4, 0, 0), kn=TK_K(.270, toleh=-6), kr=(.026, .045, .120, 8, 6, 6, .2))), (1.42, sg(g=(.004, -.150, .210), pg=(10, 10, 0), bd=(19, -2, 0), kn=(-.016, 0, .270, -6, 0, 30, 0), kr=(.026, 0, .360, 6, 0, 0, 0))), (1.66, sg(g=(.004, -.150, .212), pg=(10, 10, 0), bd=(18, -2, 0), kn=(-.016, 0, .270, -6, 0, 32, 0), kr=(.026, 0, .360, 6, 0, 0, 0))),
         (1.90, sg(g=(.002, -.090, .110), kn=(-.016, 0, .250, -6, 0, 16, 0), kr=(.024, .035, .120, 12, 4, 10, .1))), (2.10, sg(g=(0, -.066, .040), kn=(-.016, .018, .190, -5, 0, 4, 0), kr=(.020, 0, -.150, 20, 0, 16, 0))), (2.4, sg())]
    p = [B(0, *CH), B(.16, (-.10, -.02, .24), (-.06, .97, .22), (0, -.2, .97)), B(.30, (-.17, .08, .08), (-.22, .82, -.52), (.1, .5, .86)), B(.40, (-.08, .07, .34), (-.10, .72, .68), (.35, -.6, .7)), B(.455, (.02, -.12, .43), (.30, .02, .95), (.55, -.82, -.1)), B(.51, (.13, -.33, .32), (.72, -.52, .46), (.2, -.6, -.75)), B(.62, (.15, -.36, .27), (.78, -.55, .28), (.1, -.35, -.93)),
         B(.78, (.13, -.24, .26), (.97, -.10, .20), (-.15, .1, .98)), B(.845, (-.02, -.15, .46), (.25, .02, .97), (-.97, 0, .25)), B(.91, (-.28, -.10, .38), (-.78, .10, .60), (-.6, .05, -.8)), B(1.02, (-.37, -.05, .22), (-.92, .22, .30), (-.28, 0, -.95)), B(1.24, *JODAN), B(1.30, (-.02, .20, .16), (0, .85, -.52), (0, .5, .85)), B(1.36, (-.01, .06, .43), (0, .62, .78), (0, -.78, .62)), B(1.42, (0, -.26, .42), (.02, -.10, .99), (0, -.99, -.1)), B(1.52, (0, -.36, .37), (.02, -.22, .97), (0, -.97, -.22)), B(1.68, (0, -.36, .36), (.02, -.20, .97), (0, -.97, -.2)), B(2.05, *CH), B(2.4, *CH)]
    uj = lambda W: ujung_pedang(W, .55)
    susun("Tebas", 2.4, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1), (.70, 1), (.79, 0), (1.02, 0), (1.18, 1), (2.4, 1)], jejak=[jj(.33, .52), jj(.775, .93), jj(1.28, 1.44)], efek_sendiri=percik(uj, [(.44, .58, .55), (.86, .98, .55), (1.38, 1.60, .8)]))
def kunci_noto(t0, dari, t1=.9):
    """kunci pedang untuk menyarungkan mulai t0: kibas, ujung dibawa ke mulut sarung, masuk perlahan"""
    return [B(t0 + .20 * t1, (-.24, -.04, .28), (-.50, .78, .38), (-.4, -.5, .76)), B(t0 + .34 * t1, (-.33, -.32, .27), (-.52, -.46, .72), (-.3, -.8, -.5)), B(t0 + .62 * t1, (-.31, -.31, .28), (-.48, -.44, .76), (-.3, -.8, -.5)), B(t0 + .92 * t1, (-.10, -.10, .50), (.60, .12, .79), (-.2, .95, -.1)), B(t0 + 1.04 * t1, (.0, -.10, .50), (.99, .02, .10), (-.1, .95, .3)), S(t0 + 1.20 * t1, .605), S(t0 + 1.62 * t1, .10), S(t0 + 1.78 * t1, .055), S(t0 + 1.86 * t1, 0)]
def sarungkan():
    d = 1.0; K = [(0, sg()), (.30, sg(g=(0, -.055, 0), pg=(2, -4, 0), bd=(3, -10, 0))), (.62, sg(g=(0, -.060, 0), pg=(3, -4, 0), bd=(5, -10, 0))), (1.0, sg(g=(-.004, -.072, .008), pg=(5, 14, 0), bd=(7, 14, 0))), (1.20, sg(g=(-.004, -.078, .012), pg=(5, 20, 0), bd=(8, 30, 0), pd=(1, 10, 10))), (1.62, sg(g=(-.004, -.072, .006), pg=(4, 14, 0), bd=(6, 10, 0), pd=(1, 8, 10))), (1.86, sg(g=(0, -.060, 0), pg=(3, 10, 0), bd=(4, 6, 0), pd=(1, 2, 5))), (2.12, T_((0, -.040, 0), (2, 8, 0), (3, 0, 0), kn=TK_K(.120, toleh=-8), kr=(.018, .022, -.050, 14, 0, 12, 0), pd=(.6, 0, 2))), (2.34, T_((0, -.026, 0), (1, 7, 0), (3, -3, 0), kn=(-.016, .016, .020, -14, 0, 6, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(.3, 0, 1))), (2.6, D1)]
    p = [B(0, *CH)] + kunci_noto(0, CH, d)
    susun("Sarungkan", 2.6, K, p, [(0, 1), (1.96, 1), (2.45, 0)], [(0, 1.86)], kiri_gagang=[(0, 1), (.10, 1), (.26, 0)], kiri_sarung=[(.42, 0), (.80, 1), (1.98, 1), (2.45, 0)], sarung=[(.50, (0, 0)), (.95, (.95, .12)), (1.20, (1, .21)), (1.62, (.85, .05)), (1.86, (.45, 0)), (2.3, (0, 0))], efek_sendiri=percik(lambda W: pedang_di_sarung(W, 0)[0] + pedang_di_sarung(W, 0)[1][:, 1] * TU.TSU, [(1.85, 2.0, .30)]))
def tebasan_kilat():
    ia = T_(**IAI); L1 = dict(g=(.010, -.215, .330), pg=(9, -20, 0), bd=(15, -32, 0), kn=TK_K(.640, -.020, toleh=-6), kr=(.040, 0, -.190, 22, 0, 52, 0), pd=(1, 0, 2))
    def getar(t, k):
        if .75 < t < 1.17: g = np.array(k["geser"], float); a = (t - .75) / .42; g[0] += .0022 * a * math.sin(t * 95); g[1] += .0016 * a * math.sin(t * 121); k["geser"] = g
        if .98 < t < 1.12: k["kedip"] = 1 - abs(t - 1.05) / .07
    K = [(0, D1), (.20, T_((.012, -.030, -.004), (3, 8, 0), (4, 4, 0), kr=(.022, .020, -.060, 16, 0, 12, 0))), (.36, T_((.0, -.090, -.010), (6, 16, 0), (9, 10, 0), kn=(-.018, .022, .060, -6, 6, 0, 0), kr=(.030, 0, -.185, 32, 0, 14, 0))), (.56, ia), (1.02, T_(**{**IAI, "g": (-.012, -.190, -.002), "bd": (17, 18, 0), "pg": (12, 27, 0)})), (1.14, T_(**{**IAI, "g": (-.008, -.200, .050), "bd": (17, 18, 0), "pg": (12, 26, 0), "kn": (-.020, .040, .300, 0, 10, 0, 0), "kr": (.032, 0, -.190, 32, 0, 34, 0)})),
         (1.215, T_((.0, -.215, .250), (10, 14, 0), (16, 20, 0), kn=(-.020, .015, .600, -2, 4, 0, 0), kr=(.036, 0, -.190, 28, 0, 48, 0), pd=(1, 0, 2))), (1.30, T_(**L1)), (1.42, T_(**{**L1, "g": (.012, -.222, .345), "pg": (9, -24, 0), "bd": (14, -36, 0)})), (1.95, T_(**{**L1, "g": (.012, -.218, .345), "pg": (9, -24, 0), "bd": (13, -34, 0)})), (2.28, T_((.004, -.120, .200), (5, -8, 0), (7, -12, 0), kn=(-.018, .030, .400, -4, 4, 6, 0), kr=(.034, 0, -.180, 20, 0, 30, 0))), (2.46, T_((0, -.085, .080), (4, 4, 0), (6, 4, 0), kn=TK_K(.190), kr=(.028, 0, -.165, 20, 0, 18, 0)))]
    n0 = 2.22; K += [(n0 + .92 * .8 + .02, T_((-.004, -.080, .030), (5, 14, 0), (7, 16, 0), kn=TK_K(.170), kr=(.024, 0, -.165, 20, 0, 16, 0))), (3.20, T_((-.004, -.082, .024), (5, 20, 0), (8, 30, 0), kn=TK_K(.165), kr=(.022, 0, -.165, 20, 0, 16, 0), pd=(1, 6, 8))), (3.52, T_((-.004, -.074, .012), (4, 14, 0), (6, 10, 0), kn=TK_K(.160), kr=(.020, 0, -.165, 20, 0, 14, 0), pd=(1, 6, 8))), (3.72, T_((0, -.060, .004), (3, 10, 0), (4, 5, 0), kn=TK_K(.150), kr=(.020, 0, -.160, 18, 0, 14, 0), pd=(1, 0, 3))), (3.98, T_((0, -.040, 0), (2, 8, 0), (3, 0, 0), kn=TK_K(.110, toleh=-8), kr=(.018, .022, -.050, 14, 0, 12, 0), pd=(.6, 0, 2))), (4.20, T_((0, -.026, 0), (1, 7, 0), (3, -3, 0), kn=(-.016, .016, .020, -14, 0, 6, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(.3, 0, 1))), (4.5, D1)]
    p = [S(.40, 0), S(1.08, 0), S(1.13, .04), S(1.215, .605), B(1.24, (.10, -.12, .46), (.98, 0, .12), (-.1, 0, 1)), B(1.27, (-.05, -.09, .50), (.30, .04, .95), (-.95, 0, .3)), B(1.31, (-.30, -.03, .40), (-.78, .10, .62), (-.6, 0, -.8)), B(1.38, (-.44, .02, .16), (-.90, .18, -.36), (.35, 0, -.93)), B(1.95, (-.43, .0, .17), (-.90, .10, -.34), (.35, 0, -.93))] + kunci_noto(n0, None, .8)
    tk = 2.22 + .8 * 1.86; pusat = lambda W: W["pinggul"][:3, 3]
    def sabit(t, W):
        if not 1.225 <= t <= 1.62: return NOL
        u = (t - 1.225) / .395; s = (.45 + .75 * float(sst(t, 1.22, 1.32))) * (1 + .12 * u); return A(0, 1.12, .32), rx(4) @ rz(-7), A(s, s * max(.05, 1 - u ** 1.5), s) * (1 if u < .8 else 1 - (u - .8) * 4)
    def kejut(t, W): u = (t - 1.24) / .45; return (A(0, .02, .35), np.eye(3), A(.25 + 1.0 * u, max(.05, 1 - u), .25 + 1.0 * u) * (1 if u < .7 else (1 - u) / .3)) if 0 <= u <= 1 else NOL
    def retak(t, W): u = (t - 1.26) / .60; return (A(0, .0, .75), ry(20 * int(u * 9)), A(1, 1, 1) * (.4 + .8 * min(1, u * 4)) * (1 if u < .5 else max(.001, 2 - 2 * u))) if 0 <= u <= 1 else NOL
    mulut = lambda W: pedang_di_sarung(W, 0)[0] + pedang_di_sarung(W, 0)[1][:, 1] * TU.TSU
    ef = {**{f"efek_percik_{i + 1}": (lambda i: (lambda t, W: percik(mulut, [(.55, 1.14, .55), (tk - .01, tk + .16, .5)])[f"efek_percik_{i + 1}"](t, W) if t < 1.15 or t > 2 else percik(lambda W: ujung_pedang(W, .5), [(1.30, 1.75, .8)])[f"efek_percik_{i + 1}"](t, W)))(i) for i in range(3)}, **sambar([(1.32, .75, 1.15, .95), (1.44, -.70, 1.25, .90), (1.56, .05, 1.55, 1.1)]), "efek_sabit": sabit, "efek_kejut": kejut, "efek_retak": retak}
    susun("Tebasan_Kilat", 4.5, K, p, [(.08, 0), (.44, 1), (tk + .10, 1), (tk + .55, 0)], [(1.10, tk)], kiri_sarung=[(.02, 0), (.34, 1), (1.24, 1), (1.42, 0), (n0 + .34, 0), (n0 + .66, 1), (tk + .12, 1), (tk + .55, 0)], sarung=[(.16, (0, 0)), (.56, (.75, .02)), (1.05, (.9, .04)), (1.215, (1, .21)), (1.34, (.9, .10)), (1.8, (.1, 0)), (n0 + .40, (.1, 0)), (n0 + .75, (.95, .12)), (n0 + .97, (1, .21)), (n0 + 1.30, (.85, .05)), (tk, (.45, 0)), (tk + .4, (0, 0))], tambah=getar, jejak=[jj(1.225, 1.39)], efek_sendiri=ef)
def naga_kilat():
    """rangkaian orisinal: cabut kilat naik, lima tebasan beruntun, putaran melompat dalam lilitan naga petir, hunjaman dari atas"""
    ia = T_(**IAI); b_ = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x); kk = lambda dz, y=0, tl=-4, jin=0, nk=0, gt=0: (-.018, y, dz, tl, nk, jin, gt); ki = lambda dz, y=0, tl=16, jin=0, nk=0, gt=0: (.022, y, dz, tl, nk, jin, gt)
    K = [(0, D1), (.18, T_((.012, -.030, -.004), (3, 8, 0), (4, 4, 0), kr=(.022, .020, -.060, 16, 0, 12, 0))), (.32, T_((.0, -.100, -.010), (6, 18, 0), (10, 12, 0), kn=(-.018, .022, .070, -6, 6, 0, 0), kr=(.030, 0, -.185, 32, 0, 14, 0))), (.46, ia), (.60, T_(**{**IAI, "g": (-.010, -.185, .000), "bd": (16, 17, 0)})),
         (.72, b_((0, -.120, .070), (5, 0, 0), (5, 0, 0), kk(.210), (.028, 0, -.180, 28, 0, 34, 0))), (.80, b_((.0, -.095, .080), (2, -18, 0), (0, -22, 0), kk(.215), (.026, 0, -.170, 24, 0, 38, 0))),                                    # 1 cabut naik
         (.94, b_((0, -.100, .090), (3, -10, 0), (4, -10, 0), kk(.215, jin=8), ki(.060, .035, 14, 6, 6))), (1.04, b_((.004, -.130, .150), (8, 16, 0), (14, 14, 2), kk(.205, jin=26), ki(.300, 0, 12))),                                      # 2 silang turun, kaki kiri maju
         (1.18, b_((.004, -.125, .155), (6, 14, 0), (9, 14, 0), kk(.205, jin=28), ki(.300))), (1.28, b_((0, -.125, .150), (6, -16, 0), (8, -24, 0), kk(.205, jin=30), ki(.300, tl=4))),                                                  # 3 mendatar
         (1.40, b_((0, -.110, .160), (5, -10, 0), (7, -16, 0), kk(.330, .035, 0, 4, 8), ki(.290, tl=8, jin=10))), (1.50, b_((0, -.105, .200), (3, 14, 0), (3, 14, 0), kk(.440), ki(.270, tl=14, jin=30))),                              # 4 naik dari kanan
         (1.62, b_((0, -.060, .200), (0, 2, 0), (-5, 0, 0), kk(.440), ki(.270, tl=14, jin=26))), (1.74, b_((0, -.165, .230), (9, 4, 0), (18, 0, 0), kk(.440), ki(.260, tl=14, jin=40))),                                              # 5 tegak
         (1.90, b_((-.004, -.140, .215), (7, -14, 0), (10, -22, 0), kk(.440, tl=-10), ki(.260, tl=10, jin=36))), (2.00, b_((0, -.160, .205), (7, 18, 0), (10, 20, 0), kk(.440, tl=6), ki(.260, tl=20, jin=36))),                       # 6 mendatar balik
         (2.16, b_((0, -.240, .190), (14, 26, 0), (20, 14, 0), kk(.400, tl=6), ki(.230, tl=20, jin=24))), (2.30, b_((0, -.020, .160), (3, 10, 0), (2, 0, 0), kk(.330, .06, 0, 40, 0, .4), ki(.180, .03, 14, 46, 0, .3))),              # tolak
         (2.50, b_((0, .330, .130), (2, 0, 0), (-2, 0, 0), kk(.200, .42, 0, 0, 0, 1), ki(.060, .34, 8, 0, 0, 1), lutut_kanan=10)), (2.72, b_((0, .470, .120), (-4, 0, 0), (-10, 0, 0), kk(.220, .66, 0, 0, 0, 1), ki(-.040, .52, 8, 0, 0, 1))),
         (2.86, b_((0, .400, .130), (4, 0, 0), (2, 0, 0), kk(.240, .52, 0, 0, 0, .9), ki(-.080, .42, 8, 0, 0, 1))), (3.00, b_((0, .060, .150), (14, 4, 0), (18, 0, 0), kk(.330, .10, -2, 0, 4, .3), ki(-.120, .09, 12, 20, 0, .6))), (3.07, b_((0, -.210, .160), (14, 8, 0), (24, -2, 0), kk(.360), ki(-.150, 0, 14, 46), pd=(1, 0, 6))), (3.18, b_((0, -.300, .165), (13, 10, 0), (26, -2, 0), kk(.360), ki(-.150, 0, 14, 56), pd=(1, 0, 8))),
         (3.62, b_((0, -.290, .165), (12, 10, 0), (24, -2, 0), kk(.360), ki(-.150, 0, 14, 54), pd=(1, 0, 4))), (3.95, b_((0, -.120, .110), (5, 2, 0), (8, -4, 0), kk(.300, .016, -4, 4), ki(-.150, 0, 16, 28))), (4.14, b_((0, -.080, .050), (3, -4, 0), (4, -10, 0), kk(.190), ki(-.160, 0, 18, 18)))]
    n0 = 3.86; d = .85; tk = n0 + 1.86 * d; K += [(n0 + 1.0 * d, b_((-.004, -.080, .030), (5, 14, 0), (7, 16, 0), kk(.170), ki(-.165, jin=16, tl=20))), (n0 + 1.2 * d, b_((-.004, -.082, .024), (5, 20, 0), (8, 30, 0), kk(.165), ki(-.165, jin=16, tl=20), pd=(1, 6, 8))), (n0 + 1.62 * d, b_((-.004, -.074, .012), (4, 14, 0), (6, 10, 0), kk(.160), ki(-.165, jin=14, tl=20), pd=(1, 6, 8))), (tk, b_((0, -.060, .004), (3, 10, 0), (4, 5, 0), kk(.150), ki(-.160, jin=14, tl=18), pd=(1, 0, 3))), (tk + .26, T_((0, -.040, 0), (2, 8, 0), (3, 0, 0), kn=TK_K(.110, toleh=-8), kr=(.018, .022, -.050, 14, 0, 12, 0), pd=(.6, 0, 2))), (tk + .48, T_((0, -.026, 0), (1, 7, 0), (3, -3, 0), kn=(-.016, .016, .020, -14, 0, 6, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(.3, 0, 1))), (tk + .78, D1)]; L_ = tk + .78
    p = [S(.42, 0), S(.58, .02), S(.68, .605), B(.705, (.10, -.28, .36), (.86, -.42, .20), (-.2, .5, .85)), B(.745, (-.04, -.12, .49), (.05, .10, .99), (-.7, .7, 0)), B(.80, (-.27, .12, .30), (-.62, .74, .22), (-.5, -.1, -.85)),
         B(.93, (-.20, .12, .12), (-.35, .86, -.36), (.2, .4, .9)), B(.985, (-.06, .04, .40), (.0, .60, .80), (.45, -.7, .5)), B(1.03, (.06, -.20, .42), (.48, -.16, .86), (.5, -.8, -.4)), B(1.08, (.15, -.33, .26), (.84, -.48, .22), (.0, -.35, -.93)),
         B(1.17, (.12, -.22, .26), (.98, -.05, .15), (-.1, .1, .98)), B(1.225, (-.02, -.14, .47), (.22, .03, .97), (-.97, 0, .2)), B(1.285, (-.33, -.08, .30), (-.90, .10, .40), (-.4, 0, -.9)),
         B(1.38, (-.28, -.30, .22), (-.74, -.60, .30), (.3, .6, .75)), B(1.445, (-.06, -.12, .47), (-.10, .10, .99), (.7, .7, 0)), B(1.50, (.12, .12, .34), (.56, .78, .28), (.5, .0, -.85)),
         B(1.62, *JODAN), B(1.68, (-.01, .08, .42), (0, .66, .75), (0, -.75, .66)), B(1.73, (0, -.26, .42), (.02, -.10, .99), (0, -.99, -.1)), B(1.79, (0, -.34, .36), (-.10, -.18, .97), (0, -.97, -.2)),
         B(1.90, (-.32, -.14, .24), (-.95, .0, .10), (.1, 0, 1)), B(1.955, (-.08, -.12, .46), (-.15, .02, .98), (.98, 0, .15)), B(2.01, (.12, -.16, .32), (.88, .02, .42), (.4, 0, -.9)), B(2.18, (.10, -.24, .28), (.94, -.12, .25), (-.2, .1, .97)),
         B(2.32, (-.30, -.06, .34), (-.88, .10, .44), (-.45, 0, -.88)), B(2.52, (-.34, .0, .28), (-.92, .16, .34), (-.36, 0, -.93)), B(2.72, *JODAN), B(2.90, (-.02, .20, .10), (0, .62, -.78), (0, .78, .62)), B(2.98, (-.01, .10, .42), (0, .70, .70), (0, -.7, .7)), B(3.06, (0, -.30, .40), (.01, -.30, .95), (0, -.95, -.3)), B(3.18, (0, -.42, .32), (.01, -.36, .93), (0, -.93, -.36)), B(3.62, (0, -.41, .32), (.01, -.33, .94), (0, -.94, -.33))] + kunci_noto(n0, None, d)
    dasar = lambda W: W["pinggul"][:3, 3]; mulut = lambda W: pedang_di_sarung(W, 0)[0] + pedang_di_sarung(W, 0)[1][:, 1] * TU.TSU; uj = lambda W: ujung_pedang(W, .55); titik = A(0, 0, .98)
    def naga(t, W):
        if not 2.18 <= t <= 3.02: return NOL
        u = (t - 2.18) / .84; q = float(sst(t, 2.18, 2.45)); h = 1 - float(sst(t, 2.88, 3.02)); return A(0, -.25 + .30 * float(sst(t, 2.18, 2.75)), .20) * h + titik * (1 - h), ry(-520 * u + 60), A(.55 + .55 * q, max(.05, q) * (.9 + .25 * u), .55 + .55 * q) * h
    def kejut(t, W):
        for a, z, s in ((.70, .1, .55), (2.24, .20, .8), (3.05, .95, 1.55)):
            u = (t - a) / .50
            if 0 <= u <= 1: return A(0, .02, z), np.eye(3), A(.2 + s * u ** .7, max(.05, 1 - u), .2 + s * u ** .7) * (1 if u < .7 else (1 - u) / .3)
        return NOL
    def retak(t, W): u = (t - 3.05) / .95; return (titik, ry(23 * int(u * 14)), A(1, 1, 1) * (.4 + .95 * min(1, u * 5)) * (1 if u < .55 else max(.001, (1 - u) / .45))) if 0 <= u <= 1 else NOL
    P1 = percik(mulut, [(.44, .66, .5), (tk - .01, tk + .16, .5)]); P2 = percik(uj, [(.74, .86, .6), (1.0, 1.1, .6), (1.22, 1.32, .6), (1.44, 1.54, .6), (1.70, 1.82, .7), (1.94, 2.04, .6), (2.34, 2.95, .55), (3.05, 3.60, .9)])
    ef = {**{n: (lambda a, b: (lambda t, W: a(t, W) if t < .67 or t > 3.7 else b(t, W)))(P1[n], P2[n]) for n in P1}, **sambar([(3.05, 0, .98, 1.15), (3.16, .55, .75, .8), (3.27, -.60, .85, .85), (3.40, .10, 1.45, .9)]), "efek_naga": naga, "efek_padat_naga": naga, "efek_kejut": kejut, "efek_retak": retak}
    susun("Naga_Kilat", L_, K, p, [(.08, 0), (.42, 1), (tk + .10, 1), (tk + .55, 0)], [(.60, tk)], kiri_sarung=[(.02, 0), (.32, 1), (.72, 1), (.86, 0), (n0 + .34, 0), (n0 + .70, 1), (tk + .12, 1), (tk + .55, 0)], kiri_gagang=[(.86, 0), (.95, 1), (1.12, 1), (1.18, 0), (1.52, 0), (1.62, 1), (1.82, 1), (1.89, 0), (2.56, 0), (2.70, 1), (3.66, 1), (3.86, 0)], sarung=[(.14, (0, 0)), (.44, (.75, .02)), (.58, (.9, .04)), (.68, (1, .21)), (.80, (.8, .08)), (1.1, (0, 0)), (n0 + .42, (0, 0)), (n0 + .78, (.95, .12)), (n0 + 1.02, (1, .21)), (n0 + 1.38, (.85, .05)), (tk, (.45, 0)), (tk + .4, (0, 0))], arah=[(2.20, 0), (2.68, -360), (L_, -360)], jejak=[jj(.69, .81), jj(.94, 1.09), jj(1.175, 1.30), jj(1.385, 1.51), jj(1.635, 1.76), jj(1.905, 2.03), jj(2.24, 2.42), jj(2.40, 2.62), jj(2.93, 3.08)], efek_sendiri=ef)

def jalan_lari():
    klip_siap("Jalan", "Lari")
    for n in ("Jalan", "Lari"):                                             # tangan kiri memegang sarung supaya katana tidak berguncang
        i = next(i for i, k in enumerate(TK.KLIP) if k[0] == n); _, l, f, u, e = TK.KLIP.pop(i); N = round(l * 30) + 1; X = []; x = None
        for t in np.linspace(0, l, N): k = f(t); k["lengan_kanan"] = tuple(np.array(k["lengan_kanan"]) + (0, 9, 0)); W = pose_narumi({**k, "sarung": (.25, 0)}); S_ = W["sarung"]; R = S_[:3, :3] @ RP; x, _ = cari(W["badan"], "kiri", S_[:3, 3] + R[:, 1] * .055, np.stack([R[:, 0], -R[:, 1], -R[:, 2]], 1), x if x is not None else NOM, wz=.4, wy=7, awal=x is None); X.append(x)
        X[-1] = X[0]; X = np.array(X)
        def f2(t, f=f, X=X, l=l, N=N): k = f(t); k["lengan_kanan"] = tuple(np.array(k["lengan_kanan"]) + (0, 9, 0)); u = min(t / l * (N - 1), N - 1.0001); i = int(u); isi_x(k, "kiri", X[i] * (1 - u + i) + X[i + 1] * (u - i)); k["jari_kiri"] = GEN; k["sarung"] = (.25, 0); return k
        klip(n, l, f2, u, **e)

def gerak():
    GR.pose = pose_narumi; TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5); TK.PINDAH.update(('Cabut_Pedang', 'Sarungkan'))
    def kerucut_(dy): y = .72 + dy / (1.28 if dy < 0 else 1.17); Y = [p[0] for p in PL_][::-1]; return tuple(float(np.interp(y, Y, [p[i] for p in PL_][::-1])) + (.012 if i < 3 else 0) for i in (1, 2, 3))
    TK.KERUCUT = kerucut_; TK.LUAR.update(lengan_jatuh_1=.02, lengan_jatuh_2=.02, gantung_1=.02, gantung_2=.02, gantung_3=.02, rumbai_kanan=.02, rumbai_kiri=.02, selendang_1=.03, selendang_2=.04, selendang_3=.04, kepang_4=.02, kepang_5=.02)
    diam_(); jalan_lari(); cabut(); siaga(); tebas(); tebasan_kilat(); naga_kilat(); sarungkan()
PL_ = [(.90, .121, .105, .006), (.84, .134, .119, .003), (.76, .159, .144, -.003), (.70, .176, .161, -.007), (.60, .203, .190, -.014), (.45, .240, .232, -.024), (.30, .274, .270, -.032), (.10, .312, .312, -.040)]
