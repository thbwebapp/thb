"""Centaurus pemanah: badan kuda cokelat, badan atas manusia berbaju hijau memegang busur. Klip: Diam, Jalan, Lari."""
import sys, os; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from kuda_dasar import *
from orang_dasar import *
from inti import Jala, Rangka, Tm, tulis_glb
# ---- badan atas manusia
o = Orang('Centaurus', 1.70, 1, kulit='#ab7850', detail=wajah(21, 'square'), seed=21); rambut(o, 'belah'); o.B = Busana(o)
celana(o, '#5a3520', lurus=.7); kemeja(o, '#2f7a4a'); sabuk(o); o.rakit(); N_BADAN = len(o.jala)
def busur():
    a = Alat('busur', 'genggam', .0135, [kapsul((0, -.08, 0), (0, .08, 0), .0135)]); y = np.linspace(-.58, .58, 40); p = np.stack([y * 0, y, -.17 * (np.abs(y) / .58) ** 2], 1)
    j = sapu(p, lingkaran(1., 10), skala=.015 - .007 * (np.abs(y) / .58), tutup=True); a.tambah(j, kayu('#8a4f22'))
    a.tambah(silin(tuple(p[0]), tuple(p[-1]), .0028, bevel=.001, sisi=8), polos('#f2ead8', .6)); return a
