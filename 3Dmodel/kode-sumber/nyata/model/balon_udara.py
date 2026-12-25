"""Balon udara: selubung kain 16 lajur berpola pelangi berpilin dengan pita beban dan katup parasut di puncak, rok mulut tahan api,
kabel baja ke rangka pembakar, dua pembakar gas berlilit pipa dengan api, keranjang anyaman rotan bertepi kulit, dua tabung gas, dan tali tambat.
Klip: Diam, Menyalakan Api, Terbang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Balon Udara'); YF, YM, YP = .940, 1.420, 5.020; NG = 16
h.tulang('akar', None, (0, 0, 0)); h.tulang('keranjang', 'akar', (0, .02, 0)); h.tulang('pembakar', 'keranjang', (0, YF, 0)); h.tulang('balon', 'pembakar', (0, YF + .02, 0)); h.tulang('balon_tengah', 'balon', (0, 2.30, 0)); h.tulang('balon_puncak', 'balon_tengah', (0, 3.70, 0))
XB = .085; [h.tulang('api_' + q, 'pembakar', (sg * XB, YF + .155, 0)) for q, sg in SISI.items()]; [h.tulang('keran_' + q, 'pembakar', (sg * XB, YF - .030, .060)) for q, sg in SISI.items()]
h.deret('tali', 'keranjang', [(.318, .400, .10), (.324, .300, .10), (.324, .200, .10)])
# ---------------------------------------------------------------- selubung: profil tetesan air terbalik, tiap lajur menggembung di antara pita beban
PR = np.array([(.400, YM), (.520, 1.560), (.745, 1.830), (1.010, 2.170), (1.260, 2.540), (1.455, 2.930), (1.560, 3.330), (1.555, 3.720), (1.435, 4.100), (1.205, 4.440), (.880, 4.730), (.470, 4.940), (0, YP)])
s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(PR, axis=0), axis=1))]); fr = CubicSpline(s_, PR, bc_type=((1, (.62, .78)), (1, (-1., 0.)))); LS = s_[-1]
def titik(s, th, masuk=0.):
    """Titik selubung pada panjang busur s dan sudut th."""
    q = fr(s); u = ((th / TAU * NG) % 1.) * 2 - 1; g = (1 - np.abs(u) ** 2.2) * .052 * np.clip(q[..., 0] / .9, .25, 1.) * ss(s / .5) ** .5 * ss((LS - s) / .55); lip = .010 * np.cos(th * NG * 2) * np.exp(-s / .28); r = np.maximum(q[..., 0] * (1 + g / np.maximum(q[..., 0], .3)) + lip * (q[..., 0] > .1) - masuk, 0); return np.stack([np.sin(th) * r, q[..., 1] - masuk * .3 * (q[..., 1] > 3.7), np.cos(th) * r], -1)
NS, NU = 32, 6; SS = np.linspace(0, LS, NS + 1)
def normal_(s, th):
    e = 1e-3; s1, s0 = np.minimum(s + e, LS - 1e-4), np.maximum(s - e, 0); a = titik(s1, th) - titik(s0, th); t2 = 2e-2; b = titik(np.minimum(s, LS - 2e-2), th + t2) - titik(np.minimum(s, LS - 2e-2), th - t2); n = np.cross(b, a); n = satuan_baris(n.reshape(-1, 3)).reshape(n.shape); n[s > LS - 2e-3] = (0, 1, 0); return n
warna_ = [lin(c) for c in ('#1f4fa3', '#1d9a9c', '#f2c230', '#ef7d22', '#d42f2a', '#f4ecd8')]
_pohon = cKDTree(fr(np.linspace(0, LS, 8000)))
def sth(P):
    """Koordinat selubung (panjang busur, sudut) dari titik."""
    r = np.hypot(P[:, 0], P[:, 2]); return _pohon.query(np.stack([r - .03 * np.clip(r / .9, .25, 1), P[:, 1]], 1))[1] / 7999. * LS, np.arctan2(P[:, 0], P[:, 2]) % TAU
PJ = LS / 21.
def cat_kain(P, N, px, info, gelap=1.):
    s, th = sth(P); n = len(P); g = th / TAU * NG; k = np.floor(g).astype(int); u = np.abs((g % 1) - .5) * 2; r = np.hypot(P[:, 0], P[:, 2]); jr = (1 - u) * r * np.pi / NG                       # jarak ke pita beban
    b = s / PJ; baris = np.floor(b).astype(int); at = LS - s; bt = np.round(b).astype(int); W6 = np.array(warna_); w = campur(W6[(k + bt - 1) % 6], W6[(k + bt) % 6], np.clip((b - bt) * PJ / (px * 1.3) + .5, 0, 1)); w = campur(w, lin('#8f1d20'), topeng(s - PJ, px, 1.3)); w = campur(w, lin('#d42f2a'), topeng(at - PJ * 1.98, px, 1.3)); w = campur(w, lin('#f4ecd8'), topeng(at - PJ * .98, px, 1.3))
    v = fbm(P / .35, 4, 3); f = derau(P / .012, 5); w = w * (1 + .07 * v + .035 * f)[:, None]; dj = np.abs(b - np.round(b)) * PJ; w = w * (1 - .28 * np.exp(-(dj / .0090) ** 2))[:, None]; pita = topeng(jr - .0105, px, 1.2) * (at > .20); w = campur(w, lin('#2a2d38'), pita * .85); lp = topeng(np.abs(at - PJ * 1.98) - .012, px, 1.2); w = campur(w, lin('#2a2d38'), lp * .6)
    return dict(warna=np.clip(w * gelap, 0, 1), kasar=np.full(n, .56) + .10 * v, logam=np.zeros(n))
def tinggi_kain(P):
    s, th = sth(P); g = th / TAU * NG; u = np.abs((g % 1) - .5) * 2; r = np.hypot(P[:, 0], P[:, 2]); b = s / PJ; d = np.abs(b % 1 - .5) * 2; kr = np.exp(-((1 - u) * r * np.pi / NG / .05) ** 2)
    return .010 * (1 - d ** 3) * ss((LS - s) / .5) + .006 * kr * np.sin(s * 42 + 3 * np.sin(g * 9)) + .010 * fbm(np.stack([P[:, 0], P[:, 1] * .55, P[:, 2]], 1) / .22, 3, 8) + .010 * np.exp(-s / .35) * np.sin(th * NG * 3)
def bobot_balon(V):
    W = np.zeros((len(V), len(h.r.nama))); a, b = ss((V[:, 1] - 1.65) / 1.45), ss((V[:, 1] - 2.95) / 1.60); W[:, h.r.idx['balon']] = 1 - a; W[:, h.r.idx['balon_tengah']] = a * (1 - b); W[:, h.r.idx['balon_puncak']] = a * b; return W
def lajur(k, ns, nu, masuk=0., balik_=False):
    S, U_ = np.meshgrid(np.linspace(0, LS, ns + 1), np.linspace(0, 1, nu + 1), indexing='ij'); th = (k + np.clip(U_, 1e-6, 1 - 1e-6)) * TAU / NG; V = titik(S, th, masuk).reshape(-1, 3); N = normal_(S, (k + U_) * TAU / NG).reshape(-1, 3); m = nu + 1; q = np.arange(ns * m).reshape(ns, m)[:, :-1].ravel(); F = np.vstack([np.stack([q, q + 1, q + m + 1], 1), np.stack([q, q + m + 1, q + m], 1)]); uv = np.stack([(U_ - .5) * np.maximum(fr(S)[..., 0], .01) * TAU / NG, S], -1).reshape(-1, 2)
    a = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); F = F[a > 1e-9]; fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); F = F if (fn * N[F].sum(1)).sum() > 0 else F[:, ::-1]
    return Jala(V, F, N, None), uv
for k in range(NG):
    j, uv = lajur(k, NS, NU); h.b.tambah(j, cat_kain, tulang=bobot_balon, kepadatan=1., tinggi=tinggi_kain, uv=uv)
    j, uv = lajur(k, 20, 3, .012); j = Jala(j.V, j.F[:, ::-1], -j.N, None); h.b.tambah(j, lambda P, N, px, info: cat_kain(P, N, px, info, .80), tulang=bobot_balon, kepadatan=.42, uv=uv, bayang=False)
# pita beban timbul di sepanjang jahitan lajur, cincin puncak, cincin mulut
pb_ = polos('#262a36', .75, 0, .08, .01)
for k in range(NG): th = k * TAU / NG; s = np.linspace(.0, LS - .07, 27); P = titik(s, np.full(27, th + 1e-6)); N = np.stack([np.sin(th) * np.ones(27), 0 * s, np.cos(th) * np.ones(27)], 1) + (0, .4, 0); h.b.tambah(sapu(P + satuan_baris(N) * .001, persegi(.020, .009), atas=N, ujung=False), pb_, tulang=bobot_balon, kepadatan=.35, bayang=False)
bj, kr, kng = logam('#a9b0b6', .30, .06, kotor=.25), logam('#ced3d7', .20, .05), logam('#c89a45', .28, .06, kotor=.2)
h.b.tambah(ring((0, YP - .006, 0), (0, 1, 0), .072, .011, 28, 8), kr, tulang=bobot_balon, kepadatan=1.2, bayang=False); h.b.tambah(ring((0, YM, 0), (0, 1, 0), .403, .011, 64, 8), pb_, tulang='balon', kepadatan=.8, bayang=False)
# rok mulut tahan api (kain gelap, agak mengerucut)
RK = [(.400, YM + .010), (.388, YM - .060), (.372, YM - .130), (.362, YM - .172), (.357, YM - .172), (.366, YM - .130), (.382, YM - .060), (.394, YM + .010)]; a_ = lambda P: np.arctan2(P[:, 0], P[:, 2]); h.tambah(bubut([(r, y) for r, y in RK[::-1]], 64, tajam=60), polos('#7d1a1d', .85, 0, .10, .02), 'balon', kepadatan=1.4, tinggi=lambda P: .006 * np.sin(a_(P) * 32) , bayang=False)
# kabel baja dari pita beban ke empat sudut rangka pembakar
XR, ZR = .185, .150; sudut = [np.array([sx * XR, YF + .020, sz * ZR]) for sx in (-1, 1) for sz in (-1, 1)]; kb = polos('#5d646c', .38, .8, .05)
for k in range(NG): th = k * TAU / NG; a = np.array([np.sin(th) * .400, YM + .004, np.cos(th) * .400]); c = min(sudut, key=lambda q: np.linalg.norm(q - a)); h.tambah(sapu([a, lerp(a, c + (0, .045, 0), .5), c + (0, .045, 0)], lingkaran(.0030, 6)), kb, 'balon', kepadatan=.4, bayang=False)
# ---------------------------------------------------------------- rangka pembakar, karabiner, pembakar berlilit
rg = poli_bulat([(-XR, -ZR), (XR, -ZR), (XR, ZR), (-XR, ZR)], .035, 4); h.tambah(sapu([(x, YF, z) for x, z in rg], lingkaran(.0115, 12), tutup=True, atas=(0, 1, 0)), kr, 'pembakar', kepadatan=1., bayang=False)
for c in sudut: h.tambah([ring(c + (0, .026, 0), satuan((c[2], 0, -c[0])), .0165, .0036, 20, 7, (1, 1)), silin(c - (0, .034, 0), c + (0, .008, 0), .0150, bevel=.003, sisi=16)], kr, 'pembakar', kepadatan=.9, bayang=False)
h.tambah([silin((-XR, YF, sz * .040), (XR, YF, sz * .040), .0075, bevel=.001, sisi=12) for sz in (-1, 1)], bj, 'pembakar', kepadatan=.8, bayang=False)
hitam, kuning = polos('#1d1f23', .5, 0, .06), polos('#e5b21c', .35, 0, .05)
for q, sg in SISI.items():
    x = sg * XB; Yb = YF + .012
    h.tambah(bubut([(0, Yb - .022), (.030, Yb - .022), (.046, Yb - .014), (.050, Yb), (.050, Yb + .010), (.044, Yb + .012), (0, Yb + .012)], 32, (x, 0, 0), tajam=40), bj, 'pembakar', kepadatan=1.2, bayang=False)
    h.tambah(bubut([(.052, Yb + .012), (.057, Yb + .030), (.060, Yb + .128), (.057, Yb + .130), (.054, Yb + .030), (.048, Yb + .014)], 32, (x, 0, 0), tajam=50, tutup=True), logam('#8f8a86', .34, .10, kotor=.35), 'pembakar', kepadatan=1.2, bayang=False)
    h.tambah(lilitan((x, Yb + .024, 0), (x, Yb + .122, 0), .0605, .0056, 6, 8, 22), kng, 'pembakar', kepadatan=.8, bayang=False)
    h.tambah([ring((x, Yb + .060, 0), (0, 1, 0), .028, .0042, 24, 7)] + [silin((x + np.sin(a) * .028, Yb + .060, np.cos(a) * .028), (x + np.sin(a) * .028, Yb + .076, np.cos(a) * .028), .0032, bevel=.0008, sisi=8) for a in np.linspace(0, TAU, 9)[:-1]], kng, 'pembakar', kepadatan=.7, bayang=False)
    h.tambah([silin((x, Yb - .075, 0), (x, Yb - .020, 0), .0105, bevel=.002, sisi=14), silin((x, YF - .030, 0), (x, YF - .030, .060), .0085, bevel=.002, sisi=12)], kng, 'pembakar', kepadatan=.8, bayang=False)
    h.tambah(sapu(haluskan_jalur([(x, YF - .030, .052), (x + sg * .030, YF - .034, .066), (x + sg * .064, YF - .046, .076), (x + sg * .088, YF - .062, .080)], 5), persegi(.013, .0060, .0025, 2), atas=(0, 1, 0)), polos('#c4241c', .35), 'keran_' + q, kepadatan=1., bayang=False); h.tambah(silin((x, YF - .040, .056), (x, YF - .016, .056), .0065, bevel=.001, sisi=12), kr, 'keran_' + q, kepadatan=.8, bayang=False)
    # selang gas ke tabung di dalam keranjang
    h.tambah(sapu(haluskan_jalur([(x, Yb - .070, 0), (x + sg * .004, YF - .15, -.010), (sg * .150, YF - .30, -.060), (sg * .170, .600, -.105), (sg * .165, .520, -.120)], 7), lingkaran(.0070, 8)), hitam, 'keranjang', kepadatan=.5, bayang=False)
# api: lidah luar jingga tembus pandang, inti kuning, pangkal biru
def lidah(r, L, x, y0): t = np.linspace(0, 1, 13); j = np.array([0, .42, .70, .88, .98, 1., .95, .84, .69, .51, .33, .16, 0]); j[0] = .30; return bubut([(0, y0)] + [(r * a, y0 + L * b) for a, b in zip(j, t)], 20, (x, 0, 0), tajam=95)
Bl, Bi, Bb = Bahan('api_luar', '#ff8a24', .9, 0., pancar='#ff7a14', tembus=.42), Bahan('api_inti', '#ffe9a0', .9, 0., pancar='#ffd45a', tembus=.80), Bahan('api_biru', '#4f8dff', .9, 0., pancar='#3f7bff', tembus=.55)
for q, sg in SISI.items():
    x = sg * XB
    for b, r, L, y0 in ((Bi, .029, .360, YF + .096), (Bl, .053, .560, YF + .088), (Bb, .047, .150, YF + .080)): j = lidah(r, L, x, y0) if b is not Bb else bubut([(0, y0)] + [(r * np.cos(a), y0 + .085 * np.sin(a)) for a in np.linspace(0, np.pi / 2, 8)[:-1]] + [(0, y0 + .085)], 20, (x, 0, 0), tajam=95); j = Jala(j.V, j.F, j.N, b); j.tulang = 'api_' + q; h.b.bening.append(j)
# ---------------------------------------------------------------- keranjang anyaman
WX, WZ, YB, YT = .580, .470, .030, .500; K0 = persegi(WX, WZ, .075, 7); K0 = np.vstack([K0, K0[:1]]); kel = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(K0, axis=0), axis=1))]); LK = kel[-1]
m = 96; qk = np.linspace(0, LK, m + 1); KP = np.stack([np.interp(qk, kel, K0[:, i]) for i in (0, 1)], 1); melar = lambda y: .940 + .060 * ((y - YB) / (YT - YB)) + .012 * np.sin(np.pi * (y - YB) / (YT - YB))
def dinding(t, ny, luar=True):
    ys = np.linspace(YB, YT, ny + 1); V, U = [], []
    for y in ys:
        g = np.gradient(KP, axis=0); g[0] = g[-1] = KP[1] - KP[-2]; n = np.stack([g[:, 1], -g[:, 0]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True); p = KP * melar(y) - n * t; V.append(np.column_stack([p[:, 0], np.full(m + 1, y), p[:, 1]])); U.append(np.column_stack([qk, np.full(m + 1, y)]))
    V, U = np.vstack(V), np.vstack(U); k = m + 1; q = np.arange(ny * k).reshape(ny, k)[:, :-1].ravel(); F = np.vstack([np.stack([q, q + 1, q + k + 1], 1), np.stack([q, q + k + 1, q + k], 1)]); c = V * (1, 0, 1); N = normal_jala(V, F); s = 1 if (N * c).sum() > 0 else -1
    for i in range(ny + 1): e = N[i * k] + N[i * k + m]; N[i * k] = N[i * k + m] = e / np.linalg.norm(e)
    N = N * s; F = F if s > 0 else F[:, ::-1]
    return (Jala(V, F, N, None), U) if luar else (Jala(V, F[:, ::-1], -N, None), U)
kt = cKDTree(KP[:-1])
def sel(P):
    """Koordinat anyaman (keliling, tinggi)."""
    y = P[:, 1]; Q = P[:, [0, 2]] / melar(y)[:, None]; i = kt.query(Q)[1]; a, b = KP[i], KP[i + 1]; e = b - a; t = ((Q - a) * e).sum(1) / (e * e).sum(1); return qk[i] + t * LK / m, y - YB
NT = int(round(LK / .0270 / 2)) * 2; pt_, dr = LK / NT, .0108                               # tiang anyaman (genap) dan tebal rotan
def anyam(P):
    u, v = sel(P); r = np.floor(v / dr); a = np.cos(np.pi * (u / pt_ + r)); b = np.sqrt(np.clip(1 - ((v / dr - r - .5) * 2.05) ** 2, 0, 1)); return a, b, r, u
def cat_rotan(P, N, px, info):
    a, b, r, u = anyam(P); n = len(P); v = fbm(P / .06, 3, 5); g = derau(np.stack([u / .010, r * 3.7, 0 * u], 1), 7); acak = np.sin(r * 91.7 + 4) * .5 + .5; w = campur(np.tile(lin('#a86f35'), (n, 1)), lin('#d3a25c'), np.clip(.55 + .5 * g + .3 * (acak - .5), 0, 1)); w = w * (1 + .14 * v)[:, None]; w = campur(w, lin('#3a210e'), np.clip(1 - b * 1.05, 0, 1) * .85); w = campur(w, lin('#4d2d13'), .55 * ss((-a - .35) / .6)); pit = np.isin(r, (13, 14, 28, 29)); w = np.where(pit[:, None], w * (.55, .36, .30), w); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.58 + .08 * v, 0, 1), logam=np.zeros(n))
def tg_rotan(P): a, b, r, u = anyam(P); return .0050 * b * (.55 + .45 * a) - .0010
j, uv = dinding(0., 10); h.b.tambah(j, cat_rotan, tulang='keranjang', kepadatan=3.4, tinggi=tg_rotan, uv=uv); j, uv = dinding(.022, 6, False); h.b.tambah(j, cat_rotan, tulang='keranjang', kepadatan=1.7, tinggi=tg_rotan, uv=uv)
kl = kulit('#6e4022', .50); kl2 = kulit('#8a5a34', .62); lingk = lambda y, d=0.: [(p[0] * melar(y) * (1 + d), y, p[1] * melar(y) * (1 + d)) for p in KP[:-1]]
h.tambah(sapu([(x * .985, y, z * .982) for x, y, z in lingk(YT + .006)], lingkaran(.0240, 12), tutup=True, atas=(0, 1, 0)), kl, 'keranjang', kepadatan=2.6); c = [(x * 1.004, y, z * 1.004) for x, y, z in lingk(.052)]; h.tambah(sapu(c, persegi(.016, .070, .006, 2), tutup=True, atas=(0, 1, 0)), kl2, 'keranjang', kepadatan=2.4)
h.tambah(ubah(ekstrusi(persegi(WX * .95, WZ * .95, .070, 5), .020, .004), rotx(np.pi / 2), (0, .034, 0)), kayu('#9c6c3a', '#5a3517', 0, 1.2, .65), 'keranjang', kepadatan=1.6); h.tambah([balok((.050, .024, WZ * .92), .006, 2, c=(sx * .185, .0120, 0)) for sx in (-1, 0, 1)], kayu('#7e5228', '#40240f', 2, 1.4, .7), 'keranjang', kepadatan=1.5)
# lubang pijakan berbingkai kulit pada sisi depan dan belakang
for sz in (-1, 1):
    zc = WZ / 2 * melar(.24) + .001; h.tambah(ubah(ekstrusi(persegi(.150, .090, .026, 4), .010, .0035, lubang=[persegi(.112, .052, .016, 4)]), None, (0, .235, sz * (zc + .0015))), kl, 'keranjang', kepadatan=2.); h.tambah(ubah(ekstrusi(persegi(.116, .056, .016, 4), .003, .0005), None, (0, .235, sz * (zc + .0008))), polos('#160d07', .95), 'keranjang', kepadatan=1.)
# empat tiang penyangga berselubung kulit, pegangan tali
for c in sudut:
    a = np.array([np.sign(c[0]) * (WX / 2 * .985 - .020), YT + .024, np.sign(c[2]) * (WZ / 2 * .982 - .020)]); b = c - (0, .028, 0); h.tambah(sapu([a, lerp(a, b, .03), lerp(a, b, .97), b], lingkaran(1., 14), skala=[.0135, .0165, .0150, .0125]), kl, 'keranjang', kepadatan=1.6, bayang=False); h.tambah(silin(a - (b - a) * .02, a + (b - a) * .055, .0205, bevel=.003, sisi=18), polos('#2c2f36', .6), 'keranjang', kepadatan=1.2, bayang=False)
def tali_(warna):
    w = lin(warna)
    def f(P, N, px, info): n = len(P); return dict(warna=np.clip(np.tile(w, (n, 1)) * (1 + .22 * derau(P / .0022, 4) + .12 * fbm(P / .02, 3, 6))[:, None], 0, 1), kasar=np.full(n, .93), logam=np.zeros(n))
    return f
for sx in (-1, 1):
    x = sx * (WX / 2 * melar(.38) + .006); q = np.linspace(-1, 1, 15); h.tambah(sapu([(x + sx * .014 * (1 - t ** 2), .372 + .040 * (1 - (1 - t ** 2) ** .5) - .030 * (1 - t ** 2), -.105 + t * .070) for t in q], lingkaran(.0075, 8)), tali_('#d9c49a'), 'keranjang', kepadatan=1.); h.tambah([bola((.0110, .0125, .0125), (x, .415, -.105 + t * .070), 12, 8) for t in (-1, 1)], tali_('#cdb68a'), 'keranjang', kepadatan=1.)
# gulungan tali tambat menggantung di sisi kiri keranjang
kx = WX / 2 * melar(.40) + .012; h.tambah([silin((kx - .014, .418, .10), (kx + .026, .418, .10), .0062, bevel=.001, sisi=12), bola(.0092, (kx + .028, .418, .10), 12, 8)], kng, 'keranjang', kepadatan=1.); rgk = np.random.default_rng(5)
for i in range(5):
    a = np.linspace(0, TAU, 33)[:-1]; dx = .006 + .0085 * (i % 3) - .003 * (i // 3); wy, wz = .086 + .008 * (i % 2) + .004 * i, .044 + .003 * (i % 3); P = np.stack([kx + dx + .003 * np.sin(2 * a + i), .418 + .0105 - wy + np.cos(a) * wy, .10 + np.sin(a) * wz * (1 - .35 * np.cos(a))], 1); h.lentur(sapu(P, lingkaran(.0052, 7), tutup=True), tali_('#d9c49a'), ['tali1', 'tali2', 'tali3'], (kx, .16, .10), kepadatan=.8)
h.lentur(lilitan((kx + .012, .300, .10), (kx + .012, .258, .10), .043, .0052, 4, 7, 20), tali_('#cdb68a'), ['tali1', 'tali2', 'tali3'], (kx, .16, .10), kepadatan=.8)
# dua tabung gas di dalam keranjang
for q, sg in SISI.items(): x = sg * .170; h.tambah(bubut([(0, .045), (.052, .047), (.066, .060), (.068, .075), (.068, .400), (.062, .428), (.040, .450), (.024, .455), (.024, .470), (0, .470)], 30, (x, 0, -.115), tajam=40), polos('#d9dde0', .28, .55, .04, kotor=.25, motif=((lambda P, i: np.abs(P[:, 1] - .330) - .022, '#c4241c', .4, 0.),)), 'keranjang', kepadatan=1.3); h.tambah([ring((x, .478, -.115), (0, 1, 0), .034, .0055, 24, 7), silin((x, .465, -.115), (x, .520, -.115), .0100, bevel=.002, sisi=12)], kng, 'keranjang', kepadatan=1.)
h.rakit(1536, 1280)
# ---------------------------------------------------------------- gerak
def pose(goyang=(0, 0), tunda=(0, 0), api=(0, 0), t=0., badan=(0, 0, 0), T=(0, 0, 0), gembung=0., tali=0.):
    """goyang = miring selubung (x, z); api = besar nyala (kiri, kanan) 0..1."""
    R = {'keranjang': euler(badan), 'balon': euler((goyang[0], 0, goyang[1])), 'balon_tengah': euler((tunda[0], 0, tunda[1])), 'balon_puncak': euler((tunda[0] * .8, 0, tunda[1] * .8)) @ np.diag([1 + gembung, 1 + gembung * .5, 1 + gembung])}
    for i, (q, a) in enumerate(zip(SISI, api)):
        k = max(a, .001); fl = 1 + .10 * np.sin(TAU * 7 * t + 2.1 * i) * min(a * 2, 1) + .06 * np.sin(TAU * 11 * t + i); w = 1 + .05 * np.sin(TAU * 9 * t + 1 + i) * min(a * 2, 1); R['api_' + q] = np.diag([k ** .5 * w, k * fl, k ** .5 * w]) if a > .002 else np.eye(3) * .001; R['keran_' + q] = roty((-1 if q == 'kiri' else 1) * -.55 * min(a * 1.4, 1))
    for i in range(3): R['tali%d' % (i + 1)] = rotz(tali * (1 + .3 * i))
    return R, {'keranjang': np.asarray(T, float)}
gl = lambda u, k=1, f=0.: np.sin(TAU * (k * u) + f)
klip(h, 'Diam', 6., lambda t, u: pose((.014 * gl(u), .020 * gl(u, 1, 1.2)), (.008 * gl(u, 1, -.7), .011 * gl(u, 1, .5)), (0, 0), t, gembung=.004 * gl(u, 2), tali=.012 * gl(u, 1, .4)))
def nyala_api(t, u):
    a = jendela(t, .8, 2.6, .22); b = jendela(t, 1.1, 2.6, .22); c = jendela(t, 3.6, 5.1, .22); e = float(ss((t - 1.) / 2.) * ss((8. - t) / 2.6)); g = float(ss(t / 1.) * ss((8. - t) / 1.)); return pose((.014 * gl(u), .020 * gl(u, 1, 1.2) * 1.), (.008 * gl(u, 1, -.7), .011 * gl(u, 1, .5)), (max(a, c), max(b, c)), t, gembung=.004 * gl(u, 2) + .028 * e, tali=.012 * gl(u, 1, .4) + .03 * g * gl(u, 3) * e, badan=(.010 * e * gl(u, 3), 0, .012 * e * gl(u, 2)), T=(0, .070 * float(ss((t - 2.) / 2.2) * ss((7.6 - t) / 2.4)), 0))
klip(h, 'Menyalakan Api', 8., nyala_api, False)
def terbang(t, u):
    a = jendela(t, 1.0, 2.7, .25); b = jendela(t, 5.2, 6.4, .25); return pose((.030 * gl(u, 1, .3), .034 * gl(u, 1, 1.6)), (.012 * gl(u, 1, -.6), .014 * gl(u, 1, .7)), (max(a, b), max(a, .0)), t, badan=(.040 * gl(u, 1, -.5), .10 * gl(u, 1, .2), .045 * gl(u, 1, 1.0)), T=(.16 * gl(u), 1.15 + .13 * gl(u, 1, -1.9), .10 * gl(u, 1, 1.4)), gembung=.012 + .008 * gl(u, 1, -1.5), tali=.10 * gl(u, 2, .5))
klip(h, 'Terbang', 9., terbang); h.simpan('balon_udara')
