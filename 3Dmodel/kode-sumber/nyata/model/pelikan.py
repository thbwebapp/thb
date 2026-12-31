"""Pelikan putih: paruh panjang bertulang penguat dengan kait di ujung, kantong paruh yang bisa mengembang, leher tebal melengkung S, sayap terlipat
yang menempel rapat pada badan dan sayap terbentang berbulu primer hitam untuk terbang, kaki pendek berselaput. Klip: Diam, Jalan, Terbang, Menyendok Air, Mengepak."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from unggas import *
h = Unggas('Pelikan'); h.sigma = .022
KK = [(.085, .370, -.040), (.120, .290, .052), (.102, .155, -.036), (.102, .0240, .012), (.102, .0150, .108)]
LH = [(.545, .250), (.640, .305), (.740, .312), (.840, .280), (.930, .250)]
h.rangka_std((.440, -.060), (.465, .110), LH, (1.000, .252), (.985, .305), (.455, -.370), KK)
bdn = [((.462, -.410), .050, .040, .046), ((.452, -.320), .102, .078, .096), ((.440, -.170), .148, .116, .144), ((.440, -.020), .164, .130, .158), ((.462, .105), .155, .128, .156), ((.492, .180), .132, .112, .128), ((.520, .232), .098, .088, .088)]
M = Medan(); M.tambah(lorong(bdn, (.070, .050), n=220), .036, h.tb)
M.tambah(lorong([((.505, .195), .100, .090, .104), ((.565, .262), .078, .070, .082), ((.640, .303), .055, .050, .058), ((.710, .315), .0445, .0415, .0465), ((.790, .299), .0395, .037, .041), ((.885, .262), .0370, .034, .038), ((.960, .243), .0370, .034, .039), ((1.005, .250), .0370, .035, .038)], (.040, .012), n=260), .120, h.tl_)
M.tambah(lorong([((.998, .222), .0340, .0330, .0400), ((1.016, .262), .0425, .0380, .0430), ((1.012, .305), .0390, .0310, .0380), ((.996, .345), .0310, .0200, .0290)], (.018, .010)), .018, 'kepala')
h.celana(M, [((.078, .380, -.045), .074, .092, .084), ((.108, .315, .022), .060, .068, .068), ((.114, .262, .036), .039, .045, .048), ((.108, .208, .000), .0215, .0245, .0285)], .040); dua(lambda sg: M.kurang(elips((sg * .0405, 1.0240, .2960), (.0100, .0092, .0098)), .003))
pt, kr, hm, kn, mm = lin('#f6f3ec'), lin('#efdcc2'), lin('#1b1a1c'), lin('#f0b23c'), lin('#eec2a6')
jl = lorong([((.474, -.470), .040, .034, .038), ((.462, -.400), .056, .046, .052), ((.440, -.170), .148, .116, .144), ((.450, .080), .158, .130, .155), ((.540, .250), .080, .070, .080), ((.690, .316), .046, .043, .047)], n=90)
def warna(P, N, px, info, b):
    x, y, z = P.T; n = len(P); w = campur(np.tile(pt, (n, 1)), kr, np.clip(.10 + .22 * fbm(P / .09, 3, 4) + .35 * ss((.50 - y) / .06) * ss((z - .14) / .08), 0, .55)); Q = P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = np.linalg.norm((Q - (.040, 1.0215, .300)) * (.6, 1., .72), axis=1); mk = ss((.0235 - d) / .004); w = campur(w, mm, mk); w = campur(w, kn, ss((z - .322) / .010) * (y > .93)); return dict(warna=w, kasar=np.full(n, .84) - .25 * mk, bulu=1 - mk)
cat, tg = kat_unggas(jl, warna, .036, .028, maju=True, kontras=.26, relief=.0018, halus=lambda P: np.maximum(ss((P[:, 1] - .560) / .12), .96 * ss((P[:, 2] + (.45 - P[:, 1]) * .9 + .020) / .120))); h.kulit(M, .0088, 11000, cat, tg, halus_bobot=7, fokus=[((0, 1.01, .28), .10, 1.8), ((0, .80, .29), .16, 1.2)], sisa=.01)
# ---------------------------------------------------------------- bulu
ds_ = lambda c: (lambda u, v: np.tile(c, (len(u), 1))); bh = bahan_bulu([ds_(hm), lambda u, v: campur(np.tile(hm, (len(u), 1)), lin('#4a474a'), ss((np.abs(u) - .72) / .2) * .7), ds_(pt), ds_(pt * .99)], kasar=.66)
# ---- sayap terlipat: lapisan yang tumbuh dari permukaan badan (tidak ada celah), garis luarnya digambar pada bentangan (jarak memanjang, busur)
A_, B_ = np.array([.462, -.440]), np.array([.500, .235]); LB = np.linalg.norm(B_ - A_); dA = (B_ - A_) / LB; nA = np.array([dA[1], -dA[0]]); nA = nA if nA[0] > 0 else -nA; RB = .150
def bentang(P):
    """(jarak dari depan ke belakang, busur dari punggung) dalam meter untuk sisi kiri."""
    q = P[:, 1:] - A_; s = LB - q @ dA; th = np.arctan2(np.abs(P[:, 0]), q @ nA + .012); return s, th * RB
GL = haluskan_jalur([(.020, .150), (.045, .085), (.120, .048), (.240, .034), (.380, .030), (.500, .040), (.600, .075), (.640, .118), (.600, .160), (.480, .205), (.340, .236), (.200, .246), (.090, .225), (.035, .195)], 6, True)
def d_garis(P): s, a = bentang(P); return d_poli(s, a, GL)
def tebal_(P): d = -d_garis(P); return -.030 + .0385 * ss((d + .010) / .017) + .0230 * ss(d / .090)
kb = np.array([[.0, .28, -.47], [.24, .66, .27]]); SL = Medan().tambah(bebas(lambda P: np.maximum(M.nilai(P, detail=False) - tebal_(P), -P[:, 0] + .004), kb[0], kb[1]))
def warna_s(P, N, px, info, b):
    s, a = bentang(P); n = len(P); d = -d_garis(P); w = campur(np.tile(pt, (n, 1)), kr, np.clip(.06 + .25 * fbm(P / .09, 3, 6), 0, .4)); return dict(warna=w, kasar=np.full(n, .80))
def terang(c): return lambda P, N, px, info: (info['ao'].__setitem__(slice(None), np.maximum(info['ao'], .92)), c(P, N, px, info))[1]        # bayangan celah dari bagian lain diabaikan
cs, ts = kat_unggas(jl, warna_s, .044, .036, maju=True, kontras=.34, relief=.0026)
for q, sg in SISI.items(): h.tulang('sayap_lipat_' + q, 'badan', (sg * .120, .490, .140))
js = dari_medan(SL, .0064, 9000, rapikan=3); k_ = (M.nilai(js.V, detail=False) > -.0240)[js.F].all(1); u_, r_ = np.unique(js.F[k_], return_inverse=True); js = Jala(js.V[u_], r_.reshape(-1, 3), js.N[u_], None); js.medan = None; print('lapisan sayap', len(js.F))      # hanya lapisan luar, bagian di dalam badan dibuang
for q, sg in SISI.items(): h.b.tambah(js if sg > 0 else cermin(js), terang(cs), tulang='sayap_lipat_' + q, kepadatan=1., tinggi=ts, bayang=False)
def di_sayap(s, a, naik=0.):
    """Titik dan normal pada lapisan sayap terlipat dari koordinat bentangan."""
    th = a / RB; c = A_ + dA * (LB - s) - nA * .012; u = np.array([np.sin(th), np.cos(th) * nA[0], np.cos(th) * nA[1]]); o = np.array([0, *c]); r = np.linspace(.04, .26, 160); X = o + u * r[:, None]; f = SL.nilai(X, detail=False); i = np.flatnonzero(f < 0); k = r[i[-1]] if len(i) else .15; p = o + u * k; n = SL.normal(p[None], h=.012, detail=False)[0]; return p + n * naik, n
def rapatkan_jala(j):
    """Bagi tiap segitiga menjadi empat supaya lembar bulu luwes mengikuti lengkung badan."""
    E = np.sort(np.vstack([j.F[:, [0, 1]], j.F[:, [1, 2]], j.F[:, [2, 0]]]), 1); u, r = np.unique(E, axis=0, return_inverse=True); r = r.reshape(-1); n, m = len(j.V), len(j.F); a, b, c = r[:m] + n, r[m:2 * m] + n, r[2 * m:] + n; F = np.vstack([np.stack([j.F[:, 0], a, c], 1), np.stack([a, j.F[:, 1], b], 1), np.stack([c, b, j.F[:, 2]], 1), np.stack([a, b, c], 1)]); md = lambda X: np.vstack([X, (X[u[:, 0]] + X[u[:, 1]]) / 2]); return Jala(md(j.V), F, satuan_baris(md(j.N)), j.bahan, md(j.UV))
def rapat(j, off, bebas_=.090, selip=0., jn=2):
    """Rebahkan lembar bulu ke permukaan badan dan sayap terlipat (jarak off), supaya tidak melayang dan tidak menembus."""
    V = j.V.copy(); tepi = 1 - selip * ss((-(j.UV[:, 0] * bh.K - jn - .5) / .47 - .25) / .65)                    # selip: tepi dalam lembar diselipkan rapat ke punggung
    for _ in range(5):
        a, b = SL.nilai(V, detail=False), M.nilai(V, detail=False); d = np.minimum(a, b); N = np.where((a < b)[:, None], SL.normal(V, h=.010, detail=False), M.normal(V, h=.010, detail=False)); of = off * tepi * ss(j.UV[:, 1] / .42) * (.12 + .88 * ss((V[:, 0] - .010) / .050)) - .0025 * (1 - ss(j.UV[:, 1] / .12)); w = np.where(d < of, 1., 1 - ss((d - .5 * bebas_) / (.5 * bebas_))); V = V - N * ((d - of) * w * .7)[:, None]
    V[:, 0] = np.where(V[:, 2] > -.47, np.maximum(V[:, 0], .010), V[:, 0]); q = Jala(V, j.F, normal_jala(V, j.F), j.bahan, j.UV); q.N = q.N if (q.N * j.N).sum() > 0 else -q.N; return q
def bulu_rebah(p, arah, nn, L, w, jn, off, tulang, camber=.0, n=8, lip=.03, selip=0.):
    j = rapat(rapatkan_jala(lembar_bulu(p, arah, nn, L, w, bh, jn, n, camber=camber, lipat=lip)), off, selip=selip, jn=jn); return [(j if sg > 0 else cermin_bulu(j), tulang % q if '%s' in tulang else tulang) for q, sg in SISI.items()]
LP = []
for i in range(6): LP += bulu_rebah(di_sayap(.415 + .012 * i, .186 - .009 * i, .003)[0], (-.185 + .008 * i, -.095 + .006 * i, -1), (.80 - .06 * i, .60 + .05 * i, 0), .205 + .004 * i, .036, 0, .0036 + .0009 * i, 'sayap_lipat_%s')        # ujung primer hitam menyilang di atas ekor
for i in range(5): LP += bulu_rebah(di_sayap(.330 + .016 * i, .168 - .020 * i, .003)[0], (-.11, -.05, -1), (.80 - .10 * i, .60 + .08 * i, 0), .185 + .004 * i, .050, 2, .0112 + .0010 * i, 'sayap_lipat_%s', selip=(.5, .6, .8, 1., 1.05)[i])      # tersier putih menutup pangkal primer
h.bulu_ += LP
# ---- sayap terbentang (dipakai saat terbang dan mengepak)
lg = kat_unggas(lorong([((0, .545, -.35), .10, .10), ((0, .546, .35), .10, .10)], n=20), lambda P, N, px, info, b: np.tile(pt, (len(P), 1)), .034, .028, relief=.0018, kontras=.28)
nb0, nL0 = len(h.bulu_), len(h.b.L); h.sayap((.085, .545, .120), (.260, .340, .190), (.360, .480, .60), (.250, .300), bh, np_=10, ns=14, w_p=.15, w_s=.25, tertial=5, jenis=(0, 1, 2), cat_lengan=lg, tebal=.0200, res=.0075, lipat=dict(n=(1, .70, -.05), turun=.10, atas=(.10, -.20, -.97), bawah=(.10, .12, .98), tangan=(.0, -.10, -.99), kipas=(.10, .02, .08, .04)))
for j_, nm_ in h.bulu_[nb0:]:
    if nm_.startswith('tertial'): j_.UV = np.column_stack([np.where((j_.UV[:, 0] * 4 // 1) == 1, j_.UV[:, 0] + .25, j_.UV[:, 0]), j_.UV[:, 1]])      # tersier putih
h.bulu_ = h.bulu_[:nb0] + [x for x in h.bulu_[nb0:] if x[1] != 'dada']                      # bulu skapular lepas tidak dipakai: lapisan badan sudah utuh
for b_ in h.b.L[nL0:]: b_['bayang'] = False; b_['cat'] = terang(b_['cat'])                                                    # lengan terbentang tidak menggelapkan badan
h.ekor((.468, -.385), .150, .050, bh, n=6, sebar=.80, jenis=3, jenis_tutup=2, turun=.10)
# ---------------------------------------------------------------- paruh: rahang atas berusuk, kait, rahang bawah, kantong
D2 = np.array([-.500, .866]); D3 = np.array([0, *D2]); U3 = np.array([0, .866, .500]); P0 = np.array([0, .9840, .338]); LPR = .385; ttk = lambda s, u=0., x=0.: P0 + D3 * s + U3 * u + (x, 0, 0); yz = lambda s, u=0.: tuple(ttk(s, u)[1:])
wa = lambda s: np.interp(s, [-.02, .0, .06, .15, .25, .33, .365, LPR], [.030, .030, .0250, .0205, .0215, .0245, .0220, .0120])
b_at = [(yz(s, .004), float(wa(s)), up_, .0050, 2.4) for s, up_ in ((-.010, .0220), (.030, .0165), (.080, .0120), (.150, .0090), (.240, .0075), (.320, .0066), (.365, .0055), (LPR, .0036))]
def warna_p(P, N, px, info):
    s, x = (P - P0) @ D3, np.abs(P[:, 0]); u = (P - P0) @ U3; n = len(P); v = fbm(P / .03, 3, 4); g = derau(np.stack([P[:, 0] / .0016, u / .0016, s / .03], 1), 5); c = campur(np.tile(lin('#d9b26a'), (n, 1)), lin('#7e93a6'), np.clip(.55 + .5 * v - .5 * ss((s - .20) / .15), 0, .85)); c = campur(c, lin('#c4584e'), ss((x / np.maximum(wa(s), .001) - .72) / .12) * .75); c = campur(c, lin('#d8642e'), ss((s - .372) / .008)); c = campur(c, lin('#e9c787'), np.exp(-(x / .0045) ** 2) * .5 * (u > .004)); c = campur(c, lin('#4a3524'), ss((.0014 - np.hypot(np.maximum(np.abs(s - .044) - .013, 0), x - .0150)) / .0010) * (u > .003) * .9); return dict(warna=np.clip(c * (1 + .08 * g)[:, None], 0, 1), kasar=np.clip(.40 + .06 * v, .1, 1), logam=np.zeros(n))
rl_p = lambda P: (lambda s, x: .0012 * np.exp(-(x / .0040) ** 2) - .0010 * np.exp(-((x - .55 * wa(s)) / .0022) ** 2))((P - P0) @ D3, np.abs(P[:, 0]))
A = Medan().tambah(lorong(b_at, (.010, .004), n=90)); A.tambah(urat([ttk(.372, .003), ttk(.388, .0015), ttk(.398, -.006), ttk(.3985, -.015)], [.0080, .0070, .0050, .0018]), .006); h.keras(dari_medan(A, .0036, 1500), warna_p, 'kepala', kepadatan=1.2, tinggi=rl_p)
UB = -.0065; wb = lambda s: wa(np.minimum(s, .372)) - .0015                                    # rahang bawah: dua batang tipis bertemu di ujung
ss_ = np.linspace(-.012, .360, 12); TP = [ttk(s, UB, -float(wb(s)) + .0035) for s in ss_] + [ttk(.376, UB, -.0100), ttk(.383, UB, 0.), ttk(.376, UB, .0100)] + [ttk(s, UB, float(wb(s)) - .0035) for s in ss_[::-1]]; h.keras(sapu(np.array(TP), lingkaran(1., 8), skala=np.full(len(TP), .0040)), polos('#cf9a63', .42, 0, .10, .01), 'rahang', kepadatan=1.)
KS = np.array([-.100, -.080, -.055, -.025, .010, .050, .095, .145, .200, .255, .305, .345, .368, .380]); KD = np.interp(KS, [-.10, -.055, .0, .06, .15, .25, .34, .38], [.004, .030, .040, .038, .029, .018, .0085, .003]); KW = np.array([float(wb(max(s, -.02))) - .0030 for s in KS]) * np.interp(KS, [-.10, -.02, .365, .38], [.55, 1.0, 1.0, .25])
h.tulang('kantong', 'rahang', ttk(.110, -.035)); mk_, nk_ = 17, len(KS); TH = np.linspace(0, np.pi, mk_)
def kantong(t):
    V, W = [], []
    for s, d, w in zip(KS, KD, KW):
        for q in TH: V.append(ttk(s, UB - .0010 - max(d - t, .0008) * np.sin(q) ** .85, max(w - t, .001) * np.cos(q))); W.append(np.sin(q) ** 1.5 * np.interp(s, [-.10, -.05, .02, .11, .22, .34, .38], [0, .25, .75, 1., .70, .14, 0]))
    return np.array(V), np.array(W)
q = np.arange((nk_ - 1) * mk_).reshape(nk_ - 1, mk_)[:, :-1].ravel(); Fk = np.vstack([np.stack([q, q + 1, q + mk_ + 1], 1), np.stack([q, q + mk_ + 1, q + mk_], 1)]); Vo, Wo = kantong(0.); Vi, Wi = kantong(.0022); No = normal_jala(Vo, Fk); Fo = Fk if (No @ -U3).mean() > 0 else Fk[:, ::-1].copy(); No = No if (No @ -U3).mean() > 0 else -No
def bobot_k(Vx, Wx):
    T = cKDTree(Vx); ir, ik, ikp = h.r.idx['rahang'], h.r.idx['kantong'], h.r.idx['kepala']; il = h.r.idx[h.nl[-1]]
    def f(P): w = Wx[T.query(P)[1]]; s = (P - P0) @ D3; lh = ss((-.030 - s) / .055); X = np.zeros((len(P), len(h.r.nama))); X[:, ik] = w; X[:, ikp] = (1 - w) * lh; X[:, ir] = (1 - w) * (1 - lh); return X
    return f
def warna_k(P, N, px, info): s = (P - P0) @ D3; n = len(P); v = fbm(P / .03, 4, 6); g = fbm(np.stack([P[:, 0] / .012, (P @ U3) / .012, s / .10], 1), 3, 8); c = campur(np.tile(lin('#f0b445'), (n, 1)), lin('#e08a3a'), np.clip(.35 + .6 * v, 0, .8)); c = campur(c, lin('#b9574a'), np.clip(.9 * ss((np.abs(g) * -1 + .06) / .05), 0, 1) * .38); return dict(warna=np.clip(c, 0, 1), kasar=np.clip(.50 + .08 * v, .1, 1), logam=np.zeros(n))
tk_ = lambda P: .0014 * fbm(np.stack([P[:, 0] / .008, (P @ U3) / .008, ((P - P0) @ D3) / .09], 1), 3, 8)
h.b.tambah(Jala(Vo, Fo, No, None), warna_k, tulang=bobot_k(Vo, Wo), kepadatan=1.2, tinggi=tk_, bayang=False); h.b.tambah(Jala(Vi, Fo[:, ::-1].copy(), -normal_jala(Vi, Fo), None), warna_k, tulang=bobot_k(Vi, Wi), kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- mata dan kaki
h.mata((.0345, 1.0240, .2955), .0092, (.93, .06, .34), iris='#5a2a18', pupil='bulat', kelopak='#e9bfa0', tutup=.24, bawah=.18, sklera='#3a1a10', besar_iris=1.2, tepi='#b0644a')
kk_ = lin('#e8a06a'); sk = kat_sisik(lambda P, N, px, info: np.tile(kk_, (len(P), 1)) * (1 + .10 * fbm(P / .03, 3, 4))[:, None], .0088, .55, .0007, .30); h.tarsus(.0125, *sk); sl = lambda P, N, px, info: dict(warna=np.tile(kk_ * .95, (len(P), 1)) * (1 + .12 * fbm(P / .010, 3, 3))[:, None], kasar=np.full(len(P), .52), logam=np.zeros(len(P))); h.jari_kaki(.0108, .128, sk[0], '#5c4632', pc=.15, sudut=(-.50, 0, .50), belakang=.34, tinggi=sk[1], selaput=sl)
h.rakit(1536, 1024); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
def bentuk_sayap(R, T, buka):
    """buka 0 = sayap terlipat rapat di badan, 1 = sayap terbentang; sayap yang tidak dipakai mengecil ke dalam badan."""
    a = float(ss((buka - .02) / .10)); b = float(1 - ss((buka - .06) / .16))
    for q, sg in SISI.items(): R['sayap_lipat_' + q] = np.eye(3) * max(b, .001); T['sayap_lipat_' + q] = np.array([-sg * .060 * (1 - b), -.03 * (1 - b), -.10 * (1 - b)]); R['lengan_atas_' + q] = R.get('lengan_atas_' + q, np.eye(3)) @ (np.eye(3) * max(a, .001)); T['lengan_atas_' + q] = np.array([-sg * .06 * (1 - a), -.04 * (1 - a), -.06 * (1 - a)])
fk0 = h.fk
def fk_(R, T=None):
    R, T = dict(R), dict(T or {}); buka = R.pop('_buka', 0.); bentuk_sayap(R, T, buka); return fk0(R, T)
h.fk = fk_
def kantong_(R, T, isi, goyang=0.): e = float(isi); T['kantong'] = -U3 * (.085 * e) + np.array([goyang, 0, 0]); R['kantong'] = np.diag([1 + 1.15 * e, 1 + .1 * e, 1 + .1 * e])
def ex_diam(t, u, R, T): kantong_(R, T, .05 + .05 * np.sin(TAU * 2 * u)); R['leher1'] = gab({'a': R['leher1']}, {'a': rotx(.02 * np.sin(TAU * u))})['a']
h.klip_diam(4., napas=.004, toleh=.50, angguk=.07, extra=ex_diam)
h.klip_jalan(1.2, .200, .050, naik=.009, goyang=.05, guling=.045, belakang=(.30, .70, .9), cengkeram=.4, maju_kepala=.050, extra=lambda t, u, R, T: kantong_(R, T, .06 + .05 * np.sin(TAU * 2 * u), .004 * np.sin(TAU * u)))
def terbang(t):
    R, T = h.terbang(t / 1.2, .80, badan=.06, leher={'leher1': -.75, 'leher2': -.35, 'leher3': .45, 'leher4': .75, 'leher5': .25, 'kepala': -.75}, naik_=.045, ekor=(.60, .05), kaki=(1.10, -.60, .45)); T = {'badan': np.array([0, .45, 0]) + T}; R['_buka'] = 1.; kantong_(R, T, .05); return h.fk(R, T)
h.tambah_klip('Terbang', 1.2, terbang)
uj = ttk(LPR + .008, -.012)[1:]; ds = {'badan': .30, 'leher1': .72, 'leher2': .60, 'leher3': .38, 'leher4': -.10, 'leher5': -.45, 'kepala': -.95}; pt_ = h.tunduk(tuple(uj), .020, ds); tr = {n: (tuple(np.asarray(v) * .55) if np.ndim(v) else v * .55) for n, v in pt_.items()}
nai = {'badan': -.06, 'leher1': -.12, 'leher2': -.10, 'leher4': -.16, 'leher5': -.22, 'kepala': -.52}
IS = PchipInterpolator([0, .8, 1.25, 1.9, 2.6, 3.6, 4.5, 5.2, 6.], [.05, .10, .45, 1., 1., .85, .30, .05, .05]); GY = lambda t: .012 * np.sin(TAU * 1.6 * t) * jendela(t, 1.9, 4.6, .4)
def sendok(t, u, R, T): kantong_(R, T, float(IS(t)), GY(t)); R['leher3'] = R['leher3'] @ rotx(.05 * np.sin(TAU * 1.6 * t) * jendela(t, 3.6, 5.0, .3))
h.klip_kunci('Menyendok Air', 6., [(0, {}), (.55, {**tr, 'mulut': .05}), (1.05, {**pt_, 'mulut': .30}), (1.55, {**pt_, 'mulut': .34, 'leher1': pt_['leher1'] * .92}), (1.95, {**pt_, 'mulut': .06, 'leher1': pt_['leher1'] * .94}), (2.7, {'badan': .04, 'leher1': .10, 'kepala': .10, 'mulut': .02}), (3.6, {**nai, 'mulut': .03}), (4.6, {**nai, 'mulut': .0}), (5.4, {'kepala': .06}), (6., {})], extra=sendok)
def kepak(t):
    e = jendela(t, .05, 2.35, .30); p = t * 2.5; c = np.cos(TAU * p); R = h.sayap_pose(e, (e * (.42 * c + .24), e * .18 * np.cos(TAU * (p - .08)), e * .24 * np.cos(TAU * (p - .15))), siku=.35 * e * ss((np.sin(TAU * p + np.pi) + .1) / 1.05)); R.update(h.ekor_pose(.05 + .6 * e, .08 * e)); R['badan'] = rotx(-.26 * e); R['leher1'] = rotx(-.04 * e); R['leher2'] = rotx(.10 * e); R['kepala'] = rotx(.16 * e); R['_buka'] = e; T = {'badan': np.array([0, .018 * e + .006 * e * c, 0])}; kantong_(R, T, .05 + .05 * e * c); return h.berdiri(R, T)
h.tambah_klip('Mengepak', 2.4, kepak); h.simpan('pelikan', 'Pelikan')
