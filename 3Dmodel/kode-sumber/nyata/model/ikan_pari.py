"""Ikan pari totol biru (penghuni terumbu karang Nusantara): badan pipih lonjong berwarna zaitun kekuningan dengan totol biru terang, mata menonjol dan spirakel di belakangnya,
perut putih dengan mulut, lubang hidung, dan lima pasang celah insang, sirip perut, ekor bergaris biru dengan duri sengat dan lipatan sirip. Tepi sirip dada bertulang banyak sehingga beriak seperti aslinya.
Klip: Diam, Berenang, Menggali Pasir, Mengibaskan Ekor."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = HewanAir('Ikan Pari'); Y0, Z0, WX, AF, AB = .130, .020, .262, .240, .250                     # tinggi melayang, pusat cakram, setengah lebar, setengah panjang depan/belakang
az = lambda z: np.where(z > Z0, AF, AB)
def rho(P): x, z = np.abs(P[:, 0]), P[:, 2]; return (np.clip(x / WX, 1e-9, None) ** 2.12 + np.clip(np.abs(z - Z0) / az(z), 1e-9, None) ** 2.12) ** (1 / 2.12)
sudut = lambda P: np.arctan2(np.abs(P[:, 0]) / WX, (P[:, 2] - Z0) / az(P[:, 2]))                 # 0 = moncong, pi = pangkal ekor
def cakram(P):
    r = rho(P); y = P[:, 1] - Y0; q = np.clip(1 - r * r, 0, 1); a, b = .0300 * q ** 1.10, .0125 * q ** .85; m, t = (a - b) / 2, (a + b) / 2; e = np.maximum(r - 1, 0) * .25; d = np.where(r < 1, np.abs(y - m) - t, 0); return np.where(r < 1, d / np.sqrt(1 + (.30 * r) ** 2), np.hypot(e, y)) - .0031
# ---------------------------------------------------------------- rangka
h.tulang('badan', None, (0, Y0 + .010, Z0)); h.tulang('kepala', 'badan', (0, Y0 + .015, .085)); ZE = list(np.linspace(-.205, -.795, 11)); YE = lambda z: Y0 + .013 - .012 * np.clip((-z - .2) / .6, 0, 1); h.ne = h.deret('ekor', 'badan', [(0, YE(z), z) for z in ZE]); UE = np.array([0, YE(-.86), -.86])
TH = np.radians([24, 52, 80, 108, 136, 160]); titik = lambda r, t: np.array([WX * np.sin(t) * r, Y0 + .012 * (1 - r), Z0 + (AF if np.cos(t) > 0 else AB) * np.cos(t) * r]); NS = len(TH)
for i, t in enumerate(TH): h.pasang('sirip%da_%%s' % (i + 1), 'badan', titik(.36, t)); h.pasang('sirip%db_%%s' % (i + 1), 'sirip%da_%%s' % (i + 1), titik(.66, t)); h.pasang('sirip%dc_%%s' % (i + 1), 'sirip%db_%%s' % (i + 1), titik(.86, t))
SPR = np.array([.034, Y0 + .008, -.215]); h.pasang('sirip_perut_%s', 'badan', SPR)
h.tulang('gundukan', None if False else 'badan', (0, .004, Z0)); [h.tulang('butir%d' % (i + 1), 'badan', (0, .010, Z0)) for i in range(6)]; h.tulang('taburan', 'badan', (0, Y0 + .004, Z0))
# ---------------------------------------------------------------- badan (medan jarak)
M = Medan(); M.tambah(bebas(cakram, (-WX - .006, Y0 - .02, Z0 - AB - .006), (WX + .006, Y0 + .04, Z0 + AF + .006)))
M.tambah(lorong([((Y0 + .010, .195), .030, .014, .010), ((Y0 + .013, .150), .050, .025, .013), ((Y0 + .015, .095), .062, .034, .016), ((Y0 + .015, .030), .066, .037, .017), ((Y0 + .014, -.060), .056, .033, .016), ((Y0 + .013, -.140), .036, .025, .014), ((Y0 + .013, -.215), .0215, .0165, .0135)], (.030, .015), n=70), .030)
tl = lorong([((YE(-.15), -.15), .0240, .0170, .0140), ((YE(-.215), -.215), .0195, .0150, .0130), ((YE(-.29), -.29), .0150, .0125, .0115), ((YE(-.40), -.40), .0118, .0105, .0098), ((YE(-.52), -.52), .0092, .0085, .0082), ((YE(-.66), -.66), .0068, .0064, .0062), ((YE(-.80), -.80), .0046, .0044, .0044), ((YE(-.855), -.855), .0034, .0034, .0034)], (.01, .006), n=90); M.tambah(tl, .012)
for sg in (-1, 1): M.tambah(elips((sg * .0440, Y0 + .0440, .1060), (.0200, .0175, .0240)), .014); M.tambah(elips((sg * .0520, Y0 + .034, .0700), (.0150, .0120, .0170)), .012); M.kurang(elips((sg * .0560, Y0 + .0450, .0690), (.0085, .0100, .0125), rotz(-sg * .7)), .005)
for sg in (-1, 1): M.tambah(sirip([((sg * .024, Y0 + .009, -.205), .034, .0060), ((sg * .050, Y0 + .007, -.236), .030, .0046), ((sg * .074, Y0 + .005, -.268), .020, .0034), ((sg * .086, Y0 + .004, -.288), .009, .0026)], bulat=(.01, .006)), .010)
MB = np.array([0, Y0 - .012, .128]); M.kurang(elips((0, Y0 - .0165, .128), (.024, .0065, .0055)), .004)
SL = [(.0520 - .0035 * i, .078 - .0165 * i) for i in range(5)]
for x, z in SL:
    for sg in (-1, 1): M.kurang(elips((sg * x, Y0 - .0155, z), (.0090, .0050, .0022), roty(sg * .35)), .002)
for sg in (-1, 1): M.kurang(elips((sg * .021, Y0 - .0120, .149), (.0065, .0050, .0038), roty(sg * .5)), .002)
# ---------------------------------------------------------------- bobot kulit
bt_e = h.ruas_bobot(['badan'] + h.ne, UE, .5); ix = h.r.idx
def bobot(V):
    n = len(V); r, t = rho(V), sudut(V); W = np.zeros((n, len(h.r.nama))); s1, s2, s3 = ss((r - .20) / .34), ss((r - .50) / .32), ss((r - .75) / .24); K = np.concatenate([[0.], TH, [np.pi]]); k = np.clip(np.searchsorted(K, t, side='right') - 1, 0, NS); f = np.clip((t - K[k]) / (K[k + 1] - K[k]), 0, 1); f = f * f * (3 - 2 * f) * .6 + f * .4; kiri = V[:, 0] >= 0; tepi = np.clip(np.abs(V[:, 0]) / .02, 0, 1)
    for j in range(NS):
        w = np.where(k == j + 1, 1 - f, 0) + np.where(k == j, f, 0)
        for q, m in (('kiri', kiri), ('kanan', ~kiri)): u = w * m * tepi; W[:, ix['sirip%da_%s' % (j + 1, q)]] += u * (s1 - s2); W[:, ix['sirip%db_%s' % (j + 1, q)]] += u * (s2 - s3); W[:, ix['sirip%dc_%s' % (j + 1, q)]] += u * s3
    sisa = np.clip(1 - W.sum(1), 0, 1); kp = ss((V[:, 2] - .055) / .05) * ss((.16 - np.abs(V[:, 0]) * 1.4) / .06); W[:, ix['kepala']] += sisa * kp; W[:, ix['badan']] += sisa * (1 - kp)
    mt = ss((-.185 - V[:, 2]) / .055) * np.maximum(ss((.032 - np.abs(V[:, 0])) / .014), ss((-.285 - V[:, 2]) / .01)); W = W * (1 - mt[:, None]) + bt_e(V) * mt[:, None]
    mp = ss((np.abs(V[:, 0]) - .024) / .020) * ss((-Z0 - AB + .262 - V[:, 2] - .235) / .02) * ss((r - .97) / .03) * ss((V[:, 2] + .33) / .01)
    for q, m in (('kiri', kiri), ('kanan', ~kiri)): e = np.zeros_like(W); e[:, ix['sirip_perut_' + q]] = 1; g = (mp * m)[:, None]; W = W * (1 - g) + e * g
    return W
# ---------------------------------------------------------------- warna: zaitun kekuningan bertotol biru, perut putih
rg = np.random.default_rng(17); ttk, jr_ = [], []
for _ in range(9000):
    p = np.array([rg.uniform(-WX, WX), 0, rg.uniform(Z0 - AB, Z0 + AF)]); r = float(rho(p[None])[0])
    if r > .965: continue
    R = np.interp(r, [0, .45, .8, 1], [.0098, .0088, .0060, .0038]) * rg.uniform(.72, 1.22)
    if any(np.hypot(*(p[[0, 2]] - q)) < (R + s) * 1.42 + .0016 for q, s in zip(ttk, jr_)): continue
    ttk.append(p[[0, 2]]); jr_.append(R)
po = cKDTree(np.array(ttk)); jr_ = np.array(jr_); zt, kn, bi, pt = lin('#8d7636'), lin('#b8933f'), lin('#1c86e0'), lin('#efeadc')
def totol(P): d, i = po.query(P[:, [0, 2]], k=4); return (d - jr_[i] * (1 + .10 * derau(P / .006, 5))[:, None]).min(1)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); r = rho(P); v, g = fbm(P / .05, 4, 3), fbm(P / .010, 3, 8); ek = ss((-.215 - z) / .03) * ss((.030 - np.abs(x)) / .008); w = np.tile(zt, (n, 1)) * (1 + .22 * v + .10 * g)[:, None]; w = campur(w, kn, ss((r - .62) / .38) * .75 * (1 - ek)); w = campur(w, zt * .52, .55 * ss((v - .05) / .3) * (r < .8)); d = totol(P); up = ss((N[:, 1] - .42) / .22); w = campur(w, zt * .45, ss((.0032 - d) / .003) * .45 * up * (1 - ek)); w = campur(w, bi * (1 + .25 * g[:, None]), topeng(d, max(px, .0006), 1.8) * up * (1 - ek))
    a = np.arctan2(np.abs(x), y - YE(z)); s = ss((.34 - np.abs(a - .98)) / .16) * ek; w = campur(w, zt * .55, ek * .45); w = campur(w, bi * .92, s * .95); w = campur(w, bi * .85, ek * ss((-.62 - z) / .10) * .85); bw = ss((-N[:, 1] - .15) / .30) * (1 - ek * ss((-.30 - z) / .05)); p2 = np.tile(pt, (n, 1)) * (1 + .06 * v)[:, None]; p2 = campur(p2, kn * .9, ss((r - .86) / .12) * .55); w = campur(w, p2, bw)
    q = np.abs(x); m = np.exp(-(((q / .026) ** 2 + ((z - .128) / .0052) ** 2)) ** 1.5) * bw; w = campur(w, lin('#6d3a34'), .85 * m)
    for X, Z in SL: c, s_ = np.cos(.35), np.sin(.35); u, t = (q - X) * c - (z - Z) * s_, (q - X) * s_ + (z - Z) * c; w = campur(w, lin('#8a5a52'), .80 * np.exp(-((u / .0085) ** 2 + (t / .0022) ** 2) ** 1.5) * bw)
    w = campur(w, lin('#7d5048'), .8 * np.exp(-(((q - .021) / .0060) ** 2 + ((z - .149) / .0032) ** 2) ** 1.5) * bw); sp = np.linalg.norm((np.column_stack([q, y, z]) - (.0560, Y0 + .0450, .0690)) / (.0092, .0110, .0132), axis=1); w = campur(w, lin('#1a1510'), ss((1.02 - sp) / .35) * .9); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.40 + .10 * g - .06 * bw, .1, 1), bulu=1.)
jari_ = lambda P: np.sin(sudut(P) * 74.) * ss((rho(P) - .55) / .3) * ss((1.02 - rho(P)) / .05)                      # jari-jari tulang rawan samar di sirip dada
M.h_normal = .004; V, F = jala_medan(M, .0030, detail=False); V, F = kurangi(V, F, 13500, fokus=[((0, Y0 + .03, .10), .11, 1.9)]); V = tempel(V, M, 2, detail=False, maks=.003); F = arah_luar(V, F, M); V, F = bersihkan(V, F, 1e-6); V, F = buang_serpihan(V, F, .02)
V, F = belah(V, F, lambda V, F: (lambda c: np.where((c[:, 2] < -.22) & (np.abs(c[:, 0]) < .03), .0125, np.where(rho(c) > .80, .024, .034)))(V[F].mean(1)), lambda P: tempel(P, M, 2, detail=False), 6); N = M.normal(V, h=.0010, detail=False); G = normal_jala(V, F); q = (N * G).sum(1) < .2; N[q] = G[q]     # ekor dan tepi sirip dibelah agar lekuknya mulus
J4, W4 = empat(haluskan_bobot(bobot(V), F, 5)); kl = Jala(V, F, N, None, None, J4, W4); kl.medan = M; kc = kat_licin(warna, .42, .04, .02, relief=lambda P: .00030 * jari_(P) + .00026 * fbm(P / .0035, 2, 3)); h.b.tambah(kl, kc[0], tulang='*', tinggi=kc[1])
h.mata((.0520, Y0 + .0490, .1090), .0136, (.86, .34, .38), iris='#d9a92f', pupil='datar', kelopak='#96803e', tutup=.30, bawah=.20, sklera='#4a3a16', besar_iris=1.25, tepi='#2a2210', tepi_iris=.35)
# ---------------------------------------------------------------- duri sengat dan lipatan sirip ekor
for x, z, L in ((.0014, -.392, .050), (-.0016, -.402, .036)): y = YE(z) + .0086; h.keras(duri([(x, y - .003, z + .010), (x, y + .0025, z - L * .45), (x, y + .0040, z - L)], .0026, .0003, 8, 5, elips=(1.25, .7)), cat_tanduk('#e6dcc0', '#b9a47a', sk=.004, kasar=.35), h.ne[3], kepadatan=1.4)
zz = np.linspace(-.50, -.845, 22); hg = np.interp(-zz, [.50, .56, .68, .80, .845], [.0010, .0095, .0150, .0100, .0020]); fl = sapu([(0, YE(z) - .0030 - a / 2, z) for z, a in zip(zz, hg)], persegi(.0016, 1., .0004, 1), skala=np.stack([np.ones(22), hg], 1), atas=(0, 1, 0)); h.lentur(fl, kat_licin(lambda P, N, px, info: campur(np.tile(bi * .8, (len(P), 1)), zt * .6, ss((YE(P[:, 2]) - P[:, 1] - .006) / .008)), .4)[0], ['badan'] + h.ne, UE, 1.3, lebar=.5)
# ---------------------------------------------------------------- pasir (hanya tampak pada klip Menggali Pasir)
def cat_pasir(P, N, px, info): n = len(P); g = derau(P / .0016, 3); v = fbm(P / .02, 3, 5); return dict(warna=np.clip(np.tile(lin('#d9c59a'), (n, 1)) * (1 + .22 * g + .12 * v)[:, None], 0, 1), kasar=np.full(n, .95), logam=np.zeros(n))
a = np.linspace(0, TAU, 73)[:-1]; ta = [np.array([WX * np.sin(q), .002, Z0 + (AF if np.cos(q) > 0 else AB) * np.cos(q)]) * (1.03, 1, 1.03) for q in a]; h.keras(sapu(ta, lingkaran(1., 11, (1, .34)), skala=.034 + .007 * np.sin(a * 3 + 1) + .004 * np.sin(a * 7 + 2) + .002 * np.sin(a * 13), tutup=True, atas=(0, 1, 0), tajam=80), cat_pasir, 'gundukan', kepadatan=.55, tinggi=lambda P: .0012 * derau(P / .0022, 3) + .003 * fbm(P / .02, 2, 4), bayang=False)
bd_ = Bahan('debu_pasir', '#dcc9a2', 1., 0., tembus=.22)
for i in range(6):
    t = TAU * (i + .5) / 6; c0 = np.array([np.sin(t) * WX * .92, .012, Z0 + np.cos(t) * AF * .92]); g = np.random.default_rng(i + 3); h.keras([bola(g.uniform(.0014, .0042), tuple(c0 + g.normal(size=3) * (.036, .014, .036)), 6, 5) for _ in range(20)], cat_pasir, 'butir%d' % (i + 1), kepadatan=.35, bayang=False); q = asap_bola(np.random.default_rng(i + 31), 7, .046); q = Jala(q.V * (1, .7, 1) + c0, q.F, q.N, bd_); q.tulang = 'butir%d' % (i + 1); h.b.bening.append(q)
def selimut(P): r = rho(P); d = np.hypot(np.abs(P[:, 0]) - .050, P[:, 2] - .098); return .10 + 1.1 * fbm(P * (1, 0, 1) / .055 + 3.1, 3, 9) - .62 * ss((r - .30) / .5) + 1.4 * np.clip(1 - d / .062, 0, 1) + 3. * ss((r - .955) / .02) + 3. * ss((-.17 - P[:, 2]) / .03) * (np.abs(P[:, 0]) < .05)   # < 0 = tertutup pasir
at_ = N[F].mean(1)[:, 1] > .35; u, iv = np.unique(F[at_], return_inverse=True); Vs, Fs = V[u], iv.reshape(-1, 3); Vs, Fs = belah(Vs, Fs, lambda V, F: .013, lambda P: tempel(P, M, 2, detail=False), 5); Vs, Fs = potong(Vs, Fs, selimut); Vs, Fs = bersihkan(Vs, Fs, 1e-6); Ns = M.normal(Vs, .002, detail=False); Vs = Vs + Ns * (-.0009 + .0060 * ss(-selimut(Vs) / .30) * (.75 + .5 * fbm(Vs / .012, 2, 6)))[:, None]; h.keras(Jala(Vs, Fs, normal_jala(Vs, Fs), None), cat_pasir, 'taburan', kepadatan=.7, bayang=False, tinggi=lambda P: .0010 * derau(P / .0022, 3))
h.rakit(1792, 1152)
# ---------------------------------------------------------------- gerak
SB = {}
for i, t in enumerate(TH):
    for q, sg in SISI.items(): d = satuan(titik(1., t) - titik(.3, t)); d = np.array([d[0] * sg, 0, d[2]]); SB[(i, q)] = np.cross(satuan(d), (0, 1., 0))
AMP = np.array([.26, .64, .95, 1., .86, .55])
def riak(u, a, k=.92, dasar=0., tekuk=0., beda=0.):
    """Gelombang sirip dada berjalan dari moncong ke ekor. a = amplitudo (rad), dasar = angkatan tetap, tekuk = lengkung tepi tetap."""
    R = {}
    for (i, q), sb in SB.items(): f = TAU * u - k * i + (beda if q == 'kiri' else 0); m = AMP[i]; R['sirip%da_%s' % (i + 1, q)] = putar(sb, m * (dasar + a * .55 * np.sin(f))); R['sirip%db_%s' % (i + 1, q)] = putar(sb, m * (tekuk + a * .85 * np.sin(f - .55))); R['sirip%dc_%s' % (i + 1, q)] = putar(sb, m * (tekuk + a * .75 * np.sin(f - 1.15)))
    return R
def sembunyi(R, T):
    for n in ['gundukan', 'taburan'] + ['butir%d' % (i + 1) for i in range(6)]: R[n] = np.eye(3) * .001; T[n] = np.array([0, .0 if n == 'taburan' else Y0 - .0, 0])
    return R, T
def ekor(u, a, naik=1.9, fase=.62, sumbu_=1, k=1): return {n: (rotx, roty)[sumbu_](a * (1 + (naik - 1) * i / 10) * .66 * np.sin(TAU * k * u - fase * .64 * i)) for i, n in enumerate(h.ne)}
def perut(u, a): return {'sirip_perut_' + q: rotz(sg * a * np.sin(TAU * u - 4.8)) @ rotx(.5 * a * np.sin(TAU * u - 4.2)) for q, sg in SISI.items()}
def diam(t):
    u = t / 4.; R = gab(riak(2 * u, .17, .85, .02, -.02), ekor(u, .045), perut(2 * u, .12), h.kedipan(t, 4.), h.lirik(.12 * np.sin(TAU * u), .05)); T = {'badan': np.array([0, .007 * np.sin(TAU * 2 * u - .6), 0])}; R['kepala'] = rotx(.018 * np.sin(TAU * 2 * u)); return h.fk(*sembunyi(R, T))
def berenang(t):
    u = t / 1.2; R = gab(riak(u, .52, .96, .03, .0), ekor(u, .060, 1.5, .55), {n: rotx(.030 * np.sin(TAU * u - .7 * i)) for i, n in enumerate(h.ne)}, perut(u, .22), {'kepala': rotx(.03 * np.sin(TAU * u))}); R['badan'] = rotx(.035 * np.sin(TAU * u - 1.2)); T = {'badan': np.array([0, .085 + .016 * np.sin(TAU * u - .4), 0])}; return h.fk(*sembunyi(R, T))
DG = 7.; yg = PchipInterpolator([0, .3, 1.3, 1.6, 5.45, 6.6, 7.], [0, 0, -Y0 + .021, -Y0 + .0165, -Y0 + .0165, 0, 0])
def gali(t):
    u = t / DG; k = float(jendela(t, 1.2, 3.5, .45)); b = float(jendela(t, .5, 6.5, .8)); e = float(ss((t - 3.45) / .55) * ss((5.65 - t) / .45)); f = t / .5; R = gab(riak(2 * t / 4., .17 * (1 - b), .85, .02 * (1 - b), -.02 * (1 - b)), riak(f, .40 * k, 1.05, .16 * k, .03 * k), ekor(t / 3.5, .045), perut(t / 2., .12 * (1 - b)), h.kedipan(t, DG, [4.0, 4.7, 6.3]), h.lirik(.35 * float(jendela(t, 3.8, 5.0, .3)) * np.sin(TAU * (t - 3.8) / 1.2), 0)); y = float(yg(t)) + .010 * k * np.sin(TAU * f - 1.) * .6 + .007 * np.sin(TAU * 2 * t / 4. - .6) * (1 - b); T = {'badan': np.array([0, y, 0])}; R['kepala'] = rotx(-.05 * float(jendela(t, 3.7, 5.2, .4)))
    s = max(float(ss((t - 1.5) / 1.4) * ss((6.3 - t) / .8)), .001); R['gundukan'] = np.diag([s ** .25, s, s ** .25]) if s > .002 else np.eye(3) * .001; T['gundukan'] = np.array([0, -y, 0]); s = max(e, .001); R['taburan'] = np.diag([.97 + .03 * e, max(.55 + .45 * e, .001), .97 + .03 * e]) if e > .002 else np.eye(3) * .001; T['taburan'] = np.array([0, .0, 0])
    for i in range(6):
        a_ = ((t - 1.35 - .17 * i) / .85); n = np.floor(a_); a_ = a_ - n; hid = 0 <= n < 3; s = float(ss(a_ / .12) * ss((1 - a_) / .3)) if hid else 0.; q = TAU * (i + .5) / 6; R['butir%d' % (i + 1)] = np.eye(3) * max(s * 1.1, .001); T['butir%d' % (i + 1)] = np.array([np.sin(q) * .10 * a_, -y + .080 * 4 * a_ * (1 - a_), np.cos(q) * .10 * a_]) if hid else np.array([0, -y, 0])
    return h.fk(R, T)
DK = 3.; na = PchipInterpolator([0, .35, .8, 1.05, 1.22, 1.45, 1.75, 2.4, 3.], [0, .05, .48, .56, .84, .70, .38, .05, 0]); sa = PchipInterpolator([0, .5, .85, 1.12, 1.35, 1.65, 2.1, 3.], [0, .10, .35, -.38, .30, -.12, .03, 0])
def kibas(t):
    u = t / DK; b = float(jendela(t, .2, 2.7, .6)); R = gab(riak(2 * t / 3., .17, .85, .02 - .10 * b, -.02 - .05 * b), ekor(u, .045 * (1 - b)), perut(2 * u, .12), h.kedipan(t, DK, [1.02]), {'kepala': rotx(-.05 * b)}); T = {'badan': np.array([0, .007 * np.sin(TAU * 2 * u - .6) - .020 * b, -.018 * float(jendela(t, 1.0, 1.7, .25))])}
    for i, n in enumerate(h.ne): tt = max(t - .024 * i, 0.); R[n] = R[n] @ rotx(-float(-na(tt)) * (.40 + .022 * i) * 1.0) @ roty(float(sa(tt)) * (.26 + .02 * i))
    R['badan'] = rotx(.10 * b); return h.fk(*sembunyi(R, T))
h.tambah_klip('Diam', 4., diam); h.tambah_klip('Berenang', 1.2, berenang); h.tambah_klip('Menggali Pasir', DG, gali, False); h.tambah_klip('Mengibaskan Ekor', DK, kibas, False); h.simpan('ikan_pari')
