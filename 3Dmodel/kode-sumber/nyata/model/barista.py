"""Barista v3.2 (nyata): kemeja hijau tua berlengan gulung, celemek kanvas bertali kulit dengan emblem biji kopi, rambut ikal,  teko susu baja di tangan kanan,
cangkir kopi berbusa gambar hati di atas tatakan di tangan kiri. Klip: Diam, Jalan, Menuang_Susu, Menyajikan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
o = Orang('Barista', 1.71, 1, usia=.46, otot=.54, berat=.46, kulit='#b17c54', detail=wajah(487, 'oval'), seed=487, rambut='#1d120d', senyum=.42); rambut(o, 'ikal', segitiga=4400); o.B = B = Busana(o); k = B.k
# ---------------------------------------------------------------- pakaian
cl = celana(o, '#262a33', lurus=.7); bj = kemeja(o, '#2c4b46', lengan=1.40, saku_=(), kancing_='#e9dfc8', manset='#38605a', lapis=[cl], jatuh=(.007, .034)); klt, knv = '#4a2917', '#c39a68'
celemek(o, knv, tali=klt, lebar=.42, lebar_dada=.24, y_bawah=B.y_sela - .27 * k, saku_=False, kasar=.92); ya = B.y_dada - .020 * k; f = luar(o, tempel=True); bw = lambda P: B.bobot_rok(P)
saku(o, 0, B.y_pinggang - .060 * k, .235, .135, '#b98f5e', f=f, bobot=bw, lancip=.0, nama='celemek_saku', kasar=.92, motif=[(lambda P, i: np.abs(np.abs(i['ab'][:, 0]) - .0016 * k) - .0006 * k, '#8a6238'), (lambda P, i: np.abs(i['ab'][:, 1] - B.y_pinggang + .072 * k) - .0006 * k, '#8a6238')])
def biji(P, i):
    """Emblem ciptaan sendiri: biji kopi miring dengan belahan berkelok di dalam lingkaran."""
    a = (i['ab'] - (0, ya)) / k; c, s = np.cos(.55), np.sin(.55); x, y = a[:, 0] * c + a[:, 1] * s, -a[:, 0] * s + a[:, 1] * c; r = np.hypot(x / .0105, y / .0155); d = (r - 1) * .0105; b = np.abs(x - .0032 * np.sin(y / .0155 * 2.6)) - .0011; return np.minimum(np.maximum(d, -b), np.abs(np.hypot(a[:, 0], a[:, 1]) - .0215) - .0010) * k
tempelan(o, lingkaran(.0262 * k, 36) + (0, ya), klt, .0022, .55, motif=[(biji, '#ecd9b4')], jahit=False, f=f, nama='emblem', kepadatan=1.6)
sepatu(o, 'kets', '#6d4426', '#4a2917', sol='#efe8da', tali='#efe8da'); jam_tangan(o, 'kanan', '#3a2214', '#f2efe6'); o.rakit()
g = rig_awal(o); lerp = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t
# ---------------------------------------------------------------- teko susu baja: gagang pita di asal, badan di sisi telapak (+X), cerat di ujung +X
CT, MS = .074, np.array([.1215, .0545, 0]); a = Alat('teko', 'genggam', .0082, [kapsul((0, -.045, 0), (0, .045, 0), .0082)]); baja = logam('#c8cdd1', .20, .05, None)
bd = bubut([(0, -.060), (.0335, -.060), (.0370, -.0565), (.0390, -.040), (.0385, -.015), (.0335, .016), (.0312, .031), (.0340, .0490), (.0337, .0505), (.0326, .0500), (.0296, .031), (.0318, .015), (.0368, -.015), (.0372, -.050), (0, -.0555)], 48, tajam=55); V = bd.V.copy(); an = np.arctan2(V[:, 2], V[:, 0]); e = ss((V[:, 1] - .012) / .038) * np.exp(-(an / .40) ** 2); r_ = np.hypot(V[:, 0], V[:, 2]) + .0140 * e; V = np.column_stack([np.cos(an) * r_, V[:, 1] + .0050 * e ** 2, np.sin(an) * r_]) + (CT, 0, 0); Nn = normal_jala(V, bd.F); a.tambah(Jala(V, bd.F, np.where(((Nn * (V - (CT, 0, 0))) [:, [0, 2]].sum(1) * 0 + 1)[:, None] > 0, Nn, Nn), None), baja, kepadatan=1.2)
a.tambah(sapu(haluskan_jalur([(CT - .0310, .0360, 0), (.0230, .0435, 0), (.0070, .0420, 0), (.0005, .0300, 0), (0, .0, 0), (.0005, -.0260, 0), (.0070, -.0385, 0), (.0230, -.0410, 0), (CT - .0372, -.0400, 0)], 5), persegi(.0050, .0160, .0018, 2), atas=(0, 0, 1)), baja, kepadatan=.9); a.tambah(bubut([(0, .0085), (.0325, .0085), (0, .0100)], 32, (CT, 0, 0), tajam=70), polos('#fbf6ea', .25), kepadatan=.6); GR = pakai(g, 'kanan', 'teko', a.jadi(384))
# ---------------------------------------------------------------- cangkir di atas tatakan; permukaan kopi dan busa hati punya tulang sendiri
a = Alat('cangkir', 'telapak', .0600, [silinder((0, .001, 0), (0, .016, 0), .0672)]); por = polos('#f7f3ea', .16, 0, .02, motif=[(lambda P, i: np.where(P[:, 1] > .020, np.abs(P[:, 1] - .0560) - .0016, np.where(P[:, 1] > .0085, np.abs(np.hypot(P[:, 0], P[:, 2]) - .0600) - .0012, 1.)), '#2f6a5a')])
a.tambah(bubut([(0, 0), (.0270, 0), (.0290, .0020), (.0440, .0050), (.0655, .0125), (.0672, .0140), (.0655, .0150), (.0440, .0076), (.0290, .0054), (.0270, .0062), (0, .0050)], 48, tajam=60), por); a.tambah(bubut([(0, .0060), (.0200, .0060), (.0212, .0052), (.0226, .0056), (.0232, .0085), (.0335, .0220), (.0402, .0420), (.0424, .0620), (.0420, .0634), (.0408, .0626), (.0386, .0420), (.0318, .0236), (.0200, .0125), (0, .0115)], 48, tajam=60), por); at = satuan((.92, 0, .40)); a.tambah(sapu(np.array([at * r + (0, y, 0) for r, y in haluskan_jalur([(.0398, .0535), (.0520, .0560), (.0600, .0480), (.0585, .0360), (.0480, .0270), (.0345, .0245)], 5)]), lingkaran(.0034, 9, (1., 1.35)), atas=np.cross(at, (0, 1, 0))), por, kepadatan=.7)
sd = satuan((-.55, 0, .84)); sm = np.cross(sd, (0, 1., 0)); a.tambah(sapu([sm * -.052 + sd * .034 + (0, .0165, 0), sm * -.020 + sd * .048 + (0, .0158, 0), sm * .010 + sd * .054 + (0, .0165, 0)], persegi(.0040, .0016, .0006, 1), atas=(0, 1, 0)), logam('#c8cdd1', .2), kepadatan=.5); a.tambah(ubah(bola((.0075, .0020, .0115), sisi=16, baris=9), np.stack([np.cross((0, 1., 0), sm), (0, 1., 0), sm], 1), sm * .020 + sd * .0555 + (0, .0168, 0)), logam('#c8cdd1', .2), kepadatan=.5)
RM, Y1, Y0 = .0400, .0560, .0200
def krema(P, N, px, i): r = np.hypot(P[:, 0], P[:, 2]) / RM; n = len(P); v = fbm(P / .006, 3, 4); w = campur(np.tile(lin('#8a5226'), (n, 1)), lin('#c08a4e'), ss((r - .55 + .16 * v) / .45)); return dict(warna=np.clip(w * (1 + .16 * v)[:, None], 0, 1), kasar=np.full(n, .30), logam=np.zeros(n))
n0 = len(a.L); a.tambah(bubut([(0, -.0006), (RM, -.0006), (RM, 0), (RM * .96, .0003), (0, .0004)], 40, (0, Y1, 0), tajam=70), krema, kepadatan=1.3); t = np.linspace(0, TAU_ := 2 * np.pi, 65)[:-1]; hx, hy = 16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t); HT = np.column_stack([hx, hy + 2.5]) * .00155
hati = lambda s, h: ubah(ekstrusi(HT * s, h, h * .45, n=2), np.stack([(1., 0, 0), (0, 0, -1.), (0, 1., 0)], 1), (0, Y1 + .0004 + h * .15, 0)); bs = polos('#fbf3e2', .55, 0, .03, .004); a.tambah(hati(1., .0010), bs, kepadatan=1.); a.tambah(hati(.60, .0014), polos('#d8aa72', .5, 0, .03), kepadatan=.7); a.tambah(hati(.44, .0020), bs, kepadatan=.7); a.jadi(512)
for i, j in enumerate(a.jala): j.bagian = None if i < n0 else ('isi' if i == n0 else 'busa')
GL = pakai(g, 'kiri', 'cangkir', a, tutup=dict(oposisi=-.15, ibu_mulai=(.02, .02, .02)), tulang={'isi': (None, (0, Y1, 0)), 'busa': (None, (0, Y1, 0))}); AT, AC = g.A['teko'], g.A['cangkir']
g.r.tulang('aliran', 'tangan_kanan', AT['c'] + AT['R'] @ MS * k); al = bubut([(.0036, 0), (.0030, -.25), (.0025, -.60), (.0026, -.92), (.0046, -1.)][::-1], 12, tajam=80); o.jala.append(Jala(g.r.pos['aliran'] + al.V * k, al.F, al.N, Bahan('aliran', '#fbf6ea', .15, 0.)).kaku(g.r.idx['aliran']))
def titik_(W, A_, q, p): H_ = W['tangan_' + q]; return H_[:3, :3] @ (A_['c'] + A_['R'] @ np.asarray(p, float) * k - g.r.pos['tangan_' + q]) + H_[:3, 3]
tinggi_ = lambda P: Y0 + (Y1 - Y0) * P['_kw'].get('isi', 1.); lebar_ = lambda y: np.interp(y, [.0125, .0236, .0420, .0560], [.0195, .0312, .0380, .0398]) / RM
def isi_(W, P, h=1.): y = tinggi_(P); s = max(lebar_(y) * h, .001); R = AC['R']; H_ = W['tangan_kiri'][:3, :3]; return H_ @ R @ np.diag([s, 1. if h > .02 else .01, s]) @ R.T, H_ @ R @ np.array([0, (y - Y1) * k, 0])
def aliran_(W, P):
    e = P['_kw'].get('alir', 0.); p0 = titik_(W, AT, 'kanan', MS); pm = titik_(W, AC, 'kiri', (0, tinggi_(P), 0)); pj = max(p0[1] - pm[1], .01 * k) / k; return np.diag([max(e, 1e-3), max(pj * e, 1e-3), max(e, 1e-3)]), np.zeros(3)
g.gantung['isi'] = isi_; g.gantung['busa'] = lambda W, P: isi_(W, P, P['_kw'].get('busa', 1.)); g.gantung['aliran'] = aliran_
# ---------------------------------------------------------------- pose
def tk(x=-.205, y=-.075, z=.250, Y=(-.03, 1, -.02), Z=(.16, -.04, 1.), **e): return g.ik_alat('teko', (x, y, z), Y, Z, **{**dict(siku=(-.75, -1, -.45), kaku=2.), **e})
def cg(x=.150, y=-.115, z=.300, Y=(0, 1, 0), Z=(-.34, 0, 1.), **e): return g.ik_alat('cangkir', (x, y, z), Y, Z, **{**dict(siku=(.65, -1, -.45), kaku=2.5), **e})
P0 = dasar_klip(g, dict(jari=GR, tangan=tk()), dict(jari=GL, tangan=cg()), Dj=1.14, ayun=.18, kuat=.75)
GT = np.array([.075, -.115, .335])
def tuang(th, h=.030, dz=0., **e):
    """Cerat tepat di atas tengah cangkir; th = kemiringan teko (rad), h = jarak cerat ke bibir cangkir."""
    Y = satuan((np.sin(th), np.cos(th), .02)); Z = np.array([.20, -.06, 1.]); Z = satuan(Z - (Z @ Y) * Y); X = np.cross(Y, Z); mu = GT + (-.085 * (1 - ss((th - .15) / .6)), .063 + h, dz); return g.pose(P0, tangan_kiri=cg(*GT), tangan_kanan=tk(*(mu - X * MS[0] - Y * MS[1]), Y=Y, Z=Z, siku=tuple(lerp((-.75, -1, -.45), (-1, -.65, -.35), ss(th / 1.2)))), **{**dict(kepala=(.24, .10, .05), leher=(.06, 0, 0), badan=(.06, 0, 0), dada=(.03, 0, 0), pandang=(.04, -.16)), **e})
D = 8.6; ks = [(0, P0), (1.35, tuang(.25, .050)), (1.95, tuang(.62, .045)), (2.55, tuang(.98, .036)), (3.1, tuang(1.04, .032, .007)), (3.55, tuang(1.07, .030, -.007)), (4.0, tuang(1.10, .026, .006)), (4.45, tuang(1.13, .022, -.005)), (4.95, tuang(1.16, .018, .002)), (5.45, tuang(.80, .034)), (6.05, tuang(.22, .055, kepala=(.20, .12, .07))), (7.0, tuang(.12, .070, kepala=(.10, .06, .04))), (D, P0)]; f8 = g.jalur(ks)
def menuang(t):
    P = f8(t); u = float(np.clip((t - 2.75) / 2.2, 0, 1)); s0 = 1 - float(ss((t - .15) / .9)); i = .38 + .62 * s0 if t < 1.2 else .38 + .62 * (.7 * u + .3 * ss(u)); P['_kw'] = {**P['_kw'], 'alir': float(ss((t - 2.45) / .28) * ss((5.10 - t) / .22)), 'isi': i, 'busa': s0 if t < 1.2 else float(ss((t - 3.6) / 1.5))}; return g.hidup(P, t, D, .5)
g.klip('Menuang_Susu', D, menuang)
S = lambda y=-.030, **e: g.pose(P0, tangan_kiri=cg(.085, y, .455, Z=(-.22, 0, 1.)), tangan_kanan=tk(-.215, -.100, .235), **{**dict(badan=(.09, .05, 0), dada=(.05, .04, 0), kepala=(-.03, -.05, .05), kaki_kiri=dict(di=(.110, None, .060))), **e})
klip_jalur(g, 'Menyajikan', 5.2, [(0, P0), (1.25, S()), (1.75, S(kepala=(.12, -.04, .05))), (2.25, S(kepala=(-.04, -.05, .06))), (3.3, S(-.024)), (5.2, P0)], .7)
for r in g.riwayat:
    if r['tangan'] > 30: print('koreksi', r['q'], round(r['tangan']), np.round(r['sudut']))
simpan(o, 'barista', 'Barista')