g = rig_awal(o); G = pakai(g, 'kiri', 'busur', busur().jadi(256)); g.diam(4., jari_kiri=G); g.jalan(pegang=dict(jari_kiri=G), lengan=.35)
# ---- badan kuda tanpa leher dan kepala
c0, c1, htm = lin('#8a4a25'), lin('#5f2f17'), lin('#17120f')
h = Mamalia('Centaurus'); h.sigma = .035
D_ = [(.16, 1.08, .47), (.17, .90, .30), (.153, .48, .345), (.15, .175, .325), (.15, .005, .425)]; B_ = [(.13, 1.17, -.46), (.168, .89, -.30), (.145, .56, -.61), (.14, .185, -.595), (.14, .005, -.487)]
h.rangka_std((1.20, -.55), (1.24, -.15), (1.24, .22), [(1.30, .40), (1.36, .46), (1.40, .50)], (1.42, .52), (1.40, .54), [(1.405, -.765), (1.335, -.865), (1.17, -.93), (.97, -.95), (.77, -.945)], (.14, 1.36, .36), D_, B_)
M = Medan()
h.tubuh(M, [((1.21, -.62), .235, .270, .25), ((1.18, -.48), .268, .312, .27), ((1.14, -.28), .285, .325, .285), ((1.12, -.05), .30, .305, .325, 2.1), ((1.12, .16), .285, .335, .355, 2.1), ((1.13, .33), .230, .375, .355, 1.9), ((1.14, .46), .190, .31, .30)],
    [((1.24, .36), .17, .17, .20), ((1.34, .44), .165, .14, .16), ((1.42, .47), .15, .10, .13)],
    [((.150, 1.10, .44), .07, .12, .13), ((.165, .98, .37), .080, .115, .13), ((.170, .88, .335), .070, .082, .105), ((.164, .75, .338), .055, .066, .064), ((.157, .61, .343), .043, .047, .046), ((.153, .485, .346), .045, .046, .044), ((.151, .32, .334), .026, .025, .038), ((.150, .178, .325), .034, .033, .045), ((.150, .085, .372), .037, .037, .042), ((.150, .068, .380), .039, .039, .045)],
    [((.120, 1.18, -.54), .10, .20, .22), ((.145, 1.04, -.52), .115, .230, .225), ((.162, .91, -.48), .100, .195, .195), ((.157, .70, -.510), .055, .072, .082), ((.145, .555, -.602), .041, .044, .056), ((.142, .36, -.603), .028, .028, .040), ((.140, .187, -.595), .035, .034, .046), ((.140, .085, -.545), .037, .037, .042), ((.140, .068, -.537), .039, .039, .045)],
    bulat=(.17, .15), otot=[((.14, 1.32, -.52), (.13, .14, .23), (.2, 0, 0), .06, 'pinggul'), ((.165, 1.02, .26), (.075, .13, .12), (.2, 0, 0), .05, 'bahu_%s')])
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .22, 3, 11); w = campur(np.tile(c0, (n, 1)), c1, np.clip((y - 1.18) * 1.6 + .25 + .35 * v, 0, 1)); w = campur(w, htm, ss((.70 - y + .10 * v) / .22) * .96); return dict(warna=w, kasar=np.full(n, .6), bulu=np.ones(n))
cat, tg = kat_bulu(warna, sk=.0030, kontras=.30, panjang=11, relief=.0007); h.kulit(M, .0095, 13000, cat, tg, halus_bobot=10)
for c, tl in (((.150, 0, .392), 'jari_depan_%s'), ((.140, 0, -.522), 'jari_belakang_%s')): h.keras(kuku_kaki(c, .054, .062, .060, .078, mancung=.42), cat_tanduk('#3b3029', '#2a211c', sk=.012), tl, dua=True, kepadatan=.8)
batang_ekor(h, cat_tanduk('#1b1512', sk=.01, kasar=.8)); h.rakit(1024, 768)
rg = np.random.default_rng(7); jl = np.array([h.r.pos[n] for n in h.ne]); T_, A_, L_ = [], [], []
for i in range(96): u = rg.random() ** 1.8 * 1.5; k = min(int(u), 1); p = lerp(jl[k], jl[k + 1], u - k) + rg.normal(size=3) * .012; a = rg.uniform(0, TAU); T_.append(p); A_.append((.30 * np.cos(a), -.55, -.9 + .3 * np.sin(a))); L_.append(.72 + .16 * rg.random() - .12 * u)
j = jumbai(T_, A_, L_, .040, '#17120f', n=7, lengkung=.98, seed=7, acak=.13, warna2='#2a1f19', profil=([0, .15, .5, .85, 1], [.7, 1, 1, .7, .15])); j.J, j.W = empat(h.ruas_bobot(h.ne, (0, .55, -.95), .5)(j.V)); h.jala.append(j)
h.klip_diam(4., ekor=.12); h.klip_jalan(1.16, 1.05, .11, naik=.014, goyang=.030, angguk=.0, ekor=.10, depan=(.45, .95, .9), belakang=(.42, .62, .6))
h.klip_jalan(.60, 1.15, .24, 'derap', naik=.050, goyang=0, angguk=0, ekor=.10, lentur=.06, nama='Lari', depan=(.7, 1.25, 1.1), belakang=(.7, .85, .8), dasar={'ekor1': (.55, 0, 0)}, turun=.03)
# ---- gabung: rangka manusia menumpang di dada kuda, dipotong di bawah pinggang
Y_POT = o.r.pos['pinggul'][1] - .015; off = np.array([0, 1.36, .40]) - np.array([0, Y_POT + .03, 0])
ganti = lambda n: 'kuda_' + n if n in o.r.idx else n
R = Rangka(); hn = {n: ganti(n) for n in h.r.nama}
for n in h.r.nama: R.tulang(hn[n], hn[h.r.induk[n]] if h.r.induk[n] else None, h.r.pos[n])
for n in o.r.nama: R.tulang(n, o.r.induk[n] or hn['dada'], o.r.pos[n] + off)
jala = list(h.jala); n0 = len(h.r.nama)
for i_, j in enumerate(o.jala):
    F = j.F[(j.V[j.F][:, :, 1] > Y_POT).all(1)] if i_ < N_BADAN else j.F
    if len(F) == 0: continue
    u, inv = np.unique(F, return_inverse=True); q = Jala(j.V[u] + off, inv.reshape(-1, 3), j.N[u], j.bahan, None if j.UV is None else j.UV[u], (np.asarray(j.J)[u].astype(int) + n0).astype(np.asarray(j.J).dtype), np.asarray(j.W)[u], None if j.C is None else j.C[u]); jala.append(q)
kuda = {c[0]: c for c in h.klip}; org = {c[0]: c for c in o.klip}
def gabung_klip(nama, D, ko, ulang):
    fk, fo, Do = kuda[nama][2], org[ko][2], org[ko][1]
    def f(t):
        W = fk(t); A = W['dada'] @ Tm(*(-h.r.pos['dada'])); out = {hn[n]: w for n, w in W.items()}
        for n, w in fo((t * ulang * Do / D) % Do).items(): out[n] = A @ Tm(*off) @ w
        return out
    return (nama, D, f, True)
kl = [gabung_klip('Diam', 4., 'Diam', 1), gabung_klip('Jalan', 1.16, 'Jalan', 1), gabung_klip('Lari', .60, 'Jalan', 1)]
d = os.environ.get('KELUAR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'keluar'))
print('centaurus', tulis_glb(os.path.join(d, 'centaurus.glb'), R, jala, kl, 'Centaurus', dict(nama='Centaurus', versi='3.0')))
