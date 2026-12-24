"""Harimau: oranye bergaris hitam, perut dan pipi putih. Klip: Diam, Jalan, Lari, Mengaum."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from kucing_dasar import *
kn, tua, pt, htm = lin('#c97a2c'), lin('#a85a1c'), lin('#ece4d6'), lin('#17100c')
pj = lorong([((.80, -.64), .1, .1), ((.79, -.40), .1, .1), ((.775, -.05), .1, .1), ((.785, .25), .1, .1), ((.86, .45), .1, .1), ((.95, .62), .1, .1), ((1.02, .76), .1, .1)], n=80)
def loreng(P):
    """Garis harimau: runcing, bercabang, melingkari badan dan kaki."""
    x, y, z = P.T; s, a, b = posisi_lorong(pj, P); S = s * 1.52; q = np.stack([x * 0, y, z], 1); w = .055 * fbm(q / .16 + (np.sign(x) * 3)[:, None], 2, 4) + .020 * fbm(P / .05, 2, 9); ph = (S + w + .10 * np.abs(b) * (S < .5)) / .098; t = np.cos(TAU * ph) - 1.2 * ss((.045 - s) / .02); k = np.round(ph); r = np.stack([k * 7.31, np.sign(x) * 5.7, 0 * k], 1); pj_ = .45 + .55 * derau(r, 3); tb = np.clip(1.05 - np.abs(b - .03) / (.15 + .10 * pj_), -1, 1); lebar = .30 + .34 * np.clip(tb, 0, 1); g = t - 1 + lebar * 1.25 * np.clip(tb * 2.2, 0, 1); belah = np.exp(-((ph - k) / .035) ** 2) * ss((derau(r + 9, 5) - .05) / .1) * ss((.10 - np.abs(b)) / .05); g = g - 1.2 * belah * .35
    kd = (y < .60) & (z > -.02); kb = ((y < .62) & (z <= -.02)); phk = (y + .030 * fbm(P / .09, 2, 14) + .25 * np.where(z > 0, z - .32, z + .55) * np.where(kb, 1, .4)) / .078; gk = np.cos(TAU * phk) - .52 + .35 * fbm(P / .12, 2, 6) - .75 * ss((.26 - y) / .10) - np.where(kd, .25, 0); m = np.where(z > -.02, ss((.60 - y) / .06), ss((.66 - y) / .08)); return g * (1 - m) + gk * m
def warna(h, P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .16, 3, 11); w = campur(np.tile(kn, (n, 1)), tua, np.clip((N[:, 1] - .2) * .6 + .15 * v, 0, .55)); dalam = ss((-N[:, 0] * np.sign(x) - .35) / .35) * (y < .60); pr = np.maximum(ss((-N[:, 1] - .10 + .06 * v) / .35) * (y < .80), dalam * .85); w = campur(w, pt, pr); w = campur(w, lin('#dba46a'), ss((.24 - y) / .2) * .5 * (1 - pr))
    kp = (z > .78) & (y > .78); s, a, b = posisi_lorong(h.kep, P); g = loreng(P); g = np.where(kp, -1., g)
    if kp.any():
        Q = P[kp]; X = np.abs(Q[:, 0]); Y, Z = Q[:, 1], Q[:, 2]; m = np.maximum.reduce([ss((.962 - Y + .012 * v[kp]) / .014) * ss((Z - .90) / .04), ss((.915 - Y) / .02), ss((X - .070) / .02) * ss((1.000 - Y) / .03) * ss((.93 - Z) / .03)]); w[kp] = campur(w[kp], pt, m); wk = lingkar_mata(h, Q, w[kp], '#17100c', '#efe6d6'); w[kp] = wk
        # garis dahi (melengkung) dan pipi
        r = np.hypot(X * 1.15, (Y - .93) * 1.0); d = np.cos(TAU * (r + .006 * fbm(Q / .03, 2, 3)) / .0235) - .45; d = np.where((Y > 1.055) & (Z < .90), d - .5 * ss((.010 - X) / .006), -1); c = np.cos(TAU * (X * .55 + (Y - .92) * .95 + (Z - .8) * .55 + .008 * fbm(Q / .03, 2, 5)) / .034) - .52; c = np.where((X > .068) & (Z < .905) & (Y < 1.055), c, -1); al = np.exp(-(((X - .052) / .016) ** 2 + ((Y - 1.064) / .0045) ** 2)) * 2 - 1; g[kp] = np.maximum.reduce([d, c, np.where(Z > .85, al, -1)]); tt = np.zeros(len(Q))
        for q in range(3): yy = .944 + .010 * q; zz = .985 + .012 * np.round((Z - .985) / .012); tt = np.maximum(tt, np.exp(-(((Y - yy) ** 2 + (Z - zz - .004 * (q % 2)) ** 2) / .0022 ** 2)) * (X > .030) * (Z < 1.032))
        w[kp] = campur(w[kp], htm, tt * .7)
    return campur(w, htm, ss(g / .10 + .5) * .97)
def telinga_l(P, N, px, info): c = np.array([.082, 1.135, .77]); d = np.linalg.norm(P * np.sign(P[:, :1]) ** [1, 0, 0] - c, axis=1); return campur(np.tile(htm, (len(P), 1)), pt, ss((.020 - d) / .006))
h = bangun('Harimau', warna, bulu=dict(sk=.0024, kontras=.26), leher_=1.12, badan_=1.04, kaki_=1.14, r_mata=.0180, iris='#c7a13a', brewok=1., telinga_warna=telinga_l, ekor_r=.026, ekor_pj=1.05, hidung='#b5736a', segitiga=16000)
def cat_e(P, N, px, info): r = h.cat_ekor[0](P, N, px, info); s, _, _ = posisi_lorong(h.et, P); g = np.cos(TAU * (s * 13 + .10 * fbm(P / .05, 2, 3))) - .45 + 1.6 * ss((s - .93) / .04); w = campur(campur(np.tile(kn, (len(P), 1)), pt, ss((s - .45) / .4) * .7), htm, ss(g / .12 + .5)); r['warna'] = w * (.85 + .3 * helai_bulu(P, 1, .0024))[:, None]; return r
for b in h.b.L:
    if b['cat'] is h.cat_ekor[0]: b['cat'] = cat_e
h.rakit(1536, 1024); gerak(h, 3., 1.5, .7)
def aum(t, u, R, T): e = jendela(t, .60, 2.0, .22); q = np.sin(TAU * 9 * t) * e; R['rahang'] = rotx(h.buka_mulut * (-1 + 2.6 * e) - h.rapat * (1 - e) + .012 * q); R['kepala'] = R.get('kepala', np.eye(3)) @ euler((.006 * q, .006 * np.sin(TAU * 7 * t) * e, 0))
tl = {'telinga_kiri': (-.35, 0, .25), 'telinga_kanan': (-.35, 0, -.25)}
h.klip_kunci('Mengaum', 2.6, [(0, {}), (.45, {'leher1': .10, 'leher2': .06, 'kepala': .08, 'dada': .03}), (.85, {'leher1': -.12, 'leher2': -.08, 'kepala': -.12, 'dada': -.03, 'T:pinggul': (0, 0, .02), 'ekor1': (.15, 0, 0), **tl}), (1.8, {'leher1': -.10, 'leher2': (-.08, .10, 0), 'kepala': -.08, 'dada': -.03, 'T:pinggul': (0, 0, .02), 'ekor1': (.15, .1, 0), **tl}), (2.6, {})], extra=aum)
h.simpan('harimau')
