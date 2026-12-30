"""Gasing kayu tradisional: badan bubutan kayu jati berhias pucuk rebung, leher lilitan, paksi baja, tali pilin bergagang kayu, dan papan arena berbingkai kawung.
Tali benar-benar melilit leher gasing (72 ruas); saat gagang ditarik, putaran gasing dihitung dari panjang tali yang terurai, lalu gasing berputar, oleng, rebah,
dan menggelinding tanpa selip sampai diam. Klip: Diam, Berputar, Dimainkan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
h = Mesin('Gasing')
# ---------------------------------------------------------------- ukuran
YP, YA, CA, RA = .0240, .0200, np.array([-.105, 0, 0]), .165                  # atas papan, lantai arena, pusat dan jari-jari arena
RL, RT, NT, LIL = .0128, .0021, 72, 5.0                                       # jari-jari leher, tali, jumlah ruas tali, jumlah lilitan
RW = RL + RT * .95; PIT = RT * 2.12; LW = TAU * RW * LIL; LT = LW + .240       # jari-jari lilitan, jarak antarlilitan, panjang terlilit, panjang tali
YL0 = .0915                                                                   # lilitan terbawah di leher (dari ujung paksi)
PRO = [(.0050, .0125), (.0120, .0178), (.0262, .0318), (.0398, .0470), (.0462, .0570), (.0476, .0640), (.0446, .0712), (.0350, .0780), (.0235, .0822), (.0165, .0850), (.0135, .0880), (RL, .0905), (RL, .1050), (RL, .1185), (.0140, .1212), (.0172, .1236), (.0190, .1268), (.0186, .1302), (.0150, .1334), (.0080, .1354), (0, .1360)]
PH = haluskan_jalur([(a, b, 0) for a, b in PRO], 4)[:, :2]; PH[:, 0] = np.maximum(PH[:, 0], 0); PJ = np.vstack([[(.0012, .0002)], PH])
rendah = lambda th: float((PJ[:, 1] * np.cos(th) - PJ[:, 0] * np.sin(th)).min())
TR = float(np.arctan2(PH[:, 1], np.maximum(PH[:, 0], 1e-6)).min())             # kemiringan saat rebah: paksi dan perut sama-sama menyentuh lantai
# ---------------------------------------------------------------- tulang
h.tulang('akar', None, (0, 0, 0)); h.tulang('gasing', 'akar', CA + (0, YA, 0)); BX = np.linspace(-LT / 2, LT / 2, NT); YB = .36
h.tulang('gagang', 'akar', (BX[0], YB, 0))
for i, x in enumerate(BX): h.tulang('tali_%02d' % i, 'akar', (x, YB, 0))
# ---------------------------------------------------------------- gasing
baja = logam('#c3c8cc', .20, .05); kw = kayu('#b5713a', arah=1, kasar=.30, pusat=(.012, .02), skala=.8); G0 = h.r.pos['gasing']
def cat_gasing(P, N, px, info):
    r = kw(P, N, px, info); Q = P - G0; y, rr, a = Q[:, 1], np.hypot(Q[:, 0], Q[:, 2]), np.arctan2(Q[:, 0], Q[:, 2]); w, k = r['warna'], r['kasar']; f = fbm(P / .004, 3, 8)
    def isi(m, c, ks=.24): nonlocal w, k; w = campur(w, lin(c) * (1 + .10 * f)[:, None], m); k = campur(k, ks, m)
    pita = lambda y0, y1: np.minimum(topeng(y0 - y, px), topeng(y - y1, px))
    isi(pita(.0525, .0690), '#8e1f17'); isi(pita(.0510, .0528) + pita(.0687, .0703), '#d8a53a'); isi(pita(.0180, .0225), '#2a1a12'); isi(pita(.0233, .0243), '#d8a53a')
    # pucuk rebung di bahu dan perut bawah: segitiga berjajar
    for y0, y1, n, c, naik in ((.0712, .0812, 14, '#2a1a12', 1), (.0500, .0370, 18, '#2a1a12', -1)):
        t = (y - y0) / (y1 - y0); u = np.abs((a / TAU * n) % 1 - .5) * 2; s = TAU * rr / n / 2; d = (u - (1 - t) * .92) * s * .75; m = topeng(d, px) * (t > 0) * (t < 1); isi(m, c); d2 = (u - (1 - t * 1.45) * .52) * s * .75; isi(topeng(d2, px) * (t > .06) * (t < .69), '#e8c35a')
    # wajik emas di pita merah
    u = np.abs((a / TAU * 16) % 1 - .5) * TAU * rr / 16; d = u / .0062 + np.abs(y - .0608) / .0052 - 1; isi(topeng(d * .004, px), '#e8c35a'); isi(topeng((u / .0030 + np.abs(y - .0608) / .0025 - 1) * .002, px), '#8e1f17')
    isi(pita(.1236, .1300), '#8e1f17'); isi(pita(.1300, .1312) + pita(.1226, .1238), '#d8a53a'); isi(topeng(rr - .0034, px) * (y > .13), '#d8a53a'); aus = np.clip(.5 + .8 * fbm(P / .012, 3, 3), 0, 1) * .10; w = campur(w, lin('#7a5230'), aus); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(k + .05 * f, .08, 1), logam=np.zeros(len(P)))
alur = lambda P: (lambda y: -.00045 * sum(np.exp(-((y - c) / .00042) ** 2) for c in (.0250, .0503, .0710, .0862, .1220, .1318)))(P[:, 1] - G0[1])
h.tambah(bubut([(a, b) for a, b in np.vstack([[(0, .0120)], PH])], 72, G0, tajam=70), cat_gasing, 'gasing', kepadatan=2.0, tinggi=alur, bayang=False)
h.tambah(bubut([(0, 0), (.0011, .0002), (.0018, .0012), (.0026, .0060), (.0030, .0110), (.0062, .0116), (.0066, .0124), (.0062, .0136), (0, .0140)], 28, G0, tajam=45), baja, 'gasing', kepadatan=1.4, bayang=False)
# ---------------------------------------------------------------- tali pilin dan gagang (pose ikat lurus)
KL = 3; LP = .0105
ulir = lambda P: np.abs(np.sin((np.arctan2(P[:, 2], P[:, 1] - YB) * KL / TAU + P[:, 0] / LP) * np.pi))
def cat_tali(P, N, px, info): n = len(P); g = ulir(P); f = fbm(P / .0012, 3, 5); return dict(warna=np.clip(np.tile(lin('#e9dcb8'), (n, 1)) * (.50 + .52 * g ** .6 + .14 * f)[:, None], 0, 1), kasar=np.full(n, .92), logam=np.zeros(n))
def wt(V): s = np.clip((V[:, 0] - BX[0]) / (BX[-1] - BX[0]) * (NT - 1), 0, NT - 1 - 1e-6); i = s.astype(int); u = s - i; W = np.zeros((len(V), len(h.r.nama))); k0 = h.r.idx['tali_00']; W[np.arange(len(V)), k0 + i] = 1 - u; W[np.arange(len(V)), k0 + i + 1] += u; return W
h.b.tambah(sapu([(x, YB, 0) for x in np.linspace(BX[0], BX[-1], (NT - 1) * 2 + 1)], lingkaran(RT, 8), atas=(0, 1, 0)), cat_tali, tulang=wt, kepadatan=1.3, bayang=False, tinggi=lambda P: .00055 * ulir(P) ** .6)
h.tambah(bola((RT * 1.75, RT * 1.6, RT * 1.6), (BX[-1] - .001, YB, 0), 14, 9), cat_tali, 'tali_%02d' % (NT - 1), kepadatan=.8, bayang=False)
gg = kayu('#7a4526', arah=2, kasar=.34, skala=.6); q0 = np.array([BX[0], YB, 0]); h.tambah(bubut([(0, -.0480), (.0045, -.0478), (.0066, -.0455), (.0070, -.0420), (.0060, -.0380), (.0066, -.0250), (.0068, -.0100), (.0052, -.0060), (.0050, 0), (.0052, .0060), (.0068, .0100), (.0066, .0250), (.0060, .0380), (.0070, .0420), (.0066, .0455), (.0045, .0478), (0, .0480)], 24, q0, (0, 0, 1), tajam=60), gg, 'gagang', kepadatan=1.4, bayang=False)
h.tambah([ring(q0 + (0, 0, z), (0, 0, 1), .0052 + RT * .8, RT, 24, 8) for z in (-.0041, 0, .0041)], polos('#dccfa9', .92, 0, .10, .003), 'gagang', kepadatan=1., bayang=False)
# ---------------------------------------------------------------- papan arena
kp, kt = kayu('#6e3f22', arah=0, kasar=.42), kayu('#c08a4e', arah=0, kasar=.36, pusat=(.05, .5)); PX, PZ, CX = .335, .215, .010
def kawung(u, v, s):
    """Jarak ke kelopak kawung pada kisi miring (satuan meter)."""
    a, b = (u + v) / s, (u - v) / s; a, b = a - np.round(a), b - np.round(b); x, y = (a + b) * s / 2, (a - b) * s / 2; k = .5 * s; d = 9.
    for sx in (-1, 1): d = np.minimum(d, np.hypot(x / (k * .20), (y - sx * k * .5) / (k * .43)) - 1)
    for sx in (-1, 1): d = np.minimum(d, np.hypot((x - sx * k * .5) / (k * .43), y / (k * .20)) - 1)
    return d * k * .20
def cat_papan(P, N, px, info):
    r = kp(P, N, px, info); x, z = P[:, 0] - CX, P[:, 2]; e = np.minimum(PX - np.abs(x), PZ - np.abs(z)); atas = N[:, 1] > .7; w = r['warna']; f = fbm(P / .005, 3, 8)
    p = topeng(np.abs(e - .0245) - .0125, px) * atas; w = campur(w, lin('#24140c'), p); w = campur(w, lin('#e3c98f') * (1 + .08 * f)[:, None], p * topeng(kawung(x, z, .0250), px)); g = (topeng(np.abs(e - .0110) - .0008, px) + topeng(np.abs(e - .0380) - .0008, px)) * atas; w = campur(w, lin('#d8a53a'), np.clip(g, 0, 1))
    r['warna'] = w; r['tinggi'] = None; return r
O_ = poli_bulat([(CX - PX, -PZ), (CX + PX, -PZ), (CX + PX, PZ), (CX - PX, PZ)], .022, 6); LB = lingkaran(RA + .004, 72) + CA[[0, 2]]; RY = np.array([[1., 0, 0], [0, 0, 1.], [0, 1., 0]])
h.tambah(ubah(ekstrusi(O_, YP - .006, .0026, lubang=[LB], n=3), RY, (0, (YP + .006) / 2, 0)), cat_papan, 'akar', kepadatan=1.1)
def cat_arena(P, N, px, info):
    r = kt(P, N, px, info); rr = np.hypot(P[:, 0] - CA[0], P[:, 2]); w = r['warna']
    for c, t in ((.150, .0014), (.143, .0006), (.052, .0014), (.046, .0006)): w = campur(w, lin('#5a2c17'), topeng(np.abs(rr - c) - t, px))
    w = campur(w, lin('#8e1f17'), topeng(rr - .0085, px)); w = campur(w, lin('#e8c35a'), topeng(np.abs(rr - .0105) - .0012, px)); r['warna'] = w; r['tinggi'] = None; return r
h.tambah(bubut([(0, .0080), (RA + .006, .0080), (RA + .006, YA), (0, YA)], 72, CA, tajam=30), cat_arena, 'akar', kepadatan=1.0)
h.tambah(bubut([(RA - .002, .0150), (RA + .0120, .0150), (RA + .0125, YP + .0030), (RA + .0105, YP + .0060), (RA + .0060, YP + .0072), (RA + .0015, YP + .0060), (RA - .0015, YP + .0025)], 96, CA, tajam=60, tutup=True), kayu('#5a2f1a', arah=1, kasar=.30, urat=.5), 'akar', kepadatan=.9)
h.tambah([bubut([(0, 0), (.012, 0), (.0135, .0018), (.0130, .0070), (0, .0070)], 22, (CX + sx * (PX - .035), 0, sz * (PZ - .035)), tajam=40) for sx in (-1, 1) for sz in (-1, 1)], karet('#1c1d1f'), 'akar', kepadatan=.4)
h.rakit(1536, 1152, q=84); print('segitiga', sum(len(j.F) for j in h.jala), 'miring rebah', round(np.degrees(TR), 1))
# ---------------------------------------------------------------- bentuk tali: gulungan di papan, terbentang, melilit
def ratakan(P, n):
    P = np.asarray(P, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); s = np.linspace(0, d[-1], n); return np.stack([np.interp(s, d, P[:, k]) for k in range(3)], 1), d[-1]
yr = YP + RT + .0002; CG = np.array([.205, yr, -.045]); GR = np.array([.262, YP + .0071, .105])
def gulung(n_put):
    a = np.linspace(0, TAU * n_put, 400); r = .0600 - (.0600 - .0130) * a / a[-1]; sp = CG + np.stack([np.cos(a) * r, 0 * a, -np.sin(a) * r], 1); q = np.linspace(0, 1, 60)[:, None]; A, D = GR, sp[0]; B, C = A + (-.030, 0, -.050), D + (.001, 0, .060); lead = (1 - q) ** 3 * A + 3 * q * (1 - q) ** 2 * B + 3 * q * q * (1 - q) * C + q ** 3 * D; lead[:, 1] = yr + (GR[1] - yr) * (1 - np.clip(q[:, 0] / .22, 0, 1)) ** 2; return np.vstack([lead[:-1], sp])
lo, hi = 1.5, 6.
for _ in range(30):
    m = (lo + hi) / 2; lo, hi = (m, hi) if ratakan(gulung(m), 9)[1] < LT else (lo, m)
P_REBAH = ratakan(gulung(lo), NT)[0]; print('putaran gulungan', round(lo, 2)); SS = np.linspace(0, LT, NT)
_d = np.diff(P_REBAH, axis=0); HR = np.unwrap(np.arctan2(_d[:, 2], _d[:, 0])); HR = HR + TAU * np.round((1.5 * np.pi - HR[0]) / TAU); DR = np.hypot(_d[:, 0], _d[:, 2])
def urai(b, gagang, y1):
    """Tali antara gulungan di papan (b = 0) dan garis lurus ke arah -x (b = 1): arah tiap ruas dibuka perlahan sehingga panjangnya tetap."""
    a = HR + (np.pi - HR) * b; d = DR + (LT / (NT - 1) - DR) * b; P = np.zeros((NT, 3)); P[1:, 0], P[1:, 2] = np.cumsum(np.cos(a) * d), np.cumsum(np.sin(a) * d); P[:, 0] += gagang[0]; P[:, 2] += gagang[2]; P[:, 1] = P_REBAH[:, 1] + (np.asarray(y1) - P_REBAH[:, 1]) * b; return P
def p_lilit(G, Lf, tinggi_gagang=0.):
    """Tali saat Lf meter pertamanya bebas (lurus ke gagang, arah +x) dan sisanya melilit leher gasing tegak berujung paksi di G."""
    P = np.zeros((NT, 3)); y = lambda s: YL0 + (LT - s) / (TAU * RW) * PIT; yt = y(max(Lf, LT - LW)) if Lf < LT else YL0
    for i, s in enumerate(SS):
        if s >= Lf: a = -(s - Lf) / RW; P[i] = G + np.array([np.sin(a) * RW, y(s), np.cos(a) * RW])
        else: u = (Lf - s); P[i] = G + np.array([u, yt + tinggi_gagang * (u / LT) ** 1.5, RW])
    return P
def rangka_tali(P):
    """Kerangka sejajar sepanjang tali -> rotasi tiap ruas (x lokal = arah tali)."""
    T = satuan_baris(np.gradient(P, axis=0)); a = np.array([0, 1., 0]); a = satuan(a - (a @ T[0]) * T[0]); out = []
    for i in range(NT): a = satuan(a - (a @ T[i]) * T[i]); out.append(np.stack([T[i], a, np.cross(T[i], a)], 1))
    return out
def mulus(t, a, b): x = np.clip((t - a) / (b - a), 0, 1); return float(x * x * x * (x * (6 * x - 15) + 10))
def pose(G, ph, th, ps, tali):
    R, T = {}, {}; R['gasing'] = roty(ph) @ rotx(th) @ roty(ps); T['gasing'] = np.asarray(G) - G0; F = rangka_tali(tali); T['gagang'] = tali[0] - h.r.pos['gagang']
    for i in range(NT): n = 'tali_%02d' % i; T[n] = tali[i] - h.r.pos[n]; R[n] = F[i]
    return R, T
tegak = lambda th: YA - rendah(th)
PH0, PS0 = .95, .35; ar = lambda p: np.array([np.sin(p), 0, np.cos(p)]); D_ = .075; GRB = CA - ar(PH0) * D_ * .55 + (0, 0, .012); GRB[1] = tegak(TR)
klip(h, 'Diam', 4., lambda t, u: pose(GRB, PH0 + .010 * np.sin(TAU * u), TR, PS0 - .010 * np.sin(TAU * u) / np.cos(TR), P_REBAH))
def berputar(t, u): th = np.radians(5.5 + 1.2 * np.sin(TAU * 2 * u)); a = TAU * u; G = CA + np.array([.018 * np.sin(a), 0, .018 * np.cos(a)]); G[1] = tegak(th); return pose(G, TAU * 2 * u, th, TAU * 15 * u, P_REBAH)
klip(h, 'Berputar', 6., berputar)
# ---------------------------------------------------------------- dimainkan: angkat, lilit, tarik, berputar, oleng, rebah
W0 = 16.6; HV = CA + np.array([0, .235, 0]); PSI = LW / RW; T1, RP1 = 1.8, .55; T2 = T1 + PSI / W0 + RP1; T3 = T2 + .45; RP2 = .7; T4 = T3 + PSI / W0 + RP2 / 2; T5, T6, T7, DUR = T4 + 5.0, T4 + 8.0, T4 + 11.2, T4 + 11.8
def trap(t, r1, r2, T): v = 1 / (T - r1 / 2 - r2 / 2); t = np.clip(t, 0, T); return float(.5 * v * t * t / r1 if r1 and t < r1 else (1 - .5 * v * (T - t) ** 2 / r2 if r2 and t > T - r2 else v * (t - r1 / 2)))
dt = 1 / 480.; ts = np.arange(T4, DUR + dt, dt); th_ = np.array([np.radians(5.0) + (TR - np.radians(5.0)) * np.clip((t - T5) / (T6 - T5), 0, 1) ** 2.6 for t in ts]); th_ *= np.array([mulus(t, T4 - .001, T4 + .8) for t in ts])
pot = np.array([1. if t > T6 else 0. for t in ts]); pant = np.where(ts > T6, np.exp(-5 * (ts - T6)) * np.abs(np.sin(9 * (ts - T6))) * .10, 0.); th_ = th_ - pant
wps = np.array([W0 * (1 - .50 * mulus(t, T5 - 1.5, T6 + .3)) * (1 - mulus(t, T6 + .2, T7)) for t in ts]); wpr = np.array([1.6 + 5.2 * np.clip((t - T5) / (T6 - T5), 0, 1) ** 2 for t in ts]) * np.array([mulus(t, T4, T4 + .8) for t in ts]); gl = np.array([mulus(t, T6 - .12, T6 + .55) for t in ts]); wph = wpr * (1 - gl) - wps * np.cos(th_) * gl
ps_, ph_ = np.concatenate([[0], np.cumsum(wps)[:-1]]) * dt, np.concatenate([[0], np.cumsum(wph)[:-1]]) * dt
# samakan pose akhir dengan pose Diam (selisih kurang dari setengah putaran, dibagi halus selama gasing masih berputar cepat)
bgk = lambda a: (a + np.pi) % TAU - np.pi; dps, dph = bgk(PS0 - ps_[-1] - PS0), bgk(-ph_[-1]); bt = np.array([mulus(t, T4 + .5, T5 + 1.) for t in ts]); ps_, ph_ = ps_ + dps * bt, ph_ + dph * bt
def dimainkan(t, u):
    if t < T4:
        a = mulus(t, .1, 1.35); th = TR * (1 - mulus(t, .0, 1.1)); G = GRB + (HV - GRB) * a; G[1] = max(G[1], tegak(th)); ph, ps = PH0, PS0
        if t < T1: q = p_lilit(HV, LT); b = mulus(t, .10, T1); tali = urai(b, GR + (q[0] - GR) * b, q[:, 1]); tali[:, 1] += .15 * np.sin(np.pi * b) * np.linspace(0, 1, NT)
        elif t < T2: k = trap(t - T1, RP1, RP1, T2 - T1); tali = p_lilit(HV, LT - LW * k); ps = PS0 - PSI * k
        elif t < T3: tali = p_lilit(HV, LT - LW); ps = PS0 - PSI
        else:
            k = trap(t - T3, RP2, 0, T4 - T3); j = (t - T3) / (T4 - T3); G = HV + (CA + (0, tegak(0.), 0) - HV) * j ** 2.2; tali = p_lilit(G, LT - LW * (1 - k), .05 * j ** 1.5); ps = PS0 - PSI * (1 - k)
        return pose(G, ph, th, ps, tali)
    f = lambda X: float(np.interp(t, ts, X)); th, ph, ps = f(th_), PH0 + f(ph_), PS0 + f(ps_); a = .55 * (t - T4) + .3; m = mulus(t, T4, T4 + 2.) * (1 - mulus(t, T5, T6 + .4)); G = CA + np.array([.030 * np.sin(a), 0, .024 * np.sin(1.3 * a)]) * m; G = G + (GRB - G) * mulus(t, T5 - .5, T6 + 1.2); G[1] = tegak(th)
    A = p_lilit(CA + (0, tegak(0.), 0), LT, .05); b = mulus(t, T4 + .02, T4 + 2.1); tali = urai(1 - b, A[0] + (GR - A[0]) * b + np.array([0, 0, .10 * np.sin(np.pi * b)]), A[:, 1]); tali[:, 1] += .13 * np.sin(np.pi * b ** .7) * np.linspace(0, 1, NT) + .02 * np.sin(np.pi * b)
    return pose(G, ph, th, ps, tali)
h.fps = 24; klip(h, 'Dimainkan', DUR, dimainkan, False); print('waktu', [round(x, 2) for x in (T1, T2, T3, T4, T5, T6, T7, DUR)])
h.simpan('gasing', 'Gasing')
