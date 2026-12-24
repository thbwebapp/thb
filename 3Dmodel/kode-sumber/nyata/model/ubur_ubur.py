"""Ubur-ubur: payung tembus cahaya yang berdenyut, empat cincin daun kuda, lengan mulut berumbai, dan rumbai penyengat panjang. Klip: Diam, Berenang, Berputar."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from serangga import *
h = Artropoda('Ubur-ubur'); NR = 8; NT = 3; ND = 24
h.tulang('payung', None, (0, .72, 0)); h.tulang('puncak', 'payung', (0, .84, 0)); SR = [TAU * i / NR for i in range(NR)]
for i, a in enumerate(SR): h.tulang('tepi%d_1' % i, 'payung', (np.sin(a) * .235, .800, np.cos(a) * .235)); h.tulang('tepi%d_2' % i, 'tepi%d_1' % i, (np.sin(a) * .345, .690, np.cos(a) * .345))
YT = [.610, .470, .330, .190]
for i, a in enumerate(SR):
    par = 'tepi%d_2' % i
    for j in range(4): h.tulang('rumbai%d_%d' % (i, j + 1), par, (np.sin(a) * .372, YT[j], np.cos(a) * .372)); par = 'rumbai%d_%d' % (i, j + 1)
SA = [np.radians(45 + 90 * i) for i in range(4)]
for i, a in enumerate(SA):
    par = 'payung'
    for j, (r, y) in enumerate(((.045, .690), (.075, .560), (.090, .430), (.095, .300))): h.tulang('mulut%d_%d' % (i, j + 1), par, (np.sin(a) * r, y, np.cos(a) * r)); par = 'mulut%d_%d' % (i, j + 1)
# ---- payung: dua lapis putaran, tepi berlekuk 16 cuping
PL = np.array([(0, .925), (.080, .920), (.160, .897), (.235, .852), (.300, .785), (.345, .705), (.372, .625), (.380, .590)]); PD = np.array([(.372, .592), (.350, .640), (.318, .705), (.268, .765), (.200, .805), (.120, .825), (0, .832)]); NA = 96
def bobot(V):
    n = len(V); W = np.zeros((n, len(h.r.nama))); r = np.hypot(V[:, 0], V[:, 2]); a = np.arctan2(V[:, 0], V[:, 2]) % TAU; t1 = ss((r - .130) / .16); t2 = ss((r - .285) / .085); W[:, h.r.idx['puncak']] += (1 - t1) * ss((V[:, 1] - .80) / .06); W[:, h.r.idx['payung']] += (1 - t1) * (1 - ss((V[:, 1] - .80) / .06)); q = a / TAU * NR; i0 = np.floor(q).astype(int) % NR; f = q - np.floor(q); f = f * f * (3 - 2 * f)
    for i in range(NR):
        w = np.where(i0 == i, 1 - f, 0) + np.where((i0 + 1) % NR == i, f, 0); W[:, h.r.idx['tepi%d_1' % i]] += w * t1 * (1 - t2); W[:, h.r.idx['tepi%d_2' % i]] += w * t1 * t2
    return W
def lapis(P, luar):
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = np.linspace(0, 1, 26 if luar else 18); Q = CubicSpline(d / d[-1], P, bc_type=((1, (np.linalg.norm(P[1] - P[0]) and 1., 0.)), 'not-a-knot') if False else 'natural')(t); Q[:, 0] = np.maximum(Q[:, 0], 0); V, U, F = [], [], []; a = np.linspace(0, TAU, NA + 1); m = len(t)
    for i in range(NA + 1):
        for k in range(m): r, y = Q[k]; e = ss((r - .30) / .08); lk = np.cos(a[i] * 16); r_ = r * (1 + .018 * e * lk); y_ = y + e * (.020 * lk * ss((.70 - y) / .1)); V.append((np.sin(a[i]) * r_, y_, np.cos(a[i]) * r_)); U.append((a[i] / TAU * 4, r / .39))
    for i in range(NA):
        for k in range(m - 1): p, q = i * m + k, (i + 1) * m + k; F += [(p, q, q + 1), (p, q + 1, p + 1)]
    V, U, F = np.array(V), np.array(U), np.array(F); N = normal_jala(V, F); G = np.sum(N * (V - (0, .55, 0)), 1).mean(); 
    if (G < 0) == luar: F = F[:, ::-1].copy(); N = -N
    N = nd.gaussian_filter1d(N.reshape(NA + 1, m, 3), 1.2, axis=0, mode='wrap').reshape(-1, 3); return V, F, satuan_baris(N), U
def tex_payung(H=384, W=768):
    y, x = np.mgrid[0:H, 0:W]; r = (y + .5) / H; a = (x + .5) / W; f = (a * 4) % 1 - .5; g = (a * 8) % 1 - .5; P = np.stack([np.cos(a * TAU).ravel() * 6 * r.ravel(), np.sin(a * TAU).ravel() * 6 * r.ravel(), 3 * r.ravel()], 1); v = fbm(P, 4, 3).reshape(H, W); ur = np.exp(-((f + .02 * np.sin(r * 30)) / (.022 + .02 * r)) ** 2) * ss((r - .30) / .1); ur = np.maximum(ur, .75 * np.exp(-(g / .035) ** 2) * ss((r - .45) / .1)); cb = np.exp(-(((np.abs(f) - .23 * ss((r - .55) / .35)) / .028)) ** 2) * ss((r - .55) / .1) * .55; tp = np.exp(-((r - .955) / .030) ** 2); bt = np.clip(1 - np.hypot(((a * 24) % 1 - .5) * .9, ((r * 9) % 1 - .5)) / (.16 + .10 * v), 0, 1) ** .5 * ss((.80 - r) / .1) * ss((r - .12) / .1); A = np.clip(.40 + .10 * v + .45 * np.maximum(ur, cb) + .38 * tp + .16 * ss((r - .75) / .2) + .30 * bt, 0, 1); c0, c1, c2 = (np.array(ke_srgb(lin(q))) for q in ('#f3d3ea', '#cf6fae', '#fff2fb')); C = c0[None, None] * (1 - np.maximum(ur, cb)[..., None] * .75) + c1[None, None] * np.maximum(ur, cb)[..., None] * .75; C = C * (1 - .6 * tp[..., None]) + c1[None, None] * .6 * tp[..., None]; C = C * (1 - .7 * bt[..., None]) + c2[None, None] * .7 * bt[..., None]; return png_rgba(C, A)
bp = Bahan('payung', '#ffffff', .18, 0., t_warna=tex_payung(), tembus=.95, dua_sisi=False)
def jl(V, F, N, b, U=None, C=None, W=None): j = Jala(V, F, N, b, U, C=C); j.J, j.W = empat(W); return j
V, F, N, U = lapis(PD, False); U[:, 0] = U[:, 0] / 4; bd_ = Bahan('payung_dalam', '#e9b8d8', .35, 0., tembus=.50); h.jala.append(jl(V, F, N, bd_, None, None, bobot(V)))
# cincin gonad berbentuk tapal kuda dan lambung
bg = Bahan('gonad', '#b9468f', .40, 0.)
for a in SA:
    c = np.array([np.sin(a) * .122, .838, np.cos(a) * .122]); T = [c + np.array([np.sin(a + b) * .062, .008 * np.cos(b), np.cos(a + b) * .062]) for b in np.linspace(-2.35, 2.35, 17)]; j = sapu(np.array(T), lingkaran(1., 8, (1, .7)), skala=.0125 * (1 + .25 * np.sin(np.arange(17) * 2.2)), tajam=80, bulat_ujung=1.); h.jala.append(jl(j.V, j.F, j.N, bg, None, None, bobot(j.V)))
# lengan mulut berumbai
ba = bahan_sirip('umbai', .86, 6, .40, .35)
for i, a in enumerate(SA):
    T = np.array([(np.sin(a) * r, y, np.cos(a) * r) for r, y in ((.030, .800), (.048, .690), (.078, .560), (.092, .430), (.096, .300), (.090, .205))]); s = np.linspace(0, 1, 40); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]); P = PchipInterpolator(d / d[-1], T)(s); fw = h.ruas_bobot(['payung'] + ['mulut%d_%d' % (i, j + 1) for j in range(4)], T[-1], .45)
    for g in (0, 1):
        an = a + np.pi / 2 * g + .6 * s; w = np.interp(s, [0, .15, .5, .85, 1], [.018, .046, .052, .034, .008]); V, U, C = [], [], []
        for u_ in np.linspace(-1, 1, 9): rf = np.sin(s * 46 + (1.6 if u_ > 0 else 0) + g) * .020 * abs(u_) ** 1.6 * np.interp(s, [0, .1, 1], [0, 1, .7]); V.append(P + np.stack([np.sin(an) * w * u_ + np.cos(an) * rf, 0 * s + .008 * np.sin(s * 46 + 1.3) * abs(u_), np.cos(an) * w * u_ - np.sin(an) * rf], 1)); U.append(np.column_stack([s * 5, .15 + .8 * abs(u_) + 0 * s])); q = abs(u_); C.append(np.tile(np.append(lin('#c4609f') * (1 - q) + lin('#f9dcef') * q, 1 - .25 * q), (len(s), 1)))
        V, U, C = np.vstack(V), np.vstack(U), np.vstack(C); n = len(s); r = np.arange(n - 1); F = np.vstack([np.vstack([np.stack([k * n + r, k * n + r + 1, (k + 1) * n + r + 1], 1), np.stack([k * n + r, (k + 1) * n + r + 1, (k + 1) * n + r], 1)]) for k in range(8)]); h.jala.append(jl(V, F, normal_jala(V, F), ba, U, C, fw(V)))
# rumbai penyengat di tepi payung
br = Bahan('rumbai', '#ffffff', .30, 0., tembus=.90); rg = np.random.default_rng(3)
for k in range(ND):
    a = TAU * (k + .5) / ND; q = a / TAU * NR; i0, f = int(q) % NR, q - int(q); L = rg.uniform(.80, 1.0); y = np.linspace(.598, .598 - .555 * L, 26); s = (.598 - y) / .56; sw = .020 * np.sin(s * 9 + k * 1.7) * ss(s / .15); r = .366 + .012 * s; T = np.stack([np.sin(a) * r + np.cos(a) * sw, y, np.cos(a) * r - np.sin(a) * sw], 1); j = sapu(T, lingkaran(1., 6), skala=np.interp(s, [0, .1, .8, 1], [.0078, .0056, .0036, .0016]) * (1 + .22 * np.sin(s * 120)), tajam=80); fs = [h.ruas_bobot(['tepi%d_2' % i] + ['rumbai%d_%d' % (i, m + 1) for m in range(4)], (np.sin(SR[i]) * .372, .05, np.cos(SR[i]) * .372), .45) for i in (i0, (i0 + 1) % NR)]
    def geser_(V, i): b = SR[i] - a; c_, s_ = np.cos(b), np.sin(b); return np.stack([V[:, 0] * c_ + V[:, 2] * s_, V[:, 1], -V[:, 0] * s_ + V[:, 2] * c_], 1)
    W = fs[0](geser_(j.V, i0)) * (1 - f) + fs[1](geser_(j.V, (i0 + 1) % NR)) * f; t_ = np.clip((.598 - j.V[:, 1]) / .5, 0, 1)[:, None]; C = np.hstack([lin('#d98bc0') * (1 - t_) + lin('#fbe6f5') * t_, 1 - .25 * t_]); h.jala.append(jl(j.V, j.F, j.N, br, None, C, W))
# lapisan luar digambar terakhir agar isi tubuh terlihat menembus payung
V, F, N, U = lapis(PL, True); U[:, 0] = U[:, 0] / 4; h.jala.append(jl(V, F, N, bp, U, None, bobot(V)))
def denyut(b, fr, u, k=1, ay=.05, lepas_=0.):
    """b = kuncup payung (-..1); fr = rumbai tertinggal; ayunan berombak."""
    R, T = {}, {}
    for i, a in enumerate(SR):
        ax = np.array([np.cos(a), 0, -np.sin(a)]); R['tepi%d_1' % i] = putar(ax, .34 * b); R['tepi%d_2' % i] = putar(ax, .50 * b + .10 * np.sin(TAU * k * u - 1)); T['tepi%d_1' % i] = np.array([np.sin(a), 0, np.cos(a)]) * -.050 * b + np.array([0, -.022 * b, 0])
        for j in range(4): R['rumbai%d_%d' % (i, j + 1)] = putar(ax, (-.62 * b * (1 if j == 0 else 0) + fr * (.20 if j else .08)) + ay * np.sin(TAU * k * u - .8 * j + .9 * i)) @ rotz(ay * .8 * np.sin(TAU * k * u - .8 * j + 1.7 * i))
    for i, a in enumerate(SA):
        for j in range(4): R['mulut%d_%d' % (i, j + 1)] = euler((ay * 1.1 * np.sin(TAU * k * u - .7 * j + i), 0, ay * 1.1 * np.sin(TAU * k * u - .7 * j + 1.4 * i + 1)))
    T['puncak'] = np.array([0, .030 * b, 0]); return R, T
OF = -.02
def diam(t): u = t / 4.; b = .22 * np.sin(TAU * 2 * u); R, T = denyut(b, .10 * np.sin(TAU * 2 * u - 1.2), u, 1, .055); T['payung'] = np.array([0, .018 * np.sin(TAU * 2 * u - .9), 0]); R['payung'] = euler((.03 * np.sin(TAU * u), 0, .03 * np.sin(TAU * u + 1.5))); return h.fk(R, T)
KU = PchipInterpolator([0, .16, .32, .60, 1.], [-.25, .55, 1., .15, -.25]); NA_ = PchipInterpolator([0, .20, .42, .75, 1.], [-.045, .01, .075, .010, -.045])
def berenang(t): u = t / 2.2; b = float(KU(u)); b2 = float(KU((u - .16) % 1)); R, T = denyut(b, .9 * (b2 - .25), u, 1, .045); T['payung'] = np.array([0, float(NA_(u)) + .02, 0]); R['payung'] = euler((.035 * np.sin(TAU * u), 0, 0)); return h.fk(R, T)
def berputar(t): u = t / 5.5; b = .16 + .38 * np.sin(TAU * 3 * u); R, T = denyut(b * jendela(t, 0, 5.5, .5) + .0, .35 * np.sin(TAU * 3 * u - 1.1) * jendela(t, 0, 5.5, .5), u, 3, .05); g = float(jendela(t, .1, 5.4, 1.)); w = TAU * float(ss((t - .1) / 5.3)); T['payung'] = np.array([0, .05 * g + .02 * g * np.sin(TAU * 3 * u), 0]); R['payung'] = roty(w) @ rotx(.16 * g) ; return h.fk(R, T)
h.tambah_klip('Diam', 4., diam); h.tambah_klip('Berenang', 2.2, berenang); h.tambah_klip('Berputar', 5.5, berputar); h.simpan('ubur_ubur')
