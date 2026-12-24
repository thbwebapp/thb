"""Singa jantan bersurai. Klip: Diam, Jalan, Lari, Mengaum, Menerkam."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from kucing_dasar import *
kn, tr, pt, gl = lin('#b98a4e'), lin('#d9b98a'), lin('#e9dcc4'), lin('#7f5a30')
def warna(h, P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .16, 3, 11); w = np.tile(kn, (n, 1)) * (1 + .08 * v)[:, None]; w = campur(w, gl, np.clip((N[:, 1] - .35) * .7, 0, .35)); pr = ss((-N[:, 1] - .05) / .7) * (y < .80); w = campur(w, tr, pr * .8); w = campur(w, tr, ss((.30 - y) / .25) * .35)
    s, a, b = posisi_lorong(h.kep, P); kp = (z > .80) & (y > .78); m = ss((.965 - y + .02 * v) / .02) * kp * ss((z - .90) / .04); w = campur(w, pt, m * .9); dg = ss((.912 - y) / .02) * kp * ss((z - .84) / .04); w = campur(w, pt, dg * .8); w = np.where(kp[:, None], lingkar_mata(h, P, w, terang='#e8d6b4'), w); tt = np.zeros(n)
    for r in range(3): yy = .944 + .010 * r; zz = .985 + .012 * np.round((z - .985) / .012); tt = np.maximum(tt, np.exp(-(((y - yy) ** 2 + (z - zz - .004 * (r % 2)) ** 2) / .0022 ** 2)) * (np.abs(x) > .030) * (z < 1.032))
    lh = ss((z - .40) / .10) * ss((.80 - z) / .05) * (y > .50); w = campur(w, lin('#4a2d18'), lh * .9); return campur(w, lin('#2a1a10'), tt * kp * .75)
h = bangun('Singa', warna, leher_=1.15, badan_=1.06, kaki_=1.16, r_mata=.0185, telinga_warna=lambda P, N, px, info: campur(np.tile(kn, (len(P), 1)), lin('#33241a'), .55), ekor_pj=1.0, segitiga=14000); h.rakit(1536, 1024)
# surai: berlapis dari belakang ke depan
rg = np.random.default_rng(3); T_, A_, L_, C_, C2 = [], [], [], [], []; cr = lorong([((.80, .34), .150, .20, .22), ((.915, .54), .135, .165, .20), ((.985, .68), .118, .130, .155), ((1.018, .765), .112, .100, .120), ((1.022, .825), .108, .086, .100)], n=50); m = len(cr.pusat); T0 = satuan_baris(np.gradient(cr.pusat, axis=0))
for r in range(11):
    u = r / 10; k = u * (m - 1); a = min(int(k), m - 2); c = lerp(cr.pusat[a], cr.pusat[a + 1], k - a); jr = lerp(cr.jari[a], cr.jari[a + 1], k - a); nt = 26 if r < 10 else 24
    for i in range(nt):
        th = TAU * (i + .5 * (r % 2) + rg.uniform(-.25, .25)) / nt; sx, cy = np.sin(th), np.cos(th); d = np.array([1, 0, 0]) * sx * jr[0] + cr.ats[a] * cy * (jr[1] if cy > 0 else jr[2]); 
        if r == 0 and cy > .2: continue
        p = c + d * .90; o = satuan(d); T_.append(p); f = u ** 1.5; A_.append(o * (.75 + .5 * u) - T0[a] * (.85 - .75 * u) + np.array([0, -.35 * (1 - cy) * .5, 0])); L_.append((.20 + .07 * rg.random()) * (1 - .38 * f) * (1 + .35 * max(-cy, 0) * (1 - f))); w = lerp(lin('#3d2414'), lin('#9a6430'), np.clip(f * 1.15 + rg.uniform(-.12, .12), 0, 1)); C_.append(w); C2.append(w * .55)
j = jumbai(T_, A_, np.array(L_), .058, C_, n=4, lengkung=.62, seed=5, acak=.22, warna2=C2, profil=([0, .25, .65, 1], [.8, 1, .8, .10])); W = h.bobot_medan(h.kulit_[0].medan, j.V, .05); tb = h.r.idx; W[:, tb['rahang']] = 0
for q in ('kanan', 'kiri'): W[:, tb['bahu_' + q]] *= .4; W[:, tb['lengan_atas_' + q]] = 0
j.J, j.W = empat(W / np.maximum(W.sum(1, keepdims=True), 1e-9)); h.jala.append(j)
ux = h.ujung_ekor; ax = satuan(ux - h.r.pos['ekor5']); T_ = [ux - ax * rg.uniform(0, .07) + rg.normal(size=3) * .006 for _ in range(26)]; j = jumbai(T_, [ax + rg.normal(size=3) * .35 for _ in range(26)], .13, .034, '#33200f', n=4, lengkung=.35, seed=8, acak=.2, warna2='#1a110a'); h.jala.append(j.kaku(tb['ekor5']))
gerak(h)
def aum(t, u, R, T): e = jendela(t, .55, 1.85, .22); q = np.sin(TAU * 9 * t) * e; R['rahang'] = rotx(h.buka_mulut * (-1 + 2.6 * e) - h.rapat * (1 - e) + .012 * q); R['kepala'] = R.get('kepala', np.eye(3)) @ euler((.006 * q, .006 * np.sin(TAU * 7 * t) * e, 0))
h.klip_kunci('Mengaum', 2.4, [(0, {}), (.40, {'leher1': .10, 'leher2': .06, 'kepala': .10, 'dada': .03}), (.80, {'leher1': -.14, 'leher2': -.10, 'kepala': -.16, 'dada': -.03, 'T:pinggul': (0, 0, .02), 'telinga_kiri': (-.25, 0, .15), 'telinga_kanan': (-.25, 0, -.15), 'ekor1': (.15, 0, 0)}), (1.6, {'leher1': -.10, 'leher2': -.10, 'kepala': -.10, 'dada': -.03, 'T:pinggul': (0, 0, .02), 'telinga_kiri': (-.25, 0, .15), 'telinga_kanan': (-.25, 0, -.15), 'ekor1': (.15, .1, 0)}), (2.4, {})], extra=aum)
def terkam(t, u, R, T): e = jendela(t, .45, 1.15, .15); R['rahang'] = rotx(h.buka_mulut * (-1 + 2.2 * e) - h.rapat * (1 - e))
q0 = {'T:pinggul': (0, -.13, -.10), 'pinggul': .02, 'leher1': .22, 'leher2': .10, 'kepala': -.20, 'ekor1': (.10, .25, 0), 'K:dk': (.06, 0, 0, 0), 'K:dn': (-.05, 0, 0, 0)}
h.klip_kunci('Menerkam', 1.6, [(0, {}), (.35, q0), (.48, {'T:pinggul': (0, .02, .10), 'pinggul': -.32, 'punggung': -.08, 'leher1': .05, 'kepala': .16, 'ekor1': (.3, 0, 0), 'K:dk': (.22, .30, .5, .5), 'K:dn': (.18, .26, .5, .5), 'K:bk': (-.04, 0, .15, .2), 'K:bn': (-.06, 0, .15, .2)}), (.72, {'T:pinggul': (0, .20, .32), 'pinggul': -.10, 'dada': .06, 'leher1': -.06, 'kepala': .06, 'ekor1': (.55, 0, 0), 'K:dk': (.62, .36, -.25, -.2), 'K:dn': (.56, .40, -.25, -.2), 'K:bk': (.02, .16, .5, .6), 'K:bn': (-.03, .14, .5, .6)}), (.95, {'T:pinggul': (0, .02, .34), 'pinggul': .16, 'dada': .04, 'leher1': .10, 'kepala': -.10, 'ekor1': (.2, 0, 0), 'K:dk': (.46, 0, 0, 0), 'K:dn': (.38, 0, 0, 0), 'K:bk': (.46, .10, .2, .3), 'K:bn': (.40, .08, .2, .3)}), (1.15, {'T:pinggul': (0, -.08, .20), 'leher1': .14, 'kepala': -.10, 'K:dk': (.26, 0, 0, 0), 'K:dn': (.20, 0, 0, 0), 'K:bk': (.24, 0, 0, 0), 'K:bn': (.20, 0, 0, 0)}), (1.6, {})], extra=terkam)
h.simpan('singa')
