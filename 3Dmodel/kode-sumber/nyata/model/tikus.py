"""Tikus: bulu abu cokelat, telinga bundar tipis, ekor panjang bersisik, kaki depan memegang biji saat makan. Klip: Diam, Jalan, Lari, Makan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mamalia import *
h = Mamalia('Tikus'); h.sigma = .004
D = [(.0235, .054, .058), (.0290, .036, .036), (.0220, .0150, .052), (.0220, .0055, .0605), (.0220, .0030, .0740)]; B = [(.0210, .058, -.046), (.0375, .038, -.010), (.0300, .0140, -.063), (.0300, .0050, -.0270), (.0300, .0030, -.0080)]
ek = [(.0520, -.0960), (.0430, -.1260), (.0300, -.1540), (.0190, -.1840), (.0120, -.2160), (.0090, -.2480), (.0090, -.2800), (.0110, -.3110)]
h.rangka_std((.062, -.043), (.066, -.008), (.062, .026), [(.063, .050), (.067, .066)], (.0695, .082), (.0640, .095), ek, (.019, .064, .050), D, B, (.0165, .0865, .0880))
M = Medan(); h.tubuh(M, [((.0555, -.066), .0365, .0350, .0360), ((.0630, -.042), .0425, .0400, .0440), ((.0640, -.004), .0405, .0375, .0425), ((.0600, .032), .0335, .0335, .0370), ((.0590, .052), .0275, .0295, .0305)], [((.0610, .046), .0255, .0285, .0260), ((.0660, .070), .0225, .0235, .0235), ((.0685, .082), .0215, .0215, .0220)],
    [((.0215, .0550, .0540), .0115, .0170, .0165), ((.0275, .0420, .0440), .0095, .0115, .0120), ((.0265, .0290, .0420), .0066, .0070, .0076), ((.0235, .0195, .0475), .0050, .0050, .0052), ((.0220, .0125, .0545), .0046, .0045, .0044), ((.0220, .0080, .0590), .0050, .0040, .0040)],
    [((.0225, .0570, -.0460), .0170, .0265, .0245), ((.0330, .0460, -.0340), .0175, .0260, .0260), ((.0365, .0330, -.0310), .0120, .0185, .0200), ((.0335, .0215, -.0450), .0072, .0085, .0100), ((.0305, .0140, -.0600), .0050, .0050, .0060), ((.0300, .0095, -.0500), .0050, .0043, .0048), ((.0300, .0070, -.0330), .0055, .0040, .0044)],
    k_badan=.006, k_leher=.012, k_kaki=.009, bulat=(.027, .018), bulat_kaki=(.005, .0025), lebar_sendi=.34)
h.tapak(M, 'd', .0125, .0155, r=.00145, tinggi=.0072, k=.0012, cakar=(.0030, .0006), warna_cakar='#d8c3b6', renggang=1.25); h.tapak(M, 'b', .0140, .0200, r=.00160, tinggi=.0076, k=.0012, cakar=(.0034, .0006), warna_cakar='#d8c3b6', renggang=1.15)
kep = lorong([((.0685, .0750), .0190, .0205, .0210), ((.0715, .0945), .0232, .0218, .0222), ((.0675, .1160), .0190, .0165, .0182), ((.0610, .1370), .0122, .0110, .0120), ((.0578, .1500), .0086, .0076, .0080)], (.010, .0058)); M.tambah(kep, .006, 'kepala'); M.tambah(elips((0, .0520, .1390), (.0060, .0046, .0110)), .0035, 'rahang'); dua(lambda sg: (M.tambah(elips((sg * .0052, .0545, .1500), (.0056, .0052, .0062)), .003, 'kepala'), M.tambah(elips((sg * .0140, .0765, .1130), (.0055, .0055, .0070)), .004, 'kepala'), M.kurang(elips((sg * .0188, .0765, .1155), (.0034, .0041, .0047)), .001)))
M.tambah(elips((0, .0592, .1562), (.0040, .0033, .0030)), .002, 'kepala'); dua(lambda sg: (M.kurang(elips((sg * .0021, .0588, .1590), (.0009, .0009, .0014)), .0006), M.kurang(urat([(0, .0535, .1555), (sg * .0030, .0508, .1530), (sg * .0062, .0500, .1450)], [.0005, .0005, .0002]), .0007)))
ab, tua, ter, mr = lin('#8b7a6b'), lin('#4c4039'), lin('#d9cfc3'), lin('#d5a294')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .018, 3, 4); ag = derau(P / .0005, 8); w = campur(np.tile(ab, (n, 1)) * (1 + .12 * v)[:, None], tua, np.clip(ss((N[:, 1] - .1) / .9) * .5 + .16 * np.clip(ag, 0, 1), 0, .8)); w = campur(w, ter, ss((-N[:, 1] - .15 + .12 * v) / .35)); kk = ss((.0125 - y) / .003) * (z < .09); w = campur(w, mr, kk); hd = ss((.0052 - np.linalg.norm(P - (0, .0592, .1580), axis=1)) / .0012); w = campur(w, mr, hd); w = campur(w, mr * .95, ss((.0560 - y) / .002) * (z > .137) * .6); return dict(warna=w, kasar=np.full(n, .88) - .3 * np.maximum(kk, hd), bulu=1 - np.maximum(kk, hd))
cat, tg = kat_bulu(warna, sk=.00062, kontras=.50, kaki=lambda P: ss((.022 - P[:, 1]) / .006), panjang=7, relief=.0004, bercak=.12); h.kulit(M, .00135, 14000, cat, tg, halus_bobot=8, fokus=[((0, .066, .118), .046, 1.9)], sisa=.004)
pasang_telinga(h, (.0150, .0850, .0865), (.62, 1, -.35), .0265, [(0, .0140), (.25, .0235), (.55, .0275), (.82, .0215), (1, .0070)], [(0, 3.4), (.3, 2.1), (.7, 1.4), (1, 1.)], (.30, .0, 1), .0009, '#8a7468', '#d5a597', lentik=.03, sk=.0010)
h.mata((.0156, .0765, .1148), .0043, (.88, .22, .42), iris='#0c0907', pupil='penuh', kelopak='#4c4039', tutup=.26, bawah=.20, sklera='#0c0907', besar_iris=1.3)
T_ = [(.0072 + .0012 * (i % 3), .0560 + .0020 * (i // 3 - 1), .1505 - .0022 * (i % 3)) for i in range(9)]; A_ = [(1, .22 * (i // 3 - 1) + .10, .30 - .25 * (i % 3)) for i in range(9)]
dua(lambda sg: h.jala.append(kumis(np.array(T_) * (sg, 1, 1), np.array(A_) * (sg, 1, 1), .036, '#e8e2d8', .00032, seed=3).kaku(h.r.idx['kepala'])))
h.keras([ubah(balok((.0019, .0044, .0011), .0004), None, (sx, .0500, .1505)) for sx in (-.0011, .0011)], polos('#e8d49a', .35), 'kepala', kepadatan=.6)
et = lorong([((.0560, -.0830), .0120, .0110), ((.0500, -.1000), .0066, .0062), ((.0400, -.1300), .0047, .0045), ((.0190, -.1840), .0036, .0035), ((.0095, -.2480), .0026, .0025), ((.0115, -.3110), .0017, .0017), ((.0145, -.3400), .0010, .0010)], (.004, .003), n=80)
def cat_ekor(P, N, px, info): s, a, b = posisi_lorong(et, P); g = .5 + .5 * np.cos(TAU * s * 118); w = campur(np.tile(mr * .92, (len(P), 1)), lin('#8c6a5f'), .40 * (1 - g)); w = campur(w, ab, ss((.055 - s) / .02)); return dict(warna=w, kasar=np.full(len(P), .60), logam=np.zeros(len(P)))
h.lentur(dari_medan(Medan().tambah(et), .0011, 1500), cat_ekor, h.ne, (0, .0145, -.340), tinggi=lambda P: .00022 * np.cos(TAU * posisi_lorong(et, P)[0] * 118))
h.tulang('biji', 'kepala', (0, .046, .162)); bj = Medan().tambah(lorong([((.0460, .1575), .0036, .0030, .0030), ((.0460, .1640), .0044, .0036, .0036), ((.0460, .1700), .0026, .0022, .0022)], (.0022, .0032))); h.keras(dari_medan(bj, .0009, 320), polos('#d9a441', .5, 0, .16, .004, motif=((lambda P, i: np.abs(np.sin(np.arctan2(P[:, 0], P[:, 1] - .046) * 4)) * .003 - .0006, '#8c5a1f'),)), 'biji', kepadatan=.7); h.rakit(1536, 1024)
def sembunyi(f): return lambda t: (lambda W: {**W, 'biji': W['biji'] @ np.diag([1e-3, 1e-3, 1e-3, 1.])})(f(t))
def endus(t, u, R, T): R['kepala'] = R['kepala'] @ rotx(.030 * np.sin(TAU * 5 * t)); R['rahang'] = rotx(.02 * np.sin(TAU * 5 * t))
h.klip_diam(2., napas=.0014, ekor=.10, toleh=.24, kepala=(.06, .08), telinga=.3, extra=endus)
jl = dict(depan=(0, .85, .6), belakang=(0, .50, .5), tapak=True, tumit=.70)
h.klip_jalan(1., .055, .010, naik=.0018, goyang=.10, angguk=.05, ekor=.14, guling=.03, **jl); h.klip_jalan(.5, .056, .012, 'trot', naik=.0030, goyang=.08, angguk=.05, ekor=.16, nama='Lari', depan=(0, .60, .4), belakang=(0, .32, .35), tapak=True, tumit=.55)
h.klip = [(n, d, sembunyi(f), l) for n, d, f, l in h.klip]
# makan: duduk tegak, kedua kaki depan memegang biji di depan mulut (sudut kaki depan, leher, dan kepala dicari bersama)
from scipy.optimize import least_squares
ds = {'pinggul': -.92, 'punggung': -.06, 'dada': .16, 'leher1': .30, 'leher2': .30, 'kepala': .45}; T0 = {'pinggul': np.array([0, -.0135, .006])}; KB = {'bk': (.036, 0, -.35, 0), 'bn': (.036, 0, -.35, 0)}; LP = ('dk', 'dn')
def susun(v):
    R = {n: rotx(a) for n, a in ds.items()}; R['dada'] = rotx(ds['dada'] + v[7]); R['leher1'] = rotx(ds['leher1'] + v[8]); R['leher2'] = rotx(ds['leher2'] + v[8]); R['kepala'] = rotx(ds['kepala'] + v[9])
    for q, sg in SISI.items(): n = [x % q for x in h.nd]; R[n[0]] = euler((v[0], 0, sg * v[1])); R[n[1]] = euler((v[2], 0, sg * v[3])); R[n[2]] = euler((v[4], 0, sg * v[5])); R[n[3]] = euler((v[6], 0, 0))
    return R
v0 = np.array([-.6, .1, -1.0, -.2, .3, .1, .6, 0, 0, 0])
def galat(v): W = h.berdiri(susun(v), T0, KB, lepas=LP); g = lambda b, p: (W[b] @ np.append(np.asarray(p) - h.r.pos[b], 1))[:3]; tj = g('jari_depan_kiri', h.pd[4]); bl = g('jari_depan_kiri', h.pd[3]); return np.concatenate([(tj - g('kepala', (.0046, .0445, .1660))) * 900, (bl - g('kepala', (.0105, .0440, .1585))) * 500, .12 * (v - v0) * np.array([1, 1, 1, 1, 1, 1, 1, 6, 5, 4.])])
sl = min((least_squares(galat, v0 + np.array([a, 0, b, 0, 0, 0, 0, 0, 0, 0])) for a in (-1.2, 0, .8) for b in (-.8, 0, .6)), key=lambda q: q.cost); print('pegang biji: selisih mm', np.round(galat(sl.x)[:3] / .9, 2), 'sudut', np.round(sl.x, 2))
def makan(t):
    R = susun(sl.x); k = np.sin(TAU * 5 * t); m = np.sin(TAU * t / 2.4); R['rahang'] = rotx(.07 * (.5 + .5 * k)); R['dada'] = R['dada'] @ roty(.05 * m); R = gab(R, gelombang(h.ne, t, 2.4, .08, 1, 1, .5, 1.3), h.kedipan(t, 2.4, [1.7]), {'telinga_kiri': rotx(-.1 * m), 'telinga_kanan': rotx(.1 * m)}); R['jari_depan_kiri'] = R['jari_depan_kiri'] @ rotx(.06 * k); R['jari_depan_kanan'] = R['jari_depan_kanan'] @ rotx(-.06 * k); T = {'pinggul': T0['pinggul'] + np.array([0, .0004 * k, 0])}; W = h.berdiri(R, T, KB, lepas=LP); L = np.eye(4); L[:3, :3] = roty(.25 * m) @ rotx(.10 * k); return {**W, 'biji': W['biji'] @ L}
h.tambah_klip('Makan', 2.4, makan); h.simpan('tikus')
