"""Lonceng sekolah: lonceng perunggu tuang bermahkota yang berayun pada poros besi, rangka kayu jati bersokong dengan sepatu besi, atap genting tanah liat di atas usuk dan reng, umpak batu, alas semen dua tingkat, tali pilin tiga untai bergagang kayu. Klip: Diam, Berdentang, Ditarik."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Lonceng Sekolah'); PV, PA = np.array([0, 1.50, 0.]), np.array([0, 1.375, 0.]); XP = .52; YT = [.925, .83, .735, .64, .545, .45]
h.tulang('akar', None, (0, 0, 0)); h.tulang('lonceng', 'akar', PV); h.tulang('anak_lonceng', 'lonceng', PA); [h.tulang('tali%d' % (i + 1), 'anak_lonceng' if i == 0 else 'tali%d' % i, (0, YT[i], 0)) for i in range(5)]
rg = np.random.default_rng(11)
def miring(cat, R, c):
    """Bahan pada koordinat bagian yang diputar R dan digeser c (serat kayu ikut arah baloknya)."""
    R, c = np.asarray(R, float), np.asarray(c, float)
    def f(P, N, px, info):
        r = cat((P - c) @ R, N @ R, px, info); t = r.get('tinggi')
        if t is not None: r['tinggi'] = lambda P: t((P - c) @ R)
        return r
    return f
jati, tua, reng_ = dict(warna='#8a5a30', gelap='#4a2a14', kasar=.62), dict(warna='#6e4524', gelap='#36200f', kasar=.66), dict(warna='#a47a4a', gelap='#5f3f20', kasar=.75)
def kayu_(uk, R, c, w=jati, r=.006, **k): uk = np.asarray(uk, float); pj = int(np.argmax(uk)); h.tambah(ubah(balok(uk, r, 2), R, c), miring(kayu(w['warna'], w['gelap'], pj, 1.6, w['kasar'], (float(rg.uniform(.02, .12)), float(rg.uniform(.04, .16)))), np.eye(3) if R is None else R, c), **k)
besi, baut_ = logam('#6b7077', .50, .10, kotor=.5), logam('#8b9096', .42, .10, kotor=.4)
# ---- alas semen dan umpak batu
def semen(P, N, px, info): n = len(P); v, f, g = fbm(P / .22, 4, 2), fbm(P / .018, 3, 5), derau(P / .0045, 9); w = np.tile(lin('#a9a59b'), (n, 1)) * (1 + .16 * v + .10 * f + .10 * g)[:, None]; w = campur(w, lin('#6d6a5c'), .55 * ss((v - .02) / .3) * ss((.98 - info['ao']) * 4 + .25)); w = campur(w, lin('#66703f'), .42 * ss((fbm(P / .09, 3, 12) - .10) / .2) * ss((.045 - (P[:, 1] % .1001)) / .04) * (np.abs(N[:, 1]) < .5)); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.90 + .06 * f, 0, 1), logam=np.zeros(n))
rs = lambda P: .0012 * fbm(P / .016, 3, 5) + .0006 * derau(P / .0045, 9); h.tambah([balok((1.50, .10, .88), .012, 3, c=(0, .05, 0)), balok((1.26, .10, .64), .012, 3, c=(0, .15, 0))], semen, kepadatan=.8, tinggi=rs)
def batu(P, N, px, info): n = len(P); v, g = fbm(P / .05, 4, 3), derau(P / .0055, 7); w = np.tile(lin('#77756f'), (n, 1)) * (1 + .22 * v + .24 * g)[:, None]; w = campur(w, lin('#c9c4b6'), .5 * ss((derau(P / .0032, 21) - .45) / .1)); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .86), logam=np.zeros(n))
for x in (-XP, XP): h.tambah(sapu([(x, .195, 0), (x, .215, 0), (x, .325, 0), (x, .340, 0)], persegi(.205, .205, .018, 3), skala=[1, 1, .74, .69], atas=(0, 0, 1)), batu, kepadatan=1.1, tinggi=lambda P: .0014 * fbm(P / .012, 3, 4))
# ---- tiang, blandar, sokong, sepatu besi
YB, ZT = 1.655, 1.735
for x in (-XP, XP):
    kayu_((.096, YB - .335, .096), None, (x, (YB + .335) / 2 - .02, 0), kepadatan=1.); s = np.sign(x)
    h.tambah(sapu([(x, .345, 0), (x, .425, 0)], persegi(.1035, .1035, .008, 2), ujung=False, atas=(0, 0, 1)), besi, kepadatan=.8); h.tambah(sapu([(x, .338, 0), (x, .352, 0)], persegi(.128, .128, .010, 2), atas=(0, 0, 1)), besi, kepadatan=.8); [h.tambah(baut((x + a[0] * .0520, .388, a[2] * .0520), a, .0085), baut_, kepadatan=.6) for a in ((1., 0, 0), (-1., 0, 0), (0, 0, 1.), (0, 0, -1.))]
    a, b = np.array([x - s * .030, 1.315, 0]), np.array([x - s * .325, 1.610, 0]); v = satuan(b - a); R = np.stack([np.cross(v, (0, 0, 1.)), v, (0, 0, 1.)], 1); kayu_((.062, np.linalg.norm(b - a) + .02, .060), R, (a + b) / 2, r=.005)
    for z in (-1, 1): h.tambah(silin((x - s * .054, 1.340, z * .029), (x - s * .054, 1.340, z * .034), .0085, bevel=.0015, sisi=16), kayu(**{**tua, 'arah': 2}), kepadatan=.5); h.tambah(silin((x - s * .292, 1.578, z * .029), (x - s * .292, 1.578, z * .034), .0085, bevel=.0015, sisi=16), kayu(**{**tua, 'arah': 2}), kepadatan=.5)
    kayu_((.088, .080, .70), None, (x, ZT + .010, 0), jati); kayu_((.076, .300, .076), None, (x, ZT + .200, 0), jati)                       # balok melintang dan tiang nok
    for z in (-1, 1): h.tambah(ubah(balok((.050, .130, .0045), .001, 1), None, (x, 1.655, z * .0535)), besi, kepadatan=.7); [h.tambah(baut((x, y, z * .0555), (0, 0, z), .0085), baut_, kepadatan=.6) for y in (1.618, 1.692)]
kayu_((1.32, .110, .102), None, (0, YB, 0), r=.010, kepadatan=1.1)
# ---- rangka atap: nok, usuk, reng, lisplang
SL = np.radians(34.); YN = 2.190; LA = .565; XA = .70
kayu_((2 * XA, .080, .050), None, (0, YN - .098, 0), tua)
def bidang(z): v = np.array([0, -np.sin(SL), z * np.cos(SL)]); n = np.array([0, np.cos(SL), z * np.sin(SL)]); return v, n, np.array([0, YN, 0.])
G = [polos(w, .88, 0, .22, .04, kotor=.75, relief=lambda P: .0004 * fbm(P / .006, 3, 4)) for w in ('#a35a40', '#96503a', '#ab6448', '#8a4836', '#a86c50')]
# genting: penampang bergelombang tebal, ujung bawah menindih genting di bawahnya
LG, TG, PG = .1750, .0105, .200; u_ = np.linspace(0, 1, 11); gl = lambda u: .0170 * np.sin(TAU * u - .35) + .0075 * np.sin(2 * TAU * u + .6); at = np.stack([(u_ - .5) * (LG + .022), gl(u_)], 1); K_ = np.vstack([at, (at - (0, TG))[::-1]])[::-1]; K_ = K_ if ((K_[:, 0] * np.roll(K_[:, 1], -1) - np.roll(K_[:, 0], -1) * K_[:, 1]).sum() > 0) else K_[::-1]
for z in (-1, 1):
    v, n, O_ = bidang(z); R = np.stack([(1., 0, 0), v, np.cross((1., 0, 0), v)], 1); no = R[:, 2] * np.sign(R[:, 2] @ n)
    for x in (-XA + .035, -XP + .06, 0, XP - .06, XA - .035): kayu_((.045, LA, .052), R, O_ + v * (LA / 2) - n * .1045, tua, r=.004, kepadatan=.8)
    for i in range(4): kayu_((2 * XA + .02, .034, .022), R, O_ + v * (.070 + i * .1345) - n * .0675, reng_, r=.003, kepadatan=.7)
    kayu_((2 * XA + .045, .105, .020), np.stack([(1., 0, 0), (0, 1., 0), (0, 0, 1.)], 1), O_ + v * (LA + .012) - n * .083, jati, r=.004)
    for x in (-1, 1): kayu_((.020, LA + .045, .118), R, O_ + v * (LA / 2 + .012) - n * .072 + (x * (XA + .012), 0, 0), jati, r=.004)
    m = 8; lb = (2 * XA + .030) / m
    for i in range(4):
        for j in range(m):
            a = O_ + v * (.028 + i * .1345) - n * .0225 + (-XA - .015 + (j + .5) * lb, 0, 0); g = rg.normal(size=3) * (.0010, .0016, .0008); b = a + v * PG + n * .0165; J = [a + g, lerp(a, b, .5) + n * .0014 + g, lerp(a, b, .93) + g, b - n * .0014 + g]
            h.tambah(sapu(J, K_, atas=n, tajam=60), G[int(rg.integers(5))], kepadatan=.62)
ph = np.linspace(-.15, np.pi + .15, 12); hr = np.vstack([np.stack([np.cos(ph) * .066, np.sin(ph) * .050], 1), np.stack([np.cos(ph) * .055, np.sin(ph) * .039], 1)[::-1]])
for j in range(7): x0 = -XA - .030 + j * .2085; h.tambah(sapu([(x0, YN - .018, 0), (x0 + .012, YN - .0165, 0), (x0 + .020, YN - .0190, 0), (x0 + .232 if j < 6 else x0 + .208, YN - .0235, 0)], hr, skala=[1.05, 1.07, 1.0, .93], atas=(0, 1, 0), tajam=60), G[(j * 2) % 5], kepadatan=.8)
adukan = polos('#b3aa98', .95, 0, .15, .02, kotor=.5)
for x in (-1, 1): h.tambah(sapu([(x * (XA - .010), YN - .022, 0), (x * (XA + .018), YN - .022, 0)], np.stack([np.cos(np.linspace(-.3, np.pi + .3, 16)) * .058, np.sin(np.linspace(-.3, np.pi + .3, 16)) * .042], 1), atas=(0, 1, 0)), adukan, kepadatan=.6)
t_ = np.linspace(0, TAU, 25)[:-1]; h.tambah(sapu([(-XA + .002, YN - .046, 0), (0, YN - .046, 0), (XA - .002, YN - .046, 0)], np.stack([np.cos(t_) * .071, np.sin(t_) * .031], 1), atas=(0, 1, 0)), adukan, kepadatan=.4)
# ---- penggantung besi, poros berpasak
h.tambah(balok((.150, .010, .150), .002, 1, c=(0, 1.5955, 0)), besi, kepadatan=.8); [h.tambah(baut((sx * .056, 1.5905, sz * .056), (0, -1, 0), .0090), baut_, kepadatan=.6) for sx in (-1, 1) for sz in (-1, 1)]
for z in (-1, 1):
    h.tambah(ubah(ekstrusi(poli_bulat([(-.034, .098), (-.024, -.010), (-.014, -.026), (.014, -.026), (.024, -.010), (.034, .098)], [.002, .010, .012, .012, .010, .002]), .010, .0018), None, PV + (0, 0, z * .046)), besi, kepadatan=.8); h.tambah(sapu([PV + (0, .0905, z * .041), PV + (0, .0905, z * .0410 + z * .012)], persegi(.070, .010, .004, 2), atas=(0, 1, 0)), besi, kepadatan=.4); h.tambah(silin(PV + (0, 0, z * .051), PV + (0, 0, z * .056), .021, bevel=.0012, sisi=26), baut_, kepadatan=.6)
h.tambah(silin(PV - (0, 0, .070), PV + (0, 0, .070), .0115, bevel=.0025, sisi=24), logam('#83888e', .30, .08, kotor=.2)); h.tambah(sapu([PV + (0, -.021, .063), PV + (0, .021, .063)], lingkaran(.0024, 8)), baut_, kepadatan=.5); h.tambah(silin(PV - (0, 0, .070), PV - (0, 0, .062), .0175, bevel=.003, sisi=20), baut_, kepadatan=.5)
# ---- lonceng perunggu
P_ = np.array([(.0, -.122), (.045, -.124), (.082, -.134), (.108, -.158), (.121, -.200), (.128, -.260), (.137, -.325), (.152, -.385), (.172, -.435), (.192, -.468), (.2035, -.4778), (.2125, -.473), (.2140, -.460), (.2060, -.442), (.1880, -.408), (.1700, -.362), (.1565, -.300), (.1480, -.235), (.1400, -.172), (.1220, -.128), (.0900, -.104), (.0480, -.0945), (.0, -.092)])
s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]); q_ = np.unique(np.concatenate([np.linspace(0, s_[-1], 58), s_[8:14]])); Q_ = PchipInterpolator(s_, P_)(q_); pt = int(np.argmin(Q_[:, 1])); pita = [(-.440, .0032, .0055), (-.4255, .0022, .0035), (-.352, .0020, .0032), (-.343, .0026, .0038), (-.334, .0020, .0032), (-.200, .0020, .0032), (-.191, .0028, .0040), (-.182, .0020, .0032)]
luar_ = [tuple(p) for p in Q_[pt + 1:]]; pr = [tuple(p) for p in Q_[:pt + 1]]; fr = PchipInterpolator([y for _, y in sorted([(r, y) for r, y in luar_ if y < -.100], key=lambda x: x[1])], [r for r, y in sorted([(r, y) for r, y in luar_ if y < -.100], key=lambda x: x[1])]); ys = np.unique(np.concatenate([[y for r, y in luar_ if -.470 < y < -.104]] + [c + np.linspace(-1.25, 1.25, 6) * w for c, a, w in pita])); pr += [p for p in luar_ if p[1] <= -.470] + [(float(fr(y)) + sum(a * np.sqrt(max(0., 1 - ((y - c) / (w * 1.02)) ** 2)) for c, a, w in pita), y) for y in ys] + [p for p in luar_ if p[1] >= -.104]
pr[0] = (0, pr[0][1]); pr[-1] = (0, pr[-1][1]); per = lin('#94683a')
def ukir(P):
    """Relief tuang: untaian kelopak di bahu dan butir di pinggang lonceng."""
    Q = P - PV; a = np.arctan2(Q[:, 0], Q[:, 2]); y = Q[:, 1]; u = (a / TAU * 20) % 1 - .5; r = np.hypot(Q[:, 0], Q[:, 2]); k = ss((r - .118) / .004)
    d1 = 1 - np.hypot(u / .40, (y + .228 + .010 * np.abs(u)) / .0165); d1b = 1 - np.hypot(u / .22, (y + .226) / .0100); b = (a / TAU * 60) % 1 - .5; d2 = 1 - np.hypot(b * .0165, y + .366) / .0048; return k * (.0022 * np.sqrt(np.clip(d1, 0, 1)) - .0011 * np.sqrt(np.clip(d1b, 0, 1)) + .0024 * np.sqrt(np.clip(d2, 0, 1)))
def perunggu(P, N, px, info):
    n = len(P); Q = P - PV; v, f = fbm(P / .06, 4, 3), fbm(P / .010, 3, 8); a = info['ao']; rel = ukir(P); dl = ss(((-.128 - Q[:, 1]) / .01)) * ((N[:, 0] * Q[:, 0] + N[:, 2] * Q[:, 2]) < 0); w = np.tile(per, (n, 1)) * (1 + .16 * v + .05 * f)[:, None]; w = campur(w, lin('#c79a58'), .60 * np.clip(rel / .0018, 0, 1)); alur = sum(np.exp(-((Q[:, 1] - c) / (wd * 1.8)) ** 2) - np.exp(-((Q[:, 1] - c) / (wd * .8)) ** 2) for c, _, wd in pita); w = campur(w, lin('#3f3a22'), np.clip(.62 * np.clip(alur, 0, 1) + .5 * ss((.72 - a) / .4), 0, .8)); w = campur(w, lin('#5e8c74'), .38 * ss((v + .45 * alur - .22) / .30) * (1 - .6 * dl)); w = campur(w, lin('#4b3216'), .6 * dl)
    return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.30 + .14 * v + .25 * np.clip(alur, 0, 1) + .25 * dl, .15, .9), logam=np.clip(1 - .55 * ss((v - .1) / .3) - .3 * dl, 0, 1))
h.tambah(bubut(pr, 72, PV, tajam=50), perunggu, 'lonceng', kepadatan=1.5, tinggi=ukir, bayang=False)
# mahkota lonceng: gelang tengah berpasangan empat telinga tuang
mh = Medan().tambah(silinder(PV - (0, .100, 0), PV - (0, .086, 0), .050, .006)); a_ = np.linspace(0, TAU, 25)
cc = [(np.sin(t) * .0265, np.cos(t) * .0265, 0) for t in a_]; mh.tambah(rantai([PV + c for c in cc], [.0105] * 25), .002); mh.tambah(kapsul(PV - (0, .034, 0), PV - (0, .092, 0), .0150, .0230), .012)
for k in range(4):
    t = TAU * k / 4 + TAU / 8; d = np.array([np.sin(t), 0, np.cos(t)]); mh.tambah(rantai([PV + d * r + (0, y, 0) for r, y in ((.012, -.046), (.030, -.040), (.043, -.052), (.046, -.074), (.043, -.092))], [.0080, .0085, .0085, .0088, .0105]), .006)
h.sdf(mh, .0034, 3400, perunggu, 'lonceng', bayang=False)
# ---- anak lonceng besi tempa
ab = logam('#3c3f44', .55, .14, 1, kotor=.4); h.tambah(ring(PA + (0, .002, 0), (1, 0, 0), .0125, .0048, 22, 8), ab, 'anak_lonceng', kepadatan=.6, bayang=False); h.tambah(sapu(haluskan_jalur([PA + (-.024, .010, 0), PA + (-.020, .000, 0), PA + (0, -.0045, 0), PA + (.020, .000, 0), PA + (.024, .010, 0)], 4), lingkaran(.0052, 10)), ab, 'lonceng', kepadatan=.5, bayang=False)
h.tambah(bubut([(0, .948), (.0085, .949), (.0100, .956), (.0100, .985), (.0125, .996), (.030, 1.006), (.0405, 1.022), (.0425, 1.038), (.0395, 1.055), (.029, 1.070), (.0140, 1.082), (.0100, 1.098), (.0088, 1.140), (.0080, 1.300), (.0090, 1.348), (.0110, 1.360), (0, 1.3625)], 32, tajam=60), ab, 'anak_lonceng', kepadatan=1.1, bayang=False); h.tambah(ring((0, .9340, 0), (0, 0, 1), .0160, .0044, 26, 8), ab, 'anak_lonceng', kepadatan=.6, bayang=False)
# ---- tali pilin tiga untai (satu untai merah), simpul, lilitan, gagang kayu bubut
def tali_(warna, sk=.0022):
    w = lin(warna)
    def f(P, N, px, info): n = len(P); g = derau(np.stack([P[:, 0] / .0011, (P[:, 1] + 9 * np.arctan2(P[:, 0], P[:, 2]) * .004) / .0030, P[:, 2] / .0011], 1), 4); v = fbm(P / .02, 3, 6); return dict(warna=np.clip(np.tile(w, (n, 1)) * (1 + .20 * g + .14 * v)[:, None], 0, 1), kasar=np.full(n, .93), logam=np.zeros(n))
    return f
RT = ['tali%d' % (i + 1) for i in range(5)]; ak = (0, YT[5], 0); t = np.linspace(0, 1, 92); y0, y1 = .905, .440
for k in range(3): a = TAU * (9.5 * t + k / 3); h.lentur(sapu(np.stack([np.sin(a) * .0066, y0 + (y1 - y0) * t, np.cos(a) * .0066], 1), lingkaran(.0068, 7)), tali_('#b8322c' if k == 0 else '#d8c59a'), RT, ak, kepadatan=.8)
s1 = [(0, .912, .004), (.0125, .922, .003), (.0205, .940, .0), (.014, .9560, -.001), (0, .9615, -.0), (-.014, .9560, .001), (-.0205, .940, 0), (-.0125, .922, -.003), (0, .912, -.004)]; h.lentur(sapu(haluskan_jalur([(x * .32 + (0 if abs(x) < 1e-9 else np.sign(x) * .0030), .912 + (y - .912) * .82, z + .016 * np.sin((y - .912) / .0495 * np.pi) * (1 if x >= 0 else 1)) for x, y, z in s1], 4), lingkaran(.0056, 8)), tali_('#d8c59a'), ['tali1', 'tali2'], kepadatan=.6); h.lentur(lilitan((0, .915, 0), (0, .878, 0), .0128, .0024, 8, 6, 12), tali_('#efe6cc'), RT, ak, kepadatan=.6); h.lentur(lilitan((0, .472, 0), (0, .446, 0), .0122, .0020, 7, 6, 12), tali_('#efe6cc'), RT, ak, kepadatan=.6)
h.tambah(bubut([(0, .330), (.012, .3305), (.0235, .336), (.0300, .350), (.0290, .364), (.0215, .374), (.0185, .380), (.0210, .388), (.0225, .400), (.0205, .420), (.0190, .432), (.0215, .438), (.0215, .444), (.0165, .4500), (.0120, .4515), (0, .4515)], 30, tajam=46), kayu('#7a4322', '#3d1d0c', 1, .8, .32, (.01, .10), motif=[(lambda P, i: np.abs(P[:, 1] - .3800) - .0016, '#2a160b', .5)]), 'tali5', kepadatan=1.1, bayang=False)
h.rakit(1536, 1024)
# ---- gerak: bidang XY; ruas tali diberi sudut dunia lalu diubah ke sudut lokal
def susun(b, a, w):
    R = {'lonceng': rotz(b), 'anak_lonceng': rotz(a)}; p = a + b
    for i, x in enumerate(w): R['tali%d' % (i + 1)] = rotz(x - p); p = x
    return R, {}
gel = lambda t, D, f=0.: np.sin(TAU * t / D + f); AB, AK = .34, .375; tumbuk = lambda x: np.tanh(1.5 * x) / np.tanh(1.5)
diam = lambda t, D=4.: (.022 * gel(t, D), .035 * gel(t, D, -.8), [.030 * gel(t, D, -.9 - .35 * i) * (1 + .15 * i) for i in range(5)])
def dentang(t, D=1.8): s = TAU * t / D; return AB * np.sin(s), AK * tumbuk(np.sin(s - 1.15)), [(.16 - .02 * i) * np.sin(s - .55 - .42 * i) for i in range(5)]
def ditarik(t, D=9.):
    e = float(ss(t / 1.6) * ss((D - t) / 5.6)); T_ = PchipInterpolator([0, .45, .95, 1.8, 2.25, 2.8, D], [0, 1, 0, 0, .8, 0, 0])(t); d, g = diam(t * 8. / D), dentang(t); m = lambda x, y: x * (1 - e) + y * e; return susun(m(d[0], g[0]), m(d[1], g[1]), [m(x, y) + T_ * (.05 + .02 * i) for i, (x, y) in enumerate(zip(d[2], g[2]))])
for n_, D_, f_ in (('dentang', 1.8, lambda t: susun(*dentang(t))), ('ditarik', 9., ditarik)): print(n_, 'gagang tali paling jauh x = %.3f (tiang %.3f)' % (max(abs((h.fk(*f_(t))['tali5'] @ (0, .350 - YT[4], 0, 1.))[0]) for t in np.linspace(0, D_, 90)), XP - .048))
klip(h, 'Diam', 4., lambda t, u: susun(*diam(t))); klip(h, 'Berdentang', 1.8, lambda t, u: susun(*dentang(t))); klip(h, 'Ditarik', 9., lambda t, u: ditarik(t), False); h.simpan('lonceng_sekolah')
