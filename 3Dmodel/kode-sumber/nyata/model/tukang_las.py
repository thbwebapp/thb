"""Tukang las v3.2 (nyata): kemeja biru keabuan, celemek kulit bersaku, sarung tangan kulit panjang, sepatu bot; topeng las berengsel yang bisa diturunkan, stang las dengan elektroda dan kabel lentur ke mesin las kecil di punggung, tang penjepit memegang dua pelat baja yang sedang disambung. Klip: Diam, Jalan, Mengelas, Memeriksa Hasil."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
from mesin import baut, ring
o = Orang('Tukang Las', 1.72, 1, otot=.72, usia=.58, kulit='#a87349', detail=wajah(441, 'square'), seed=441); rambut(o, 'pendek', topi=(2.2, .10)); janggut(o, 'kumis', tebal=.9); o.B = B = Busana(o); k = B.k; K = o.K if hasattr(o, 'K') else Kepala(o); o.K = K; jm = K.jm
cl = celana(o, '#2d3547', lurus=.8); kemeja(o, '#5d7a96', lengan=1.86, saku_=(), kancing_='#d8dde2', lapis=[cl], manset='#5d7a96')
gc = celemek(o, '#8b5a33', y_atas=B.y_dada + .075 * k, y_bawah=B.y_sela - .34 * k, lebar=.41, lebar_dada=.215, saku_=False, tali='#5a3a22', cat=kulit('#8b5a33', .62), tebal=.0036); saku(o, 0, B.y_pinggang - .075 * k, .205, .150, '#74472a', f=lambda P: gc['f'](P) - .0068 * k, bobot=B.bobot_rok, lancip=0., nama='celemek_saku', motif=[(lambda P, i: np.abs(P[:, 0]) - .0012 * k, '#d8b27a')])
sepatu(o, 'bot', '#33241a', '#33241a', sol='#141210', tinggi=.12, kasar=.5); sarung_tangan(o, '#cf9a3c', panjang=.075, tebal=.0026, kasar=.78, manset='#b9822c')
f = luar(o, tempel=True); zn = o.J['joint-neck'][2]
for sg in (-1, 1): pita(o, [(sg * .070 * k, B.y_dada - .150 * k, -.2), (sg * .150 * k, B.y_dada - .150 * k, -.03 * k), (sg * .150 * k, B.y_dada - .085 * k, .06 * k), (sg * .132 * k, B.y_dada + .015 * k, .2), (sg * .126 * k, B.y_dada + .085 * k, .2), (sg * .112 * k, B.y_bahu + .085 * k, zn + .010 * k), (sg * .092 * k, B.y_dada + .070 * k, -.2), (sg * .080 * k, B.y_dada + .010 * k, -.2)], .036, .0040, '#23262b', .75, f=f, sinari=True, pusat_z=zn - .01 * k, naik=.0050, nama='tali_mesin')
# ikat kepala topeng: pita keliling, pita atas, sekrup putar di pelipis
YP = 1.35; fr = luar_rambut(o); P = keliling(o, (0, K.ye + 2.15 * jm, K.zt), (0, 1, .10), fr, n=48, jauh=.2); pita(o, P, .020, .0028, '#1f2227', .6, f=fr, naik=.0012, tutup=True, halus=2, tulang='kepala', nama='ikat_topeng'); T = Topi(o); a_, b_, c_ = ukur_kepala(o, YP, .16); PZ = c_ * jm + .25 * jm
for sg in (-1, 1): x0 = sg * (a_ + .22) * jm; T.tambah(silin((x0 - sg * .3 * jm, K.ye + YP * jm, PZ), (x0 + sg * .30 * jm, K.ye + YP * jm, PZ), .16 * jm, bevel=.02 * jm, sisi=16), polos('#1f2227', .5)); T.tambah(sapu([(x0, K.ye + YP * jm, PZ), (sg * (a_ + .10) * jm, K.ye + 2.12 * jm, PZ + .05 * jm)], persegi(.50 * jm, .10 * jm, .03 * jm, 2), atas=(1, 0, 0)), polos('#1f2227', .5))
T.pasang_(192); o.rakit(1536, 1024)
g = rig_awal(o); lerp = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t; PT = np.array([0, K.ye + YP * jm, PZ]); g.r.tulang('topeng', 'kepala', PT)
# ---- topeng las: cangkang melengkung, bingkai jendela, kaca gelap, kenop
from hewan import lorong
tp = Benda('topeng'); kr = a_ + .62; L_ = lambda y, rx, rz, cz, p=2.5: ((0, y, cz), rx, rz, rz, p)
def cangkang_(t): return lorong([L_(1.75, kr * .86 - t, 3.30 - t, .10), L_(1.05, kr - t, 3.85 - t, .10), L_(-.4, kr - t, 4.10 - t, .05), L_(-1.9, kr * .97 - t, 4.10 - t, 0.), L_(-3.3, kr * .86 - t, 3.85 - t, 0.), L_(-4.7, kr * .66 - t, 3.35 - t, .05), L_(-5.5, kr * .50 - t, 2.95 - t, .10)], (1.0 - t, .5 - t), n=70, acuan=(1., 0, 0))
M = Medan().tambah(cangkang_(0.)); M.kurang(cangkang_(.17), .05); M.kurang(kotak((0, -2, -4.0), (12, 14, 8.0), .1), .10); M.kurang(kotak((0, -7.2, 1.0), (12, 3.2, 8), .3), .15); BW, BH, BY = 3.6, 2.15, -1.28; zf = 4.02
M.tambah(prisma(poli_bulat([(-BW / 2 - .42, -BH / 2 - .42), (BW / 2 + .42, -BH / 2 - .42), (BW / 2 + .42, BH / 2 + .42), (-BW / 2 - .42, BH / 2 + .42)], .35), zf - .75, zf + .22, .08, 'z', c=(0, BY, 0)), .12); M.kurang(kotak((0, BY, zf + .1), (BW, BH, 1.0), .18), .04); M.kurang(kotak((0, BY, zf - .4), (BW - .5, BH - .5, 2.0), .15), .04)
for y in (-3.55, -3.95, -4.35): M.kurang(kotak((0, y, 4.0), (2.2 - .25 * abs(y + 3.9), .13, 2.4), .06), .03)
j = dari_medan(M, .105, 5200); cb = polos('#23272e', .42, 0, .05, .02, kotor=.4, motif=[(lambda P, i: np.maximum(np.abs(np.abs(P[:, 0]) - 1.45) - .17, .15 - P[:, 1]), '#d9772a', .4)]); sk = jm / k
tp.tambah(ubah(j, None, (0, 0, 0), sk), (lambda P, N, px, i: cb(P / sk, N, px / sk, i)), kepadatan=1.1)
tp.tambah(ubah(balok((BW + .06, BH + .06, .10), .03, 2, (0, BY, zf - .28)), None, (0, 0, 0), sk), polos('#0d2a1c', .04, .0, .02), kepadatan=.7)
for sg in (-1, 1): tp.tambah(ubah(bubut([(.62, 0), (.66, .06), (.62, .30), (.52, .40), (0, .42)], 26, (sg * (kr - .06), 0, 0), (sg, 0, 0), tajam=50), None, (0, 0, 0), sk), polos('#d9772a', .45), kepadatan=.7)
tp.rakit(512, dua_sisi=True); tempel_benda(g, tp, 'topeng', PT)
# ---- mesin las kecil di punggung
ms = Benda('mesin'); mr, ht = polos('#b8392c', .38, 0, .05, .03, kotor=.4), polos('#24272c', .6, kotor=.3)
sirip = lambda P: -.0030 * ss((np.abs(((P[:, 1] / .0125) % 1.) - .5) - .22) / .06) * (np.abs(P[:, 1] + .010) < .056) * (np.abs(P[:, 2]) < .032)
ms.tambah(balok((.215, .165, .088), .010, 3), mr); [ms.tambah(balok((.012, .172, .096), .006, 3, (sg * .108, 0, 0)), ht, tinggi=sirip) for sg in (-1, 1)]; ms.tambah(balok((.150, .105, .004), .002, 1, (-.012, .004, -.0445)), polos('#1c1f24', .35, motif=[(lambda P, i: np.maximum(np.abs(P[:, 0] + .046) - .026, np.abs(P[:, 1] - .030) - .011), '#0b2a16', .1), (lambda P, i: np.maximum(np.abs(np.abs(P[:, 0] + .046) - .009) - .0045, np.abs(P[:, 1] - .030) - .0065), '#7be08a', .2)]), kepadatan=1.3); ms.tambah(ubah(bubut([(.0175, 0), (.0175, .010), (.0150, .014), (0, .015)], 22, tajam=50), rotx(-np.pi / 2), (.028, .022, -.046)), polos('#d9772a', .4)); ms.tambah([ubah(balok((.0026, .012, .002), .0006, 1), None, (.028, .031, -.0615))], polos('#f4f2ea', .5), kepadatan=.6)
for x in (-.060, .012): ms.tambah(ubah(bubut([(.0145, 0), (.0145, .004), (.0110, .006), (.0110, .020), (.0085, .022), (0, .022)], 20, tajam=50), rotx(-np.pi / 2), (x, -.028, -.046)), logam('#8d9298', .35))
ms.tambah(sapu(haluskan_jalur([(-.060, .080, 0), (-.058, .108, 0), (-.030, .118, 0), (.030, .118, 0), (.058, .108, 0), (.060, .080, 0)], 5), persegi(.020, .012, .005, 3), atas=(0, 0, 1)), ht); [ms.tambah(silin((x, y, .040), (x, y, .052), .009, bevel=.002, sisi=14), ht, kepadatan=.5) for x in (-.08, .08) for y in (-.055, .055)]; ms.rakit(512)
f = luar(o, tempel=True); ym = B.y_dada - .085 * k; S, _ = sinar(f, np.array([[x * k, ym + y * k, -.6] for x in (-.07, 0, .07) for y in (-.07, 0, .07)]), np.array([[0, 0, 1.]] * 9)); pm = np.array([0, ym, S[:, 2].min() - .050 * k]); RM = rotx(.04); tempel_benda(g, ms, 'dada', pm, RM); SK = pm + RM @ np.array([-.060, -.028, -.068]) * k
# ---- stang las + elektroda (tangan kanan)
a = Alat('stang', 'genggam', .0140, [kapsul((0, -.075, 0), (0, .075, 0), .0140)]); a.tambah(bubut([(0, -.100), (.0085, -.099), (.0100, -.092), (.0118, -.080), (.0150, -.072), (.0138, -.060), (.0138, .055), (.0158, .066), (.0215, .072), (.0215, .078), (.0130, .084), (0, .085)], 22, tajam=42), polos('#d9772a', .55, bintik=.08, relief=lambda P: .0008 * np.sin(P[:, 1] * 900) * (np.abs(P[:, 1]) < .055), kotor=.3)); lg = logam('#a4763a', .38, .1, kotor=.4)
a.tambah(balok((.016, .058, .018), .004, 2, (0, .110, 0)), lg); a.tambah(ubah(balok((.012, .052, .0055), .002, 2), rotx(-.16), (0, .108, -.0165)), lg); a.tambah(ubah(ekstrusi(poli_bulat([(-.004, -.014), (.004, -.014), (.004, .014), (-.004, .014)], .002), .010, .002), rotx(.5), (0, .082, -.0215)), polos('#22252a', .5), kepadatan=.6)
DE = satuan((0, .22, .975)); E0 = np.array([0, .128, -.010]); LE = .235; UE = E0 + DE * LE; a.tambah(silin(E0, E0 + DE * .030, .0017, bevel=.0004, sisi=10), logam('#c5c9cd', .3), kepadatan=.8); a.tambah(silin(E0 + DE * .030, UE, .0030, bevel=.0008, sisi=12), polos('#b9b2a2', .85, bintik=.12, skala=.004, motif=[(lambda P, i: ((UE - P) @ DE) - .010, '#4a2c1c', .7)]), kepadatan=.9); GR = pakai(g, 'kanan', 'stang', a.jadi(384), miring=.75); AS = g.A['stang']
# ---- tang penjepit dan dua pelat baja (tangan kiri); jalur las sepanjang sumbu Y alat, muka pelat ke +X
a = Alat('tang', 'genggam', .0150, [kapsul((0, -.085, .0), (0, .075, 0), .0150)]); bj = logam('#8f959b', .34, .10, 1, kotor=.4); kg = karet('#a32b24', .7)
for sg in (-1, 1): a.tambah(sapu(haluskan_jalur([(0, -.105, sg * .0125), (0, -.060, sg * .0095), (0, .010, sg * .0085), (0, .060, sg * .0085)], 6), persegi(.013, .0105, .004, 3), atas=(0, 0, 1)), kg); a.tambah(sapu(haluskan_jalur([(0, .055, sg * .0085), (0, .080, sg * .0060), (0, .100, -sg * .0090)], 5), persegi(.011, .012, .003, 2), atas=(0, 0, 1)), bj)
a.tambah(silin((-.0085, .084, 0), (.0085, .084, 0), .0085, bevel=.0015, sisi=18), logam('#6d7277', .4)); [a.tambah(sapu(haluskan_jalur([(sg * .0060, .092, 0), (sg * .0115, .112, 0), (sg * .0085, .150, 0)], 5), persegi(.024, .0085, .003, 2), atas=(1, 0, 0)), bj) for sg in (-1, 1)]
Y0, Y1 = .128, .318
def baja(P, N, px, i): n = len(P); v = fbm(P / .03, 3, 4); s = derau(P / (.0011, .0011, .07), 5); w = np.tile(lin('#8d9399'), (n, 1)) * (1 + .10 * s + .08 * v)[:, None]; d = np.abs(P[:, 2]) + .003 * v; w = campur(w, lin('#4f6fa8'), .60 * np.exp(-((d - .0185) / .0045) ** 2)); w = campur(w, lin('#a5702f'), .70 * np.exp(-((d - .0120) / .0040) ** 2)); w = campur(w, lin('#3f3a38'), .65 * ss((.0085 - d) / .003)); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.34 + .10 * s + .2 * ss((.0085 - d) / .003), 0, 1), logam=np.full(n, .95))
[a.tambah(balok((.0055, Y1 - Y0, .058), .0012, 2, (0, (Y0 + Y1) / 2, sg * .0296)), baja, kepadatan=1.1) for sg in (-1, 1)]; yy = np.linspace(Y0 + .012, Y1 - .010, 60); a.tambah(sapu(np.stack([0 * yy + .0030, yy, .0006 * np.sin(yy * 700)], 1), lingkaran(1., 10, (.0036, .0052)), skala=1 + .13 * np.sin(yy * 1150), atas=(1, 0, 0), tajam=80), logam('#7a7d82', .35, .1, kotor=.3), kepadatan=1.); GL = pakai(g, 'kiri', 'tang', a.jadi(512), miring=.55); AT = g.A['tang']
# ---- busur dan percik api
rg = np.random.default_rng(7); J = [bola(.0100, (0, 0, 0), 12, 8)]
for i in range(16): d = satuan(rg.normal(size=3) + (0, .35, 0)); J.append(ubah(bubut([(0, -.1), (.16, 0), (.05, .55), (0, 1.)], 6, tajam=80), dari_ke((0, 1., 0), d), (0, 0, 0), np.array([.0110, .024 + .030 * rg.random(), .0110])))
bs = gabung(J); UB = AS['c'] + AS['R'] @ UE * k; g.r.tulang('busur', 'tangan_kanan', UB); o.jala.append(Jala(UB + bs.V * 1.75 * k, bs.F, bs.N, Bahan('busur', '#ffffff', .3, 0., pancar='#e9f3ff')).kaku(g.r.idx['busur'])); pr = bola((.0026, .0062, .0026), (0, 0, 0), 8, 6); BP = Bahan('percik', '#ffd27a', .4, 0., pancar='#ffb347'); NP = 8
for i in range(NP): n_ = 'percik%d' % (i + 1); g.r.tulang(n_, 'tangan_kanan', UB); o.jala.append(Jala(UB + pr.V * 1.7 * k, pr.F, pr.N, BP).kaku(g.r.idx[n_]))
def di_(W, tl, p0): return W[tl][:3, :3] @ (np.asarray(p0) - g.r.pos[tl]) + W[tl][:3, 3]
TAU = 2 * np.pi
def busur_(W, P):
    t, e = P.get('t', 0.), P['_kw'].get('api', 0.)
    if e <= 0: return np.eye(3) * 1e-3
    return euler(np.array([.5 * np.sin(TAU * 1.3 * t), .8 * np.sin(TAU * .7 * t), .5 * np.sin(TAU * 1.1 * t + 1)]) * ss(e)) * max(e * (.80 + .20 * np.sin(TAU * 9.1 * t) + .14 * np.sin(TAU * 13.3 * t + 1.)), 1e-3)
def percik_(i):
    a_ = 2.4 * i + .7; v = np.array([np.cos(a_) * (.30 + .08 * (i % 3)), .60 + .12 * ((i * 5) % 4), np.sin(a_) * .26 + .12]); R_ = dari_ke((0, 1., 0), satuan(v + np.array([0, -.9, 0])))
    def f(W, P):
        t, e = P.get('t', 0.), P['_kw'].get('api', 0.); L = .66; u = (t / L + i / NP) % 1.
        if e <= 0: return R_ * 1e-3
        return R_ * max(e * np.sin(np.pi * u) ** .7, 1e-3), (v * u * L + np.array([0, -2.7, 0]) * (u * L) ** 2) * k
    return f
g.gantung['busur'] = busur_
for i in range(NP): g.gantung['percik%d' % (i + 1)] = percik_(i)
# ---- kabel lentur dari mesin ke pangkal stang: panjang tetap, menggantung di sisi kanan badan
NK = 10; UK = AS['c'] + AS['R'] @ np.array([0, -.096, 0]) * k; PK = .86 * k
def lengkung(S0, S1, d1, n=61):
    def kurva(h): Q = [S0, S0 + np.array([-.10 * k, -.02 * k - .35 * h, -.055 * k]), S0 + np.array([-.17 * k, -h, .02 * k]), S1 + d1 * .10 * k + np.array([-.045 * k, -h * .95, -.02 * k]), S1 + d1 * .085 * k, S1]; t = np.linspace(0, 1, n)[:, None]; C_ = [1, 5, 10, 10, 5, 1]; return sum(C_[i] * (1 - t) ** (5 - i) * t ** i * Q[i] for i in range(6))
    lo, hi = 0., 1.5 * k
    for _ in range(18): m = (lo + hi) / 2; (lo, hi) = (m, hi) if np.linalg.norm(np.diff(kurva(m), axis=0), axis=1).sum() < PK else (lo, m)
    P = kurva((lo + hi) / 2); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); u = np.linspace(0, s[-1], NK); return np.stack([np.interp(u, s, P[:, c]) for c in range(3)], 1)
B0 = np.stack([SK + np.array([0, -i * PK / (NK - 1), 0]) for i in range(NK)])
for i in range(NK): g.r.tulang('kabel%d' % (i + 1), 'dada', B0[i])
def simpul(W):
    kunci = W['tangan_kanan'].tobytes() + W['dada'].tobytes()
    if simpul.k != kunci: simpul.k = kunci; P = lengkung(di_(W, 'dada', SK), di_(W, 'tangan_kanan', UK), -(W['tangan_kanan'][:3, :3] @ AS['R'][:, 1])); T_ = np.gradient(P, axis=0); T_[0] = W['dada'][:3, :3] @ RM @ np.array([-.25, -.15, -1.]) * np.linalg.norm(T_[0]); T_[-1] = W['tangan_kanan'][:3, :3] @ AS['R'][:, 1]; simpul.v = P, satuan_baris(T_)
    return simpul.v
simpul.k = None
for i in range(NK): g.gantung['kabel%d' % (i + 1)] = lambda W, P, i=i: (lambda q: (dari_ke((0, -1., 0), q[1][i]), q[0][i] - di_(W, 'dada', B0[i])))(simpul(W))
t = np.linspace(0, 1, 90); kb = Benda('kabel'); kb.tambah(sapu(np.stack([0 * t, -t * PK / k, 0 * t], 1), lingkaran(.0058, 9), ujung=False), karet('#17181b', .55)); kb.tambah(bubut([(.0058, -.046), (.0085, -.040), (.0095, -.012), (.0110, .004), (0, .005)], 14, tajam=50), karet('#17181b', .6)); kb.rakit(192)
for j in kb.jala: V = SK + j.V * k; x = np.clip((SK[1] - V[:, 1]) / (PK / (NK - 1)), 0, NK - 1 - 1e-6); i0 = x.astype(int); u = x - i0; w = u * u * (3 - 2 * u); J_4 = np.zeros((len(V), 4), np.uint8); W_4 = np.zeros((len(V), 4)); J_4[:, 0] = [g.r.idx['kabel%d' % (i + 1)] for i in i0]; J_4[:, 1] = [g.r.idx['kabel%d' % (i + 2)] for i in i0]; W_4[:, 0], W_4[:, 1] = 1 - w, w; o.jala.append(Jala(V, j.F, j.N, j.bahan, j.UV, J_4, W_4, j.C))
# ---- pose
NAIK = -1.52; tb = lambda a: {'lain': {'topeng': (a, 0, 0)}}; KK = dict(kaki_kanan=dict(di=(-.120, None, -.02)), kaki_kiri=dict(di=(.120, None, .02)))
st = lambda x=-.255, y=-.205, z=.190, Y=(.10, .22, .97), Z=(.10, -.95, .25), **e: g.ik_alat('stang', (x, y, z), Y, Z, siku=(-.35, -1, -.7), **{**dict(kaku=1.2), **e}); tg = lambda x=.250, y=-.195, z=.200, Y=(-.30, .30, .90), **e: g.ik_alat('tang', (x, y, z), Y, **{**dict(telapak=(-.80, -.55, 0), jari=(-.1, -.2, .97), siku=(.35, -1, -.7), kaku=1.2), **e})
P0 = dasar_klip(g, dict(jari=GR, tangan=st()), dict(jari=GL, tangan=tg()), Dj=1.15, ayun=.35, kuat=.9, jalan_kw=tb(NAIK), **tb(NAIK), **KK)
# mengelas: pelat mendatar di depan perut, ujung elektroda berjalan sepanjang jalur las
LB = dict(badan=(.10, 0, 0), dada=(.07, 0, 0), leher=(.08, 0, 0), kepala=(.20, -.02, 0), pandang=(0, -.12), kaki_kanan=dict(di=(-.135, None, -.05)), kaki_kiri=dict(di=(.135, None, .06))); PL = g.pose(P0, tangan_kiri=g.ik_alat('tang', (.150, -.115, .370), (-.93, -.04, .36), (.36, -.06, .93), siku=(.8, -1, -.2), kaku=2.), **LB); WL = g.r.fk(PL['R'], PL['T']); alat_d = lambda A_, q, p: di_(WL, 'tangan_' + q, A_['c'] + A_['R'] @ np.asarray(p, float) * k); RT = WL['tangan_kiri'][:3, :3] @ AT['R']; ATAS = RT[:, 0]
def las(y, naik=0., a=0., **e):
    q = alat_d(AT, 'kiri', (.0062, y, 0)) + ATAS * naik * k; Zt = satuan(-ATAS + RT[:, 1] * .22 + np.array([0, 0, .10])); Yt = satuan(np.array([.55, .10, .83]) - (np.array([.55, .10, .83]) @ Zt) * Zt); R_ = np.stack([np.cross(Yt, Zt), Yt, Zt], 1); Dt = DE[1] * Yt + DE[2] * Zt; d = g.ik_alat('stang', (0, 0, 0), Yt, Zt, ruang='dunia', siku=(-.75, -1, -.3), kaku=1.6); d['titik'] = UB; d['di'] = q / k; return g.pose(PL, tangan_kanan=d, **{**tb(a), **e})
Ys = np.linspace(Y1 - .020, Y0 + .040, 7); ng = dict(kepala=(.30, -.02, 0)); ks = [(0, P0), (1.35, las(Ys[0], .060, NAIK)), (1.62, las(Ys[0], .060, NAIK, kepala=(.10, -.02, 0))), (2.05, las(Ys[0], .058, 0., **ng)), (2.45, las(Ys[0], .040)), (2.90, las(Ys[0], .0025))] + [(3.0 + 3.8 * i / 6, las(y, .0025, kepala=(.20, -.05 + .05 * i / 6, 0))) for i, y in enumerate(Ys)] + [(7.25, las(Ys[-1], .060)), (7.55, las(Ys[-1], .070, kepala=(.24, .02, 0))), (8.05, las(Ys[-1], .075, NAIK, kepala=(.10, .02, 0))), (8.55, las(Ys[-1], .080, NAIK)), (10., P0)]; f10 = g.jalur(ks)
def mengelas(t): P = f10(t); P['_kw'] = {**P['_kw'], 'api': float(ss((t - 2.92) / .12) * ss((6.86 - t) / .14))}; return g.hidup(P, t, 10., .35, kedip=not 2.0 < t < 7.9)
g.klip('Mengelas', 10., mengelas)
def PR(r=0., **e):
    """Pelat diangkat ke depan muka; muka lasnya (sumbu X alat) menghadap mata, lalu dimiringkan sedikit untuk melihat pantulan cahaya."""
    X = satuan((-.05 + .30 * r, .62, -.76)); Y = np.array([-.80, .46, .38]); Y = satuan(Y - (Y @ X) * X); return g.pose(P0, tangan_kiri=g.ik_alat('tang', (.195, .035, .330), Y, np.cross(X, Y), siku=(.6, -1, -.25), kaku=1.3), badan=(.02, .04, 0), dada=(.02, .05, 0), **{**dict(kepala=(.16, .06, .04), leher=(.04, 0, 0), pandang=(-.02, -.10)), **e})
klip_jalur(g, 'Memeriksa Hasil', 6., [(0, P0), (1.3, PR()), (2.1, PR(.6, kepala=(.16, .10, -.04))), (2.9, PR(-.6, kepala=(.17, .03, .08))), (3.5, PR()), (3.9, PR(kepala=(.26, .05, .03))), (4.3, PR(kepala=(.10, .05, .03))), (6., P0)], .7); simpan(o, 'tukang_las', 'Tukang Las')
