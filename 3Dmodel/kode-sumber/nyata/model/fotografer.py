"""Fotografer v3.0 (nyata): kaus krem, rompi hijau zaitun berkantong, jin biru, sepatu kets, tali kamera merah; kamera berlensa panjang dipegang dua tangan. Klip: Diam, Jalan, Memotret, Melihat Hasil."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *; import busana
o = Orang('Fotografer', 1.62, 0, kulit='#c18f69', detail=wajah(191, 'oval'), seed=191); rambut(o, 'kuncir', warna='#241611'); o.B = B = Busana(o); k = B.k; w = '#6b6d3e'
cl = celana(o, '#3f5f92', lurus=.45, tenun=.12); bj = atasan(o, '#e6dbc2', lengan=.62, leher=('bulat', .006), lapis=[cl]); rompi(o, w, lapis=[bj, cl], v=.10, buka=.040, y_hem=B.y_pinggul - .035 * k, lereng_v=1.4); f = luar(o); [saku(o, sg * .105 * k, B.y_dada + .035 * k, .085, .085, w, tutup=True, f=f, lancip=.0) for sg in (-1, 1)]; [saku(o, sg * .115 * k, B.y_pinggang - .030 * k, .105, .115, w, tutup=True, f=f, lancip=.0, bobot=B.bobot_rok) for sg in (-1, 1)]; sepatu(o, 'kets', '#f0eee7', '#6b6d3e', sol='#f4f2ea'); zn = o.J['joint-neck'][2]; fr = luar(o); tk = busana.jalur_tengkuk(o, 'rompi', .016); UJ = busana.muka(o, luar(o, tempel=True), [(sg * .066 * k, B.y_dada + .050 * k) for sg in (-1, 1)]); dp = lambda sg: busana.muka(o, fr, [(sg * .070 * k, B.y_dada + .085 * k), (sg * .078 * k, B.y_bahu + .015 * k)])
lilit(o, [UJ[0]] + dp(-1) + tk + dp(1)[::-1] + [UJ[1]], lambda u: .012 + .012 * ss(min(u, 1 - u) / .10), kain('#b8302a', .7, (), (), .05, k), 'tali_kamera', f=fr, angkat=.0016, tebal=.0026, tutup=False, pusat_z=zn, langkah=.009, bayang=False, tepat=True); o.rakit()
g = rig_awal(o); KM = kamera(); GR = pakai(g, 'kanan', 'kamera', KM); S = g.tutup('kiri', Medan().tambah(silinder((0, 0, 0), (0, .001, 0), .04)), jari=()) if False else g.genggaman('kiri', (.35, .75, .45), (.40, .80, .45), (.45, .82, .45), (.55, .85, .45), (.30, .35, .30), renggang=(.16, .04, -.06, -.16), oposisi=.75)
def kam(x, y, z, pitch=0., yaw=0., s=0., **e):
    """Badan kamera di (x, y, z), lensa menghadap depan; tangan kiri menopang lensa (s = 0 dari bawah, 1 dari samping kiri, agar lengan bawah tidak melintasi badan kamera saat kamera rendah)."""
    F = roty(yaw) @ rotx(pitch); fw, up, rt = F @ (0, 0, 1.), F @ (0, 1., 0), F @ (1., 0, 0); c = np.array([x, y, z]); gr = c - rt * .074; return dict(tangan_kanan=g.ik_alat('kamera', gr, up, fw, siku=(-.9, -1, -.1)), tangan_kiri=dict(di=c + fw * .098 - up * .062 + s * (rt * .050 + up * .026 + fw * .012), telapak=up * (.9 - .50 * s) - rt * (.35 + .60 * s) - fw * .1, jari=-rt * (.72 - .42 * s) + fw * (.62 + .20 * s) + up * (.30 - .55 * s), siku=(.55 + .5 * s, -1 + .3 * s, -.1)), jari_kanan=GR, jari_kiri=S, **e)
D0 = kam(-.01, -.12, .30, .35, s=1.); P0 = g.pose(kaki_kanan=dict(di=(-.105, None, -.012)), kaki_kiri=dict(di=(.108, None, .018)), **D0); f = luar(o, tempel=True); g.diam(4., **D0); g.jalan(1.10, pegang=lambda u: kam(-.01 + .004 * np.sin(2 * np.pi * u), -.12 + .008 * np.cos(4 * np.pi * u), .30, .35, s=1.))
# ---- tali kamera: bantalan merah di tengkuk dan dada, disambung dua tali tipis yang benar-benar tergantung ke telinga kamera
NT = 10; RT = .0026 * k; AK = g.A['kamera']; dunia_ = lambda W, tl, p0: W[tl][:3, :3] @ (np.asarray(p0) - g.r.pos[tl]) + W[tl][:3, 3]
TL = {'kanan': np.array([-.006, .043, -.018]), 'kiri': np.array([.138, .0455, -.014])}; TL = {q: AK['c'] + AK['R'] @ v * k for q, v in TL.items()}; HL = {'kanan': AK['R'] @ np.array([-.35, .90, -.25]), 'kiri': AK['R'] @ np.array([.10, .90, -.35])}; PJ = {q: .56 * k for q in TL}
def kurva_(S0, S1, d1, L, n=49):
    t = np.linspace(0, 1, n)[:, None]; C_ = [1, 5, 10, 10, 5, 1]
    def K_(h): Q = [S0, S0 + np.array([0, -.035 * k - .25 * h, .020 * k]), S0 * .7 + S1 * .3 + np.array([0, -h, .030 * k]), S0 * .3 + S1 * .7 + np.array([0, -h, .020 * k]), S1 + d1 * .045 * k, S1]; return sum(C_[i] * (1 - t) ** (5 - i) * t ** i * Q[i] for i in range(6))
    lo, hi = -.1 * k, 1. * k
    for _ in range(18): m = (lo + hi) / 2; (lo, hi) = (m, hi) if np.linalg.norm(np.diff(K_(m), axis=0), axis=1).sum() < L else (lo, m)
    P = K_((lo + hi) / 2); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = np.linspace(0, s[-1], NT); return np.stack([np.interp(u, s, P[:, c]) for c in range(3)], 1)
up = lambda **e: g.pose(P0, **kam(-.012, .345, .245, .0, 0., **{**dict(kepala=(.05, .0, -.03), leher=(.04, 0, 0), dada=(.02, 0, 0)), **e})); jp = {**GR, 'telunjuk1_kanan': GR['telunjuk1_kanan'] @ putar(g.sj['telunjuk1_kanan'][0], .16), 'telunjuk2_kanan': GR['telunjuk2_kanan'] @ putar(g.sj['telunjuk2_kanan'][0], .14)}; A = up(); C = g.pose(A, jari_kanan=jp); klip_jalur(g, 'Memotret', 5.8, [(0, P0), (1.0, A), (1.7, A), (1.85, C), (2.0, A), (2.7, up(dada=(.02, .12, 0))), (3.4, up(dada=(.02, .12, 0))), (3.55, g.pose(up(dada=(.02, .12, 0)), jari_kanan=jp)), (3.7, up(dada=(.02, .12, 0))), (4.5, up()), (5.8, P0)])
V = lambda **e: g.pose(P0, **kam(-.01, .06, .31, -.25, 0., **{**dict(kepala=(.26, 0, .02), leher=(.10, 0, 0), pandang=(0, -.12)), **e})); klip_jalur(g, 'Melihat Hasil', 5.2, [(0, P0), (.9, V()), (1.9, V(kepala=(.24, .06, .06))), (2.7, V(kepala=(.30, 0, 0))), (3.2, V(kepala=(.18, 0, 0))), (3.9, V()), (5.2, P0)]); 
# pasang tali tipis: panjangnya cukup untuk jarak terjauh di semua gerakan
f = luar(o, tempel=True); SD = {q: np.array(UJ[i]) + lereng(f, np.array([UJ[i]]), .004)[0] * .0022 * k for i, q in enumerate(('kanan', 'kiri'))}; PJ = {q: 1.07 * max(np.linalg.norm(dunia_(W, 'tangan_kanan', TL[q]) - dunia_(W, 'dada', SD[q])) for _, D_, fn, *_x in o.klip for W in [fn(t)[0] if isinstance(fn(t), tuple) else fn(t) for t in np.linspace(0, D_, 40)]) + .012 * k for q in TL}; print('panjang tali', PJ)
simpan_ = {}
def arah_tali(t): # putaran (0, -1, 0) -> t tanpa lonjakan saat tali membalik lewat depan badan
    a = (np.arctan2(t[2], -t[1]) + 1.75) % (2 * np.pi) - 1.75; return rotx(-a) @ rotz(np.arcsin(np.clip(t[0], -1, 1)))
def simpul_(W, q):
    kc = W['tangan_kanan'].tobytes() + W['dada'].tobytes(); v = simpan_.get(q)
    if v is None or v[0] != kc:
        S0, S1 = dunia_(W, 'dada', SD[q]), dunia_(W, 'tangan_kanan', TL[q]); d1 = satuan(W['tangan_kanan'][:3, :3] @ satuan(HL[q]) * .6 + satuan(S0 - S1) * .8); jr = np.linalg.norm(S1 - S0); P = kurva_(S0, S1, d1, min(PJ[q], jr * (1.045 + .30 * ss((S1[1] - S0[1] - .02 * k) / (.16 * k))) + .008 * k)); # kendur hanya saat kamera diangkat, supaya tali tidak menyentuh lengan
        T_ = np.gradient(P, axis=0); T_[-1] = -d1; v = simpan_[q] = (kc, P, satuan_baris(T_))
    return v[1], v[2]
for q in TL:
    L_ = PJ[q]; B0 = np.stack([SD[q] + np.array([0, -i * L_ / (NT - 1), 0]) for i in range(NT)])
    for i in range(NT):
        nb = 'tali_%s%d' % (q, i + 1); g.r.tulang(nb, 'dada', B0[i]); g.gantung[nb] = lambda W, P, i=i, q=q, b0=B0[i]: (lambda v: (arah_tali(v[1][i]), v[0][i] - dunia_(W, 'dada', b0)))(simpul_(W, q))
    t = np.linspace(0, 1, 60); kb = Benda('tali'); kb.tambah(sapu(np.stack([0 * t, -t * L_ / k, 0 * t], 1), lingkaran(RT / k, 8), ujung=False), kain('#8e2420', .75, (), (), .03, 1.)); kb.tambah(balok((.016, .016, .0062), .0018, 2, (0, -.003, 0)), karet('#1b1c1e', .5)); kb.tambah(bubut([(RT / k, -.004), (.0046, -.002), (.0046, .009), (RT / k, .012)], 12, (0, -L_ / k + .002, 0), tajam=50), karet('#1b1c1e', .5)); kb.rakit(192)
    for j in kb.jala:
        V = SD[q] + j.V * k; x = np.clip((SD[q][1] - V[:, 1]) / (L_ / (NT - 1)), 0, NT - 1 - 1e-6); i0 = x.astype(int); u = x - i0; w = u; J_4 = np.zeros((len(V), 4), np.uint8); W_4 = np.zeros((len(V), 4)); J_4[:, 0] = [g.r.idx['tali_%s%d' % (q, i + 1)] for i in i0]; J_4[:, 1] = [g.r.idx['tali_%s%d' % (q, i + 2)] for i in i0]; W_4[:, 0], W_4[:, 1] = 1 - w, w; o.jala.append(Jala(V, j.F, j.N, j.bahan, j.UV, J_4, W_4, j.C))
simpan(o, 'fotografer', 'Fotografer')
