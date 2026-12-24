"""Gurita: kepala dan kantung badan lentur, mata berpupil mendatar, corong, delapan lengan bertulang banyak dengan dua baris batil isap. Klip: Diam, Merayap, Berenang, Melambai."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from serangga import *
h = Artropoda('Gurita'); h.sigma = .030; NL = 9
h.tulang('kepala', None, (0, .235, .02)); h.tulang('badan1', 'kepala', (0, .400, -.03)); h.tulang('badan2', 'badan1', (0, .545, -.115)); h.tulang('corong', 'kepala', (.085, .225, .135)); SUD = [np.radians(a) for a in (22, 67, 112, 157, 203, 248, 293, 338)]                                     # 0 = depan (+z)
RL = np.array([.075, .150, .235, .325, .420, .515, .610, .700, .785, .870]); YL = np.array([.175, .110, .066, .048, .041, .035, .029, .023, .017, .012]); JL = np.array([.078, .070, .058, .049, .041, .034, .027, .020, .013, .005]); LK = np.array([0, .0, .02, .06, .12, .20, .29, .39, .50, .62])          # jari-jari, tinggi, tebal, belok ke samping
LG = []; BLK = [-.25, .15, .30, .05, -.05, -.30, -.15, .25]
for k, a in enumerate(SUD):
    b = BLK[k] * LK / .62; P = np.stack([np.sin(a + b) * RL, YL, np.cos(a + b) * RL], 1); LG.append(P); par = 'kepala'
    for i in range(NL): h.tulang('lengan%d_%d' % (k + 1, i + 1), par, P[i]); par = 'lengan%d_%d' % (k + 1, i + 1)
M = Medan(); M.tambah(elips((0, .270, .020), (.128, .125, .128)), .02, 'kepala'); fb = h.ruas_bobot(['kepala', 'badan1', 'badan2'], (0, .70, -.20), .55); M.tambah(lorong([((.330, .000), .118, .115, .115), ((.440, -.045), .148, .140, .150), ((.560, -.115), .178, .165, .180), ((.670, -.175), .150, .140, .155), ((.745, -.210), .080, .075, .085)], (.05, .045)), .06, fb)
for k, P in enumerate(LG): M.tambah(urat(P, JL, 7), .030 if k else .030, h.ruas_bobot(['lengan%d_%d' % (k + 1, i + 1) for i in range(NL)], P[-1], .45))
M.tambah(elips((0, .135, .0), (.150, .055, .150)), .05, 'kepala'); dua(lambda sg: (M.tambah(elips((sg * .098, .385, .078), (.056, .058, .060)), .030, 'kepala'), M.kurang(elips((sg * .134, .392, .104), (.034, .036, .038)), .008))); M.tambah(urat([(.060, .250, .100), (.100, .222, .150), (.128, .205, .190)], [.036, .030, .027]), .020, 'corong'); M.kurang(elips((.134, .201, .200), (.018, .018, .022)), .006)
M.geser(lambda P: .0024 * ss((fbm(P / .022, 3, 6) - .16) / .30) * ss((P[:, 1] - .10) / .06))
or_, mr, kr, gl = lin('#d9552e'), lin('#a5301c'), lin('#f7d9c0'), lin('#6b1a14')
def w_g(P, N, px, info): x, y, z = P.T; n = len(P); v = fbm(P / .09, 4, 4); g = fbm(P / .030, 3, 7); w = campur(np.tile(or_, (n, 1)), mr, ss((v + .02) / .30) * .75); w = campur(w, gl, ss((g - .22) / .14) * .55); w = campur(w, lin('#f0a070'), ss((fbm(P / .016, 2, 9) - .34) / .06) * .55); r = np.hypot(x, z); bw = ss((-N[:, 1] - .05 + .1 * v) / .35) * ss((.16 - y) / .04); w = campur(w, lin('#e8b392'), bw * .92); return w
jk = h.kulit(M, .0092, 14500, kat_licin(w_g, .34, .05, .02)[0], None, halus_bobot=5, sisa=.004)
WK = np.zeros((len(jk.V), len(h.r.nama))); np.add.at(WK, (np.arange(len(jk.V))[:, None], jk.J.astype(int)), jk.W); pk_ = cKDTree(jk.V)
def bobot_kulit(V): d, i = pk_.query(V, k=3); w = 1 / (d + 1e-4); return (WK[i] * (w / w.sum(1, keepdims=True))[..., None]).sum(1)
# batil isap: cawan kecil dua baris di sisi bawah lengan
def cawan(c, n, r):
    n = satuan(n); a = satuan(np.cross(n, (.3, .1, 1.))); b = np.cross(n, a); q = np.linspace(0, TAU, 10)[:-1]; V = []; 
    for rr, hh in ((.80, -.55), (1., .20), (.86, .55), (.52, .20)): V += [c + (a * np.cos(t) + b * np.sin(t)) * r * rr + n * r * hh for t in q]
    V.append(c - n * r * .10); V = np.array(V); F = [f for i in range(3) for j in range(9) for f in ((i * 9 + j, i * 9 + (j + 1) % 9, (i + 1) * 9 + (j + 1) % 9), (i * 9 + j, (i + 1) * 9 + (j + 1) % 9, (i + 1) * 9 + j))] + [(27 + j, 27 + (j + 1) % 9, 36) for j in range(9)]; F = np.array(F); N = normal_jala(V, F)
    if (N[9:18] @ n).mean() < 0: F = F[:, ::-1].copy(); N = -N
    return Jala(V, F, N, None)
kb = polos('#f6dccb', .42, 0, .06, .01)
for k, P in enumerate(LG):
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); f = CubicSpline(d, P, bc_type='natural'); fr = PchipInterpolator(d, JL); s = .115; J = []; PC, NC_, RC = [], [], []
    while s < d[-1] - .05:
        r = float(fr(s)); T = satuan(f(s, 1)); sd = satuan(np.cross((0, 1, 0), T)); dn = satuan(np.cross(T, sd)); dn = dn if dn[1] < 0 else -dn
        for g in (-1, 1): p = f(s + (0 if g > 0 else r * .28)); n_ = satuan(dn * .86 + sd * g * .50); PC.append(p + n_ * r * 1.1); NC_.append(n_); RC.append(max(r * .34, .0032))
        s += max(r * .82, .011)
    PC = di_kulit(M, PC); J = [cawan(c + n_ * r * .25, n_, r) for c, n_, r in zip(PC, NC_, RC)]; h.b.tambah(gabung(J), kb, tulang=bobot_kulit, kepadatan=.45)
h.mata((.1250, .3900, .0990), .0300, (.86, .06, .50), iris='#e2b33a', pupil='datar', kelopak='#c24a28', tutup=.26, bawah=.20, sklera='#5a1c10', besar_iris=1.30, tepi='#5a1c10'); h.rakit(1536, 1024, alas=-5.)
AM = [np.array([np.cos(a), 0, -np.sin(a)]) for a in SUD]                                                    # sumbu 'naik' tiap lengan (samping lengan)
def lengan(fn):
    """fn(k, i) -> (naik, belok): putaran lokal ruas i lengan k."""
    R = {}
    for k in range(8):
        P = LG[k]
        for i in range(NL): n, b = fn(k, i); T = satuan(P[i + 1] - P[i]); ax = satuan(np.cross(T, (0, 1, 0))); R['lengan%d_%d' % (k + 1, i + 1)] = putar(ax, n) @ roty(b)
    return R
def bdn(t, D, k=1, a=.03): s = np.sin(TAU * k * t / D); return {'badan1': euler((a * s, 0, a * .6 * np.sin(TAU * k * t / D + 1))), 'badan2': euler((a * 1.4 * np.sin(TAU * k * t / D - .6), 0, 0)), 'corong': euler((.10 * s, .08 * s, 0))}
PH = np.array([0, 2.1, 4.0, .9, 3.1, 5.2, 1.6, 4.6]); UJ = np.arange(NL) / (NL - 1)
def diam(t):
    u = t / 5.; f = lambda k, i: (UJ[i] ** 2 * (.16 + .22 * np.sin(TAU * u + PH[k])) * ss((i - 3) / 2.), .05 * np.sin(TAU * u - .5 * i + PH[k]) * ss(i / 3.) + .12 * UJ[i] ** 2 * np.sin(TAU * u + PH[k] * 1.7)); return h.fk(gab(lengan(f), bdn(t, 5., 2, .035), {'kepala': euler((0, .05 * np.sin(TAU * u), 0))}, h.kedipan(t, 5.)), {'kepala': np.array([0, .004 * np.sin(TAU * 2 * u), 0])})
def rayap(t):
    u = t / 2.
    def f(k, i): p = TAU * (u + (k * 3 % 8) / 8.); ang = max(np.sin(p), 0) ** 1.2; return (.16 * ang * (1 if i in (1, 2) else -.5 if i in (3, 4) else .0) + .10 * UJ[i] ** 2 * np.sin(p - i * .5), .13 * np.cos(p - .35 * i) * (1 if i < 5 else .6) * (1 if k < 4 else -1))
    return h.fk(gab(lengan(f), bdn(t, 2., 1, .07), {'kepala': euler((.04 * np.sin(TAU * u), 0, .035 * np.sin(TAU * u + 1)))}, h.kedipan(t, 2., [1.])), {'kepala': np.array([0, .016 + .012 * np.sin(TAU * 2 * u), .02 * np.sin(TAU * u)])})
def berenang(t):
    u = t / 1.8; b = float(PchipInterpolator([0, .22, .50, 1.], [1., 0., .30, 1.])(u)); q = np.sin(TAU * u)
    f = lambda k, i: (-(1 - b) * (.86 if i == 0 else .13 if i < 4 else -.03) + b * (.30 if i == 0 else .10 * (1 if i < 5 else 1.4)) - .05 * UJ[i], .05 * np.sin(TAU * u - .5 * i + PH[k]) * UJ[i]); return h.fk(gab(lengan(f), {'badan1': euler((-.05 * b, 0, 0)), 'badan2': rotx(-.06 * b), 'corong': rotx(.25 * (1 - b))}, h.kedipan(t, 1.8, [1.1])), {'kepala': np.array([0, .62 + .13 * float(PchipInterpolator([0, .25, .6, 1.], [-.5, .3, .9, -.5])(u)), 0])})
def lambai(t):
    g = float(jendela(t, .25, 4.1, .65)); w = TAU * 1.1 * (t - .8)
    def f(k, i):
        n, b = UJ[i] ** 2 * (.16 + .14 * np.sin(TAU * t / 4.5 + PH[k])) * ss((i - 3) / 2.), .04 * np.sin(TAU * t / 4.5 - .5 * i + PH[k]) * ss(i / 3.)
        if k in (0, 7): m = g if k == 0 else g * .75; n = n * (1 - m) + m * (.66 if i == 0 else .34 if i < 3 else .10 if i < 5 else -.12); b = b * (1 - m) + m * (.17 * np.sin(w - .5 * i + (0 if k == 0 else 1.6)) * (.3 + UJ[i]))
        return n, b
    return h.fk(gab(lengan(f), bdn(t, 4.5, 2, .04), {'kepala': euler((-.10 * g, .08 * g * np.sin(TAU * t / 2.25), .05 * g * np.sin(w * .5)))}, h.kedipan(t, 4.5)), {'kepala': np.array([0, .012 * g, 0])})
h.tambah_klip('Diam', 5., diam); h.tambah_klip('Merayap', 2., rayap); h.tambah_klip('Berenang', 1.8, berenang); h.tambah_klip('Melambai', 4.5, lambai); h.simpan('gurita')
