"""Timbangan duduk pegas: badan besi berenamel, piringan angka 0-5 kg (1 garis kecil = 100 gram), jarum merah, kaca cembung berbingkai krom,
pinggan baja, dan tutup belakang bening yang memperlihatkan cara kerjanya: beban menekan rangka geser, dua pegas memanjang, batang bergigi turun
dan memutar roda gigi jarum. Buah timbangannya semangka 3 kg dan pepaya 1 kg.
Klip: Diam, Menimbang Semangka, Menimbang Pepaya, Menimbang Semua."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *; import panggang
_uv = panggang.uv_buka; panggang.uv_buka = lambda V, F, N=None, **k: (lambda r: (r[0], r[1], r[2] / 4))(_uv(V * 4, F, N, **k))   # benda kecil: buka UV pada skala 4x
h = Mesin('Timbangan'); YD, RD, ZF = .176, .0985, .0700                                   # pusat dan jari-jari piringan angka, muka depan
RP, KG = .0070, np.radians(60)                                                            # jari-jari roda gigi jarum; 1 kg = 60 derajat
YP = .3920; TURUN = RP * KG                                                               # dasar pinggan; turun per kg (m)
SMK = np.array([.268, .0885, .055]); PPY = np.array([-.232, .0520, .050]); SMK1 = np.array([-.046, YP + .0915, .004]); PPY1 = np.array([.0905, YP + .0640, .006])
h.tulang('akar', None, (0, 0, 0)); h.tulang('jarum', 'akar', (0, YD, ZF + .010)); h.tulang('pinggan', 'akar', (0, .340, -.018)); h.tulang('semangka', 'akar', SMK); h.tulang('pepaya', 'akar', PPY)
# ---------------------------------------------------------------- bahan
en = polos('#b3261e', .22, 0, .03, .06, kotor=.30); kr, bs, kn = logam('#e3e7ea', .10, .03), logam('#9aa0a6', .30, .08), logam('#d2a748', .26, .06); ht = karet('#1b1b1d', .8); bj = logam('#cfd3d6', .22, .07)
# ---------------------------------------------------------------- badan: kulit besi berongga, belakang terbuka
BL = [(-.128, .030), (.128, .030), (.110, .322), (-.110, .322)]; BD = [(-.1175, .044), (.1175, .044), (.1015, .3115), (-.1015, .3115)]
M = Medan().tambah(prisma(poli_bulat(BL, .034, 6), -.0720, ZF, .013, 'z')); M.kurang(prisma(poli_bulat(BD, .026, 6), -.120, .0540, .003, 'z'), .001)
M.kurang(silinder((0, YD, ZF - .0035), (0, YD, ZF + .03), RD + .0015, .0006), .0008); M.kurang(silinder((0, .290, -.018), (0, .35, -.018), .0165, .001), .001)
j = h.sdf(M, .0045, 5200, en, 'akar', kepadatan=.9, h_normal=.0018)
h.tambah(ubah(ekstrusi(poli_bulat([(-.142, -.086), (.142, -.086), (.142, .086), (-.142, .086)], .024, 5), .016, .005, n=2), rotx(-np.pi / 2), (0, .0265, 0)), polos('#23262a', .45, .1, .05, kotor=.3), 'akar', kepadatan=.7)
h.tambah([bubut([(0, 0), (.0155, 0), (.0175, .003), (.0165, .015), (.012, .020), (0, .020)], 24, (sx * .112, 0, sz * .058), tajam=45) for sx in (-1, 1) for sz in (-1, 1)], ht, 'akar', kepadatan=.6)
# ---------------------------------------------------------------- piringan angka (tekstur sendiri supaya tajam)
S = 1024
def gambar():
    K = 2; s = S * K; im = Image.new('RGB', (s, s), (250, 246, 232)); d = ImageDraw.Draw(im); FB, FN = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; ht_, mr = (26, 26, 30), (190, 30, 26); c = s / 2; u = s / 2 / RD
    P = lambda r, a: (c + np.sin(a) * r * u, c - np.cos(a) * r * u); R0 = .0925; d.ellipse([c - .0955 * u, c - .0955 * u, c + .0955 * u, c + .0955 * u], outline=(150, 142, 120), width=int(.0006 * u))
    a = [np.degrees(x) - 90 for x in (0, 5 * KG)]; d.arc([c - R0 * u, c - R0 * u, c + R0 * u, c + R0 * u], a[0], a[1], fill=ht_, width=int(.0009 * u))
    for i in range(51):
        an = i * KG / 10; w, r0 = (.0020, .0790) if i % 10 == 0 else (.0014, .0825) if i % 5 == 0 else (.0008, .0862); q = np.array([np.cos(an), np.sin(an)]) * w / 2 * u; p0, p1 = np.array(P(r0, an)), np.array(P(R0, an)); d.polygon([tuple(p0 - q), tuple(p0 + q), tuple(p1 + q), tuple(p1 - q)], fill=ht_)
    def tulis(t, x, y, tg, f, w): g = ImageFont.truetype(f, int(tg * u * 1.37)); b = d.textbbox((0, 0), t, font=g); d.text((x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), t, font=g, fill=w)
    for i in range(6): tulis(str(i), *P(.0655, i * KG), .0145, FB, mr if i == 0 else ht_)
    tulis('kg', c, c + .0415 * u, .0095, FB, ht_); tulis('TIMBANGAN', c, c - .0385 * u, .0062, FB, (30, 70, 140)); tulis('maks. 5 kg', c, c - .0280 * u, .0046, FN, ht_); tulis('1 garis kecil = 100 gram', c, c + .0530 * u, .0037, FN, ht_)
    return im.resize((S, S), Image.LANCZOS)
bp = Bahan('piringan_angka', '#ffffff', .50, 0., t_warna=jpeg(np.asarray(gambar()), 88, 0)); a = np.arange(64) * TAU / 64; Q = np.vstack([[[0, 0, 0]], np.stack([np.cos(a), np.sin(a), 0 * a], 1) * RD]); F = np.array([(0, i + 1, (i + 1) % 64 + 1) for i in range(64)]); jd = Jala(Q + (0, YD, ZF - .0028), F, np.tile((0, 0, 1.), (65, 1)), bp, np.stack([Q[:, 0] / RD * .5 + .5, .5 - Q[:, 1] / RD * .5], 1)); jd.tulang = 'akar'; h.b.bening.append(jd)
h.tambah(bubut([(.0960, -.0030), (.0960, .0040), (.0985, .0090), (.1030, .0115), (.1085, .0100), (.1120, .0050), (.1125, -.0004)], 72, (0, YD, ZF), (0, 0, 1), tajam=45), kr, 'akar', kepadatan=.8)
h.kaca(bubut([(.0990, .0070), (.0900, .0108), (.0700, .0150), (.0450, .0180), (.0200, .0194), (0, .0198)], 56, (0, YD, ZF), (0, 0, 1), tajam=70), 'akar', '#eef6f8', .10, .02)
# ---------------------------------------------------------------- jarum, poros, roda gigi, rangka penahan
zj = ZF + .0068; jr = ekstrusi(np.array([(-.0034, -.0270), (.0034, -.0270), (.0026, -.004), (.0021, .040), (.0007, .0840), (-.0007, .0840), (-.0021, .040), (-.0026, -.004)]), .0016, .0004, n=1)
h.tambah([ubah(jr, None, (0, YD, zj)), silin((0, YD - .0260, zj - .0009), (0, YD - .0260, zj + .0009), .0070, bevel=.0004, sisi=24)], polos('#c4161a', .25), 'jarum', kepadatan=2., bayang=False)
h.tambah([bubut([(.0068, -.0015), (.0072, .0004), (.0066, .0024), (.0040, .0036), (0, .0040)], 28, (0, YD, zj), (0, 0, 1), tajam=50)], polos('#1c1d20', .3), 'jarum', kepadatan=1.4, bayang=False); h.tambah([silin((0, YD, -.0100), (0, YD, zj), .0021, bevel=.0003, sisi=14)], bs, 'jarum', kepadatan=1., bayang=False)
NT = 12; ag = np.arange(NT * 4) * TAU / (NT * 4); kg_ = np.arange(NT * 4) % 4; rg_ = np.where((kg_ == 1) | (kg_ == 2), RP + .00105, RP - .00115); G2 = np.stack([np.cos(ag + TAU / (NT * 8)) * rg_, np.sin(ag + TAU / (NT * 8)) * rg_], 1); ZG = .0100
h.tambah([ubah(ekstrusi(G2, .0090, .0004, n=1), None, (0, YD, ZG)), silin((0, YD, ZG - .0085), (0, YD, ZG - .0045), .0050, bevel=.0006, sisi=20)], kn, 'jarum', kepadatan=1.8, bayang=False)
h.tambah([ubah(ekstrusi(poli_bulat([(-.036, -.0085), (.036, -.0085), (.036, .0085), (-.036, .0085)], .0080, 4), .0024, .0005, n=1), None, (0, YD, -.0052))] + [silin((s * .029, YD, .0545), (s * .029, YD, -.0040), .0040, bevel=.0005, sisi=14) for s in (-1, 1)], bs, 'akar', kepadatan=.8); h.tambah([baut((s * .029, YD, -.0064), (0, 0, -1), .0034, segi=6, cincin=False) for s in (-1, 1)] + [baut((0, YD, -.0100), (0, 0, -1), .0028, segi=0, cincin=False)], kn, 'akar', kepadatan=.9)
# ---------------------------------------------------------------- rangka geser: batang, dua palang, batang bergigi, dudukan pinggan
XB, ZS = .047, -.018; Y1, Y0 = .2790, .1060; pt = TAU * RP / NT; n = 38; yg = YD - 11 * pt; T = []
for i in range(n): y = yg + i * pt - pt * .25; T += [(RP + .00115, y - pt * .02), (RP - .00095, y + pt * .16), (RP - .00095, y + pt * .34), (RP + .00115, y + pt * .52)]
T = np.array(T); RK_ = np.vstack([T, [(RP + .0085, T[-1, 1]), (RP + .0085, T[0, 1])]]); h.tambah(ubah(ekstrusi(RK_, .0060, .0003, n=1), None, (0, 0, ZG)), kn, 'pinggan', kepadatan=1.4, bayang=False)
yt0, yt1 = float(T[0, 1]), float(T[-1, 1]); h.tambah([sapu([(RP + .0060, y, ZG + .001), (RP + .0060, y, ZS)], persegi(.0060, .0050, .001, 1), atas=(0, 1, 0)) for y in (yt0 + .004, yt1 - .004)] + [balok((2 * XB, .0060, .0050), .001, 1, c=(0, y, ZS)) for y in (yt0 + .004, yt1 - .004)], bj, 'pinggan', kepadatan=.8, bayang=False)
h.tambah([silin((s * XB, Y0 - .004, ZS), (s * XB, Y1 + .004, ZS), .0036, bevel=.0006, sisi=16) for s in (-1, 1)] + [silin((0, Y1 - .002, ZS), (0, .3760, ZS), .0105, bevel=.001, sisi=26)], kr, 'pinggan', kepadatan=.8, bayang=False)
h.tambah([ubah(ekstrusi(poli_bulat([(-w, -.0060), (w, -.0060), (w, .0060), (-w, .0060)], .0050, 4), .0130, .0012, n=1), rotx(np.pi / 2), (0, y, ZS)) for y, w in ((Y1, .0570), (Y0, .0830))] + [silin((s * XB, Y0 - .011, ZS), (s * XB, Y0 - .003, ZS), .0062, bevel=.001, sisi=6, n=1) for s in (-1, 1)], bj, 'pinggan', kepadatan=.8, bayang=False)
h.tambah([bubut([(.0170, .3180), (.0300, .3180), (.0300, .3235), (.0270, .3290), (.0190, .3335), (.0125, .3345), (.0125, .3300)], 40, (0, 0, ZS), tajam=45)], ht, 'akar', kepadatan=.8)
# ---- pegas ulir: ujung atas tetap, ujung bawah ikut rangka geser (bobot kulit linear sepanjang pegas)
YA, YB_, XS = .2960, Y0 + .0085, .0700; m = 15 * 10; t = np.linspace(0, 1, m + 1); idx = h.r.idx
def bobot_pegas(V): W = np.zeros((len(V), len(h.r.nama))); u = np.clip((YA - .008 - V[:, 1]) / (YA - .008 - YB_ - .004), 0, 1); W[:, idx['akar']] = 1 - u; W[:, idx['pinggan']] = u; return W
for s in (-1, 1):
    P = np.stack([s * XS + np.cos(TAU * 15 * t) * .0098, YA - .009 - (YA - .009 - YB_ - .005) * t, ZS + np.sin(TAU * 15 * t) * .0098], 1); P = np.vstack([[(s * XS, YA + .001, ZS), (s * XS + .003, YA - .004, ZS), (s * XS + .0085, YA - .0075, ZS)], P, [(s * XS + .0085, YB_ + .0035, ZS), (s * XS + .003, YB_, ZS), (s * XS, YB_ - .005, ZS)]])
    h.b.tambah(sapu(P, lingkaran(.0016, 6)), logam('#dfe3e6', .16, .04), tulang=bobot_pegas, kepadatan=.9, bayang=False)
h.tambah([silin((s * XS, .3125, ZS), (s * XS, YA - .001, ZS), .0050, bevel=.0008, sisi=16) for s in (-1, 1)], bs, 'akar', kepadatan=.7)
# ---------------------------------------------------------------- tutup belakang bening dan sekrupnya
h.kaca(ubah(ekstrusi(poli_bulat([(-.1225, .0365), (.1225, .0365), (.1055, .3155), (-.1055, .3155)], .029, 6), .0030, .0008, n=1), None, (0, 0, -.0738)), 'akar', '#d6ecf4', .16, .03)
h.tambah([baut((x, y, -.0750), (0, 0, -1), .0040, segi=0, cincin=True) for x, y in ((-.1130, .060), (.1130, .060), (-.0980, .300), (.0980, .300), (-.1065, .180), (.1065, .180))], kr, 'akar', kepadatan=.9)
# ---------------------------------------------------------------- dudukan silang dan pinggan baja
c0 = np.array([0, .3862, ZS]); h.tambah([silin((0, .3700, ZS), (0, .3896, ZS), .0200, bevel=.002, sisi=30)], polos('#23262a', .4, .1), 'pinggan', kepadatan=.8, bayang=False)
for a in (np.pi / 4, 3 * np.pi / 4): e = np.array([np.cos(a), 0, np.sin(a)]); h.tambah(sapu(np.array([c0 + e * x + (0, y, 0) for x, y in ((-.1080, .0062), (-.0950, .0034), (-.0800, .0020), (.0800, .0020), (.0950, .0034), (.1080, .0062))]), persegi(.0170, .0045, .0015, 1), atas=(0, 1, 0)), polos('#23262a', .4, .1), 'pinggan', kepadatan=.8, bayang=False)
pp = haluskan_jalur([(.0, .0), (.060, .0), (.0920, .0012), (.1150, .0070), (.1370, .0170), (.1500, .0245), (.1555, .0265)], 4); at = np.vstack([pp, [(.1590, .0268), (.1605, .0250), (.1592, .0230), (.1565, .0232)]]); bw = pp[::-1] + (0, -.0016); bw = bw[bw[:, 0] < .1545]
cg_ = lambda P, N, px, info: (lambda r, v: dict(warna=np.tile(lin('#d5d9dc'), (len(P), 1)) * (1 + .05 * v + .04 * derau(np.stack([r / .0012, 0 * r, 0 * r], 1), 3))[:, None], kasar=np.clip(.19 + .05 * v + .05 * derau(np.stack([r / .0009, 0 * r, 0 * r], 1), 5), .08, 1), logam=np.ones(len(P))))(np.hypot(P[:, 0], P[:, 2] - ZS), fbm(P / .03, 3, 4))
h.tambah(bubut(np.vstack([at, bw, ]), 72, (0, YP, ZS), tajam=50), cg_, 'pinggan', kepadatan=.9, bayang=False)
# ---------------------------------------------------------------- semangka
RS = .0900; US = satuan((.30, .62, .50)); BS = bingkai(US, (0, 0, 1))
def cat_semangka(P, N, px, info):
    Q = (P - SMK) @ BS; f = np.arctan2(Q[:, 2], Q[:, 0]); y = Q[:, 1] / RS; n = len(P); v = fbm(np.stack([Q[:, 0], Q[:, 1] * .55, Q[:, 2]], 1) / .020, 4, 3); v2 = fbm(P / .006, 3, 8); g = np.cos(9 * f + 1.35 * v + .5 * np.sin(5 * y)); lb = .10 + .22 * v; a = ss((g - lb) / .16); w = campur(np.tile(lin('#7fae4c'), (n, 1)) * (1 + .22 * v2)[:, None], np.tile(lin('#173d1f'), (n, 1)) * (1 + .20 * v2)[:, None], a); w = campur(w, lin('#a9c777'), .35 * ss((-.55 - g + .2 * v2) / .3)); w = campur(w, lin('#dcc873'), .75 * ss((-.80 - (Q @ np.array([0, 0, 1.])) / RS * .9 - .5 * np.abs(y)) / .12)); w = campur(w, lin('#6d7a35'), ss((np.abs(y) - .955) / .03) * .8); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.30 + .08 * v2, .1, 1), logam=np.zeros(n))
b = np.linspace(-np.pi / 2, np.pi / 2, 25); ps = [(max(np.cos(x) * RS * (1 - .10 * np.exp(-((abs(x) - 1.5708) / .16) ** 2)), 0) if abs(x) < 1.57 else 0., np.sin(x) * RS * .985 * (1 - .045 * np.exp(-((abs(x) - 1.5708) / .16) ** 2))) for x in b]
h.tambah(ubah(bubut(ps, 44, tajam=80), BS, SMK), cat_semangka, 'semangka', kepadatan=1.25, bayang=False); tk_ = [SMK + BS @ np.array(p) for p in ((0, RS * .925, 0), (.001, RS * 1.00, .001), (.005, RS * 1.10, .002), (.014, RS * 1.17, .003), (.024, RS * 1.19, .001))]
h.tambah(sapu(haluskan_jalur(tk_, 4), lingkaran(1., 9), skala=np.interp(np.linspace(0, 1, 17), [0, .12, .8, 1], [.0085, .0045, .0034, .0040])), polos('#6b7436', .8, 0, .2, .004), 'semangka', kepadatan=1.2, bayang=False)
# ---------------------------------------------------------------- pepaya (memanjang ke arah z)
RY = np.array([[1., 0, 0], [0, 0, 1.], [0, -1., 0]]) @ np.eye(3); LP = .108
def cat_pepaya(P, N, px, info): Q = (P - PPY) @ RY; y = Q[:, 1] / LP; n = len(P); v, g = fbm(P / .035, 4, 5), fbm(P / .004, 3, 9); t = np.clip(.52 + .42 * y + .42 * v + .16 * Q[:, 0] / .05, 0, 1); w = campur(np.tile(lin('#e9922a'), (n, 1)), lin('#dcb033'), ss(t / .5)); w = campur(w, lin('#5f8a2e'), ss((t - .50) / .42) * .92); b_ = ss((fbm(P / .0032, 2, 4) - .42) / .06); w = campur(w * (1 + .07 * g)[:, None], lin('#6e5220'), b_ * .45); w = campur(w, lin('#3b3018'), ss((-.955 - y) / .02)); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.34 + .07 * g + .2 * b_, .1, 1), logam=np.zeros(n))
pr = haluskan_jalur([(0, -1.0), (.10, -.990), (.30, -.930), (.60, -.760), (.88, -.450), (.99, -.120), (.95, .200), (.80, .500), (.58, .760), (.34, .930), (.16, .985), (0, .975)], 3); pr[0, 0] = pr[-1, 0] = 0; pr = np.maximum(pr, [0, -9]) * (.0490, LP)
j = bubut(pr, 40, tajam=80); j.V = j.V * (1 + .020 * np.cos(5 * np.arctan2(j.V[:, 2], j.V[:, 0])) * ss(1 - np.abs(j.V[:, 1]) / LP))[:, None] ** np.array([1, 0, 1]); j = Jala(j.V, j.F, normal_jala(j.V, j.F), None); j = j if ((j.N * j.V).sum(1)).mean() > 0 else balik(j); h.tambah(ubah(j, RY, PPY), cat_pepaya, 'pepaya', kepadatan=1.2, bayang=False)
h.tambah(ubah(bubut([(.0070, .955 * LP), (.0056, 1.00 * LP), (.0060, 1.05 * LP), (.0046, 1.065 * LP), (0, 1.060 * LP)], 14, tajam=50), RY, PPY), polos('#7d8a45', .85, 0, .2, .003), 'pepaya', kepadatan=1.2, bayang=False)
h.rakit(1536, 1024, q=84); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak: jarum = sistem pegas teredam terhadap beban
def simulasi(D, beban, w0=6.2, z=.17, n=3000):
    t = np.linspace(0, D, n); dt = t[1] - t[0]; x = v = 0.; X = []
    for q in t: X.append(x); v += (w0 * w0 * (beban(q) - x) - 2 * z * w0 * v) * dt; x += v * dt
    X = np.array(X); s = ss((t - D + .8) / .8); return PchipInterpolator(t, X * (1 - s))
mul = lambda t, a, b: (lambda x: float(x * x * x * (x * (6 * x - 15) + 10)))(np.clip((t - a) / (b - a), 0, 1))
def jalur(p0, p1, t, ta, td, tl, tb, naik):
    """Buah diangkat (mulai ta), mendarat di pinggan (td), diangkat lagi (tl), kembali ke meja (tb). Hasil letak dan bagian yang ikut pinggan."""
    a = mul(t, ta, td) * (1 - mul(t, tl, tb)); u = (t - ta) / (td - ta) if t < tl else (tb - t) / (tb - tl); u = float(np.clip(u, 0, 1)); atas = max(p0[1], p1[1]) + naik; xz = ss((u - .22) / .56); y = PchipInterpolator([0, .34, .66, 1], [p0[1], atas, atas, p1[1]])(ss(u)); q = p0 + (p1 - p0) * xz; q[1] = y; return q, (float(ss((t - td + .02) / .02) * ss((tl + .30 - t) / .30)))
def klip_timbang(nama, D, isi):
    """isi = [(tulang, letak awal, letak di pinggan, kg, ta, td, tl, tb, putar)]"""
    bb = lambda t: sum(k * float(ss((t - td) / .16) * ss((tl + .22 - t) / .22)) for _, _, _, k, _, td, tl, _, _ in isi); X = simulasi(D, bb)
    def f(t, u):
        x = float(X(t)); R, T = pose(x)
        for tl_, p0, p1, k, ta, td, tl, tb, pt_ in isi: q, on = jalur(p0, p1, t, ta, td, tl, tb, .100); T[tl_] = q - p0 + np.array([0, -max(x, 0) * TURUN * on, 0]); R[tl_] = euler(np.array(pt_) * mul(t, ta, td) * (1 - mul(t, tl, tb)))
        return R, T
    klip(h, nama, D, f)
def pose(x): x = min(max(x, -.12), 5.1); return {'jarum': rotz(-x * KG)}, {'pinggan': np.array([0, -max(x, -.12) * TURUN, 0])}
klip(h, 'Diam', 4., lambda t, u: pose(.012 * np.sin(TAU * 2 * u) + .006 * np.sin(TAU * 5 * u)))
A = ('semangka', SMK, SMK1, 3.); B = ('pepaya', PPY, PPY1, 1.); A1 = ('semangka', SMK, np.array([0, YP + .0885, ZS]), 3.); B1 = ('pepaya', PPY, np.array([0, YP + .0500, ZS]), 1.)
klip_timbang('Menimbang Semangka', 11., [(*A1, .4, 1.9, 7.0, 8.5, (0, -.5, 0))]); klip_timbang('Menimbang Pepaya', 10., [(*B1, .4, 1.8, 6.0, 7.4, (0, .15, 0))]); klip_timbang('Menimbang Semua', 16., [(*A, .4, 1.9, 12.2, 13.7, (0, -.5, 0)), (*B, 5.4, 6.8, 10.0, 11.4, (0, .15, 0))])
h.simpan('timbangan', 'Timbangan')
