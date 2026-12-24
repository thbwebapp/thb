"""Kuda: bay (cokelat, surai hitam), garis putih di muka, satu kaus kaki putih. Klip: Diam, Jalan, Lari, Meringkik, Merumput."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from kuda_dasar import *
c0, c1, htm, pth = lin('#8a4a25'), lin('#5f2f17'), lin('#17120f'), lin('#efe9df')
def warna(h, P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .22, 3, 11); w = campur(np.tile(c0, (n, 1)), c1, np.clip((y - 1.18) * 1.6 + .25 + .35 * v, 0, 1)); w = campur(w, lin('#a8693c'), np.clip((1.0 - y) * 2.2, 0, 1) * (y > .72) * .6 * (np.abs(z + .05) < .55)); w = campur(w, htm, ss((.70 - y + .10 * v) / .22) * (z < .8) * .96); s_, dy, kepala = moncong(h, P); mc = ss((s_ - .80 + .05 * v) / .14) * kepala; w = campur(w, lin('#2a211d'), mc * .88)
    depan = N @ np.array([0, .69, .72]); bl = ss((.027 - .010 * np.sin(s_ * 8) + .008 * v + .003 * derau(P / .006, 5) - np.abs(x)) / .006) * kepala * ss((depan - .45) / .2) * ss((s_ - .26) / .05) * ss((.90 - s_) / .05); w = campur(w, pth, bl); w = campur(w, pth, ss((.36 + .02 * v - y) / .015) * (z < -.3) * (x > 0)); w = campur(w, lin('#0c0909'), lubang_hidung(P) * .9 * kepala)
    return dict(warna=w, kasar=np.where(mc > .5, .62, .58), bulu=1 - .7 * mc)
h = bangun('Kuda', warna, telinga_warna=lambda P, N, px, info: campur(np.tile(c1, (len(P), 1)), htm, ss((P[:, 1] - 1.97) / .05))); batang_ekor(h, cat_tanduk('#1b1512', sk=.01, kasar=.8)); h.rakit(1536, 1024)
rg = np.random.default_rng(4); cr = h.lr; T_, A_ = [], []; NS = 130; m = len(cr.pusat)          # surai, jambul, ekor
for i in range(NS): k = (.10 + .87 * i / (NS - 1)) * (m - 1); a = min(int(k), m - 2); p = lerp(cr.pusat[a], cr.pusat[a + 1], k - a) + cr.ats[a] * lerp(cr.jari[a, 1], cr.jari[a + 1, 1], k - a) * .97; T_.append(p + (rg.uniform(-.010, .012), 0, 0)); A_.append(satuan(cr.ats[a] * .8 + np.array([.95 + .3 * rg.random(), 0, 0])))
j = jumbai(T_, A_, .24 + .09 * rg.random(NS), .046, '#1b1512', n=6, lengkung=np.where(np.arange(NS) % 5 == 0, 1.0, .92), seed=5, acak=.16, warna2='#2c211b'); W = h.tl_(j.V); W[:, h.r.idx['kepala']] += 2 * ss((j.V[:, 1] - 1.78) / .08) * W.sum(1); j.J, j.W = empat(W / W.sum(1, keepdims=True)); h.jala.append(j)
j = jumbai([(rg.uniform(-.022, .022), 1.898, .955) for _ in range(12)], [(rg.uniform(-.25, .25), -.05, 1) for _ in range(12)], .19, .030, '#1b1512', n=5, lengkung=.85, seed=6, jatuh=(0, -1, .75)); h.jala.append(j.kaku(h.r.idx['kepala']))
jl = np.array([h.r.pos[n] for n in h.ne]); T_, A_, L_ = [], [], []
for i in range(96): u = rg.random() ** 1.8 * 1.5; k = min(int(u), 1); p = lerp(jl[k], jl[k + 1], u - k) + rg.normal(size=3) * .012; a = rg.uniform(0, TAU); T_.append(p); A_.append((.30 * np.cos(a), -.55, -.9 + .3 * np.sin(a))); L_.append(.72 + .16 * rg.random() - .12 * u)
j = jumbai(T_, A_, L_, .040, '#17120f', n=7, lengkung=.98, seed=7, acak=.13, warna2='#2a1f19', profil=([0, .15, .5, .85, 1], [.7, 1, 1, .7, .15])); j.J, j.W = empat(h.ruas_bobot(h.ne, (0, .55, -.95), .5)(j.V)); h.jala.append(j)
gerak(h)
def ringkik(t, u, R, T): e = jendela(t, .9, 3.6, .3); R['rahang'] = rotx(.075 * e * (.6 + .4 * np.sin(TAU * 5 * t))); R['kepala'] = R.get('kepala', np.eye(3)) @ euler((0, 0, .05 * e * np.sin(TAU * 5 * t))); R.update(gab(gelombang(h.ne, t, 5., .12, 1, 3, .4, 1.5)))
tl = {'telinga_kiri': (-.4, 0, 0), 'telinga_kanan': (-.4, 0, 0)}
h.klip_kunci('Meringkik', 5., [(0, {}), (.8, {'leher1': .06, 'leher2': .05, 'kepala': .10, 'T:pinggul': (0, 0, -.02)}), (1.3, {'leher1': -.20, 'leher2': -.15, 'leher3': -.06, 'kepala': -.20, 'pinggul': (-.03, 0, 0), **tl}), (3.4, {'leher1': -.18, 'leher2': -.16, 'leher3': -.06, 'kepala': -.14, 'pinggul': (-.03, 0, 0), **tl}), (4.2, {'leher1': .05, 'kepala': .10}), (5., {})], extra=ringkik)
merumput(h); h.simpan('kuda')
