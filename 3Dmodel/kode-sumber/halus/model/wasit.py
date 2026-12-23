"""Wasit v2.0 (halus): wasit sepak bola laki-laki berkulit cokelat, kaus hijau stabilo berkerah dan bermanset hitam dengan bahu hitam,
celana pendek hitam berlis putih, kaus kaki hitam berpita hijau stabilo, sepatu hitam bersol putih, jam tangan di pergelangan kiri, dan saku dada
tempat kartu merah mengintip (semuanya cat di atas satu permukaan tubuh yang mulus). Peluit di tangan kanan dan kartu kuning di tangan kiri =
bagian kaku yang ikut tulang tangan. Posisi tangan saat meniup peluit dan mengangkat kartu dihitung dengan IK agar pas.
Tulang: 18 tulang standar. Klip: Diam, Jalan, Tiup Peluit (peluit ke mulut, tangan kiri menunjuk arah), Angkat Kartu (kartu kuning diangkat tinggi).
python3 wasit.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
from scipy import sparse
from scipy.optimize import least_squares
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from orang_umum import *
from bentuk_putar import Bubut, Kawat, Lempeng


class ModelHemat(Model):
    """Model yang hemat segitiga: pemecahan batas cat sekali untuk seluruh tubuh, tambahan hanya di area penting (mis. wajah),
    lalu titik-titik yang nyaris berimpit di batas warna disatukan (tanpa celah, garis cat tetap tajam)."""
    area = (); batas = 1.6; rapat = 3e-4; bulat = ()
    def mesh(s, res=.008, segitiga=20000, chunk=400000):
        s._lvl = 0; V, F, N, lab = super().mesh(res, segitiga, chunk)
        return V, F, N, lab
    def _perhalus_batas(s, V, F, N, res=.008):
        s._lvl += 1; C = V[F].mean(1); L = np.max([np.linalg.norm(V[F[:, i]] - V[F[:, (i + 1) % 3]], axis=1) for i in range(3)], 0)
        near = np.zeros(len(F), bool); vf = V[F].reshape(-1, 3)
        for c_ in s.cat_list:
            dc = c_['b'].d(C); dv = c_['b'].d(vf).reshape(-1, 3)
            near |= ((dv < 0) != (dc < 0)[:, None]).any(1) | ((np.abs(dc) < L * .3) & (s._lvl > 1))
        dekat = np.zeros(len(F), bool)
        for pc, pr, f in s.area: dekat |= (np.linalg.norm(C - pc, axis=1) < pr) & (L > res * f)
        near &= (L > res * s.batas) if s._lvl == 1 else dekat
        for pc, pr, f in s.bulat: near |= (np.linalg.norm(C - pc, axis=1) < pr) & (L > res * f)      # bentuk kecil: dibagi rata supaya bulat
        return s._pecah(V, F, N, near)
    def _potong_warna(s, V, F, N):
        V, F, N = super()._potong_warna(V, F, N)
        pr = cKDTree(V).query_pairs(s.rapat, output_type='ndarray')
        if len(pr):
            g = sparse.coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(V), len(V)))
            _, k = connected_components(g, directed=False); _, wakil = np.unique(k, return_index=True); F = wakil[k][F]
        F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
        pakai = np.unique(F); peta = -np.ones(len(V), int); peta[pakai] = np.arange(len(pakai))
        return V[pakai], peta[F], N[pakai]


# ---------------------------------------------------------------- IK lengan (posisi tangan dihitung agar pas pada sasaran)
def siapkan_ik(m, c):
    """Mengembalikan alat bantu: INFO tangan (pusat telapak pc, arah telapak n, arah jari d2, sisi ibu jari zf) dan fungsi ik()."""
    k = c['k']; W0 = m.W0(); iW0 = {n: np.linalg.inv(W0[n]) for n in m.names}; INFO = {}
    for sn, s in SISI.items():
        sh, el, wr, d, d2 = c['arah_lengan'][sn]; n = np.array([-s * np.cos(c['sudut_a']), -np.sin(c['sudut_a']), 0.]); zf = np.cross(n, d2); zf *= np.sign(zf[2])
        INFO[sn] = dict(pc=wr + d2 * .075 * k, n=n, zf=zf, d2=d2, wr=wr)
    LB = np.array([-2.9, -1.4, -2.7, -2.6, -1.7, -.9, -.6, -.9]); UB = np.array([.9, 1.4, 2.7, 0., 1.7, .9, .6, .9])
    def arm(sn, x): return {'lengan_atas_' + sn: (x[0], x[1], x[2]), 'lengan_bawah_' + sn: (x[3], x[4], 0.), 'tangan_' + sn: (x[5], x[6], x[7])}
    def W_dari(pose): return m.fk(gabung(pose, kerangka=c['kerangka']))
    def ik(sn, dasar, titik, target, ori, x0, w_ori=.35, reg=.03):
        """titik: daftar titik pada pose ikat; target: posisi dunia; ori: [(vektor pose ikat, vektor dunia, bobot)]"""
        nm = 'tangan_' + sn; x0 = np.asarray(x0, float)
        def res(x):
            p = dict(dasar); p.update(arm(sn, x)); M = W_dari(p)[nm] @ iW0[nm]; R, t = M[:3, :3], M[:3, 3]
            r = [12 * (R @ np.asarray(a) + t - b) for a, b in zip(titik, target)] + [w_ori * w * (R @ a - b) for a, b, w in ori] + [reg * (x - x0)]
            return np.concatenate(r)
        s = least_squares(res, np.clip(x0, LB + 1e-3, UB - 1e-3), bounds=(LB, UB)); r = res(s.x)
        print('IK %s: galat posisi %.4f m, sudut %s' % (sn, max(np.linalg.norm(r[3 * i:3 * i + 3]) / 12 for i in range(len(titik))), np.round(s.x, 2)))
        return arm(sn, s.x)
    return INFO, ik, W_dari

def campur(p0, p1, e):
    """Campuran pose (kamus sudut) tulang demi tulang; e = angka atau fungsi(nama_tulang)."""
    out = {}
    for b in set(p0) | set(p1):
        a, z = np.zeros(6), np.zeros(6); va, vz = p0.get(b, (0,)), p1.get(b, p0.get(b, (0,))); a[:len(va)] = va; z[:len(vz)] = vz
        w = e(b) if callable(e) else e; out[b] = tuple(a + (z - a) * w)
    return out


B = bahan({'kulit': '#a8744e', 'rambut': '#17110f', 'atas': '#c3df2f', 'bawah': '#23252b', 'sepatu': '#1d1e22', 'sol': '#f3f3ee', 'hitam': '#1e2026',
           'garis': '#f4f4ef', 'merah': '#d92f2b', 'kuning': '#ffd21f', 'logam': '#c9ced6', 'tali': '#d92f2b', 'jam': '#e9edf2', 'mulut': '#8a3f3a'},
          {'sepatu': .45, 'rambut': .7, 'atas': .65, 'logam': .3, 'kuning': .45, 'jam': .3, 'hitam': .6})
m = ModelHemat('Wasit', B)
c = tubuh(m, dict(tinggi_total=1.78, lengan='pendek', bawah='celana_pendek', rambut='botak', bahu_lebar=1.0, perut=.98))
k = c['k']; HC = np.array([0, 1.645, .005]) * k; kh = k
def H(x, y, z): return HC + np.array([x, y, z]) * kh
def P(x, y, z): return np.array([x, y, z]) * k
m.perhalus = 3; m.batas = 1.8; m.area = [(H(0, -.01, .09), .10 * k, .7), (P(.088, 1.30, .1), .06 * k, .8)] + [(P(s_ * .1, .409, 0), .080 * k, 1.15) for s_ in (-1, 1)] + [(c['arah_lengan'][sn][0] * .45 + c['arah_lengan'][sn][1] * .55, .065 * k, 1.2) for sn in SISI]
m.bulat = [(HC, .16 * k, 3.0)]

# ---- rambut pendek rapi (telinga terlihat)
m.tambah(elips(H(0, .058, -.022), np.array([.1215, .092, .121]) * kh), 'kepala', 'rambut', k=.012, lentur=.02)
m.tambah(elips(H(0, .000, -.056), np.array([.1125, .098, .082]) * kh), 'kepala', 'rambut', k=.015, lentur=.02)
# ---- kaus: lengan raglan hitam bermanset hijau, kerah hitam, leher, saku dan kartu merah
LA = {sn: c['arah_lengan'][sn] for sn in SISI}
for sn, s_ in SISI.items():
    sh, el, wr, d, d2 = LA[sn]; Lk = np.linalg.norm(el - sh) * .55
    def raglan(Q, s_=s_, sh=sh, d=d, Lk=Lk):
        return np.maximum.reduce([(1.432 * k - Q[:, 1]) - 1.32 * (s_ * Q[:, 0] - .062 * k), (Q - sh) @ d - Lk, .03 * k - s_ * Q[:, 0], 1.0 * k - Q[:, 1], Q[:, 1] - 1.50 * k]) * .6
    m.cat(daerah(raglan, P(-.5, 1.0, -.3), P(.5, 1.5, .3)), 'hitam')
    m.cat(daerah(lambda Q, sh=sh, d=d, Lk=Lk, s_=s_: np.maximum.reduce([np.abs((Q - sh) @ d - Lk + .009 * k) - .014 * k, np.linalg.norm(Q - sh - d * Lk, axis=1) - .09 * k]), P(-.5, 1.0, -.3), P(.5, 1.5, .3)), 'atas')
m.cat(elips(P(0, 1.462, .030), np.array([.086, .078, .135]) * k), 'hitam')
m.cat(elips(P(0, 1.480, .030), np.array([.070, .075, .120]) * k), 'kulit')
m.cat(kotak(P(.088, 1.292, .12), np.array([.074, .062, .10]) * k, .010 * k), 'hitam')                 # saku dada
m.cat(kotak(P(.088, 1.292, .12), np.array([.064, .052, .10]) * k, .007 * k), 'atas')
m.cat(kotak(P(.088, 1.336, .12), np.array([.044, .030, .10]) * k, .004 * k), 'merah')                  # kartu merah mengintip
m.cat(kotak(P(.088, 1.3205, .12), np.array([.074, .0065, .10]) * k), 'hitam')
# ---- celana pendek hitam berlis putih, kaus kaki, sepatu
yh = .60 * k
for sn, s_ in SISI.items():
    m.cat(daerah(lambda Q, s_=s_: np.maximum.reduce([yh - Q[:, 1], Q[:, 1] - .99 * k, np.abs(Q[:, 0] - s_ * .1 * k) - .1 * k]), P(s_ * .1 - .13, .5, -.2), P(s_ * .1 + .13, 1.05, .2)), 'bawah')
    m.cat(daerah(lambda Q, s_=s_: np.maximum.reduce([np.abs(Q[:, 2] + .002 * k) - .0115 * k, .10 * k - s_ * Q[:, 0], s_ * Q[:, 0] - .22 * k, yh - Q[:, 1], Q[:, 1] - .985 * k]), P(s_ * .15 - .15, .5, -.1), P(s_ * .15 + .15, 1.05, .1)), 'garis')
kaus_kaki(m, c, atas=.43, bahan='hitam')
m.cat(daerah(lambda Q: np.abs(Q[:, 1] - .409 * k) - .0215 * k, P(-.3, .3, -.3), P(.3, .5, .3)), 'atas')          # pita atas kaus kaki
m.cat(daerah(lambda Q: np.abs(Q[:, 1] - .070 * k) - .040 * k, P(-.4, .0, -.4), P(.4, .2, .4)), 'sepatu')                        # kerah sepatu menutup mata kaki
m.cat(daerah(lambda Q: Q[:, 1] - .024 * k, P(-.4, -.1, -.4), P(.4, .1, .4)), 'sol')
# ---- jam tangan (cat) di pergelangan kiri
sh, el, wr, d, d2 = c['arah_lengan']['kiri']
m.cat(kapsul(wr - d2 * .040 * k, wr - d2 * .030 * k, .05 * k), 'hitam')

INFO, ik, W_dari = siapkan_ik(m, c)
for sn in SISI: m.bulat.append((INFO[sn]['pc'], .075 * k, 2.8))
# muka jam: di sisi luar pergelangan kiri
_n = INFO['kiri']['n']; jm = Bubut(B, [(0., 0., 'hitam'), (.0165 * k, 0., 'hitam'), (.0175 * k, .003 * k, 'hitam'), (.0165 * k, .0062 * k, 'hitam'), (.0138 * k, .0068 * k, 'jam'), (.007 * k, .0074 * k, 'jam'), (0., .0076 * k, 'jam')],
                                  c=wr - d2 * .035 * k - _n * .0335 * k, sumbu=-_n, sisi=24); m.pasang(jm, 'lengan_bawah_kiri')

# ---- peluit (tangan kanan): dijepit ibu jari dan telunjuk, corong menghadap sisi ibu jari
I = INFO['kanan']; zf, n_, d2_ = I['zf'], I['n'], I['d2']
u_ = 1.3 * k                                    # skala peluit (sedikit diperbesar agar terlihat)
cp = I['pc'] + zf * .058 * k + n_ * .010 * k + d2_ * .002 * k; Rp = np.stack([n_, d2_, np.cross(n_, d2_)], 1)
ar = zf; UJUNG = cp + ar * .056 * u_ + n_ * .0085 * u_
pl = Bagian(B, res=.0011, segitiga=2200); pl.perhalus = 1
pl.tambah(silinder(cp - d2_ * .0105 * u_, cp + d2_ * .0105 * u_, .0175 * u_, .0035 * u_), None, 'logam', k=.002)                                     # ruang bola
Rk = np.stack([n_, d2_, ar], 1)
pl.tambah(kotak(cp + ar * .030 * u_ + n_ * .0085 * u_, np.array([.0150, .0185, .054]) * u_, .004 * u_, Rk), None, 'logam', k=.006)                      # corong tiup
pl.kurang(kotak(cp + ar * .020 * u_ + n_ * .0190 * u_, np.array([.010, .0125, .0085]) * u_, .0015 * u_, Rk), k=.0015)                                  # lubang suara
pl.cat(daerah(lambda Q: np.maximum(np.abs((Q - cp) @ d2_) - .0045 * u_, np.abs(np.linalg.norm((Q - cp) - np.outer((Q - cp) @ d2_, d2_), axis=1) - .0175 * u_) - .003 * u_)), 'merah')
m.pasang(pl, 'tangan_kanan')
# tali peluit: lengkung kecil dari ruang bola ke sekeliling telapak
pcr = I['wr'] - d2_ * .004 * k
lk = [pcr + (n_ * np.cos(a) + zf * np.sin(a)) * .0395 * k + d2_ * .004 * k * np.sin(a) for a in np.linspace(0, 2 * np.pi, 25)]
tl = Kawat(B, 'tali', .0030 * k, sisi=8); tl.tambah_jalur(np.array(lk), tutup=True); m.pasang(tl, 'tangan_kanan')                                   # gelang tali peluit

# ---- kartu kuning (tangan kiri): terjepit di ujung jari, menghadap arah telapak
J = INFO['kiri']; zj, nj, dj = J['zf'], J['n'], J['d2']; Rj = np.stack([nj, dj, zj], 1)
kp = J['pc'] + dj * .092 * k + nj * .006 * k + zj * .004 * k
sdt = [(np.pi / 2 * q + np.pi / 2 * t, cx, cy) for q, (cx, cy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))) for t in np.linspace(0, 1, 5)]
kl = np.array([(cx * (.040 - .006) + .006 * np.cos(a), cy * (.058 - .006) + .006 * np.sin(a)) for a, cx, cy in sdt]) * k
m.pasang(Lempeng(B, 'kuning', kl, kp, np.stack([np.cross(dj, nj), dj, nj], 1), 0., .0022 * k, n_tepi=5), 'tangan_kiri')

# ---------------------------------------------------------------- pose dan klip
def tenang():                                    # pose Diam tanpa ayunan napas (dasar perhitungan IK)
    p = {b: (0., 0., 0.) for b in m.names if b != 'akar'}
    for sn, s in SISI.items():
        for a, v in (('lengan_atas_', (0, 0, -s * .40)), ('lengan_bawah_', (-.16, 0, 0)), ('tangan_', (0, 0, -s * .04))): p[a + sn] = v
    return p
T0 = tenang()
# Tiup peluit: ujung corong tepat di bibir, sisi ibu jari menghadap wajah, jari mengarah ke kiri atas
PT = dict(T0); PT.update({'badan': (-.03, 0, 0), 'kepala': (.03, .0, 0), 'pinggul': (0, 0, 0)})
M_ = W_dari(PT)['kepala'] @ np.linalg.inv(m.W0()['kepala']); mulut = M_[:3, :3] @ H(0, -.0585, .1245) + M_[:3, 3]
PT.update(ik('kanan', PT, [UJUNG], [mulut], [(I['zf'], np.array([.52, .22, -.83]), 1.), (I['d2'], np.array([.25, .87, .42]), 1.)], [-1.0, .2, .1, -2.2, .2, 0, 0, 0]))
sm = c['arah_lengan']['kiri'][0]
tuju = sm + np.array([.53, .03, .19]) * k
PT.update(ik('kiri', PT, [J['pc']], [tuju], [(J['d2'], np.array([.93, .05, .36]), 1.), (J['n'], np.array([-.30, -.55, .78]), .8)], [-.6, 0, 1.1, -.1, 0, 0, 0, 0]))
# Angkat kartu: tangan kiri lurus ke atas, muka kartu menghadap depan
PA = dict(T0); PA.update({'badan': (-.04, .06, -.03), 'kepala': (-.06, .06, 0)})
PA.update(ik('kiri', PA, [J['pc']], [sm + np.array([.09, .545, .10]) * k], [(J['d2'], np.array([-.02, 1., .06]), 1.), (J['n'], np.array([0., -.05, 1.]), 1.2)], [-.9, .3, 2.2, -.2, .4, 0, 0, 0]))

def E_(t, a, b, c_, d_): return float(ss((t - a) / (b - a)) * ss((d_ - t) / (d_ - c_)))
def tiup(D=4.6):
    def fn(t):
        ek = E_(t, .15, 1.15, 3.3, 4.45); el = E_(t, .75, 1.75, 3.2, 4.3); eb = E_(t, .1, 1.2, 3.3, 4.5)
        p = campur(pose_diam(t * 4. / D), PT, lambda b: ek if b.endswith('kanan') and b.startswith(('lengan', 'tangan', 'bahu')) else (el if b.endswith('kiri') and b.startswith(('lengan', 'tangan', 'bahu')) else eb))
        w = E_(t, 1.25, 1.45, 2.85, 3.1)                   # tiupan: badan sedikit bergetar dan dada mengembang
        add = {'badan': (-.035 * w, 0, 0), 'bahu_kanan': (0, 0, 0), 'kepala': (.012 * w * np.sin(2 * np.pi * 2.5 * t), 0, 0)}
        add['lengan_atas_kiri'] = (0, 0, .05 * np.sin(2 * np.pi * 1.0 * (t - 1.75)) * E_(t, 1.75, 2.0, 2.9, 3.2))
        return gabung(p, add, kerangka=c['kerangka'])
    return ('Tiup Peluit', D, fn, False)

def angkat(D=4.4):
    def fn(t):
        e = E_(t, .15, 1.35, 3.0, 4.25); eb = E_(t, .1, 1.3, 3.0, 4.3)
        p = campur(pose_diam(t * 4. / D), PA, lambda b: e if b.endswith('kiri') and b.startswith(('lengan', 'tangan', 'bahu')) else eb)
        g = np.sin(2 * np.pi * 1.1 * (t - 1.45)) * E_(t, 1.45, 1.8, 2.7, 3.05)
        add = {'lengan_bawah_kiri': (-.10 * g, 0, 0), 'badan': (.012 * g, 0, 0), 'bahu_kiri': (0, 0, .12 * e)}
        return gabung(p, add, kerangka=c['kerangka'])
    return ('Angkat Kartu', D, fn, False)

if __name__ == '__main__':
    print(tulis_glb(os.path.join(sys.argv[1], 'wasit.glb'), m, [diam(c), jalan(c), tiup(), angkat()], ground=(['kaki_kanan', 'kaki_kiri'], c['y_kaki']),
                    res=.0058, segitiga=6500, info={'nama': 'Wasit', 'versi': '2.0', 'kategori': 'profesi'}))
