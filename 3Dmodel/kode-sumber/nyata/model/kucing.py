"""Kucing rumah: oranye belang (tabby), dada dan kaki putih, mata hijau. Klip: Diam, Jalan, Lari, Duduk, Mengeong."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from kucing_dasar import *
kn, tua, pt = lin('#d08a45'), lin('#8f4a1c'), lin('#f1ebe0')
pj = lorong([((.80, -.64), .1, .1), ((.79, -.40), .1, .1), ((.775, -.05), .1, .1), ((.785, .25), .1, .1), ((.86, .45), .1, .1), ((.95, .62), .1, .1), ((1.02, .76), .1, .1)], n=80)
def belang(P):
    x, y, z = P.T; s, a, b = posisi_lorong(pj, P); w = .05 * fbm(P / .14 + (np.sign(x) * 3)[:, None], 2, 4); ph = (s * 1.52 + w + .08 * np.abs(b)) / .118; t = np.cos(TAU * ph) * .8 + .5 * fbm(P / .05, 3, 8) + .9 * ss((.05 - np.abs(x)) / .04) * (N_ > .5) - .9 * ss((.70 - y) / .1) * 0; k = (y < .60); ph2 = (y + .02 * fbm(P / .09, 2, 14)) / .095; t2 = np.cos(TAU * ph2) * .8 + .4 * fbm(P / .05, 3, 5) - .2; m = ss((.62 - y) / .08); return t * (1 - m) + t2 * m
def warna(h, P, N, px, info):
    global N_
    N_ = N[:, 1]; x, y, z = P.T; n = len(P); v = fbm(P / .16, 3, 11); w = campur(np.tile(kn, (n, 1)), lin('#e0ab70'), np.clip(.2 - N[:, 1] * .4 + .2 * v, 0, .7)); g = belang(P); kp = (z > .74) & (y > .74)
    if kp.any():
        Q = P[kp]; q = (Q - h.r.pos['kepala']) / h.ks + np.array([0, 1.005, .735]); X, Y, Z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; d = np.cos(TAU * (X + .10 * (1.09 - Y)) / .030) * ss((Y - 1.055) / .01) * ss((.92 - Z) / .02) - .1; c = (np.cos(TAU * ((Y - .97) + .25 * (Z - .8)) / .042) - .1) * ss((X - .080) / .01) * ss((.92 - Z) / .02); g[kp] = np.maximum(d, c)
    w = campur(w, tua, ss((g - .12) / .30) * .85); pr = np.maximum(ss((-N[:, 1] - .15 + .1 * v) / .3) * (y < .80), ss((.17 + .02 * v - y) / .02)); dd = ss((z - .40 + .04 * v) / .06) * ss((.80 + .02 * v - y) / .06) * ss((.13 - np.abs(x)) / .04) * ss(N[:, 2] / .3 + .5); pr = np.maximum(pr, dd * (y > .45))
    if kp.any(): m = np.maximum(ss((.968 - Y + .006 * v[kp]) / .012) * ss((Z - .895) / .02), ss((.925 - Y) / .015)); bl = ss((.010 + .012 * np.clip((1.03 - Y) / .06, 0, 1) - X) / .005) * ss((1.055 - Y) / .02) * ss((Z - .90) / .02); pr[kp] = np.maximum(m, bl)
    w = campur(w, pt, np.clip(pr, 0, 1))
    if kp.any(): w[kp] = lingkar_mata(h, Q, w[kp], '#4a2a16')
    return w
hw = dict(pj=.118, lebar=[(0, .098), (.3, .102), (.65, .062), (.9, .024), (1, .006)], cekung=[(0, 3.2), (.4, 2.2), (1, 1.0)], arah=(.30, 1, .02), hadap=(.45, .10, 1), lentik=.04)
h = bangun('Kucing', warna, bulu=dict(sk=.0050, kontras=.36, relief=.0014), ks=1.34, mcg=.66, mata_=dict(tutup=.36, bawah=.26, miring=.24), telinga_=hw, badan_=1.18, kaki_=.88, leher_=1.02, dada_=.3, belikat=.75, iris='#9db33c', pupil='celah', r_mata=.0255, cakar=(.013, .0032), ekor_r=.026, ekor_pj=.95, hidung='#c77f7a', gigi=.55, segitiga=12000, dalam_warna='#d8a79a', kelopak='#6b3f1f', kumis_pj=.20, pipi=.92, telinga_warna=lambda P, N, px, info: np.tile(kn * .85, (len(P), 1)))
ce = h.cat_ekor[0]
def cat_e(P, N, px, info): r = ce(P, N, px, info); s, _, _ = posisi_lorong(h.et, P); g = np.cos(TAU * s * 11) + .4 * fbm(P / .05, 2, 3); w = campur(campur(np.tile(kn, (len(P), 1)), tua, ss(g / .4 + .3) * .85), pt, ss((s - .90) / .04)); r['warna'] = w * (.80 + .4 * helai_bulu(P, 1, .005))[:, None]; return r
for b in h.b.L:
    if b['cat'] is ce: b['cat'] = cat_e
h.rakit(1536, 1024); gerak(h, 3., 1., .5, S=.62, S2=.9, ekor=.16)
# duduk: panggul turun, kaki belakang terlipat, badan tegak
def duduk(t, u, R, T): R.update(gab(gelombang(h.ne, t, 3., .16, 1, 1, .5, 1.4), {'ekor1': (-.10, .75, 0), 'ekor2': (0, .55, 0), 'ekor3': (0, .55, 0), 'ekor4': (0, .5, 0)}))
ds = {'T:pinggul': (0, -.50, .10), 'pinggul': -.90, 'punggung': .12, 'dada': .16, 'leher1': .18, 'leher2': .20, 'kepala': .24, 'K:bk': (.40, 0, -1.22, 0), 'K:bn': (.40, 0, -1.22, 0), 'K:dk': (-.12, 0, .05, 0), 'K:dn': (-.12, 0, .05, 0)}
h.klip_kunci('Duduk', 3., [(0, ds), (.9, {**ds, 'kepala': (.20, .22, .03), 'leher1': (.20, .10, 0), 'T:pinggul': (0, -.496, .10)}), (2., {**ds, 'kepala': (.26, -.18, -.02), 'leher1': (.20, -.08, 0)}), (3., ds)], extra=duduk, periodik=True)
def meong(t, u, R, T): e = jendela(t, .25, 1.25, .28); R['rahang'] = rotx(h.buka_mulut * (-1 + 1.25 * e) - h.rapat * (1 - e))
h.klip_kunci('Mengeong', 1.6, [(0, {}), (.45, {'leher1': -.06, 'kepala': -.16, 'ekor1': (.3, 0, 0), 'telinga_kiri': (-.1, 0, 0), 'telinga_kanan': (-.1, 0, 0)}), (1.05, {'leher1': -.06, 'kepala': (-.14, .05, 0), 'ekor1': (.3, .1, 0)}), (1.6, {})], extra=meong)
h.simpan('kucing', skala=.27)
