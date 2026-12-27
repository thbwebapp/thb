"""Kapal selam peneliti laut (rancangan sendiri, tanpa merek): badan baja hijau laut berperut krem, kubah kaca di haluan dengan kursi kemudi dan meja kendali,
jendela bundar berbaut, menara berpalka dan periskop yang naik berputar, sirip kemudi berengsel, baling-baling perunggu dalam cincin, dua pendorong samping, lampu sorot, dan kaki peluncur.
Klip: Diam, Berlayar, Menyelam, Periskop."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Kapal Selam'); YC = 1.12; Z1, Z0 = 1.95, -2.62
O_ = lambda x, y, z: np.array([x, YC + y, z], float)
profil = PchipInterpolator([Z0, -2.45, -2.15, -1.75, -1.25, -.65, .0, .9, 1.35, 1.70, Z1], [.135, .205, .345, .515, .680, .780, .800, .800, .785, .735, .665]); rh = lambda z: profil(np.clip(z, Z0, Z1))
# ---------------------------------------------------------------- rangka
YT = 1.52; ZP, ZK, RK = .20, -.20, .175                                   # puncak menara, periskop, palka
h.tulang('akar', None, (0, 0, 0)); h.tulang('kapal', 'akar', O_(0, 0, 0)); h.tulang('baling', 'kapal', O_(0, 0, -2.745)); h.tulang('periskop', 'kapal', O_(0, YT, ZP)); h.tulang('kepala_periskop', 'periskop', O_(0, YT + .30, ZP)); h.tulang('palka', 'kapal', O_(0, YT + .085, ZK - RK - .045)); h.tulang('roda_palka', 'palka', O_(0, YT + .135, ZK))
ZS = -1.98; h.tulang('kemudi_atas', 'kapal', O_(0, .55, ZS)); h.tulang('kemudi_bawah', 'kapal', O_(0, -.55, ZS)); h.pasang('kemudi_datar_%s', 'kapal', O_(.55, 0, ZS)); h.pasang('sirip_menara_%s', 'kapal', O_(.30, 1.12, .10)); PP = O_(1.02, -.06, -.62); h.pasang('pendorong_%s', 'kapal', PP)
NG = 8; [h.tulang('gelembung%d' % (i + 1), 'akar', O_(0, 0, -2.9)) for i in range(NG)]
# ---------------------------------------------------------------- cat
toska, krem, jingga, gelap = '#1c7284', '#e9e4d3', '#ee7420', '#23292d'
def kampuh(P):
    """Jarak ke garis kampuh pelat badan dan letak paku keling di sampingnya."""
    Q = P - (0, YC, 0); a = np.arctan2(Q[:, 0], Q[:, 1]); r = np.hypot(Q[:, 0], Q[:, 1]); zz = np.array([1.30, .62, -.10, -.82, -1.50]); k = np.argmin(np.abs(P[:, 2:] - zz), 1); dz = np.abs(P[:, 2] - zz[k]); n = np.maximum(np.round(TAU * rh(zz[k]) / .105), 8); u = (a / TAU * n) % 1 - .5; paku = np.hypot(u * TAU * r / n, dz - .030); return dz, paku
def tg_badan(P): d, p = kampuh(P); return -.0045 * np.exp(-(d / .0055) ** 2) + .0050 * np.sqrt(np.clip(1 - (p / .0125) ** 2, 0, 1)) + .0008 * fbm(P / .22, 2, 6)
def nomor(teks, z, y, t, sg):
    im = tulisan(teks, 120); w = t * im.width / im.height; u = (0, 0, -sg); f = cap(im, u, (0, 1, 0), (0, YC + y, z + sg * w / 2), (w, t)); return lambda P, info: f(P, info) * (P[:, 0] * sg > 0)
def cat_badan(P, N, px, info):
    n = len(P); y = P[:, 1] - YC; v, f = fbm(P / .30, 4, 3), fbm(P / .035, 3, 8); w = np.tile(lin(toska), (n, 1)) * (1 + .07 * v)[:, None]; yb = -.16 - .035 * (P[:, 2] - .3); b = topeng(y - yb, px, 1.4); w = campur(w, np.tile(lin(krem), (n, 1)) * (1 + .05 * v)[:, None], b); w = campur(w, lin(jingga), topeng(np.abs(y - yb - .035) - .022, px, 1.4)); w = campur(w, lin(jingga), topeng(np.abs(P[:, 2] - 1.80) - .045, px, 1.4) * (y > yb))
    gr = ss((np.abs(P[:, 0]) - .30) / .01); lt = (1 - gr) * (y > .3) * ss((P[:, 2] + 1.62) / .01) * ss((1.12 - P[:, 2]) / .01); w = campur(w, lin('#30383c') * 1., lt); tl = np.maximum(nomor('07', -1.12, .10, .26, 1)(P, info), nomor('07', -1.12, .10, .26, -1)(P, info)); w = campur(w, lin(krem), tl)
    d, p = kampuh(P); w = w * (1 - .22 * np.exp(-(d / .009) ** 2))[:, None]; luntur = ss((fbm(P * (1 / .05, 1 / .30, 1 / .05), 3, 21) - .22) / .3) * ss((-y - .02) / .25) * .30; w = campur(w, lin('#8d8a72'), luntur); w = campur(w, lin('#55624a'), .30 * ss((-y - .60 + .12 * v) / .14)); ks = .34 + .06 * f + .30 * luntur + .45 * lt
    return dict(warna=np.clip(w, 0, 1), kasar=np.clip(ks, .05, 1), logam=np.zeros(n))
zz = np.concatenate([np.linspace(Z0, -1.6, 13), np.linspace(-1.4, 1.2, 10), np.linspace(1.32, Z1, 8)]); h.tambah(bubut([(rh(z), z) for z in zz] + [(.600, Z1)], 72, O_(0, 0, 0), (0, 0, 1), tajam=50), cat_badan, 'kapal', tinggi=tg_badan, kepadatan=1.15)
putih, kr, or_, htm = cat_mobil('#f0ede2', .34), cat_mobil(krem, .36), cat_mobil(jingga, .34), cat_mobil('#2b3236', .55); baja, baja2, prg = logam('#a9b0b6', .30, .06, kotor=.25), logam('#6f777d', .42, .08, kotor=.4), logam('#b3823c', .27, .07, kotor=.2); krt = karet('#1d1f21')
# ---------------------------------------------------------------- haluan: cincin kubah berbaut, kubah kaca, ruang kemudi
h.tambah(bubut([(.600, Z1 - .02), (.735, Z1 - .02), (.752, Z1 - .002), (.752, Z1 + .045), (.735, Z1 + .062), (.668, Z1 + .062), (.655, Z1 + .050), (.600, Z1 + .050)], 72, O_(0, 0, 0), (0, 0, 1), tajam=40, tutup=True), or_, 'kapal', kepadatan=1.1)
h.tambah([baut(O_(np.sin(a) * .704, np.cos(a) * .704, Z1 + .062), (0, 0, 1), .0165, cincin=False) for a in np.linspace(0, TAU, 21)[:-1]], baja, 'kapal', kepadatan=.7); h.tambah(ring(O_(0, 0, Z1 + .052), (0, 0, 1), .648, .013, 56, 8), krt, 'kapal', kepadatan=.8)
kb = np.linspace(0, np.pi / 2, 16); h.kaca(bubut([(.645 * np.cos(a) if a < 1.57 else 0., Z1 + .045 + .560 * np.sin(a)) for a in kb], 56, O_(0, 0, 0), (0, 0, 1), tajam=80), 'kapal', '#a9dbe6', .30, .02)
def dinding(P, N, px, info):
    n = len(P); w = np.tile(lin('#d9dcd6'), (n, 1)) * (1 + .05 * fbm(P / .1, 3, 4))[:, None]; Q = P - (0, YC, 0); a = np.arctan2(Q[:, 0], Q[:, 1]) / TAU * 16; g = np.abs(a - np.round(a)); w = w * (1 - .25 * np.exp(-(g / .02) ** 2))[:, None]; w = campur(w, lin('#3a7f8c'), topeng(np.abs(Q[:, 1] + .02) - .035, px, 1.4) * (P[:, 2] > .97)); return dict(warna=w, kasar=np.full(n, .7), logam=np.zeros(n))
jd = bubut([(.650, Z1 + .045), (.655, 1.80), (.665, 1.45), (.660, 1.10), (.635, .96), (.50, .93), (.25, .925), (0, .925)], 56, O_(0, 0, 0), (0, 0, 1), tajam=60); jd = jd if (jd.N[:, :2] * (jd.V[:, :2] - (0, YC))).sum() < 0 else balik(jd); h.tambah(jd, dinding, 'kapal', kepadatan=.8)
h.tambah(ubah(ekstrusi([(-.49, .95), (.49, .95), (.49, 1.90), (-.49, 1.90)], .03, .005), rotx(np.pi / 2), O_(0, -.440, 0)), polos('#4b5358', .75, 0, .1, .01), 'kapal', kepadatan=.7)
KS = kursi(O_(0, -.18, 1.10), .44, .42, .50, .20, .09, True, .11); h.sdf(KS, .014, 1800, cat_jok('#c25a22'), 'kapal', kepadatan=.8); h.tambah([silin(O_(0, -.43, 1.31), O_(0, -.27, 1.31), .045, bevel=.004, sisi=18), silin(O_(0, -.435, 1.31), O_(0, -.415, 1.31), .13, bevel=.006, sisi=24)], baja2, 'kapal', kepadatan=.6)
mk = poli_bulat([(1.66, -.43), (1.90, -.43), (1.94, -.22), (1.86, -.155), (1.70, -.225)], .025, 3); h.tambah(ubah(ekstrusi(mk[:, ::1], .74, .014), np.array([[0, 0, 1.], [0, 1, 0], [-1, 0, 0]]).T @ np.eye(3) if False else np.array([[0, 0, -1.], [0, 1, 0], [1, 0, 0]]), O_(0, 0, 0)), polos('#39444a', .55, 0, .06, .01), 'kapal', kepadatan=.8)
nm = satuan(np.array([0, .16, -.07])); nm = satuan(np.array([0, .16, -.075])); Rm = ke_sumbu(nm, (0, 0, 1)); cm = O_(0, -.186, 1.782)
for x, w_, c_, e_ in ((-.22, .19, '#0f3b46', '#1c8aa0'), (.0, .19, '#113d2a', '#27a35c'), (.22, .19, '#0f3b46', '#1c8aa0')): h.nyala(ubah(balok((w_, .115, .008), .003, 1), Rm, cm + (x, 0, 0) + nm * .003), 'kapal', c_, e_, .25)
h.tambah([ubah(balok((.205, .128, .008), .003, 1), Rm, cm + (x, 0, 0)) for x in (-.22, 0, .22)], polos('#16191b', .5), 'kapal', kepadatan=.5); rb_ = np.random.default_rng(3)
for i, c_ in enumerate(('#d9412c', '#f0b429', '#3fae5a', '#e8e6de')): h.tambah([bola((.010, .007, .010), tuple(O_(-.30 + .085 * j + (i % 2) * .02, -.140 - .012 * 0 + .0, 1.852 + .0)), 10, 7) for j in range(i, 8, 4)], polos(c_, .35), 'kapal', kepadatan=.4)
for sg in (-1, 1): h.tambah(silin(O_(sg * .30, -.27, 1.62), O_(sg * .30, -.12, 1.655), .011, .009, bevel=.002, sisi=10), baja, 'kapal', kepadatan=.5); h.tambah(bola((.024, .030, .024), tuple(O_(sg * .30, -.105, 1.658)), 14, 9), krt, 'kapal', kepadatan=.5); h.tambah(balok((.08, .06, .16), .012, 2, tuple(O_(sg * .30, -.29, 1.60))), polos('#39444a', .55), 'kapal', kepadatan=.5)
# ---------------------------------------------------------------- jendela bundar
def jendela_bundar(c, arah, r, tulang='kapal', b=8, t=.030):
    w = satuan(arah); c = np.asarray(c, float); J = bubut([(r * 1.0, -.03), (r * 1.42, -.03), (r * 1.42, t * .7), (r * 1.36, t), (r * 1.08, t), (r * 1.0, t * .75)], 30, c, w, tajam=40, tutup=True); h.tambah(J, baja, tulang, kepadatan=1.); R = ke_sumbu(w); h.tambah([baut(c + R @ np.array([np.cos(a) * r * 1.22, np.sin(a) * r * 1.22, t]), w, r * .062, cincin=False) for a in np.linspace(0, TAU, b + 1)[:-1]], baja2, tulang, kepadatan=.6)
    h.nyala(bubut([(r * 1.01, t * .25), (r * .7, t * .42), (0, t * .5)], 28, c, w, tajam=80), tulang, '#f3d79a', '#7a5a22', .12)
for sg in (-1, 1):
    for z in (.98, .28, -.42):
        a = np.radians(78); jendela_bundar(O_(sg * np.sin(a) * (rh(z) + .0), np.cos(a) * rh(z), z), (sg * np.sin(a), np.cos(a), 0), .125)
# ---------------------------------------------------------------- menara
MN = Medan(); MN.tambah(lorong([((0, YC + .60, -.12), .400, .980, .800), ((0, YC + .76, -.12), .345, .900, .660), ((0, YC + .92, -.12), .312, .840, .580), ((0, YC + 1.20, -.12), .296, .800, .545), ((0, YC + YT - .02, -.12), .284, .760, .520)], (0, .035), n=40)); MN.kurang(silinder(O_(0, YT - .34, ZK), O_(0, YT + .2, ZK), RK - .012, .004), .004)
def cat_menara(P, N, px, info):
    n = len(P); y = P[:, 1] - YC; v = fbm(P / .25, 4, 5); w = np.tile(lin(jingga), (n, 1)) * (1 + .06 * v)[:, None]; w = campur(w, lin(toska), topeng(y - .86, px, 1.4)); w = campur(w, lin(krem), topeng(np.abs(y - .885) - .024, px, 1.4)); d = np.hypot(P[:, 0], P[:, 2] - ZK); dl = (d < RK - .004) * (y < YT + .01); w = campur(w, lin('#c9ccc6') * (.25 + .75 * ss((y - YT + .32) / .32))[:, None], dl * 1.); at = (N[:, 1] > .8) * (y > YT - .05) * (1 - dl); w = campur(w, lin('#30383c'), at * ss((d - RK - .055) / .01)); g = -np.minimum(0, 0); ks = .34 + .4 * at; w = w * (1 - .25 * ss((.93 - info['ao']) * 3))[:, None]
    return dict(warna=np.clip(w, 0, 1), kasar=ks, logam=np.zeros(n))
tg_m = lambda P: -.004 * np.exp(-((P[:, 1] - YC - 1.22) / .006) ** 2) * (np.hypot(P[:, 0], P[:, 2] - ZK) > RK)
h.sdf(MN, .020, 4600, cat_menara, 'kapal', tinggi=tg_m, kepadatan=1.1)
for a in (-.62, 0., .62): e = np.array([np.sin(a), 0, np.cos(a)]); p0 = O_(0, 1.10, 0); t_ = np.linspace(.1, 1.2, 400); q = p0 + (0, 0, -.02) + e * t_[:, None]; i = np.argmax(MN.nilai(q, detail=False) > 0); nn = MN.normal(q[i:i + 1], .004, detail=False)[0]; jendela_bundar(q[i] - nn * .004, nn, .078, b=6, t=.024)
# palka: bibir, tutup berengsel, roda putar
h.tambah(bubut([(RK - .012, YT - .02), (RK + .034, YT - .02), (RK + .034, YT + .050), (RK + .026, YT + .058), (RK - .002, YT + .058), (RK - .012, YT + .048)], 44, (0, YC, ZK), tajam=40, tutup=True), baja, 'kapal', kepadatan=.9); h.tambah(ring((0, YC + YT + .060, ZK), (0, 1, 0), RK + .010, .008, 40, 6), krt, 'kapal', kepadatan=.6)
h.tambah(bubut([(0, YT + .064), (RK + .030, YT + .064), (RK + .038, YT + .072), (RK + .036, YT + .088), (RK + .010, YT + .104), (RK * .55, YT + .122), (0, YT + .128)], 44, (0, YC, ZK), tajam=40), kr, 'palka', kepadatan=1.)
h.tambah([silin(O_(0, YT + .115, ZK), O_(0, YT + .165, ZK), .020, bevel=.004, sisi=18), ring(O_(0, YT + .160, ZK), (0, 1, 0), .098, .0105, 36, 9)] + [silin(O_(0, YT + .160, ZK), O_(np.sin(a) * .098, YT + .160, ZK + np.cos(a) * .098), .0075, bevel=.001, sisi=10) for a in (0, TAU / 3, 2 * TAU / 3)], logam('#c23a2a', .4, .05), 'roda_palka', kepadatan=.8, bayang=False)
eh = O_(0, YT + .085, ZK - RK - .045); h.tambah([silin(eh - (.075, 0, 0), eh + (.075, 0, 0), .0135, bevel=.003, sisi=16)] + [balok((.030, .045, .050), .006, 2, tuple(eh + (x, -.030, .004))) for x in (-.055, .055)], baja2, 'kapal', kepadatan=.7); h.tambah([silin(eh - (.030, 0, 0), eh + (.030, 0, 0), .0185, bevel=.003, sisi=16), balok((.050, .014, .085), .004, 1, tuple(eh + (0, .004, .040)))], baja, 'palka', kepadatan=.7)
h.tambah([silin(O_(-.10, YT - y, ZK - RK + .040), O_(.10, YT - y, ZK - RK + .040), .009, bevel=.001, sisi=8) for y in (.07, .15, .23, .31)], baja, 'kapal', kepadatan=.4)
# periskop
h.tambah(bubut([(.046, YT - .03), (.085, YT - .03), (.085, YT + .030), (.074, YT + .046), (.050, YT + .046), (.046, YT + .040)], 32, (0, YC, ZP), tajam=40, tutup=True), baja, 'kapal', kepadatan=.8); tg_ = silin(O_(0, YT - .80, ZP), O_(0, YT + .300, ZP), .043, bevel=.003, sisi=26); tg_.bahan = Bahan('tiang', '#b4bbc1', .26, 1.); tg_.tulang = 'periskop'; h.b.bening.append(tg_)   # tanpa bayangan celah karena tersimpan di dalam menara
KP = Medan().tambah(kapsul(O_(0, YT + .31, ZP), O_(0, YT + .43, ZP), .058)).tambah(lorong([(O_(0, YT + .425, ZP - .01), .058, .058, .058), (O_(0, YT + .425, ZP + .10), .060, .060, .060)], (.02, .004), n=12), .03); h.sdf(KP, .008, 1500, putih, 'kepala_periskop', kepadatan=1., bayang=False); h.tambah([bubut([(.036, .100), (.064, .100), (.066, .108), (.066, .122), (.060, .128), (.040, .128), (.036, .120)], 28, O_(0, YT + .425, ZP), (0, 0, 1), tajam=40, tutup=True), ring(O_(0, YT + .302, ZP), (0, 1, 0), .050, .010, 28, 8)], baja2, 'kepala_periskop', kepadatan=.8, bayang=False); h.kaca(bubut([(.0375, .114), (.024, .124), (0, .128)], 22, O_(0, YT + .425, ZP), (0, 0, 1), tajam=80), 'kepala_periskop', '#3f7f9c', .75, .03)
# antena, tiang pernapasan, lampu suar
za = -.62; h.tambah([silin(O_(.07, YT - .02, za), O_(.07, YT + .34, za), .024, bevel=.003, sisi=16), sapu(haluskan_jalur([O_(.07, YT + .33, za), O_(.07, YT + .375, za - .012), O_(.07, YT + .385, za - .055), O_(.07, YT + .345, za - .085)], 5), lingkaran(.026, 14))], kr, 'kapal', kepadatan=.7); h.tambah([silin(O_(-.07, YT - .02, za - .02), O_(-.07, YT + .06, za - .02), .020, .013, bevel=.003, sisi=14), silin(O_(-.07, YT + .05, za - .02), O_(-.07, YT + .62, za - .05), .0058, .0028, bevel=.001, sisi=8)], baja2, 'kapal', kepadatan=.5)
# pegangan di menara dan pagar geladak
for sg in (-1, 1):
    pg = [(sg * .245, .800, -1.02), (sg * .245, .975, -1.02), (sg * .245, .975, -1.50), (sg * .225, .720, -1.50)]; J = [sapu(haluskan_jalur([O_(sg * .25, 1.01, -.90), O_(sg * .25, 1.015, -1.20), O_(sg * .245, 1.00, -1.46), O_(sg * .235, .93, -1.545), O_(sg * .225, .60, -1.555)], 6), lingkaran(.0125, 10))] + [silin(O_(sg * .25, y0, z), O_(sg * .25, 1.012, z), .011, bevel=.001, sisi=10) for z, y0 in ((-.90, .66), (-1.20, .60))]; h.tambah(J, baja, 'kapal', kepadatan=.5)
# ---------------------------------------------------------------- sirip ekor berengsel (salib), sirip menara
RV = np.array([[0, 0, -1.], [0, 1, 0], [1, 0, 0]])
def lempeng(P, t, sudut, cat, tulang, r=.018, rs=.05): J = ubah(ubah(ekstrusi(poli_bulat(P, rs, 4), t, r, n=3), RV), rotz(-sudut), O_(0, 0, 0)); h.tambah(J, cat, tulang, kepadatan=.9, bayang=tulang == 'kapal'); return J
TS = ((0., 'kemudi_atas', .98), (np.pi, 'kemudi_bawah', .96), (np.pi / 2, 'kemudi_datar_kiri', 1.02), (-np.pi / 2, 'kemudi_datar_kanan', 1.02))
for a, nm_, R1 in TS:
    lempeng([(ZS + .008, .30), (ZS + .008, R1 - .015), (ZS + .19, R1), (ZS + .50, .60), (ZS + .66, .40)][::-1], .058, a, cat_mobil(toska, .36), 'kapal', rs=[.02, .30, .10, .004, .004]); lempeng([(ZS - .012, .515), (ZS - .012, R1 - .04), (ZS - .285, R1 - .055), (ZS - .285, .56), (ZS - .20, .515)], .044, a, or_, nm_, rs=[.012, .012, .13, .08, .10]); q = lambda r: O_(np.sin(a) * r, np.cos(a) * r, ZS); h.tambah(silin(q(.44), q(R1 - .012), .019, bevel=.003, sisi=14), baja, nm_, kepadatan=.6, bayang=False)
for q_, sg in SISI.items(): J = ubah(ekstrusi(poli_bulat([(.0, .18), (.0, -.17), (.42, -.12), (.42, .11)], [.02, .02, .09, .13], 5), .040, .016, n=3), np.array([[sg, 0, 0], [0, 0, 1.], [0, 1, 0]]), O_(sg * .292, 1.12, .10)); h.tambah(J, or_, 'sirip_menara_' + q_, kepadatan=.8, bayang=False); h.tambah(bubut([(0, -.01), (.050, -.01), (.050, .010), (.040, .022), (0, .022)], 24, O_(sg * .286, 1.12, .10), (sg, 0, 0), tajam=40), baja, 'kapal', kepadatan=.6)
# ---------------------------------------------------------------- baling-baling utama dalam cincin
CB = O_(0, 0, -2.745); a_ = np.linspace(0, TAU, 25)[:-1]; pr = [(.432 + .026 * np.sin(a) * (1 if np.sin(a) > 0 else .45) + .012 * np.cos(a), -.155 * np.cos(a) + 0.) for a in a_]
h.tambah(bubut(pr[::1], 52, CB, (0, 0, 1), tajam=60, tutup=True), or_, 'kapal', kepadatan=1.)
h.tambah(bubut([(0, -2.60), (.140, -2.60), (.140, Z0 + .03), (.120, Z0 - .02), (.100, Z0 - .032), (0, Z0 - .032)][::-1], 32, O_(0, 0, 0), (0, 0, 1), tajam=40), baja2, 'kapal', kepadatan=.6)
for a in np.linspace(0, TAU, 5)[:-1] + np.pi / 4: e = np.array([np.sin(a), np.cos(a), 0]); h.tambah(sapu([O_(0, 0, -2.44) + e * .16, O_(0, 0, -2.58) + e * .34, O_(0, 0, -2.665) + e * .432], persegi(.020, .105, .009, 3), atas=(0, 0, 1)), cat_mobil(toska, .36), 'kapal', kepadatan=.7)
for i in range(5): h.tambah(ubah(bilah_baling(.045, .392, .235, .98, .42, .085, 18, 12, .75, .05), rotz(TAU * i / 5), CB), prg, 'baling', kepadatan=1., bayang=False)
h.tambah(bubut([(0, -.185), (.030, -.178), (.055, -.150), (.075, -.10), (.082, -.05), (.084, .045), (.078, .058), (0, .058)], 32, CB, (0, 0, 1), tajam=40), prg, 'baling', kepadatan=.9, bayang=False)
# pendorong samping
for q_, sg in SISI.items():
    c = PP * (sg, 1, 1); h.tambah(bubut([(.158 + .016 * np.sin(a) + .006 * np.cos(a), -.105 * np.cos(a)) for a in a_[::2]], 40, c, (0, 0, 1), tajam=60, tutup=True), or_, 'kapal', kepadatan=.8); h.tambah([bola((.044, .044, .115), tuple(c + (0, 0, .055)), 20, 13)], cat_mobil(toska, .36), 'kapal', kepadatan=.7); h.tambah([sapu([c + (np.cos(b) * .02, np.sin(b) * .02, .055), c + (np.cos(b) * .155, np.sin(b) * .155, .055)], persegi(.012, .055, .005, 2), atas=(0, 0, 1)) for b in (0, TAU / 3, 2 * TAU / 3)], baja, 'kapal', kepadatan=.5)
    h.tambah(sapu([O_(sg * .76, -.06, -.62), c - (sg * .160, 0, 0)], persegi(.060, .17, .025, 3), atas=(0, 0, 1)), cat_mobil(toska, .36), 'kapal', kepadatan=.7)
    for i in range(3): h.tambah(ubah(bilah_baling(.02, .138, .115, .95, .5, .09, 10, 10, .75), rotz(TAU * i / 3), c - (0, 0, .055)), prg, 'pendorong_' + q_, kepadatan=.7, bayang=False)
    h.tambah(bola((.030, .030, .042), tuple(c - (0, 0, .062)), 16, 11), prg, 'pendorong_' + q_, kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- lampu sorot dan kaki peluncur
def lampu(c, arah, r, kaki):
    w = satuan(arah); c = np.asarray(c, float); h.tambah(bubut([(0, -r * 1.5), (r * .45, -r * 1.45), (r * .85, -r * .95), (r * 1.0, -r * .3), (r * 1.06, .0), (r * 1.06, r * .14), (r * .92, r * .14), (r * .90, .0)], 28, c, w, tajam=40), htm, 'kapal', kepadatan=.8); h.nyala(bubut([(r * .93, .0), (r * .6, r * .10), (0, r * .14)], 26, c, w, tajam=80), 'kapal', '#fff6d8', '#fff0b8', .2); h.tambah(sapu(kaki, lingkaran(.020, 12)), baja2, 'kapal', kepadatan=.6)
for sg in (-1, 1): c = O_(sg * .60, -.62, 1.93); lampu(c, (sg * .08, -.10, 1), .095, [c + (-sg * .01, .06, -.06), c + (-sg * .06, .12, -.14), O_(sg * .47, -.47, 1.74)])
c = O_(0, .93, 1.36); lampu(c, (0, -.12, 1), .085, [c - (0, .07, .05), c - (0, .20, .06)])
for sg in (-1, 1):
    x = sg * .50; h.tambah(sapu(haluskan_jalur([(x, .235, 1.86), (x, .13, 1.74), (x, .062, 1.52), (x, .055, 1.2), (x, .055, .4), (x, .055, -.5), (x, .055, -1.20), (x, .075, -1.42), (x, .125, -1.54)], 4), lingkaran(.055, 13)), htm, 'kapal', kepadatan=.8); h.tambah([bola(.056, (x, .235, 1.86), 16, 11), bola(.056, (x, .125, -1.54), 16, 11)], htm, 'kapal', kepadatan=.5)
    for z in (1.28, .10, -1.08): y1 = YC - np.sqrt(rh(z) ** 2 - .40 ** 2) + .05; h.tambah(sapu([(x, .07, z), (x - sg * .02, .20, z), (sg * .40, y1, z)], persegi(.055, .13, .024, 3), atas=(0, 0, 1)), htm, 'kapal', kepadatan=.7); h.tambah(silin((x, .055, z - .09), (x, .055, z + .09), .064, bevel=.006, sisi=18), baja2, 'kapal', kepadatan=.5)
# ---------------------------------------------------------------- gelembung
bg = Bahan('gelembung', '#e6fbff', .04, 0., tembus=.42)
for i in range(NG):
    g = np.random.default_rng(i + 5); j = gabung([bola(g.uniform(.018, .050), tuple(g.normal(size=3) * (.09, .09, .11)), 10, 7) for _ in range(6)]); q = Jala(j.V + O_(0, 0, -2.9), j.F, j.N, bg); q.tulang = 'gelembung%d' % (i + 1); h.b.bening.append(q)
h.rakit(1920, 1408)
# ---------------------------------------------------------------- gerak
def pose(naik=0., angguk=0., oleng=0., belok=0., pt=0., pd=0., ps=0., kem=0., dat=0., pr_=0., pp=0., pk=0., rk=0., geser=(0, 0)):
    """pt/pd/ps = putaran baling utama/samping/periskop (rad); kem, dat = kemudi tegak dan datar; pr_ = tinggi periskop (m); pk = bukaan palka; rk = roda palka."""
    R, T = {}, {}; T['kapal'] = np.array([geser[0], naik, geser[1]]); R['kapal'] = roty(belok) @ rotx(angguk) @ rotz(oleng); R['baling'] = rotz(pt); R['pendorong_kiri'] = rotz(pd); R['pendorong_kanan'] = rotz(-pd); R['kemudi_atas'] = roty(kem); R['kemudi_bawah'] = roty(kem)
    for q in SISI: R['kemudi_datar_' + q] = rotx(dat); R['sirip_menara_' + q] = rotx(-dat * .9)
    T['periskop'] = (0, pr_, 0); R['kepala_periskop'] = roty(ps); R['palka'] = rotx(-pk); R['roda_palka'] = roty(rk); return R, T
def buih(R, T, t, D, lama, kuat, naik, asal=None, mundur=1.3, atas=.55):
    """Gumpalan gelembung lepas dari baling-baling (atau dari 'asal') lalu naik."""
    for i in range(NG):
        n = max(1, round(D / lama)); a = (t / D * n + i / NG) % 1.; s = kuat * (.45 + .75 * a) * float(ss(a / .10) * ss((1 - a) / .25)); g = np.random.default_rng(i + 40); d = g.normal(size=2) * .16; b = 'gelembung%d' % (i + 1); p0 = np.array([d[0], naik + d[1], 0.]) if asal is None else np.asarray(asal[i % len(asal)], float) - O_(0, 0, -2.9) + (0, naik, 0); R[b] = np.eye(3) * max(s, .001); T[b] = p0 + np.array([.05 * np.sin(7 * a + i), atas * a ** 1.5, -mundur * a]) if s > .002 else np.array([0, naik, 0.])
S_ = lambda t, D, f=0.: np.sin(TAU * t / D + f)
def diam(t, u): R, T = pose(pt=TAU * u, ps=.55 * S_(t, 6.), kem=.10 * S_(t, 6., .5), dat=.08 * S_(t, 3.)); buih(R, T, t, 6., 6., 0., 0.); return R, T
klip(h, 'Diam', 6., diam); NA = .62
def berlayar(t, u): R, T = pose(NA + .035 * S_(t, 4.), .022 * S_(t, 4., 1.2), .030 * S_(t, 4., .4), .035 * S_(t, 4., 2.), TAU * 7 * u, TAU * 8 * u, 0., .20 * S_(t, 4., 2.6), .16 * S_(t, 4., 1.8)); buih(R, T, t, 4., 1.33, 1., T['kapal'][1]); return R, T
klip(h, 'Berlayar', 4., berlayar)
TT = np.linspace(0, 12, 721); gas = np.interp(TT, [0, .5, 1.6, 9.8, 11.2, 12], [0, 0, 1., 1., 0, 0]); PH = np.concatenate([[0], np.cumsum((gas[1:] + gas[:-1]) / 2 * (TT[1] - TT[0]))]); PH = PH / PH[-1]; puncak = PchipInterpolator([0, 1.2, 3.6, 4.4, 5.2, 7.8, 8.6, 11.0, 12], [0, 0, 1.35, 1.42, 1.35, .42, .34, .0, 0]); ang = PchipInterpolator([0, 1., 2.2, 3.8, 5.2, 6.4, 7.6, 8.8, 10.2, 11., 12.], [0, 0, -.16, -.03, .13, .24, .14, .0, .02, 0, 0])
bal = [O_(x, -.55, z) for x in (-.62, .62) for z in (.9, -.5)]
def menyelam(t, u):
    p = float(np.interp(t, TT, PH)); y = float(puncak(t)); a = float(ang(t)); e = float(jendela(t, .8, 10.8, 1.)); pr = -.0 - .27 * float(jendela(t, .4, 11.6, 1.)); R, T = pose(y + .02 * e * S_(t, 3.), a, .03 * e * S_(t, 4.), .0, TAU * 16 * p, TAU * 18 * p, 0., .10 * e * S_(t, 4.), -1.3 * a * 1.0, pr); buih(R, T, t, 12., 1.5, float(jendela(t, 1.0, 10.6, .8)), y, bal if 4.6 < t < 8.4 else None, .75 if 4.6 < t < 8.4 else 1.3, .9 if 4.6 < t < 8.4 else .55); return R, T
klip(h, 'Menyelam', 12., menyelam, False)
hp = PchipInterpolator([0, .4, 2.0, 7.2, 8.8, 9.2, 10.], [0, 0, .40, .40, 0, 0, 0]); sp = PchipInterpolator([0, 2.1, 3.3, 3.7, 6.7, 7.1, 10.], [0, 0, 1.2, 1.2, TAU, TAU, TAU])
def periskop(t, u): R, T = pose(pt=TAU * u, ps=float(sp(t)), pr_=float(hp(t))); buih(R, T, t, 10., 10., 0., 0.); return R, T
klip(h, 'Periskop', 10., periskop, False); h.simpan('kapal_selam')
