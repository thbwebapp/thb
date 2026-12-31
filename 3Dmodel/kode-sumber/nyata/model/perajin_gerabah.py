"""Perajin gerabah v3.2 (nyata): kerudung merah bata, tunik hijau lumut berlengan panjang, celemek kanvas bernoda tanah liat dengan saku berisi butsir kayu,
rok panjang cokelat; vas tanah liat berhias pita, tumpal, dan ukel di telapak kiri, kuas hias di tangan kanan. Klip: Diam, Jalan, Menghias, Memeriksa, Lambai."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *; from scipy.interpolate import PchipInterpolator
o = Orang('Perajin Gerabah', 1.58, 0, usia=.56, berat=.56, kulit='#b3805a', detail=wajah(523, 'round'), seed=523, senyum=.45, bibir='#a85a50'); o.B = B = Busana(o); k = B.k
# ---------------------------------------------------------------- pakaian
liat = lambda s, sk=.050, amb=.36: (lambda P, i: (amb - fbm(P / (sk * k) + 5.1 * s, 4, 21 + s)) * .030 * k)      # percikan dan usapan tanah liat
rk = rok(o, '#4c352a', y_hem=.10, kembang=.075, seed=6); y0 = B.y_pinggul - .10 * k; bj = atasan(o, '#73804f', lapis=[rk], lengan=1.93, tebal_lengan=.0050, y_hem=y0, longgar=.020, kembang=.022, bobot=B.bobot_rok, motif=batik(o, '#8d9a66', '#5d6a3e', .052)[1:3])
kv = '#b9966a'; nd = [(liat(1, .040, .50), '#94634a', .95), (liat(2, .026, .54), '#d6c3a6', .95)]; celemek(o, kv, tali='#7a5434', lebar=.40, lebar_dada=.24, y_bawah=B.y_sela - .19 * k, saku_=False, kasar=.93, motif=nd, leher=False); f = luar(o, tempel=True); bw = lambda P: B.bobot_rok(P)
saku(o, 0, B.y_pinggang - .075 * k, .250, .130, '#a98459', f=f, bobot=bw, lancip=.0, nama='celemek_saku', kasar=.93, motif=nd + [(lambda P, i: np.abs(np.abs(i['ab'][:, 0]) - .0016 * k) - .0006 * k, '#7a5434')])
sepatu(o, 'datar', '#4a3020', sol='#2c1d14'); f0_ = luar(o, kepala=False); kerudung(o, '#a9523c', panjang=.075, f=lambda P: f0_(P) - .0095 * k * ss((B.y_dada + .125 * k - P[:, 1]) / (.10 * k)) * ss((P[:, 2] - .02 * k) / (.05 * k)) * ss((.165 * k - np.abs(P[:, 0])) / (.05 * k))); o.rakit(); g = rig_awal(o)      # kerudung jatuh longgar di atas dada celemek
# ---------------------------------------------------------------- vas: berputar sendiri di atas telapak (tulang 'vas_putar')
PV = haluskan_jalur([(.0400, 0), (.0440, .004), (.0560, .022), (.0720, .050), (.0780, .078), (.0715, .106), (.0530, .130), (.0385, .146), (.0345, .158), (.0375, .170), (.0480, .180)], 3); rv = lambda h: np.interp(h, PV[:, 1], PV[:, 0]); HV = .180
def hias(P, N, px, info):
    """Tanah liat bakar dengan lukisan engobe putih dan cokelat tua; bagian atas belum selesai dihias."""
    h, a = P[:, 1], np.arctan2(P[:, 2], P[:, 0]); r = np.hypot(P[:, 0], P[:, 2]); n = len(P); v, q = fbm(P / .018, 4, 3), derau(np.stack([h / .0016, 0 * h, 0 * h], 1), 5); w = np.tile(lin('#b8623a'), (n, 1)) * (1 + .20 * v + .07 * q)[:, None]; luar_ = (N[:, 0] * P[:, 0] + N[:, 2] * P[:, 2] > -.0005 * 0) & ((h < .176) | (N[:, 1] < .3)); pt, ck = lin('#f1e6cc'), lin('#3d231a'); L = []
    L.append((np.abs(h - .1085) - .0016, pt)); L.append((np.abs(h - .1125) - .0009, ck)); L.append((np.abs(h - .0465) - .0016, pt)); L.append((np.abs(h - .0425) - .0009, ck))
    u = a / TAU_ * 14; s = np.abs(u - np.round(u)) * 2; t = (.0425 - h) / .024; L.append((np.maximum((s - (1 - t)) * .010, h - .0410), pt)); L.append((np.maximum((s - (.55 - t)) * .010, h - .0410), ck))                       # tumpal terbalik di kaki
    m = 7; b = (a / TAU_ * m) % 1. - .5; x, y = b * TAU_ * .0755 / m, h - .0775; e = np.hypot(x, y); th = np.arctan2(y, x); sp = np.abs(((e / .0062 - th / TAU_) % 1.) - .5) * .0062 - .0013; L.append((np.where(e < .0205, sp, 1.), pt)); x2 = (np.abs(b) - .5) * TAU_ * .0755 / m; L.append((np.minimum(np.hypot(x2, y) - .0036, np.minimum(np.hypot(x2, y - .013) - .0022, np.hypot(x2, y + .013) - .0022)), pt)); L.append((np.hypot(x2, y) - .0016, ck))   # ukel dan titik
    u = a / TAU_ * 18; s = np.abs(u - np.round(u)) * 2; L.append((np.hypot((s) * .5 * TAU_ * .060 / 18, h - .1190) - .0022, pt))
    for d, c in L: w = campur(w, c * (1 + .06 * v)[:, None] if np.ndim(c) == 1 else c, topeng(np.where(luar_, d, 1.), px, 1.4))
    return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.80 + .06 * v, .3, 1), logam=np.zeros(n))
TAU_ = 2 * np.pi; a = Alat('vas', 'telapak', .0440, [silinder((0, .001, 0), (0, .018, 0), .0445)]); pd = np.vstack([[(0, 0)], PV, [(.0494, HV + .0014), (.0490, HV + .0034), (.0470, HV + .0036)], [(rv(h) - .0050, h) for h in (.172, .160, .148, .132, .108, .078, .050, .024)], [(.0400, .007), (0, .006)]])
a.tambah(bubut(pd, 56, tajam=55), hias, kepadatan=1.2, tinggi=lambda P: .00045 * np.sin(P[:, 1] / .0032 * 2.2 + .6 * np.sin(np.arctan2(P[:, 2], P[:, 0]))) + .0003 * derau(P / .004, 4)); a.jadi(640)
for j in a.jala: j.bagian = 'vas_putar'
GL = pakai(g, 'kiri', 'vas', a, tutup=dict(oposisi=-.15, ibu_mulai=(.02, .02, .02)), tulang={'vas_putar': (None, (0, 0, 0))}); AV = g.A['vas']
g.gantung['vas_putar'] = lambda W, P: W['tangan_kiri'][:3, :3] @ AV['R'] @ roty(P['_kw'].get('vas', 0.)) @ AV['R'].T
kw_ = kuas('#f1e6cc', .215); kw_.r = .0042; GR = pakai(g, 'kanan', 'kuas', kw_, lepas=True); GR['kelingking2_kanan'] = GR['kelingking2_kanan'] @ putar(g.sj['kelingking2_kanan'][0], -.05); GR['jari_tengah1_kanan'] = GR['jari_tengah1_kanan'] @ putar(g.sj['jari_tengah1_kanan'][0], .015); UJ = .086                                     # letak ujung bulu kuas pada sumbu alat
# ---- butsir kayu di saku celemek
b = Benda('butsir'); b.tambah(bubut([(0, -.060), (.0030, -.058), (.0042, -.040), (.0040, .030), (.0034, .046), (0, .047)], 12), kayu('#c99b62', arah=1)); b.tambah(sapu([(0, .044, 0), (.0050, .054, 0), (.0062, .066, 0), (0, .074, 0), (-.0062, .066, 0), (-.0050, .054, 0)], lingkaran(.0009, 6), tutup=True), logam('#b9bfc5', .25)); b.tambah(ubah(bubut([(0, -.060), (.0032, -.058), (.0046, -.030), (.0036, .036), (.0060, .050), (.0052, .066), (.0016, .078), (0, .078)], 12, elips=(1., .45)), rotz(-.10), (.020, .002, 0)), kayu('#8a5a33', arah=1)); b.rakit(192); S = muka(o, luar(o, tempel=True), [(-.060 * k, B.y_pinggang - .085 * k)])[0]; tempel_benda(g, b, 'pinggul', S + np.array([0, -.028, -.0060]) * k, rotx(.06))
# ---------------------------------------------------------------- pose
def vs(x=.130, y=-.120, z=.300, Y=(0, 1, 0), Z=(-.34, 0, 1.), **e): return g.ik_alat('vas', (x, y, z), Y, Z, **{**dict(siku=(.65, -1, -.45), kaku=2.5), **e})
KN = g.ik_alat('kuas', (-.150, -.045, .330), (.62, -.54, .57), telapak=(.93, -.20, .24), jari=(-.22, .08, .97), siku=(-.8, -1, -.3)); P0 = dasar_klip(g, dict(jari=GR, tangan=KN), dict(jari=GL, tangan=vs()), Dj=1.16, ayun=.16, kuat=.72)
CV = np.array([.050, -.125, .345])
def ks(h=.078, d=0., th=.38, **e):
    """Ujung kuas menyentuh dinding vas pada tinggi h (m); d = jarak ujung dari dinding; th = arah titik sentuh dari sisi kanan ke depan."""
    n = np.array([-np.cos(th), 0, np.sin(th)]); T_ = CV + np.array([0, h, 0]) + n * (rv(h) + d); y = satuan((.85, -.49, -.17)); return g.pose(P0, tangan_kiri=vs(*CV), tangan_kanan=g.ik_alat('kuas', T_ - y * UJ, y, telapak=(.88, -.09, -.46), jari=(.46, -.05, .89), siku=(-1, -.75, -.15)), **{**dict(kepala=(.23, .07, .05), leher=(.07, 0, 0), badan=(.04, 0, 0), dada=(.03, .02, 0), pandang=(.02, -.16)), **e})
D = 8.4; kj = [(0, P0), (1.10, ks(.080, .030)), (1.45, ks(.080, .0005))]; t = 1.45
for i in range(8): t += .30; kj.append((t, ks(.080 + (.012 if i % 2 == 0 else -.010), .0005))); t += .28; kj.append((t, ks(.080 + (.010 if i % 2 == 0 else -.012) * .2, .0008, kepala=(.23, .07 + .02 * np.sin(i), .05 + .015 * np.cos(i)))))
kj += [(t + .45, ks(.085, .040)), (t + 1.05, ks(.085, .060, kepala=(.14, .04, .10))), (D, P0)]; fh = g.jalur(kj); PT = PchipInterpolator([0, 1.4, t, t + .9, D], [0, 0, TAU_ * .80, TAU_, TAU_])
def menghias(x): P = fh(x); P['_kw'] = {**P['_kw'], 'vas': -float(PT(x))}; return g.hidup(P, x, D, .5)
g.klip('Menghias', D, menghias)
def pr(y=.045, z=.390, x=.075, **e): return g.pose(P0, tangan_kiri=vs(x, y, z, Z=(-.22, 0, 1.), siku=(.75, -1, -.30)), **{**dict(kepala=(.02, .10, .08), dada=(-.03, .03, 0), pandang=(.04, -.02)), **e})
DM = 6.6; fm = g.jalur([(0, P0), (1.2, pr()), (2.3, pr(.055, kepala=(.0, .12, -.05))), (3.4, pr(.050, kepala=(.04, .09, .09))), (4.3, pr(.045, .380, kepala=(.10, .10, .04))), (4.75, pr(.045, .380, kepala=(-.02, .08, .06))), (DM, P0)]); PM = PchipInterpolator([0, .9, 4.6, 5.4, DM], [0, 0, TAU_ * .92, TAU_, TAU_])
def memeriksa(x): P = fm(x); P['_kw'] = {**P['_kw'], 'vas': -float(PM(x))}; return g.hidup(P, x, DM, .7)
g.klip('Memeriksa', DM, memeriksa)
# melambai: kuas dicelupkan ke dalam vas, tangan kanan yang kosong melambai, lalu kuas diambil lagi
Yt = satuan((.20, -1, .16)); Zt = np.array([-.30, 0, 1.]); Zt = satuan(Zt - (Zt @ Yt) * Yt); TT = np.array([-.012, .196, -.010]); SK = (-1, -.5, -.1); KP = g.pose(P0, tangan_kiri=vs(.060, -.150, .320), kepala=(.18, .06, 0), badan=(.03, 0, 0), dada=(.03, .06, 0), pandang=(0, -.12)); g.titip('kuas', 'vas', np.stack([np.cross(Yt, Zt), Yt, Zt], 1), TT); n0 = len(g.riwayat)
E_ = g.pose(KP, tangan_kanan=g.ke_titipan('kuas', KP, telapak=(.28, -.80, -.52), jari=(.76, -.13, .63), siku=SK)); del g.riwayat[n0:]; W_ = g.r.fk(E_['R'], E_['T']); g.titip('kuas', 'vas', (W_['tangan_kiri'][:3, :3] @ AV['R']).T @ W_['tangan_kanan'][:3, :3] @ g.A['kuas']['R'], TT)      # arah titipan = arah alami tangan yang menaruhnya
lambai_titip(g, 'kuas', 'kanan', P0, KP, pra=(-.01, .10, 0), arah=dict(siku=SK))
for r in g.riwayat:
    if r['tangan'] > 30: print('koreksi', r['q'], round(r['tangan']), np.round(r['sudut']))
simpan(o, 'perajin_gerabah', 'Perajin Gerabah')
