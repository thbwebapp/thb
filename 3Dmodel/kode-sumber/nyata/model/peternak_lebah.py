"""Peternak Lebah v3.2 (nyata): setelan pelindung krem beresleting, sarung tangan kulit kuning, sepatu bot karet, topi lebar berjaring (kerudung jaring lebah), sabuk kain;
sisiran sarang lebah penuh madu di tangan kiri (dijepit pegangan sisiran), pengasap berpuput di tangan kanan, dan beberapa lebah yang terbang di sekitarnya. Klip: Diam, Jalan, Mengasapi Sarang, Memeriksa Sisiran."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
from mesin import baut, ring, asap_bola, ke_sumbu
import io; from scipy.ndimage import gaussian_filter1d as _g1
from PIL import Image as _Im
o = Orang('Peternak Lebah', 1.61, 0, usia=.56, kulit='#bd8a63', detail=wajah(453, 'round'), seed=453, senyum=.50, bibir='#ab5a52'); rambut(o, 'bob', warna='#1b120e', topi=(1.5, .16), tebal=.95); o.B = B = Busana(o); k = B.k; w = '#e9e2cf'
cl = celana(o, w, lurus=.75, ujung=.075, longgar=.007, tenun=.09); bj = kemeja(o, w, lengan=1.90, masuk=False, y_hem=B.y_pinggul - .030 * k, lapis=[cl], saku_=(), kancing_=None, tinggi_kerah=.030, jatuh=(.006, .022), buka=2.5, ujung_lengan=.004, longgar=.017, tenun=.09, motif=[(lambda P, i: np.where(P[:, 2] > 0, np.abs(P[:, 0]) - .0042 * k, 1.), '#c79a35', .45), (lambda P, i: np.where(P[:, 2] > 0, np.maximum(np.abs(np.abs(P[:, 0]) - .0042 * k) - .0004 * k, -1), 1.), '#8a6a26')])
yk0, yk1 = o.titik_kerah[2][1], o.titik_kerah[0][1]; tempelan(o, poli_bulat([(-.0185 * k, yk1 + .001 * k), (-.0185 * k, yk0 - .030 * k), (.0185 * k, yk0 - .030 * k), (.0185 * k, yk1 + .001 * k)], .005 * k), w, .0026, .88, f=luar(o), nama='penutup_leher', angkat=.0030); kancing(o, [(0, yk0 - .018 * k)], r=.0058, warna='#b98f3a', logam_=1., f=luar(o, tempel=True))
f = luar(o); [saku(o, sg * .082 * k, B.y_dada + .030 * k, .090, .095, w, tutup=True, f=f, lancip=.0) for sg in (-1, 1)]; kancing(o, [(sg * .082 * k, B.y_dada + .010 * k) for sg in (-1, 1)], r=.0052, warna='#b98f3a', logam_=1.); sabuk(o, B.y_pinggang - .010 * k, .032, .0030, '#c9a349', gesper='#b9bfc4', f=luar(o), naik=.0010)
sepatu(o, 'bot', '#4f5b34', '#4f5b34', sol='#23261b', tali='#3d4729', tinggi=.215, kasar=.38); sarung_tangan(o, '#d8a23c', panjang=.20, tebal=.0024, kasar=.72, manset='#e6dcc2'); TP = dict(y=1.40, pinggir=2.35); kl_ = luar(o, tanpa=tuple(x['nama'] for x in o.garmen), kepala=False); [gelang(o, q_, 2.052, .024, .0068, '#d8a23c', 0., .72, f=kl_, n=30) for q_ in ('kanan', 'kiri')]; topi_ember(o, '#d9c08a', '#7a4f2c', **TP); o.rakit()
# ---------------------------------------------------------------- jaring pelindung: dari bawah pinggir topi sampai melingkar di bahu
def tekstur_jaring(n=8, s=256):
    """Ubin jaring berlubang segi enam (PNG beralfa)."""
    y, x = (np.mgrid[0:s, 0:s] + .5) / s; u, v = x * n, y * n * 1.0; j = np.floor(v); q = u + .5 * (j % 2); a, b = np.abs(q - np.floor(q) - .5), np.abs(v - j - .5); d = np.minimum(.5 - a, .5 - b); m = np.clip((.105 - d) / .05, 0, 1); im = np.zeros((s, s, 4), np.uint8); im[..., :3] = (38, 34, 30); im[..., 3] = (m * 215).astype(np.uint8); B_ = io.BytesIO(); _Im.fromarray(im, 'RGBA').save(B_, 'PNG', optimize=True); return B_.getvalue()
K = o.K; jm = K.jm; a_, b_, c_ = ukur_kepala(o, TP['y'], .22); NF, NT = 52, 15; ph = np.linspace(0, TAU_ := 2 * np.pi, NF + 1); fz = luar(o, kepala=False, tempel=True); zn = o.J['joint-neck'][2]
rt = TP['pinggir'] - .16; p0 = np.stack([np.sin(ph) * (a_ + rt), np.full(NF + 1, TP['y'] - .60), c_ + np.cos(ph) * (b_ + rt)], 1); pv = np.array([0, TP['y'] + .02, K.zt / jm]); p0 = pv + (p0 - pv) @ rotx(-.05).T; P0_ = p0 * jm + (0, K.ye, 0)
def atas_kain(x, z): y = np.linspace(o.J['joint-neck'][1] + .02 * k, B.y_dada - .08 * k, 700); d = fz(np.column_stack([np.full(700, x), y, np.full(700, z)])); i = np.argmax(d < .0035 * k); return y[i]
rx, rzf, rzb = .152 * k, .140 * k, .122 * k; q = np.stack([np.sin(ph) * rx, 0 * ph, zn + .012 * k + np.cos(ph) * np.where(np.cos(ph) > 0, rzf, rzb)], 1); yb = np.array([atas_kain(x, z) for x, _, z in q]); yb[-1] = yb[0]; yb = _g1(yb[:-1], 3.0, mode='wrap'); q[:, 1] = np.append(yb, yb[0]) + .004 * k
def ke_luar(X, h_): d = fz(X); return X + lereng(fz, X, .004 * k) * np.maximum(h_ - d, 0)[:, None]
for _ in range(4): q = ke_luar(q, .0060 * k)
q[-1] = q[0]; V, U = [], []; tt = np.linspace(0, 1, NT)
for t in tt:
    s = t ** 1.25; X = P0_ * (1 - s) + q * s; r = X - np.array([0, 0, zn]); r[:, 1] = 0; r = r / np.linalg.norm(r, axis=1, keepdims=True); X = X + r * (((.024 + .020 * np.clip(np.cos(ph), 0, 1)) * np.sin(np.pi * t) ** 1.2 + .0045 * np.sin(ph * 11 + 1.) * t ** 1.6 * (1 - t) ** .3) * k)[:, None]; X[:, 1] -= .012 * k * np.sin(np.pi * t)
    if t > .35: X = ke_luar(X, .0065 * k)
    X[-1] = X[0]; V.append(X)
V = np.array(V); L = np.linalg.norm(np.diff(V, axis=0), axis=2).mean(1); vv = np.concatenate([[0], np.cumsum(L)]); lj = .030 * k; nu = round(2 * np.pi * .185 * k / lj); UV = np.stack([np.tile(np.linspace(0, nu, NF + 1), NT), np.repeat(vv / lj, NF + 1)], 1); Vv = V.reshape(-1, 3); i, j = np.meshgrid(np.arange(NT - 1), np.arange(NF), indexing='ij'); e = (i * (NF + 1) + j).ravel(); Fv = np.vstack([np.stack([e, e + 1, e + NF + 2], 1), np.stack([e, e + NF + 2, e + NF + 1], 1)]); Nv = normal_jala(Vv, Fv); Nv = Nv if (Nv * (Vv - (0, K.ye, zn))).sum() > 0 else -Nv
fn_ = np.cross(Vv[Fv[:, 1]] - Vv[Fv[:, 0]], Vv[Fv[:, 2]] - Vv[Fv[:, 0]]); bl = (fn_ * Nv[Fv].sum(1)).sum(1) < 0; Fv[bl] = Fv[bl][:, ::-1]
def bobot_jaring(t):
    W = np.zeros((len(t), len(o.r.nama))); h_ = 1 - ss((t - .34) / .64); W[:, o.r.idx['kepala']] = h_; W[:, o.r.idx['dada']] = 1 - h_; return empat(W)
jr = Jala(Vv, Fv, Nv, Bahan('jaring', '#ffffff', .85, 0., tembus=.99, t_warna=tekstur_jaring(), dua_sisi=True), UV); jr.J, jr.W = bobot_jaring(np.repeat(tt, NF + 1)); o.jala.append(jr)
def pita_lingkar(X, r, warna, t): j = sapu(X[:-1], lingkaran(r * k, 7), tutup=True); j.bahan = Bahan('pita_jaring', warna, .8); J, W = bobot_jaring(np.array([t])); j.J, j.W = np.tile(J, (len(j.V), 1)), np.tile(W, (len(j.V), 1)); o.jala.append(j)
pita_lingkar(V[-1], .0056, '#ded4b8', 1.); pita_lingkar(V[0], .0036, '#8a6238', 0.)
g = rig_awal(o); TAU = 2 * np.pi
# ---------------------------------------------------------------- sisiran sarang: bingkai kayu, lilin bersel segi enam, lebah, pegangan penjepit
def segienam(P, s):
    u = P[:, :2] / s; r = np.array([1., 3 ** .5]); a = u % r - r / 2; b = (u - r / 2) % r - r / 2; m = (a ** 2).sum(1) < (b ** 2).sum(1); g_ = np.where(m[:, None], a, b); d = np.maximum(np.abs(g_[:, 0]) * .5 + np.abs(g_[:, 1]) * 3 ** .5 / 2, np.abs(g_[:, 0])); i = u - g_; return (.5 - d) * s, np.sin(i[:, 0] * 12.99 + i[:, 1] * 78.2) * 43758.5 % 1.
YS, HS, WS = -.205, .176, .346
def jenis_sel(P, c): """0 terbuka kosong, 1 madu mengilap, 2 madu bertutup, 3 eram bertutup"""; x, y = P[:, 0] / (WS / 2), (P[:, 1] - YS) / (HS / 2); v = fbm(P * (1, 1, 6) / .055, 3, 7); e = y * .62 + .42 * np.abs(x) ** 1.6 + .34 * v; return np.where(e > .52, 2, np.where(e > .20, 1, np.where(e + .25 * (c - .5) > -.16, 0, 3)))
SEL = .0088
def cat_sarang(P, N, px, info):
    d, c = segienam(P, SEL); jn = jenis_sel(P, c); n = len(P); f_ = fbm(P / .004, 3, 5); W_ = np.array([lin('#5b3412'), lin('#d07a12'), lin('#efd593'), lin('#c8985a')]); w_ = W_[jn] * (1 + .26 * (c - .5) + .12 * f_)[:, None]; tb = jn >= 2; dl = ss((d - .0006) / .0016); lilin = np.tile(lin('#e2b04a'), (n, 1)) * (1 + .10 * f_)[:, None]; w_ = np.where(tb[:, None], campur(w_ * .80, w_, ss(d / .0022)), campur(lilin, w_ * (.60 + .40 * ss((d - .0012) / .003))[:, None], dl)); ks = np.where(jn == 1, .72 - .60 * dl, .62); sisi = np.abs(N[:, 2]) < .6; w_ = np.where(sisi[:, None], lin('#c98f35'), w_); return dict(warna=np.clip(w_, 0, 1), kasar=np.clip(ks, .06, 1), logam=np.zeros(n))
def tg_sarang(P): d, c = segienam(P, SEL); jn = jenis_sel(P, c); return np.where(jn >= 2, .0011 * np.sqrt(np.clip(d / .0040, 0, 1)), -.0030 * ss((d - .0004) / .0014))
def lebah_(c, arah, normal, s=1., terbang=False):
    """Satu lebah kecil: perut bergelang, dada berbulu, kepala, dan dua pasang sayap. Hasil [(jala, cat)]."""
    z = satuan(arah); y = satuan(np.asarray(normal, float) - z * (np.asarray(normal, float) @ z)); R = np.stack([np.cross(y, z), y, z], 1); c = np.asarray(c, float); T = lambda p: c + R @ (np.asarray(p, float) * s); ax, p0 = R[:, 2], c
    def cp(P, N, px, i): u = ((P - p0) @ ax) / s; n = len(P); g_ = np.sin((u + .0030) / .0030 * np.pi * 1.0); w_ = campur(np.tile(lin('#e29a1e'), (n, 1)), lin('#24140a'), ss((g_ + .15) / .4)); w_ = campur(w_, lin('#24140a'), ss((-u - .0125) / .002)); return dict(warna=w_, kasar=np.full(n, .42), logam=np.zeros(n))
    em = polos('#c98a2a', .9, 0, .25, .002); ht = polos('#23150c', .4); J = [(bola((.0040 * s, .0038 * s, .0078 * s), T((0, .0036, -.0082)), 9, 6, R), cp), (bola((.0040 * s, .0040 * s, .0042 * s), T((0, .0044, .0010)), 8, 5, R), em), (bola((.0033 * s, .0030 * s, .0022 * s), T((0, .0040, .0060)), 7, 5, R), ht)]
    for sg in (-1, 1):
        for a_, l_, o_ in ((.62 if not terbang else 1.35, .0062, .0), (.40 if not terbang else 1.75, .0045, -.0012)): d_ = np.array([sg * np.sin(a_), .10 + .25 * terbang, -np.cos(a_)]); d_ = d_ / np.linalg.norm(d_); e_ = np.cross(d_, (0, 1., 0)); e_ = e_ / np.linalg.norm(e_); Rw = R @ np.stack([e_, np.cross(d_, e_), d_], 1); J.append((bola((.0024 * s, .00035 * s, l_ * s), T(np.array([sg * .0018, .0080, .0010 + o_]) + d_ * l_), 7, 4, Rw), polos('#dfe7ea', .18)))
    return J
def sisiran():
    a = Alat('sisiran', 'genggam', .0125, [kapsul((0, -.050, 0), (0, .052, 0), .0125)]); ky = kayu('#d0a468', '#8a6034', 0, .9, .6); ky1 = kayu('#d0a468', '#8a6034', 1, .9, .6); bs = logam('#aab1b7', .30, .07, kotor=.2)
    a.tambah(bubut([(0, -.058), (.0100, -.058), (.0128, -.053), (.0132, -.030), (.0122, 0), (.0130, .030), (.0136, .050), (.0118, .060), (0, .061)], 24, elips=(1., .92), acuan=(1, 0, 0), tajam=50), kayu('#a8623a', '#5c2f18', 1, .8, .42)); a.tambah([silin((0, -.082, 0), (0, -.055, 0), .0050, bevel=.0008, sisi=14), silin((0, .058, 0), (0, .0655, 0), .0062, bevel=.0015, sisi=14), balok((.118, .0075, .020), .002, 1, (0, -.0835, 0))] + [balok((.016, .034, .0032), .0010, 1, (sx * .050, -.0985, sz * .0155)) for sx in (-1, 1) for sz in (-1, 1)] + [balok((.016, .0032, .034), .0010, 1, (sx * .050, -.0850, 0)) for sx in (-1, 1)], bs, kepadatan=.7)
    a.tambah(balok((.412, .0200, .0265), .0022, 1, (0, -.1005, 0)), ky); a.tambah([balok((.0100, .196, .0245), .0018, 1, (sx * .1785, YS - .004, 0)) for sx in (-1, 1)], ky1, kepadatan=.9); a.tambah(balok((.367, .0110, .0190), .0018, 1, (0, -.3030, 0)), ky, kepadatan=.8)
    a.tambah(balok((WS, HS + .012, .0215), .0025, 1, (0, YS + .002, 0)), cat_sarang, tinggi=tg_sarang, kepadatan=1.5); r_ = np.random.default_rng(5); T_ = []
    for sz, m in ((1, 9), (-1, 6)):
        n_ = 0
        while n_ < m:
            p = np.array([r_.uniform(-.145, .145), YS + r_.uniform(-.070, .060)])
            if any(np.linalg.norm(p - t) < .030 and z_ == sz for t, z_ in T_): continue
            T_.append((p, sz)); n_ += 1; t = r_.uniform(0, TAU); [a.tambah(q_, c__, kepadatan=.9) for q_, c__ in lebah_((p[0], p[1], sz * .0118), (np.cos(t), np.sin(t), 0), (0, 0, sz), 1.18)]
    return a.jadi(832, ukuran_normal=640, ukuran_orm=320, q=78)
# ---------------------------------------------------------------- pengasap: tabung logam berpelindung kawat, tutup kerucut bermoncong, puput kulit, gagang
CT = np.array([0, -.010, .148]); RT = .046; MC = np.array([0, .158, .232])
def pengasap():
    a = Alat('pengasap', 'genggam', .0125, [kapsul((0, -.052, 0), (0, .052, 0), .0125)]); lg = logam('#b9bfc4', .24, .07, 1, kotor=.35); lg2 = logam('#8b9298', .34, .08, kotor=.35); ky = kayu('#a8623a', '#5c2f18', 1, .8, .45); a.tambah(bubut([(0, -.056), (.0105, -.056), (.0130, -.050), (.0132, -.020), (.0122, .010), (.0132, .044), (.0105, .055), (0, .056)], 24, elips=(1., .92), acuan=(1, 0, 0), tajam=50), ky); a.tambah([silin((0, y * .84, 0), (0, y * 1.07, 0), .0078, bevel=.0015, sisi=14) for y in (-.062, .062)], lg2, kepadatan=.5)
    for y in (-.062, .062): a.tambah(sapu(haluskan_jalur([(0, y * .98, -.004), (0, y * 1.02, .012), (0, y, .030), (0, y * .92, .0405)], 4), persegi(.016, .0045, .0012, 1), atas=(0, 1, 0)), lg2, kepadatan=.6)
    kp = lambda z, t: ubah(ekstrusi(poli_bulat([(-.046, -.078), (.046, -.078), (.046, .078), (-.046, .078)], .014, 4), t, .0018, n=1), None, (0, 0, z)); a.tambah(kp(.0440, .0085), ky, kepadatan=.8); a.tambah(kp(.0905, .0085), ky, tulang='tabung', kepadatan=.8)
    zz = np.linspace(.0475, .0870, 25); kf = .041 + .0042 * np.cos((zz - zz[0]) / (zz[-1] - zz[0]) * TAU * 4); a.tambah(sapu([(0, 0, z) for z in zz], poli_bulat([(-1, -1.72), (1, -1.72), (1, 1.72), (-1, 1.72)], .32, 4), skala=kf, atas=(0, 1, 0), tajam=60, ujung=False), kulit('#6b3a1f', .55), tulang='kulit_puput', kepadatan=.9)
    c = CT; T = 'tabung'; a.tambah(bubut([(0, -.088), (RT - .003, -.088), (RT, -.085), (RT, .070), (RT + .0022, .071), (RT + .0022, .078), (RT, .079)], 40, c, tajam=40), lg, tulang=T); a.tambah(bubut([(RT + .0030, .076), (RT + .0034, .086), (RT * .92, .096), (RT * .62, .128), (RT * .42, .146), (.0165, .152), (0, .152)], 40, c, tajam=46), lg, tulang=T)
    mj = haluskan_jalur([c + (0, .138, .004), c + (0, .152, .022), c + (0, .162, .050), MC], 5); a.tambah(sapu(mj, lingkaran(1., 16), skala=np.linspace(.0190, .0125, len(mj)), ujung=False), lg, tulang=T); a.tambah(ring(MC, mj[-1] - mj[-2], .0125, .0018, 20, 6), lg2, tulang=T, kepadatan=.6); a.tambah(bubut([(.0112, 0), (.006, -.004), (0, -.005)], 16, MC, mj[-1] - mj[-2], tajam=80), polos('#1b1714', .9), tulang=T, kepadatan=.5)
    a.tambah([ring(c + (0, y, 0), (0, 1, 0), RT + .0105, .0019, 32, 5) for y in (-.062, -.006, .050)] + [sapu([c + (np.sin(q_) * (RT + .0105), -.064, np.cos(q_) * (RT + .0105)), c + (np.sin(q_) * (RT + .0105), .052, np.cos(q_) * (RT + .0105))], lingkaran(.0017, 5)) for q_ in np.linspace(-2.2, 2.2, 9)] + [silin(c + (np.sin(q_) * (RT - .001), y, np.cos(q_) * (RT - .001)), c + (np.sin(q_) * (RT + .011), y, np.cos(q_) * (RT + .011)), .0017, bevel=.0003, sisi=6) for q_ in (-1.6, 0, 1.6) for y in (-.062, .050)], lg2, tulang=T, kepadatan=.45)
    a.tambah([silin((0, y, .0935), (0, y, .1040), .0085, bevel=.001, sisi=16) for y in (-.045,)] + [balok((.030, .012, .013), .002, 1, (0, y, .0990)) for y in (.040,)], lg2, tulang=T, kepadatan=.5); a.tambah(sapu(haluskan_jalur([c + (0, .100, -RT * .86), c + (0, .118, -RT * 1.02), c + (0, .134, -RT * .92), c + (0, .136, -RT * .62)], 4), lingkaran(.0024, 7)), lg2, tulang=T, kepadatan=.4); return a
GL = pakai(g, 'kiri', 'sisiran', sisiran(), miring=-.06); GR = pasang_bertulang(g, 'kanan', 'pengasap', pengasap(), {'tabung': (None, CT), 'kulit_puput': (None, (0, 0, .0445))}, 448, miring=-.06)
AK = g.A['pengasap']; Rk = AK['R']; tek = lambda P: float(P['_kw'].get('puput', 0.)); g.gantung['kulit_puput'] = lambda W, P: W['tangan_kanan'][:3, :3] @ Rk @ np.diag([1., 1., 1 - .42 * tek(P)]) @ Rk.T; g.gantung['tabung'] = lambda W, P: (W['tangan_kanan'][:3, :3], W['tangan_kanan'][:3, :3] @ Rk @ np.array([0, 0, -.0166 * tek(P)]) * g.k)
# ---------------------------------------------------------------- lebah terbang dan asap (tulang di akar, letak dihitung dari pose dunia)
NL, NA = 6, 5; bL = Benda('lebah'); [bL.tambah(q_, c__) for q_, c__ in lebah_((0, 0, 0), (0, 0, 1), (0, 1, 0), 1.35, True)]; bL.rakit(128); PL = np.array([0, 1.0, .5]) * k; PA_ = PL
for i in range(NL): n = 'lebah%d' % (i + 1); g.r.tulang(n, 'akar', PL); [o.jala.append(Jala(PL + q_.V * k, q_.F, q_.N, q_.bahan, q_.UV).kaku(g.r.idx[n])) for q_ in bL.jala]
ba = Bahan('asap', '#eceef0', 1., 0., tembus=.26)
for i in range(NA): n = 'asap%d' % (i + 1); g.r.tulang(n, 'akar', PA_); q_ = asap_bola(np.random.default_rng(i + 11), 5, .038); o.jala.append(Jala(PA_ + q_.V * k, q_.F, q_.N, ba).kaku(g.r.idx[n]))
def titik_alat(W, nama, p): A = g.A[nama]; q_ = 'tangan_' + A['q']; H = W[q_]; return H[:3, :3] @ (A['c'] + A['R'] @ np.asarray(p, float) * g.k - g.r.pos[q_]) + H[:3, 3], H[:3, :3] @ A['R']
ORB = [(.30, .10, .10, 0., .10, 1), (.24, .07, .09, 2.1, .02, -1), (.34, .12, .12, 4.0, .22, 1), (.20, .06, .08, 1.0, -.08, 1), (.28, .16, .10, 5.2, .30, -1), (.36, .08, .14, 3.2, .16, -1)]
def lebah_terbang(i):
    ax_, ay_, az_, f0, dy, arah = ORB[i]
    def pos_(t, D, c, lb): n = max(1, round(D / (2.0 + .35 * (i % 3)))); w_ = arah * TAU * n * t / D + f0; return c + np.array([ax_ * np.cos(w_), dy + ay_ * np.sin(2 * w_ + i) , .17 + az_ * np.sin(w_)]) * lb * k
    def h_(W, P):
        c, _ = titik_alat(W, 'sisiran', (0, YS, 0)); t, D = P.get('t', 0.), P.get('D', 4.); lb = 1 + .30 * float(P['_kw'].get('buyar', 0.)); p = pos_(t, D, c, lb); w_ = arah * TAU * max(1, round(D / (2.0 + .35 * (i % 3)))) * t / D + f0; v = satuan(np.array([-np.sin(w_) * arah, .25 * np.cos(2 * w_ + i), np.cos(w_) * arah])); y = satuan(np.array([0, 1., 0]) - v * v[1]); return np.stack([np.cross(y, v), y, v], 1), p - PL
    return h_
for i in range(NL): g.gantung['lebah%d' % (i + 1)] = lebah_terbang(i)
def asap_(i):
    def h_(W, P):
        c, R = titik_alat(W, 'pengasap', MC + (0, 0, -.0166 * tek(P))); t, D = P.get('t', 0.), P.get('D', 4.); kt = float(P['_kw'].get('asap', .35)); n = max(1, round(D / 2.2)); a = (t / D * n + i / NA) % 1.; s = kt * (.30 + 1.25 * a) * float(ss(a / .12) * ss((1 - a) / .45)); d = R @ satuan((0, .35, 1.)); semb = float(P['_kw'].get('sembur', 0.)); p = c + (d * (.05 + .20 * semb) * (1 - (1 - a) ** 2) + np.array([.018 * np.sin(6 * a + i), .30 * a ** 1.35 * (1 - .35 * semb), .012 * np.cos(5 * a + i)])) * k; return np.eye(3) * max(s, .001), p - PA_
    return h_
for i in range(NA): g.gantung['asap%d' % (i + 1)] = asap_(i)
# ---------------------------------------------------------------- gerak
def ss_(x, y, z, yaw=-.12, m=0., gul=0.):
    """Sisiran: yaw = putar muka sarang (rad, - = ke kanan badan), m = condong muka ke atas, gul = miring samping."""
    Z = np.array([np.sin(yaw) * np.cos(m), np.sin(m), np.cos(yaw) * np.cos(m)]); Y = satuan(np.array([np.sin(gul), np.cos(gul), 0]) - Z * (np.array([np.sin(gul), np.cos(gul), 0]) @ Z)); return g.ik_alat('sisiran', (x, y, z), Y, Z, siku=(.75, -1, -.45), kaku=2.4)
def pg_(x, y, z, yaw=.10, m=0.): Z = np.array([np.sin(yaw) * np.cos(m), np.sin(m), np.cos(yaw) * np.cos(m)]); return g.ik_alat('pengasap', (x, y, z), satuan(np.array([0, 1., 0]) - Z * Z[1]), Z, siku=(-.70, -1, -.45), kaku=2.6)
L0, R0 = ss_(.150, .010, .315), pg_(-.205, -.050, .265); P0 = dasar_klip(g, dict(jari=GR, tangan=R0), dict(jari=GL, tangan=L0), ayun=.35, kepala=(.05, .03, 0))
def A_(**e): return g.pose(P0, **e)
def klip_(nama, D, kunci_, fn_kw):
    f_ = g.jalur(kunci_)
    def fn(t): P = f_(t); P['_kw'] = {**P['_kw'], **fn_kw(t)}; return g.hidup(P, t, D, .7)
    g.klip(nama, D, fn)
la, ra = ss_(.085, .040, .345, -.62), pg_(-.185, -.030, .285, .50, .05); s1 = A_(tangan_kiri=la, tangan_kanan=ra, kepala=(.17, .10, 0), leher=(.06, .02, 0), dada=(.04, -.02, 0), badan=(.03, 0, 0), pandang=(.05, -.15)); s2 = A_(tangan_kiri=ss_(.090, .050, .350, -.66), tangan_kanan=pg_(-.180, -.075, .290, .52, .05), kepala=(.19, .08, .02), leher=(.06, .02, 0), dada=(.05, -.02, 0), badan=(.03, 0, 0), pandang=(.05, -.18)); s3 = A_(tangan_kiri=ss_(.090, .045, .350, -.58), tangan_kanan=pg_(-.190, -.005, .290, .48, .02), kepala=(.15, .12, -.02), leher=(.06, .02, 0), dada=(.04, -.02, 0), badan=(.03, 0, 0), pandang=(.05, -.12))
TP_ = (1.35, 1.95, 2.55, 3.65, 4.25); pmp = lambda t: float(sum(np.clip(1 - ((t - q_) / .26) ** 2, 0, 1) ** 2 for q_ in TP_)); klip_('Mengasapi Sarang', 6.4, [(0, P0), (.95, s1), (1.7, s1), (2.8, s2), (3.6, s3), (4.6, s3), (5.2, s1), (6.4, P0)], lambda t: dict(puput=pmp(t), asap=.35 + .85 * float(ss((t - 1.2) / .5) * ss((5.4 - t) / .9)), sembur=float(ss((t - 1.0) / .5) * ss((5.2 - t) / .9)), buyar=float(ss((t - 1.6) / 1.2) * ss((6.2 - t) / 1.2))))
rs = pg_(-.230, -.085, .235, .05); m1 = A_(tangan_kiri=ss_(.110, .140, .360, -.10, .20), tangan_kanan=rs, kepala=(.10, .16, .0), leher=(.02, .06, 0), dada=(-.02, .03, 0), badan=(-.02, 0, 0), pandang=(.10, -.15)); m2 = A_(tangan_kiri=ss_(.105, .155, .365, -.46, .16, .03), tangan_kanan=rs, kepala=(.13, .14, .09), leher=(.02, .06, .02), dada=(-.02, .03, 0), badan=(-.02, 0, 0), pandang=(.10, -.12)); m3 = A_(tangan_kiri=ss_(.120, .165, .350, .26, .10, -.03), tangan_kanan=rs, kepala=(.08, .20, -.06), leher=(.02, .06, 0), dada=(-.02, .04, 0), badan=(-.02, 0, 0), pandang=(.12, -.12)); m4 = A_(tangan_kiri=ss_(.110, .145, .360, -.12, .18), tangan_kanan=rs, kepala=(-.03, .02, .04), leher=(0, .02, 0), dada=(-.02, .02, 0), badan=(-.02, 0, 0), rahang=.03)
klip_('Memeriksa Sisiran', 7.0, [(0, P0), (1.0, m1), (1.7, m1), (2.7, m2), (3.3, m2), (4.3, m3), (4.8, m3), (5.6, m4), (6.0, m4), (7.0, P0)], lambda t: {})
bk = sorted(g.riwayat, key=lambda r: -r['tangan'])[:6]; print('koreksi terbesar:', [(r['q'], round(r['tangan']), np.round(r['sudut']).astype(int).tolist(), round(r['lebih'], 3)) for r in bk]); simpan(o, 'peternak_lebah', 'Peternak Lebah')
