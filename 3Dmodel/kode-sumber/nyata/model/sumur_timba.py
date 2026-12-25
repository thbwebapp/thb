"""Sumur timba: cincin sumur bata berlumut berbibir semen, lantai semen bundar bersaluran air, dua tiang kayu gelondong dan palang terikat tali,
katrol besi beralur, tali yang benar-benar berjalan lewat katrol ke penggulung berengkol, timba kayu berbilah berisi air, gentong tanah liat dan gayung batok.
Klip: Diam, Menimba, Berayun."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Sumur Timba'); rg = np.random.default_rng(7)
YL, RL, YW, RO, RI, YA = .090, 1.150, .880, .620, .465, .215                                   # lantai, bibir, dinding luar/dalam, muka air
KA, RA, KB, RB = np.array([.110, 1.720, 0]), .110, np.array([.600, 1.215, 0]), .066             # katrol dan penggulung (jari-jari di sumbu tali)
YT0 = 1.330; XP, YP = .800, 2.080                                                              # simpul timba saat diam, tiang, palang
h.tulang('akar', None, (0, 0, 0)); h.tulang('katrol', 'akar', KA); h.tulang('penggulung', 'akar', KB); h.tulang('timba', 'akar', (0, YT0, 0)); h.tulang('badan_timba', 'timba', (0, YT0 - .150, 0)); h.tulang('air_timba', 'badan_timba', (0, YT0 - .190, 0)); h.tulang('riak', 'akar', (0, YA, 0))
# ---------------------------------------------------------------- jalur tali: simpul timba -> naik -> katrol -> penggulung
d_ = (KB - KA)[:2]; L_ = np.linalg.norm(d_); u_ = d_ / L_; p_ = np.array([-u_[1], u_[0]]); c_ = (RA - RB) / L_; n_ = c_ * u_ + np.sqrt(1 - c_ * c_) * p_; aT = np.arctan2(n_[1], n_[0]); LB1 = (np.pi - aT) * RA; LB2 = np.sqrt(L_ ** 2 - (RA - RB) ** 2); tT = np.array([n_[1], -n_[0]])
def jalur(s, yb, xb=0.):
    """Letak (x, y) dan sudut arah tali pada panjang s dari simpul timba di tinggi yb (xb = simpangan ayun)."""
    A0 = np.array([KA[0] - RA, KA[1]]); B0 = np.array([xb, yb]); l1 = np.linalg.norm(A0 - B0)
    if s < l1: e = (A0 - B0) / l1; return B0 + e * s, np.arctan2(e[1], e[0])
    s -= l1
    if s < LB1: a = np.pi - s / RA; return KA[:2] + RA * np.array([np.cos(a), np.sin(a)]), a - np.pi / 2
    s -= LB1
    if s < LB2: return KA[:2] + RA * n_ + tT * s, aT - np.pi / 2
    s -= LB2; a = aT - s / RB; r = RB - .022 * ss(s / .05); return KB[:2] + r * np.array([np.cos(a), np.sin(a)]), a - np.pi / 2
ST, NT = .076, 31; PB = [np.array([0, .040 + i * ST * .94, .97]) for i in range(NT)]; SK = 1 / .94; TL = ['tali%d' % (i + 1) for i in range(NT)]; [h.tulang(n, 'akar', p) for n, p in zip(TL, PB)]
# ---------------------------------------------------------------- lantai semen, saluran air, dinding bata, bibir semen, air
def semen(P, N, px, info):
    n = len(P); v, f, g = fbm(P / .26, 4, 2), fbm(P / .020, 3, 5), derau(P / .0050, 9); r = np.hypot(P[:, 0], P[:, 2]); w = np.tile(lin('#aaa598'), (n, 1)) * (1 + .15 * v + .09 * f + .08 * g)[:, None]; w = campur(w, lin('#6b6857'), .60 * ss((v - .02) / .3) * ss((.98 - info['ao']) * 4 + .20)); lm = ss((fbm(P / .10, 3, 12) - .05) / .22); w = campur(w, lin('#5f6d39'), .55 * lm * np.clip(ss((.74 - r) / .10) * (P[:, 1] < YL + .02) + ss((r - RL + .05) / .05) * .9 + (P[:, 1] > YW - .01) * .35, 0, 1))
    bs = ss((fbm(P / .30, 3, 21) + .55 * np.exp(-((r - .80) / .16) ** 2) - .34) / .14) * (P[:, 1] < YL + .02); w = w * (1 - .34 * bs)[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.92 + .05 * f - .52 * bs, .05, 1), logam=np.zeros(n))
retak = lambda P: -.0035 * ss((.012 - np.abs(derau(np.stack([P[:, 0] / .34, P[:, 2] / .34, 0 * P[:, 0] + 3.3], 1), 31) - .02)) / .010) * (P[:, 1] > YL - .02)
rs = lambda P: .0016 * fbm(P / .018, 3, 5) + .0007 * derau(P / .0050, 9) + retak(P)
h.tambah(bubut([(RO - .06, .0), (RL, 0), (RL, .030), (RL, .070), (RL - .006, .084), (RL - .022, YL), (RL - .070, YL), (RL - .078, YL - .006), (RL - .086, YL - .024), (RL - .124, YL - .024), (RL - .132, YL - .006), (RL - .140, YL), (.860, YL), (.740, YL), (RO - .06, YL)], 72, tajam=60), semen, kepadatan=.95, tinggi=rs)
NB = 18; LB_ = TAU * RO / NB; th_ = lambda P: np.arctan2(P[:, 0], P[:, 2])
def kusam(P, N, r):
    w = r['warna']; y = P[:, 1]; v, f = fbm(P / .11, 4, 6), fbm(P / .02, 3, 15); hj = ss((v + .55 * np.exp(-(y - YL) / .16) + .28 * ss((y - YW + .10) / .10) - .20) / .20) * np.clip(.65 + .6 * f, 0, 1); w = campur(w, lin('#4f5f2c'), .72 * hj); w = w * (1 - .30 * np.exp(-(y - YL) / .06))[:, None]; pt = ss((fbm(P / .17, 3, 33) - .30) / .10); w = campur(w, lin('#c4b8a2'), .55 * pt); r['warna'] = np.clip(w, 0, 1); return r
cb = cat_bata(lambda P: (th_(P) * RO, P[:, 1] - YL + .004), '#a34d34', '#b9ad98', LB_, .0665, .012, .34, .0075, tambah=kusam); h.tambah(bubut([(RO, YL - .010)] + [(RO, y) for y in np.linspace(YL, YW + .01, 5)], 72), cb[0], kepadatan=1.15, tinggi=cb[1])
def lembap(P, N, r): w = r['warna']; y = P[:, 1]; v = fbm(P / .09, 4, 9); w = w * (.30 + .55 * ss((y - .20) / .65))[:, None]; w = campur(w, lin('#2f3d1c'), .75 * ss((v + .7 * ss((.65 - y) / .4) - .22) / .25)); r['warna'] = np.clip(w, 0, 1); r['kasar'] = np.clip(r['kasar'] - .45 * ss((.55 - y) / .3), .1, 1); return r
ci = cat_bata(lambda P: (th_(P) * RI, P[:, 1] - YL + .004), '#8c4631', '#8f8672', TAU * RI / 14, .0665, .012, .34, .0075, tambah=lembap); jd = bubut([(RI, y) for y in np.linspace(YW + .01, .12, 6)], 60); jd = jd if (jd.N[:, [0, 2]] * jd.V[:, [0, 2]]).sum() < 0 else balik(jd); h.tambah(jd, ci[0], kepadatan=.75, tinggi=ci[1], bayang=True)
tr = lambda P: .0020 * fbm(P / .030, 3, 5) + .0009 * derau(P / .0060, 9); h.tambah(bubut([(RI - .012, YW - .012), (RI - .018, YW + .006), (RI - .012, YW + .030), (RI + .006, YW + .044), (RI + .040, YW + .050), (RO - .030, YW + .050), (RO + .008, YW + .042), (RO + .026, YW + .026), (RO + .030, YW + .004), (RO + .024, YW - .014), (RO + .004, YW - .020), (RO - .02, YW - .010), (RI + .02, YW - .008)], 72, tajam=60, tutup=True), semen, kepadatan=1.2, tinggi=tr)
def air(P, N, px, info): n = len(P); r = np.hypot(P[:, 0], P[:, 2]); v = fbm(P / .14, 3, 3); w = np.tile(lin('#1f4a52'), (n, 1)) * (.80 + .35 * v + .35 * ss((RI - r) / .4))[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .05), logam=np.zeros(n))
riak_ = lambda P: .0011 * fbm(P / .10, 2, 3) + .0005 * np.sin(np.hypot(P[:, 0], P[:, 2]) * 95); h.tambah(bubut([(RI + .004, YA), (.30, YA), (.15, YA), (0, YA)], 48), air, kepadatan=.8, tinggi=riak_)
h.kaca([bubut([(r - .011, YA + .0006), (r - .005, YA + .0040), (r, YA + .0052), (r + .005, YA + .0040), (r + .011, YA + .0006)], 40, tajam=80) for r in (.19, .27, .36)], 'riak', '#8fb6bc', .34, .05)
# ---------------------------------------------------------------- tiang gelondong, palang, sokong, ikatan tali
def gelondong(a, b, r0, r1, seed, warna=('#8a6440', '#4d331c'), kp=1., n=15, sisi=16):
    """Batang kayu bulat agak tak rata; ujungnya bercincin tahun."""
    a, b = np.asarray(a, float), np.asarray(b, float); g = np.random.default_rng(seed); t = np.linspace(0, 1, n); P = a + (b - a) * t[:, None]; w = satuan(b - a); s1 = satuan(np.cross(w, (.3, .2, 1.))); s2 = np.cross(w, s1); f = g.uniform(0, TAU, 4); o = .010 * np.sin(t * 5 + f[0]) * np.sin(np.pi * t); q = .008 * np.sin(t * 7 + f[1]) * np.sin(np.pi * t); P = P + s1 * o[:, None] + s2 * q[:, None]; sk = np.interp(t, [0, 1], [r0, r1]) * (1 + .035 * np.sin(t * 13 + f[2])); sk[0] *= .93; sk[-1] *= .93; e = .012 / np.linalg.norm(b - a); P[1] = a + (b - a) * e; P[-2] = b - (b - a) * e; sk[1] = r0; sk[-2] = r1
    an = np.arange(sisi) * TAU / sisi; K = np.stack([np.cos(an) * (1 + .03 * np.sin(3 * an + f[3])), np.sin(an) * (1 + .03 * np.sin(2 * an + f[0]))], 1); R = ke_sumbu(w); c = (a + b) / 2; wa, gl = lin(warna[0]), lin(warna[1])
    def cat(P, N, px, info):
        Q = (P - c) @ R; m = len(P); th = np.arctan2(Q[:, 1], Q[:, 0]); rr = np.hypot(Q[:, 0], Q[:, 1]); uj = np.abs(N @ w) > .75; s = np.stack([np.cos(th) * 7, np.sin(th) * 7, Q[:, 2] / .11], 1); v, k = fbm(s, 4, seed), derau(np.stack([np.cos(th) * 16, np.sin(th) * 16, Q[:, 2] / .20], 1), seed + 3); col = campur(np.tile(wa, (m, 1)), gl, np.clip(.38 + .75 * v, 0, .85)); col = campur(col, gl * .55, .80 * ss((k - .42) / .14)); mt = np.sin(np.floor(Q[:, 2] / .23) * 12.9 + seed) * 2.8; d = np.hypot((np.mod(th - mt + np.pi, TAU) - np.pi) * r0, (np.mod(Q[:, 2], .23) - .115) * .8) / .017; col = campur(col, gl * .6, .75 * ss((1.15 - d) / .4)); cn = .5 + .5 * np.sin(rr / .0045 * 2 + 1.5 * fbm(P / .02, 2, 4)); col = np.where(uj[:, None], campur(np.tile(lin('#b98d5c'), (m, 1)), lin('#7a5230'), np.clip(.6 * cn, 0, 1)), col); col = campur(col, lin('#6b7046'), .35 * ss((fbm(P / .14, 3, 8) - .15) / .2)); return dict(warna=np.clip(col, 0, 1), kasar=np.full(m, .82) + .06 * v, logam=np.zeros(m))
    def tg(P): Q = (P - c) @ R; th = np.arctan2(Q[:, 1], Q[:, 0]); return -.0030 * ss((derau(np.stack([np.cos(th) * 16, np.sin(th) * 16, Q[:, 2] / .20], 1), seed + 3) - .40) / .16) + .0012 * fbm(np.stack([np.cos(th) * 7, np.sin(th) * 7, Q[:, 2] / .11], 1), 4, seed)
    h.tambah(sapu(P, K, skala=sk, tajam=60), cat, kepadatan=kp, tinggi=tg); return P
def tali_(warna='#cdb486', pilin=.022):
    w = lin(warna)
    def f(P, N, px, info): n = len(P); return dict(warna=np.clip(np.tile(w, (n, 1)) * (1 + .22 * derau(P / .0026, 4) + .14 * fbm(P / .03, 3, 6))[:, None], 0, 1), kasar=np.full(n, .94), logam=np.zeros(n))
    return f
def ikat(a, b, r, p, seed=0, kw=.0085): h.tambah(lilitan(a, b, r, kw, p, 6, 14), tali_('#bfa578'), kepadatan=.8)
RT = .060
for sg in (-1, 1):
    x = sg * XP; gelondong((x, .050, 0), (x, YP + .010, 0), RT + .006, RT, 11 + sg, n=19, kp=1.1); h.tambah(bubut([(RT + .040, YL - .004), (RT + .038, YL + .014), (RT + .020, YL + .040), (RT + .002, YL + .050), (RT - .010, YL + .050)], 28, (x, 0, 0), tajam=70), semen, kepadatan=1.1, tinggi=tr)
    gelondong((x - sg * .045, 1.600, 0), (x - sg * .390, YP + .005, 0), .036, .033, 21 + sg, ('#95704a', '#543820'), n=9, sisi=13)
    v = satuan((-sg * .345, .485, 0)); c0 = np.array([x - sg * .062, 1.624, 0]); ikat((x, 1.575, 0), (x, 1.675, 0), RT + .002, 6); [ikat((x + q * .052, YP + .056, 0), (x + q * .098, YP + .056, 0), RT - .001, 3) for q in (-1, 1)]; ikat((x, YP - .078, 0), (x, YP - .020, 0), RT + .001, 4); c1 = np.array([x - sg * .372, YP + .056, 0]); ikat(c1 - (.030, 0, 0), c1 + (.030, 0, 0), RT + .001, 4)
gelondong((-XP - .19, YP + .056, 0), (XP + .19, YP + .056, 0), RT, RT - .005, 31, n=19, kp=1.1)
# ---------------------------------------------------------------- katrol besi: sabuk palang, kait, pipi, roda beralur
besi, besi2, karat = logam('#6d7278', .46, .10, kotor=.45), logam('#90969c', .32, .08, kotor=.3), logam('#7a5a44', .62, .10, kotor=.5)
xk, yk = KA[0], YP + .056; h.tambah([ring((xk + q * .014, yk, 0), (1, 0, 0), RT + .0085, .0065, 30, 8, (1., 1.7)) for q in (0,)] + [ring((xk, yk - RT - .034, 0), (1, 0, 0), .0215, .0062, 24, 8), ring((xk, yk - RT - .064, 0), (0, 0, 1), .0215, .0062, 24, 8)], besi, kepadatan=.8, bayang=False)
yb_ = yk - RT - .090; h.tambah([silin((xk, yb_ - .040, 0), (xk, yb_ + .010, 0), .0130, bevel=.003, sisi=18), balok((.052, .020, .068), .005, 2, c=(xk, yb_ - .046, 0))], besi, kepadatan=.8, bayang=False)
pp = poli_bulat([(-.024, .150 - .0), (-.030, .06), (-.034, -.012), (-.020, -.036), (.020, -.036), (.034, -.012), (.030, .06), (.024, .150)], .012, 3); tp = yb_ - .040 - KA[1]; pp[:, 1] = np.where(pp[:, 1] > .1, tp, pp[:, 1])
for z in (-1, 1): h.tambah(ubah(ekstrusi(pp, .0065, .0018), None, (xk, KA[1], z * .0285)), besi, kepadatan=.9, bayang=False); h.tambah(baut((xk, KA[1], z * .0325), (0, 0, z), .0120), besi2, kepadatan=.8, bayang=False)
RG = RA - .0100; h.tambah(bubut([(RG + .024, .0205), (RG + .026, .0165), (RG + .010, .0085), (RG + .001, .0040), (RG + .001, -.0040), (RG + .010, -.0085), (RG + .026, -.0165), (RG + .024, -.0205), (RG - .008, -.0190), (RG - .016, -.0100), (RG - .016, .0100), (RG - .008, .0190)], 56, KA, (0, 0, 1), tajam=46, tutup=True), karat, 'katrol', kepadatan=1., bayang=False)
for i in range(5): a = TAU * i / 5 + .3; e = np.array([np.cos(a), np.sin(a), 0]); h.tambah(sapu([KA + e * .014, KA + e * .050, KA + e * (RG - .011)], persegi(.0170, .0115, .004, 2), atas=(0, 0, 1), skala=[1.35, 1., 1.25]), karat, 'katrol', kepadatan=.8, bayang=False)
h.tambah(silin(KA - (0, 0, .023), KA + (0, 0, .023), .0215, bevel=.004, sisi=26), karat, 'katrol', kepadatan=.8, bayang=False)
# ---------------------------------------------------------------- penggulung berengkol di tiang kanan
kyg = kayu('#8f6234', '#4c2d15', 2, 1.4, .6)
h.tambah(silin(KB - (0, 0, .088), KB + (0, 0, .088), RB - .013, bevel=.002, sisi=30), kyg, 'penggulung', kepadatan=.9, bayang=False); h.tambah([silin(KB + (0, 0, z * .088), KB + (0, 0, z * .108), .102, bevel=.005, sisi=40) for z in (-1, 1)], kayu('#8f6234', '#4c2d15', 0, 1.6, .6), 'penggulung', kepadatan=1., bayang=False); h.tambah([ring(KB + (0, 0, z * .098), (0, 0, 1), .1005, .0036, 40, 6, (1, 2.2)) for z in (-1, 1)], besi, 'penggulung', kepadatan=.7, bayang=False)
h.tambah(lilitan(KB - (0, 0, .080), KB + (0, 0, .080), RB - .0125, .0108, 7, 7, 22), tali_(), 'penggulung', kepadatan=1.1, bayang=False)
h.tambah([silin(KB - (0, 0, .185), KB + (0, 0, .262), .0135, bevel=.003, sisi=18), silin(KB - (0, 0, .185), KB - (0, 0, .172), .0240, bevel=.004, sisi=22)], besi2, 'penggulung', kepadatan=.8, bayang=False)
ZE, LE = .248, .175; h.tambah([silin(KB + (0, 0, ZE - .013), KB + (0, 0, ZE + .013), .0250, bevel=.004, sisi=24), sapu([KB + (0, .0, ZE), KB + (0, -LE * .5, ZE + .004), KB + (0, -LE, ZE + .004)], persegi(.028, .013, .004, 2), atas=(0, 0, 1), skala=[1.15, .92, 1.]), silin(KB + (0, -LE, ZE - .006), KB + (0, -LE, ZE + .016), .0190, bevel=.003, sisi=22), silin(KB + (0, -LE, ZE), KB + (0, -LE, ZE + .140), .0068, bevel=.001, sisi=12)], besi, 'penggulung', kepadatan=.9, bayang=False)
h.tambah(ubah(bubut([(.0085, .018), (.0150, .020), (.0175, .030), (.0190, .060), (.0200, .085), (.0180, .108), (.0195, .122), (.0150, .132), (0, .134)], 24, tajam=60), rotx(np.pi / 2), KB + (0, -LE, ZE)), kayu('#a87844', '#5e3a1c', 2, .9, .45), 'penggulung', kepadatan=1.1, bayang=False)
for z in (-.142, .152):
    zs = np.sign(z) * .0715; h.tambah([baut((XP + .012, KB[1] + dy, zs * 1.075), (0, 0, np.sign(z)), .0095) for dy in (.012, -.185)], besi2, kepadatan=.8, bayang=False); h.tambah([sapu(haluskan_jalur([(XP + .034, KB[1] + .012, zs), (XP + .006, KB[1] + .012, zs * 1.02), (XP - .034, KB[1] + .011, zs * 1.10), (XP - .095, KB[1] + .004, z * .97), (KB[0] + .012, KB[1], z)], 6), persegi(.034, .0095, .003, 2), atas=(0, 0, 1)), silin(KB + (0, 0, z - .011), KB + (0, 0, z + .011), .0270, bevel=.004, sisi=26), sapu(haluskan_jalur([(XP + .030, KB[1] - .185, zs), (XP + .004, KB[1] - .184, zs * 1.02), (XP - .040, KB[1] - .150, zs * 1.12), (KB[0] + .066, KB[1] - .030, z), (KB[0] + .022, KB[1] - .013, z)], 5), persegi(.024, .0085, .003, 2), atas=(0, 0, 1))], besi, kepadatan=.8, bayang=False)
h.tambah([ring((XP, y, 0), (0, 1, 0), RT + .0055, .0050, 30, 8, (.9, 3.2)) for y in (KB[1] + .012, KB[1] - .185)], besi, kepadatan=.8, bayang=False); h.tambah([baut((XP + RT + .0085, y, 0), (1, 0, 0), .0095) for y in (KB[1] + .012, KB[1] - .185)], besi2, kepadatan=.8, bayang=False)
# ---------------------------------------------------------------- tali bertulang banyak
np_ = 196; y0 = PB[0][1]; Yt = np.linspace(y0, PB[-1][1], np_); RR = .0108
def cat_tali(P, N, px, info): a = np.arctan2(P[:, 0], P[:, 2] - .97); k = np.sin(3 * a + (P[:, 1] / .058) * TAU); n = len(P); g = derau(P / .0022, 4); w = np.tile(lin('#cdb486'), (n, 1)) * (1 + .20 * g + .10 * fbm(P / .05, 3, 6))[:, None]; return dict(warna=np.clip(w * (.60 + .46 * ss((k + 1) / 1.1))[:, None], 0, 1), kasar=np.full(n, .94), logam=np.zeros(n))
def bobot_tali(V): t = np.clip((V[:, 1] - y0) / (ST * .94), 0, NT - 1 - 1e-6); i = t.astype(int); f = t - i; W = np.zeros((len(V), len(h.r.nama))); ix = np.array([h.r.idx[n] for n in TL]); r = np.arange(len(V)); W[r, ix[i]] += 1 - f; W[r, ix[np.minimum(i + 1, NT - 1)]] += f; return W
h.b.tambah(sapu([(0, y, .97) for y in Yt], lingkaran(RR, 9)), cat_tali, tulang=bobot_tali, kepadatan=1.9, bayang=False, tinggi=lambda P: .0022 * ss((np.sin(3 * np.arctan2(P[:, 0], P[:, 2] - .97) + (P[:, 1] / .058) * TAU) + 1) / 1.2))
# ---------------------------------------------------------------- timba kayu berbilah, simpai besi, gagang, air
yT, yBt, r1, r0 = YT0 - .150, YT0 - .385, .1260, .1020; rl = lambda y: r0 + (r1 - r0) * (y - yBt) / (yT - yBt); NBt = 14
def bilah(P): a = np.arctan2(P[:, 0], P[:, 2]) / TAU * NBt; return np.abs(a - np.round(a - .5) - .5) * 2, np.floor(a)
def cat_timba(P, N, px, info):
    r = kayu('#9b7040', '#523318', 1, 1.1, .62)(P * (1, 1, 1), N, px, info); e, k = bilah(P); s = .5 + .5 * np.sin(k * 57.3 + 2.); w = r['warna'] * (.80 + .38 * s)[:, None]; w = w * (1 - .62 * ss((e - .93) / .05) * (np.abs(N[:, 1]) < .8))[:, None]; dl = np.hypot(P[:, 0], P[:, 2]) < rl(P[:, 1]) - .008; w = campur(w, w * .55, dl * 1.); w = campur(w, lin('#3a2716'), .55 * ss((yBt + .05 - P[:, 1]) / .05)); return dict(warna=np.clip(w, 0, 1), kasar=r['kasar'], logam=np.zeros(len(P)))
h.tambah(bubut([(0, yBt + .012), (r0 - .004, yBt + .012), (r0 - .004, yBt), (r0, yBt + .003), (rl(yBt + .08), yBt + .08), (rl(yBt + .16), yBt + .16), (r1, yT - .003), (r1 - .003, yT), (r1 - .013, yT), (r1 - .016, yT - .003), (rl(yBt + .12) - .016, yBt + .12), (r0 - .016, yBt + .024), (0, yBt + .024)], 56, tajam=42), cat_timba, 'badan_timba', kepadatan=1.8, bayang=False, tinggi=lambda P: -.0022 * ss((bilah(P)[0] - .90) / .08))
def simpai(y): return bubut([(rl(y - .011) + .0008, y - .011), (rl(y - .011) + .0038, y - .010), (rl(y + .011) + .0038, y + .010), (rl(y + .011) + .0008, y + .011)], 56, tajam=40)
h.tambah([simpai(y) for y in (yBt + .040, yT - .045)], besi, 'badan_timba', kepadatan=1.2, bayang=False); h.tambah([baut((np.sin(a) * (rl(y) + .0040), y, np.cos(a) * (rl(y) + .0040)), (np.sin(a), 0, np.cos(a)), .0048, segi=0, cincin=False) for y in (yBt + .040, yT - .045) for a in (.9, 1.05)], besi2, 'badan_timba', kepadatan=.8, bayang=False)
for sg in (-1, 1): h.tambah([sapu([(sg * (r1 + .0022), yT - .075, 0), (sg * (r1 + .0040), yT - .02, 0), (sg * (r1 + .0045), yT + .014, 0)], persegi(.026, .0045, .0015, 1), atas=(1, 0, 0)), silin((sg * (r1 - .004), yT + .000, 0), (sg * (r1 + .014), yT + .000, 0), .0065, bevel=.0015, sisi=14)], besi, 'badan_timba', kepadatan=1., bayang=False)
GG = haluskan_jalur([(r1 + .010, yT, 0), (r1 + .008, yT + .045, 0), (r1 * .72, yT + .108, 0), (.030, yT + .138, 0), (0, yT + .141, 0), (-.030, yT + .138, 0), (-r1 * .72, yT + .108, 0), (-r1 - .008, yT + .045, 0), (-r1 - .010, yT, 0)], 5); h.tambah(sapu(GG, lingkaran(.0052, 9)), besi, 'timba', kepadatan=.9, bayang=False)
h.tambah([lilitan((0, YT0 - .004, 0), (0, YT0 + .058, 0), .0115, .0062, 5, 6, 14), ring((0, YT0 + .006, 0), (1, 0, 0), .0195, .0095, 22, 8)], tali_(), 'timba', kepadatan=1.1, bayang=False)
ya = YT0 - .190; h.tambah(bubut([(rl(ya) - .0150, ya), (.05, ya), (0, ya)], 40), lambda P, N, px, info: dict(warna=np.tile(lin('#5f9fae'), (len(P), 1)) * (1 + .22 * fbm(P / .05, 3, 3))[:, None], kasar=np.full(len(P), .05), logam=np.zeros(len(P))), 'air_timba', kepadatan=1.2, bayang=False, tinggi=lambda P: .0012 * fbm(P / .035, 2, 3))
# ---------------------------------------------------------------- gentong tanah liat dan gayung batok kelapa
G = np.array([-.690, YL - .002, .640])
def liat(P, N, px, info): Q = P - G; n = len(P); v, f = fbm(P / .08, 4, 3), fbm(P / .012, 3, 8); w = np.tile(lin('#a9583a'), (n, 1)) * (1 + .16 * v + .08 * f)[:, None]; w = campur(w, lin('#6f3a28'), .5 * ss((v - .05) / .3)); a = np.arctan2(Q[:, 0], Q[:, 2]); y = Q[:, 1]; zz = np.abs(y - .232 - .008 * (np.abs((a / TAU * 24) % 1 - .5) * 4 - 1)); w = campur(w, lin('#5a2c1e'), .75 * topeng(zz - .0022, px, 1.4)); w = campur(w, lin('#5a2c1e'), .6 * topeng(np.minimum(np.abs(y - .253), np.abs(y - .211)) - .0016, px, 1.4)); w = campur(w, lin('#d0c2ae'), .35 * ss((.05 - y) / .05) * ss(f + .5)); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.80 + .08 * f, 0, 1), logam=np.zeros(n))
h.tambah(bubut([(0, .004), (.082, .004), (.092, .000), (.098, .006), (.125, .050), (.150, .105), (.160, .160), (.155, .210), (.135, .255), (.110, .282), (.102, .296), (.108, .310), (.120, .318), (.122, .325), (.114, .329), (.098, .322), (.090, .306), (.094, .285), (.112, .262), (0, .240)], 48, G, tajam=60), liat, kepadatan=1.4, tinggi=lambda P: .0010 * np.sin((P[:, 1]) / .0075) * .5 + .0008 * fbm(P / .014, 3, 4))
h.tambah(bubut([(.0, .286), (.05, .286), (.0955, .286)], 32, G, tajam=60), air, kepadatan=1., tinggi=lambda P: .0008 * fbm(P / .04, 2, 3))
kg = G + (.022, .338, .012); Rg = rotz(-.30) @ rotx(.10); bt = ubah(bubut([(0, -.046), (.022, -.0425), (.040, -.030), (.050, -.010), (.0515, .004), (.0485, .004), (.0465, -.009), (.037, -.027), (.020, -.0385), (0, -.0415)], 30, tajam=70), Rg, kg); h.tambah(bt, polos('#4a2c18', .42, 0, .22, .008), kepadatan=1.2); a0 = kg + Rg @ np.array([.046, -.012, 0]); a1 = kg + Rg @ np.array([.250, .030, 0]); h.tambah([silin(a0 - Rg @ np.array([.012, .002, 0]), a1, .0078, .0092, bevel=.002, sisi=14)], bambu('#c9a65c', .09, 0, .02), kepadatan=1.)
h.rakit(1792, 1280)
# ---------------------------------------------------------------- gerak
YMIN = .455
def pose(yb, ay=0., ayz=0., tx=0., miring=0., riak=0., air_=0.):
    """yb = tinggi simpul timba; ay/ayz = ayunan (rad) dilihat dari depan/samping; tx = simpangan tambahan; riak 0..1 = lingkar air membesar."""
    l = KA[1] - yb; xb = np.sin(ay) * l; y = KA[1] - np.cos(ay) * l; zb = np.sin(ayz) * l; s = YT0 - yb; R, T = {}, {}
    for i, n in enumerate(TL):
        q, a = jalur(i * ST, y, xb); w = max(0., 1 - i * ST / max(l, 1e-6)); T[n] = np.array([q[0], q[1], zb * w]) - PB[i]; R[n] = rotz(a - np.pi / 2) @ rotx(-ayz * (1. if w > 0 else 0.))
    R['katrol'] = rotz(s / RA); R['penggulung'] = rotz(s / RB); T['timba'] = (xb, y - YT0, zb); R['timba'] = rotz(ay) @ rotx(-ayz); R['badan_timba'] = rotx(miring); R['air_timba'] = rotz(-ay * .9 + air_) @ rotx(ayz * .9 - miring)
    k = max(riak, 0); R['riak'] = np.diag([max(k, .001), 1 if k > 0 else .001, max(k, .001)]); T['riak'] = (0, 0 if k > 0 else -.02, 0); return R, T
sn_ = lambda t, D, f=0.: np.sin(TAU * t / D + f)
klip(h, 'Diam', 4., lambda t, u: pose(YT0, .022 * sn_(t, 4.), .016 * sn_(t, 4., 1.1), air_=.02 * sn_(t, 2., .6)))
klip(h, 'Berayun', 3.6, lambda t, u: pose(YT0, .150 * sn_(t, 1.8), .055 * sn_(t, 3.6, .8), miring=.05 * sn_(t, 1.8, -.5), air_=.10 * sn_(t, 1.8, -.8)))
YK = PchipInterpolator([0, .5, 1.1, 4.0, 4.7, 5.0, 5.8, 6.4, 9.6, 10.4, 11., 12.], [YT0, YT0, YT0 - .05, YMIN + .06, YMIN, YMIN, YMIN + .012, YMIN + .06, YT0 - .06, YT0, YT0, YT0])
def menimba(t, u):
    y = float(YK(t)); e = float(ss(t / .6) * ss((12. - t) / 1.0)); g = float(ss((y - .62) / .25)); d = float(ss((t - 3.8) / .5) * ss((6.6 - t) / .8)); am = .022 * (1 - e) + (.030 * g + .010) * e; r = 0. if t < 3.75 or t > 7.4 else float(.30 + .85 * ((t - 3.75) % 1.217) / 1.217); r = r if (t < 7.3) else 0.
    return pose(y, am * sn_(t, 2. * 2, 0) + .012 * e * g * sn_(t, 1.5), .016 * sn_(t, 4., 1.1) * (.5 + .5 * g), miring=.16 * d * sn_(t, 2.6, .9) * (1 - .0), riak=r, air_=.02 * sn_(t, 2., .6) + .04 * e * g * sn_(t, 1.0))
klip(h, 'Menimba', 12., menimba, False); h.simpan('sumur_timba')
