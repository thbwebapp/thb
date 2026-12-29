"""Pramugari v3.2 (nyata, seragam rancangan sendiri tanpa merek): rambut bersanggul, topi bundar kecil, jas ungu tanpa kelepak berlis emas di atas blus putih, syal jingga bersimpul,
rok lurus di bawah lutut, sepatu datar hitam, papan nama; koper kabin beroda dengan gagang tarik di tangan kanan, tangan kiri bebas.
Klip: Diam, Jalan (menarik koper, rodanya berputar), Lambai, Peragaan Keselamatan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *; import busana
from hewan import TAU
o = Orang('Pramugari', 1.66, 0, usia=.46, kulit='#c48f69', detail=wajah(523, 'oval'), seed=523, senyum=.48, bibir='#b5483f'); rambut(o, 'sanggul', warna='#17100d', topi=(2.25, .16)); o.B = B = Busana(o); k = B.k; w, orn, ems = '#4d2f7c', '#e8842a', '#d9b04a'; LG = .26 * k
# ---------------------------------------------------------------- pakaian
rk = rok(o, w, y_hem=.335, kembang=.030, longgar=.007, kasar=.8, lipat=.6); bj = atasan(o, '#f3f0e8', lengan=1.905, leher=('bulat', .004), masuk=True, lapis=[rk]); yv = B.y_dada + .012 * k
lis = lambda P, i: np.where(B.aw(P) > .5, np.min([np.abs((B.lengan(P)[0] - u) * LG) for u in (1.70, 1.735)], 0) - .0034 * k, 1.)
jas(o, w, y_hem=B.y_pinggul - .010 * k, yv=yv, lengan=1.83, lapis=[bj, rk], lapel_=False, saku_=False, saku_dada=False, kancing_=ems, logam_kancing=1., n_kancing=3, kasar=.8, kembang=.014, longgar=.013, belah_belakang=False, motif=[(lis, ems, .35, .8)])
f = luar(o); [saku(o, sg * .098 * k, B.y_pinggang - .070 * k, .100, .022, w, tutup=False, f=f, bobot=B.bobot_rok, lancip=.0, nama='jas_saku', kasar=.8, motif=[(lambda P, i: np.abs(i['ab'][:, 1] - B.y_pinggang + .074 * k) - .0016 * k, ems, .35, .8)]) for sg in (-1, 1)]
# syal leher bersimpul di sisi kiri
zn = o.J['joint-neck'][2]; yk = o.J['joint-l-clavicle'][1]; f = luar(o)
def motif_syal(P, i): t = (np.arctan2(P[:, 0], P[:, 2] - zn) * .07 * k + P[:, 1]) / (.021 * k); return np.abs(t - np.round(t)) * .021 * k - .0022 * k
ks_ = kain(orn, .62, [(motif_syal, '#f8e3b4')], (), .04, k); miring_ = satuan((0, 1., .34)); Pl = keliling(o, (0, yk + .070 * k, zn + .005 * k), miring_, f, n=40, jauh=.2)      # lingkar leher miring: depan lebih rendah
js = lilit(o, [tuple(q) for q in Pl[::2]], lambda u: .044 + .003 * np.sin(u * 40), ks_, 'syal', f=f, angkat=.0026, tebal=.0042, pusat_z=zn, mulus=1.2, sinari=False)
Ps, Ns = js.jalur; c0 = int(np.argmin(np.linalg.norm((Ps - np.array([.020 * k, 0, Ps[:, 2].max()])) * (1, 0, 1), axis=1))); pk = Ps[c0] + Ns[c0] * .004 * k
[lilit(o, [(pk[0] + a * .006 * k, pk[1] - .002 * k, .2), (pk[0] + (a * .016 + .010) * k, pk[1] - .034 * k, .2), (pk[0] + (a * .026 + .018) * k, pk[1] - (.066 + .010 * a) * k, .2)], lambda u: .014 + .024 * u ** .8, ks_, 'syal_ujung', f=luar(o, tanpa=('syal_ujung',), tempel=True), angkat=.003, tebal=.0032, tutup=False, pusat_z=zn, langkah=.006) for a in (-1, 1)]
Mk = Medan().tambah([elips((0, 0, 0), (.0165 * k, .0150 * k, .0100 * k))]).geser(lambda P: .0009 * k * np.cos(P[:, 0] / (.0038 * k)) * ss((P[:, 1] / (.0150 * k)) * .5 + .7)); jk = ubah(dari_medan(Mk, .0020 * k, 700), busana.bingkai((0, 1, 0), Ns[c0]), pk); jk.J, jk.W = empat(np.repeat(B.bobot(pk[None]), len(jk.V), 0)); busana._daftar(o, 'syal_simpul', jk, ks_, kepadatan=1.4)
# papan nama, sepatu, anting, topi bundar kecil
f = luar(o, tempel=True); xn, yn = .088 * k, B.y_dada + .040 * k; tempelan(o, poli_bulat([(xn - .026 * k, yn - .0075 * k), (xn + .026 * k, yn - .0075 * k), (xn + .026 * k, yn + .0075 * k), (xn - .026 * k, yn + .0075 * k)], .0035 * k, 5), ems, .0024, .3, halus=30, angkat=.0010, motif=[(lambda P, i: np.maximum(np.abs(i['ab'][:, 0] - xn) - .018 * k, np.abs(np.abs(i['ab'][:, 1] - yn) - .0024 * k) - .0008 * k), '#3a2412')], jahit=False, f=f, nama='papan_nama', kepadatan=2.)
sepatu(o, 'datar', '#17151a', sol='#0d0c0e', kasar=.22); anting(o, '#ece6d8', .0050); jam_tangan(o, 'kiri', '#2a2026', '#f4f1e6')
K = o.K; jm = K.jm; yh = 2.30; a_, b_, c_ = ukur_kepala(o, yh, .30); t = Topi(o); hh = K.atas - yh + .62; br = [(yh, a_ - .10, b_ - .10, c_), (yh - .02, a_, b_, c_), (yh + .10, a_ + .03, b_ + .03, c_), (yh + hh * .55, a_ * .985, b_ * .985, c_), (yh + hh * .90, a_ * .95, b_ * .95, c_), (yh + hh, a_ * .88, b_ * .88, c_), (yh + hh * 1.03, a_ * .5, b_ * .5, c_), (yh + hh * 1.03, a_ * .1, b_ * .1, c_)]
t.tambah(kulit_topi(o, br, 56, miring=-.16), kain(w, .8, [(lambda P, i: np.abs(P[:, 1] - K.ye - (yh + .26) * jm + (P[:, 2] - K.zt) * -.16) - .065 * jm, ems)], (), .06, jm / .031)); t.pasang_(384); o.rakit()
g = rig_awal(o)
# ---------------------------------------------------------------- koper kabin: asal = tengah gagang, +Y = sepanjang gagang, +X = ke bawah (arah badan koper), +Z = ke arah penarik
LX, RW, ZC = .935, .027, -.062                                                       # gagang ke lantai, jari-jari roda, pusat badan koper terhadap gagang
XW = LX - RW; ZW = ZC + .078; X0, X1, YK, YR = .365, .892, .172, .088                # letak badan koper, setengah lebar, letak tabung gagang
def koper_roda(warna='#e58a2c'):
    a = Alat('koper', 'genggam', .0118, [kapsul((0, -.055, 0), (0, .055, 0), .0118)]); al, hj = logam('#c3c8cd', .24, .06, 0), polos('#23252a', .5, .05, .04, .01)
    a.tambah(sapu(haluskan_jalur([(.075, -YR, 0), (.035, -YR, 0), (.006, -YR + .010, 0), (0, -.060, 0), (0, 0, 0), (0, .060, 0), (.006, YR - .010, 0), (.035, YR, 0), (.075, YR, 0)], 5), persegi(.0215, .0235, .0090, 3), atas=(0, 0, 1)), karet('#1d1f23', .62)); a.tambah([silin((.070, sg * YR, 0), (X0 + .03, sg * YR, 0), .0070, bevel=.001, sisi=14) for sg in (-1, 1)] , al); a.tambah([silin((.215, sg * YR, 0), (X0 + .03, sg * YR, 0), .0092, bevel=.0015, sisi=16) for sg in (-1, 1)], al)
    xm, h_ = (X0 + X1) / 2, X1 - X0; al_ = lambda P: ss((np.abs(P[:, 2] - ZC) - .085) / .012) * ss((YK - .040 - np.abs(P[:, 1])) / .012) * ss((h_ / 2 - .052 - np.abs(P[:, 0] - xm)) / .015)
    alur = lambda P: -.0060 * al_(P) * ss((np.cos(P[:, 1] / .0440 * TAU) + .30) / .45) - .0040 * np.exp(-((P[:, 2] - ZC) / .0032) ** 2)
    def ct(P, N, px, i): n = len(P); v = fbm(P / .06, 3, 4); c = np.tile(lin(warna), (n, 1)) * (1 + .05 * v)[:, None]; s = np.abs(P[:, 2] - ZC); c = campur(c, lin('#2b2521'), topeng(s - .0062, px, 1.3)); c = campur(c, lin('#c9ccd0'), topeng(s - .0016, px, 1.3) * (np.abs((P[:, 0] + P[:, 1]) / .004 % 1 - .5) < .3)); return dict(warna=np.clip(c, 0, 1), kasar=np.clip(np.where(s < .006, .7, .34) + .04 * v, 0, 1), logam=np.zeros(n))
    a.tambah(balok((h_, YK * 2, .226), .046, 6, (xm, 0, ZC)), ct, kepadatan=1., tinggi=alur)
    a.tambah([sapu(haluskan_jalur([(X0 + .006, -.055, ZC - .030), (X0 - .014, -.047, ZC - .030), (X0 - .018, -.030, ZC - .030), (X0 - .018, .030, ZC - .030), (X0 - .014, .047, ZC - .030), (X0 + .006, .055, ZC - .030)], 4), persegi(.020, .011, .004, 2), atas=(0, 0, 1)), sapu(haluskan_jalur([(xm - .055, YK - .003, ZC - .040), (xm - .047, YK + .017, ZC - .040), (xm - .030, YK + .021, ZC - .040), (xm + .030, YK + .021, ZC - .040), (xm + .047, YK + .017, ZC - .040), (xm + .055, YK - .003, ZC - .040)], 4), persegi(.020, .011, .004, 2), atas=(0, 0, 1))], hj, kepadatan=.8)
    a.tambah(ubah(balok((.034, .026, .012), .004, 2), None, (xm - .02, -YK - .0005, ZC)), hj); a.tambah([balok((.016, .062, .034), .006, 2, (X0 + .004, sg * YR, -.004)) for sg in (-1, 1)], hj, kepadatan=.7)
    for sy in (-1, 1):
        for sz in (-1, 1): a.tambah([balok((.030, .034, .040), .007, 2, (XW - .024, sy * .128, ZC + sz * .078)), balok((.030, .0045, .030), .0015, 1, (XW - .006, sy * .128 - .0160, ZC + sz * .078)), balok((.030, .0045, .030), .0015, 1, (XW - .006, sy * .128 + .0160, ZC + sz * .078))], hj, kepadatan=.6)
    n0 = len(a.L)
    for sz in (1, -1): a.tambah([ubah(bubut([(.006, -.0105), (RW - .004, -.0105), (RW, -.0070), (RW, .0070), (RW - .004, .0105), (.006, .0105)], 24, tajam=40, tutup=True), None, (XW, sy * .128, ZC + sz * .078)) for sy in (-1, 1)], polos('#33363c', .55, 0, .05, .01, motif=[(lambda P, i, sz=sz: np.abs(np.hypot(P[:, 0] - XW, P[:, 2] - ZC - sz * .078) - .0125) - .0022, '#c9ced3', .3, .7), (lambda P, i, sz=sz: np.maximum(np.abs(((np.arctan2(P[:, 0] - XW, P[:, 2] - ZC - sz * .078) / TAU * 5) % 1) - .5) * .02 - .003, np.hypot(P[:, 0] - XW, P[:, 2] - ZC - sz * .078) - .0190), '#c9ced3', .3, .7)]), kepadatan=1.2)
    a.jadi(768); 
    for i, j in enumerate(a.jala): j.bagian = 'koper' if i < n0 else ('roda_depan' if i < n0 + 2 else 'roda_belakang')
    return a
GR = pakai(g, 'kanan', 'koper', koper_roda(), lepas=True, tulang={'koper': (None, (0, 0, 0)), 'roda_depan': ('koper', (XW, 0, ZW)), 'roda_belakang': ('koper', (XW, 0, ZC - .078))}); A = g.A['koper']
M0 = np.array([[0, 1., 0], [-1., 0, 0], [0, 0, 1.]]); PK = np.array([-.372, LX, .095])                                    # koper tegak: +X alat ke bawah; letak gagang saat koper berdiri
def koper_(W, P):
    """Koper berdiri di sisi badan (mengikuti goyangan kecil tangan), ditinggal berdiri (lepas = 1), atau miring diseret dengan dua roda tepat di lantai (seret = 1)."""
    kw = P.get('_kw', {}); y0 = g.tinggi_tapak(W); H = W['tangan_kanan']; p0 = H[:3, :3] @ (A['c'] - g.r.pos['tangan_kanan']) + H[:3, 3]
    if kw.get('seret'): h_ = (p0[1] - y0) / k - RW; L_ = np.hypot(XW, ZW); th = np.arccos(np.clip(h_ / L_, -1, 1)) + np.arctan2(ZW, XW); return rotx(th) @ M0 @ A['R'].T, np.zeros(3)
    e = float(kw.get('lepas', 0.)); p1 = np.array([p0[0], y0 + LX * k, p0[2]]) * (1 - e) + np.array([PK[0] * k, y0 + LX * k, PK[2] * k]) * e; return M0 @ A['R'].T, p1 - p0
g.gantung['koper'] = koper_
for n in ('roda_depan', 'roda_belakang'): g.gantung[n] = lambda W, P: W['koper'][:3, :3] @ putar(A['R'][:, 1], P.get('_kw', {}).get('gelinding', 0.))
# ---------------------------------------------------------------- gerak
pg = lambda x=PK[0], y=PK[1], z=PK[2], **e: g.ik_alat('koper', (x, y, z), (1, 0, 0), ruang='dunia', **{**dict(telapak=(0, -.62, -.70), jari=(0, -.70, .66), siku=(-.55, -.35, -1)), **e})
kiri = dict(depan=.05, samping=.13, siku=.22, pronasi=.05); P0 = g.pose(jari_kanan=GR, tangan_kanan=pg(), lengan_kiri=kiri, kaki_kanan=dict(di=(-.092, None, -.012)), kaki_kiri=dict(di=(.094, None, .020)), kepala=(-.02, .04, .01))
g.diam(4.4, kuat=.7, **{n: v for n, v in P0['_kw'].items()})
def tarik(u): w_ = 2 * np.pi * u; return dict(jari_kanan=GR, tangan_kanan=g.ik_alat('koper', (-.262 - .004 * np.cos(w_), -.485 + .006 * np.cos(2 * w_), -.235 + .012 * np.cos(w_)), (1, 0, 0), telapak=(0, -.10, -1), jari=(0, -1, -.15), siku=(-.5, -.1, -1)), seret=1, gelinding=-TAU * 2 * u)
g.jalan(1.12, kuat=.78, pegang=tarik)
g.lambai(2.8, sisi='kiri', dasar=P0)
bk = lambda q: g.genggaman(q, (.03, .06, .04), (.03, .06, .04), (.05, .08, .05), (.08, .12, .06), (.10, .12, .10), renggang=(.03, .0, -.02, -.05), oposisi=.05)
def D_(x, y, z, buka=0., **e):
    """Kedua tangan terbuka datar: buka 0 = lurus ke depan dada, 1 = terentang ke samping menunjuk pintu keluar."""
    a = {}
    for q, sg in SISI.items(): a['tangan_' + q] = dict(di=(sg * x, y, z), telapak=(-sg * (1 - buka), -.35 - .45 * buka, .55 * buka), jari=(sg * (.05 + 1.1 * buka), .06, 1. - .82 * buka), siku=(sg * .7, -1, -.25)); a['jari_' + q] = bk(q)
    return g.pose(P0, **{**a, **e})
lp = g.pose(P0, jari_kanan=g.genggaman('kanan', (.35, .45, .25), (.38, .48, .26), (.42, .52, .28), (.46, .56, .30), (.05, .10, .10)), tangan_kanan=pg(y=PK[1] + .035, z=PK[2] - .015)); D = 8.
ks = [(0, P0), (.45, lp), (1.15, D_(.150, .020, .330, 0., kepala=(-.02, 0, 0))), (1.55, D_(.150, .030, .360, .0, kepala=(-.03, 0, 0))), (2.15, D_(.460, .095, .360, .55, kepala=(-.02, -.12, 0))), (2.65, D_(.700, .125, .100, 1., kepala=(-.02, -.28, 0))), (3.35, D_(.705, .130, .095, 1., kepala=(-.02, -.30, 0))), (3.95, D_(.460, .090, .360, .55, kepala=(-.02, 0, 0))), (4.45, D_(.150, .030, .360, .0, kepala=(-.03, .04, 0))), (5.05, D_(.460, .095, .360, .55, kepala=(-.02, .16, 0))), (5.55, D_(.700, .125, .100, 1., kepala=(-.02, .30, 0))), (6.15, D_(.705, .130, .095, 1., kepala=(-.02, .28, 0))), (6.85, D_(.260, -.060, .260, .25, kepala=(-.02, .05, 0))), (7.45, lp), (D, P0)]; fk = g.jalur(ks)
def peraga(t): P = fk(t); P['_kw'] = {**P0['_kw'], 'lepas': float(ss((t - .05) / .3) * ss((D - .05 - t) / .3))}; return g.hidup(P, t, D, .5)
g.klip('Peragaan Keselamatan', D, peraga)
for r in g.riwayat:
    if r['tangan'] > 30: print('koreksi', r['q'], round(r['tangan']), np.round(r['sudut']))
simpan(o, 'pramugari', 'Pramugari')
