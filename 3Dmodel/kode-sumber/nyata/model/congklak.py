"""Congklak (dakon): papan kayu jati berbentuk perahu berukir sulur dan bunga dengan ujung ukel, tujuh lubang kecil pada tiap sisi dan dua lumbung,
serta 98 biji kerang yang masing-masing bertulang sendiri (7 biji tiap lubang). Klip: Diam, Bermain (tujuh biji dibagikan satu per satu searah jarum jam sampai lumbung), Membagi Biji (semua biji dikumpulkan ke lumbung lalu dibagikan lagi)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *; import panggang
from inti import slerp
_uv = panggang.uv_buka; panggang.uv_buka = lambda V, F, N=None, **k: (lambda r: (r[0], r[1], r[2] / 20))(_uv(V * 20, F, N, **k))   # benda kecil: buka UV pada skala 20x
h = Mesin('Congklak'); rg = np.random.default_rng(12); YT, DX, DZ, RL, TL, RB, TB = .084, .062, .0310, .0258, .0205, .0410, .0290; XB = 3 * DX + RL + .0105 + RB       # muka papan, jarak lubang, jari-jari dan dalam lubang kecil dan lumbung
LB = [((i - 3) * DX, s * DZ) for s in (1, -1) for i in range(7)]; LU = [(-XB, 0.), (XB, 0.)]
h.tulang('akar', None, (0, 0, 0)); h.tulang('papan', 'akar', (0, .04, 0))
# ---------------------------------------------------------------- papan
XE = XB + RB + .014; ZL = .0675; at = haluskan_jalur([(-XE, 0), (-XE + .010, .034), (-XE + .045, .054), (-.20, .0655), (0, ZL), (.20, .0655), (XE - .045, .054), (XE - .010, .034), (XE, 0), (XE - .010, -.034), (XE - .045, -.054), (.20, -.0655), (0, -ZL), (-.20, -.0655), (-XE + .045, -.054), (-XE + .010, -.034)], 6, True)
M = Medan().tambah(prisma(at, .022, YT, .0045, 'y')); SP = haluskan_jalur([(-.0700, YT + .01), (-.0690, .070), (-.0655, .052), (-.0560, .036), (-.0400, .0265), (0, .0240), (.0400, .0265), (.0560, .036), (.0655, .052), (.0690, .070), (.0700, YT + .01)], 5); M.iris(prisma(SP, -.5, .5, 0, 'x'), .004)
lb = lambda x: np.interp(abs(x), [0, .26, XE], [0, .004, .030]); M.iris(prisma(haluskan_jalur([(-XE - .02, YT + .02), (-XE + .000, .058), (-XE + .030, .040), (-.24, .0255), (0, .0225), (.24, .0255), (XE - .030, .040), (XE, .058), (XE + .02, YT + .02)], 6), -.2, .2, 0, 'z'), .008)
for sg in (-1, 1):
    U = [((XE - .040, .062), .0330, .0120), ((XE - .004, .066), .0250, .0125), ((XE + .024, .078), .0190, .0110), ((XE + .038, .100), .0160, .0095), ((XE + .034, .121), .0145, .0082), ((XE + .016, .130), .0135, .0070), ((XE + .001, .121), .0128, .0060), ((XE + .003, .107), .0122, .0052), ((XE + .0135, .1035), .0120, .0048), ((XE + .0205, .1090), .0118, .0050), ((XE + .0160, .1155), .0116, .0056)]; M.tambah(lorong([((sg * p[0], p[1], 0), a, b, b, 2.6) for p, a, b in U], (.01, .004), acuan=(0, 0, 1)), .010)
    M.tambah(prisma(poli_bulat([(sg * .170 - .046, .034), (sg * .170 - .040, .016), (sg * .170 - .052, .010), (sg * .170 - .052, 0), (sg * .170 + .052, 0), (sg * .170 + .052, .010), (sg * .170 + .040, .016), (sg * .170 + .046, .034)], .004), -.044, .044, .003, 'z'), .008)
[M.kurang(elips((x, YT, z), (RL, TL, RL)), .0022) for x, z in LB]; [M.kurang(elips((x, YT, z), (RB, TB, RB)), .0026) for x, z in LU]
def bunga(u, v, r, n, tekuk=.38):
    """Ketinggian relief bunga n kelopak (0..1) berpusat di (0, 0) dan jari-jari r."""
    a, q = np.arctan2(v, u), np.hypot(u, v) / r; k = np.abs(np.cos(a * n / 2)); tp = 1 - tekuk * (1 - k ** .7); b = ss((tp - q) / .10); alur = .45 * np.exp(-(np.abs(np.sin(a * n / 2)) * q / .10) ** 2) * (q > .3); return np.where(q < .26, .55 + .45 * np.sqrt(np.clip(1 - (q / .26) ** 2, 0, 1)), b * (.45 + .55 * np.sin(np.pi * np.clip((q - .26) / .80, 0, 1)) ** .8 - alur) * ss((q - .26) / .05))
def ukiran(P, N=None):
    """Relief ukiran (0 = dasar terpahat, 1 = menonjol) dan topeng daerah ukir."""
    x, y, z = P.T; r = np.zeros(len(P)); m = np.zeros(len(P)); dalam = np.min([((x - c[0]) / R_) ** 2 + ((z - c[1]) / R_) ** 2 + ((y - YT) / T_) ** 2 for c, R_, T_ in [(c, RL, TL) for c in LB] + [(c, RB, TB) for c in LU]], 0) < 1.06; s = (np.abs(z) > .0445) & ~dalam; sm = (y > .0365) & (y < .0735) & (np.abs(x) < XE - .050) & s; Y0 = .0550; u = (x / DX + .5) % 1 - .5; b = bunga(u * DX, y - Y0, .0135, 8); uu = (x / DX) % 1 - .5; w = uu * DX; v = y - Y0
    r = np.maximum(b, .92 * bunga(w, v, .0125, 4, .70)); lg = np.abs(np.hypot(np.abs(w) - .0128, v) - .0062); r = np.maximum(r, .8 * ss((.0009 - lg) / .0005) * (np.abs(w) < .0118)); bt = np.minimum(np.abs(y - .0385), np.abs(y - .0715)); r = np.where(sm, np.maximum(r, ss((.0013 - bt) / .0005)), 1.); m = sm * 1.
    tp = y > YT - .0012
    if tp.any():
        j = np.full(len(P), 9.); aa = np.zeros(len(P)); rr = np.ones(len(P))
        for (cx, cz), R in [(c, RL) for c in LB] + [(c, RB) for c in LU]: q = np.hypot(x - cx, z - cz) - R; k = q < j; j = np.where(k, q, j); aa = np.where(k, np.arctan2(z - cz, x - cx), aa); rr = np.where(k, R, rr)
        n = np.where(rr > .03, 40, 24); g = np.abs((aa / TAU * n) % 1 - .5) * 2; pn = np.sqrt(np.clip(1 - g * g, 0, 1)); al = (j > .0008) & (j < .0046) & tp; r = np.where(al, .25 + .75 * pn * ss((.0046 - j) / .0012), r); m = np.where(al, 1., m)
        for i in range(-3, 3): q = np.hypot(x - (i + .5) * DX, z); k = tp & (q < .0105) & (j > .0050); r = np.where(k, bunga(x - (i + .5) * DX, z, .0098, 8), r); m = np.where(k, 1., m)
    kk = (y < .030) & (np.abs(z) > .040) & (np.abs(np.abs(x) - .170) < .046); f = np.abs(((x - .003) / .0115) % 1 - .5) * 2; k = kk & (y > .0025) & (y < .0095); r = np.where(k, np.sqrt(np.clip(1 - f * f, 0, 1)), r); m = np.where(k, 1., m); return r, m
jt = kayu('#a5642f', '#5a2f13', 0, .55, .34, relief=.6)
def cat_p(P, N, px, info):
    r = jt(P, N, px, info); e, m = ukiran(P); c = r['warna']; v = fbm(P / .05, 3, 4); c = c * (1 + .10 * v)[:, None]; dl = m * ss((.55 - e) / .40); c = campur(c, lin('#3a1c0c'), .82 * dl); mn = m * ss((e - .62) / .25); c = campur(c, lin('#cf9340'), .42 * mn); dlm = np.zeros(len(P))
    for (x, z), R, T in [(q, RL, TL) for q in LB] + [(q, RB, TB) for q in LU]: dlm = np.maximum(dlm, ss((.0012 - np.abs(np.sqrt(((P[:, 0] - x) / R) ** 2 + ((P[:, 2] - z) / R) ** 2 + ((P[:, 1] - YT) / T) ** 2) - 1) * T) / .0008) * (P[:, 1] < YT - .001))
    c = campur(c, lin('#7a431d') * (1 + .15 * v)[:, None], .55 * dlm); a = np.clip((.92 - info['ao']) * 1.2, 0, 1); c = c * (1 - .35 * a)[:, None]; return dict(warna=np.clip(c, 0, 1), kasar=np.clip(.36 + .35 * dl + .10 * v + .08 * dlm, .15, 1), logam=np.zeros(len(P)))
rl = lambda P: (lambda e: -.0013 * e[1] * (1 - e[0]))(ukiran(P))
h.sdf(M, .0026, 15000, cat_p, 'papan', kepadatan=1., tinggi=rl, h_normal=.0008)
[h.tambah(bubut([(.0062, .0), (.0060, .0014), (.0046, .0022), (.0040, .0032), (.0022, .0044), (0, .0047)], 20, (sg * (XE + .0165), .1150, s * .0108), (0, 0, s), tajam=60), polos('#d0a04a', .3, .8), 'papan', kepadatan=1.4) for sg in (-1, 1) for s in (-1, 1)]
# ---------------------------------------------------------------- letak biji: lubang (7 biji) dan tumpukan lumbung (49 biji)
def miring(n, yaw, balik=False): y = satuan(n) * (-1 if balik else 1); a = np.array([np.cos(yaw), 0, np.sin(yaw)]); x = satuan(a - y * (a @ y)); return np.stack([x, y, np.cross(x, y)], 1)
AT, AB, HT, HB, LS = .0076, .0076, .0050, .0031, .0054; BJ = []
for ih, (cx, cz) in enumerate(LB):
    f0 = rg.uniform(0, TAU)
    for k in range(7):
        rr = 0. if k == 0 else RL * .565 + rg.uniform(-.0004, .0006); a = f0 + TAU * k / 6 + rg.uniform(-.05, .05); bl = rg.random() < .30; p = np.array([np.cos(a) * rr, 0, np.sin(a) * rr]); s = np.sqrt(max(1 - (rr / RL) ** 2, 0)); n = satuan(np.array([-p[0] / RL ** 2, s / TL, -p[2] / RL ** 2])); y = -TL * s; q = np.array([cx, YT, cz]) + p + (0, y, 0) + n * (HT if bl else HB) * .98; BJ.append((ih, k, q, miring(n, (a + np.pi / 2 if k else rg.uniform(0, TAU)) + rg.uniform(-.18, .18), bl)))
def tumpuk(n, a, b, r, seed):
    """Butir bulat jatuh ke dalam mangkuk setengah elipsoid (relaksasi sederhana)."""
    g = np.random.default_rng(seed); P = np.stack([g.uniform(-.5, .5, n) * a, g.uniform(.2, 2.6, n) * b, g.uniform(-.5, .5, n) * a], 1); A, B = a - r, b - r
    for it in range(2600):
        P[:, 1] -= .00035
        for _ in range(3):
            d = P[:, None] - P[None]; L = np.linalg.norm(d, axis=2) + np.eye(n); w = np.clip(2 * r - L, 0, None) * (1 - np.eye(n)); P += (d / L[..., None] * w[..., None]).sum(1) * .40; e = np.sqrt((P[:, 0] / A) ** 2 + (P[:, 2] / A) ** 2 + (np.minimum(P[:, 1], 0) / B) ** 2); m = e > 1; P[m] = P[m] / e[m][:, None] * np.where(P[m][:, 1:2] > 0, [[1, 0, 1]], [[1, 1, 1]]) + np.where(P[m][:, 1:2] > 0, P[m] * [[0, 1, 0]], 0)
    return P
TP = [tumpuk(49, RB, TB, .00545, 3), tumpuk(49, RB, TB, .00545, 8)]; TP = [q[np.argsort(q[:, 1])] for q in TP]; print('puncak tumpukan (m di atas papan)', [round(float(q[:, 1].max()), 4) for q in TP])
nm = ['biji_%s_%d_%d' % ('depan' if i < 7 else 'belakang', i % 7 + 1, k + 1) for i, k, _, _ in BJ]; [h.tulang(n, 'akar', q) for n, (_, _, q, _) in zip(nm, BJ)]
# bentuk kerang: punggung cembung, perut rata bercelah gigi
j0 = bola(1., sisi=12, baris=9, R=rotx(np.pi / 2) @ np.eye(3)); V = j0.V[:, [2, 1, 0]] * (1, 1, 1); u = V[:, 0]; V = np.stack([u * AT, np.where(V[:, 1] > 0, V[:, 1] * HT, V[:, 1] * HB), V[:, 2] * LS * (1 + .20 * u)], 1); V[:, 1] = np.where(V[:, 1] < 0, -HB * np.clip(-V[:, 1] / HB, 0, 1) ** .62, V[:, 1]); F = j0.F[:, ::-1]; F = F if (V[F[:, 0]] * np.cross(V[F[:, 1]], V[F[:, 2]])).sum() > 0 else F[:, ::-1]; j0 = Jala(V, F, normal_jala(V, F), None); q0, R0 = np.array([0, .6, 0]), np.eye(3)
def cat_k(P, N, px, info):
    Q = (P - q0) @ R0; n = len(P); v, f = fbm(Q / .0030, 3, 5), voronoi(np.stack([Q[:, 0], Q[:, 2], 0 * Q[:, 0]], 1) / .0021, 4, .8); u, w = Q[:, 0] / AT, Q[:, 2] / LS; c = np.tile(lin('#f6ecd6'), (n, 1)) * (1 + .06 * v)[:, None]; at_ = ss((Q[:, 1] - .0012) / .0012); rg_ = np.exp(-((np.hypot(u, w * 1.1) - .74) / .09) ** 2) * at_; c = campur(c, lin('#d99a3c'), .55 * rg_); c = campur(c, lin('#a9713c'), .50 * at_ * ss((.32 - f[0]) / .16) * (np.hypot(u, w) < .66)); bw = ss((-Q[:, 1] - .0006) / .0012); cl = np.abs(Q[:, 2] - .0003 * np.sin(u * 3)); g = .5 + .5 * np.sin(Q[:, 0] / .00095 * TAU); ge = bw * ss((.0021 - cl) / .0005) * g * (np.abs(u) < .85); c = campur(c, lin('#9a6a45'), .60 * ge); c = campur(c, lin('#2a140c'), bw * ss((.00062 - cl) / .0003) * (np.abs(u) < .92)); return dict(warna=np.clip(c, 0, 1), kasar=np.clip(.20 + .2 * ge, 0, 1), logam=np.zeros(n))
h.tambah(ubah(j0, R0, q0), cat_k, nm[0], kepadatan=6.5, bayang=False, tinggi=lambda P: (lambda Q: -.0005 * ss((.0007 - np.abs(Q[:, 2] - .0003 * np.sin(Q[:, 0] / AT * 3))) / .0004) * (Q[:, 1] < -.0008))((P - q0) @ R0))
h.rakit(1536, 1280, q=84); jk = [j for b, j in zip(h.b.L, h.b.jala) if b['tulang'] == nm[0]][0]; h.jala = [j for j in h.jala if j is not jk]; wr = [lin(c) for c in ('#ffffff', '#ffffff', '#f3dcb8', '#e9c9a0', '#ffffff', '#d9b48c', '#f7e6cc')]
for i, (n, (_, _, q, R)) in enumerate(zip(nm, BJ)): A = R @ R0.T; s = 1. + rg.uniform(-.06, .05); x = Jala((jk.V - q0) @ A.T * s + q, jk.F, jk.N @ A.T, jk.bahan, jk.UV, C=np.tile(wr[int(rg.integers(len(wr)))], (len(jk.V), 1))); h.jala.append(x.kaku(h.r.idx[n]))
print('segitiga', sum(len(j.F) for j in h.jala), 'biji', len(BJ))
# ---------------------------------------------------------------- gerak
def lompat(p, q, Ra, Rb, s, tg, sb, putaran=1):
    """Letak dan rotasi biji pada bagian s (0..1) lompatan p -> q setinggi tg, berguling sekali, memantul kecil saat jatuh."""
    if s <= 0: return p, Ra
    if s >= 1: return q, Rb
    a = min(s / .82, 1.); e = a * a * (3 - 2 * a) * .45 + a * .55; y = p[1] + (q[1] - p[1]) * a + 4 * tg * a * (1 - a); b = max(s - .82, 0) / .18; y = y + .0042 * 4 * b * (1 - b); w = float(.35 * ss(a) + .65 * a); R = putar(sb, TAU * putaran * w) @ slerp(Ra, Rb, w); return np.array([p[0] + (q[0] - p[0]) * e, y, p[2] + (q[2] - p[2]) * e]), R
def tulis_(R, T, i, p, Rr): R[nm[i]] = Rr @ BJ[i][3].T; T[nm[i]] = p - BJ[i][2]
def diam(t, u):
    R, T = {}, {}
    for i, a, f in ((0, .05, 0.), (17, .04, 1.4), (45, .05, 2.6), (59, .04, 4.0), (88, .05, 5.1)): R[nm[i]] = putar(BJ[i][3][:, 0], a * np.sin(TAU * u + f) * np.sin(TAU * 2 * u + f))
    return R, T
klip(h, 'Diam', 4., diam)
# Bermain: biji lubang depan paling kanan dibagikan ke kiri (searah jarum jam), biji ketujuh tepat masuk lumbung kiri
AS = [i for i, b in enumerate(BJ) if b[0] == 6]; TJ = [np.array([*LB[5 - k], 0])[[0, 2, 1]] for k in range(6)] + [np.array([-XB, 0, 0])]; DJ = 9.6; t1, dt = 1.15, .62
kump = [np.array([np.cos(k * TAU / 6) * .0125 * (k > 0), .0055 * (k == 0) + .0022 * (k % 2), np.sin(k * TAU / 6) * .0125 * (k > 0)]) for k in range(7)]
PX = PchipInterpolator([0, t1 - .1] + [t1 + dt * (k + .72) for k in range(7)] + [DJ], [LB[6][0]] * 2 + [c[0] for c in TJ] + [TJ[6][0]]); PZ = PchipInterpolator([0, t1 + dt * 5.72, t1 + dt * 6.72, DJ], [DZ, DZ, 0, 0]); hd = YT + .052
def bermain(t, u):
    R, T = {}, {}; tk = t1 + dt * 7 + .75
    for k, i in enumerate(AS):
        q0_, Rq = BJ[i][2], BJ[i][3]; o = 6 - k; naik = ss((t - .35 - .03 * k) / .70); gg = np.array([float(PX(t)), hd + .004 * np.sin(TAU * t * 1.6), float(PZ(t))]) + kump[k]; p = q0_ + (gg - q0_) * naik; Rr = slerp(Rq, putar((0, 1, 0), .5 * k) @ Rq, float(naik)); td = t1 + dt * (o + .80); c = TJ[o]; dasar = -TB + HB * 1.0 if o == 6 else -TL + HB + .0088; tj = np.array([c[0] + .0012 * np.cos(k), YT + dasar, c[2] + .0012 * np.sin(k)]); Rg = putar((0, 1, 0), .5 * k) @ Rq; Rt = miring((.10 * np.cos(k * 2.), 1, .10 * np.sin(k * 2.)), np.arctan2(Rg[2, 0], Rg[0, 0]), Rg[1, 1] < 0)
        if t > td:
            x = t - td; pd = np.array([float(PX(td)), hd + .004 * np.sin(TAU * td * 1.6), float(PZ(td))]) + kump[k]; tf = np.sqrt(2 * (pd[1] - tj[1]) / 5.2); s = min(x / tf, 1); p = pd + (tj - pd) * s; p[1] = pd[1] - (pd[1] - tj[1]) * s * s; b = np.clip((x - tf) / .16, 0, 1); p[1] += .0050 * 4 * b * (1 - b); Rr = slerp(putar((0, 1, 0), .5 * k) @ Rq, Rt, float(ss(s)))
            tb = tk + .09 * k
            if t > tb: p, Rr = lompat(tj, q0_, Rt, Rq, (t - tb) / 1.10, .085, satuan((0, 0, 1.)), 0 if o == 0 else 1)
        tulis_(R, T, i, p, Rr)
    return R, T
klip(h, 'Bermain', DJ, bermain, False)
# Membagi Biji: baris depan ke lumbung kiri, baris belakang ke lumbung kanan, lalu dibagikan lagi tujuh-tujuh
LM = {}; ur = {0: 0, 1: 0}
for lp in range(7):
    for ih in range(14):
        s = 0 if ih < 7 else 1; kol = ih % 7 if s == 0 else 6 - ih % 7; i = [j for j, b in enumerate(BJ) if b[0] == ih and b[1] == 6 - lp][0]; n = kol * 7 + lp; LM[i] = (s, n, kol, lp)
DM = 11.8
def membagi(t, u):
    R, T = {}, {}
    for i, (s, n, kol, lp) in LM.items():
        q = TP[s][n] + (LU[s][0], YT, 0) + (0, -.0012, 0); g = np.random.default_rng(100 + i); Rl = miring((g.normal() * .28 - TP[s][n][0] * 9, 1, g.normal() * .28 - TP[s][n][2] * 9), g.uniform(0, TAU), g.random() < .3); q0_, Rq = BJ[i][2], BJ[i][3]; sb = satuan((g.normal() * .4, 0, 1.)); ta = .35 + n * .068; tb = 5.10 + (48 - n) * .098 + 0.; jr = abs(q0_[0] - q[0]); L1, L2 = .84 + .5 * jr, .88 + .5 * jr
        if t < tb: p, Rr = lompat(q0_, q, Rq, Rl, (t - ta) / L1, .050 + .14 * jr, sb)
        else: p, Rr = lompat(q, q0_, Rl, Rq, (t - tb) / L2, .055 + .14 * jr, -sb)
        tulis_(R, T, i, p, Rr)
    return R, T
klip(h, 'Membagi Biji', DM, membagi, False); h.fps = 24; h.simpan('congklak', 'Congklak')
