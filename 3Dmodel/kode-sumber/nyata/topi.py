"""topi.py v3.2.3 - tutup kepala: peci, topi pet, topi dinas berpet keras, helm proyek, topi koki, caping, topi ember, baret, helm pemadam, ikat kepala, topi perawat.
Semua mengikuti ukuran kepala (Kepala) dan ditempel kaku pada tulang 'kepala'."""
from busana import *

def _kep(o): o.K = getattr(o, 'K', None) or Kepala(o); return o.K
def ukur_kepala(o, y, tebal=.10):
    """Jari-jari (x, z) dan pusat z kepala pada tinggi y (satuan jm), ditambah tebal rambut (jm)."""
    K = _kep(o); tk = tengkorak(o); f = Medan().tambah(tk).nilai; y_ = K.ye + y * K.jm; O = np.array([[.3, y_, K.zt], [0, y_, .4], [0, y_, -.4]]); D_ = np.array([[-1., 0, 0], [0, 0, -1], [0, 0, 1]]); S, _ = sinar(f, O, D_); a = S[0, 0] / K.jm + tebal; f_, b = S[1, 2] / K.jm, S[2, 2] / K.jm; return a, (f_ - b) / 2 + tebal, (f_ + b) / 2
def kulit_topi(o, baris, sisi=48, acuan=None, tutup_atas=True, miring=0., poros=None):
    """Permukaan topi dari cincin elips: baris = [(y, rx, rz, cz[, fn(phi)->(dr, dy)])] satuan jm, dari tepi luar bawah ke puncak. phi 0 = depan."""
    K = _kep(o); jm = K.jm; ph = 2 * np.pi * np.arange(sisi) / sisi; V = []
    for b in baris:
        y, rx, rz, cz = b[:4]; dr, dy = b[4](ph) if len(b) > 4 and b[4] else (0., 0.); V.append(np.column_stack([np.sin(ph) * (rx + dr), np.zeros(sisi) + y + dy, cz + np.cos(ph) * (rz + dr)]))
    V = np.array(V); m = len(V); P = V.reshape(-1, 3) * jm; i, j = np.meshgrid(np.arange(m - 1), np.arange(sisi), indexing='ij'); a, b = (i * sisi + j).ravel(), (i * sisi + (j + 1) % sisi).ravel(); F = np.vstack([np.stack([a, b, b + sisi], 1), np.stack([a, b + sisi, a + sisi], 1)]); n0 = len(P)
    if tutup_atas: P = np.vstack([P, P[-sisi:].mean(0)]); q = (m - 1) * sisi + np.arange(sisi); F = np.vstack([F, np.stack([q, (m - 1) * sisi + (np.arange(sisi) + 1) % sisi, np.full(sisi, n0)], 1)])
    P[:, 1] += K.ye
    if miring: c = np.array([0, K.ye + (baris[0][0] if poros is None else poros) * jm, K.zt]); P = c + (P - c) @ rotx(miring).T
    F = F[(np.linalg.norm(np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]), axis=1) > 1e-12)]; N = normal_jala(P, F); c = P.mean(0)
    if ((P - c) * N).sum() < 0: F = F[:, ::-1].copy(); N = -N
    return Jala(P, F, N, None)
def _tajam(j, sudut=38):
    """Pecah normal pada sisi tajam."""
    V, F = j.V, j.F; fn = satuan_baris(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])); c = np.cos(np.radians(sudut)); inc = [[] for _ in range(len(V))]
    for t, f in enumerate(F):
        for a in range(3): inc[f[a]].append((t, a))
    Vn, Nn, F2 = [], [], F.copy(); L = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1)
    for v, ts in enumerate(inc):
        gr = []
        for t, a in ts:
            for g in gr:
                if any(fn[t] @ fn[u] > c for u, _ in g): g.append((t, a)); break
            else: gr.append([(t, a)])
        for g in gr:
            n = satuan(sum(fn[t] * L[t] for t, _ in g) + 1e-12); 
            for t, a in g: F2[t, a] = len(Vn)
            Vn.append(V[v]); Nn.append(n)
    return Jala(np.array(Vn), F2, np.array(Nn), j.bahan)

class Topi(Benda):
    """Kumpulan bagian topi -> dipanggang bersama atlas kecil sendiri lalu ditempel ke kepala."""
    def __init__(s, o): super().__init__('topi'); s.o = o; s.K = _kep(o)
    def pasang_(s, ukuran=512, **kw):
        s.rakit(ukuran, dua_sisi=True, **kw); pangkas_rambut(s.o, s.jala)
        for j in s.jala: j.kaku(s.o.r.idx['kepala']); s.o.jala.append(j)
        return s

def lidah_topi(o, y, rx, rz, cz, panjang=1.9, turun=.55, lebar_=62, tebal=.05, lengkung=.35, n=22, baris=6, miring=.0):
    """Lidah (pet) topi: busur di depan pita topi. satuan jm."""
    K = _kep(o); jm = K.jm; ph = np.radians(np.linspace(-lebar_, lebar_, n)); X = []
    for sisi_ in (1, -1):
        for t in (np.linspace(0, 1, baris) if sisi_ > 0 else np.linspace(1, 0, baris)):
            u = ph / ph.max(); p = panjang * np.sqrt(np.maximum(1 - np.abs(u) ** 2.6, 0)); r = t * p; x = np.sin(ph) * (rx + r * .30); z = cz + np.cos(ph) * rz + r * (1 - .10 * np.abs(u)); yy = y - turun * t ** 1.15 * np.sqrt(np.maximum(1 - np.abs(u) ** 2.6, 0)) - lengkung * (np.abs(u) ** 2) * t - (0 if sisi_ > 0 else tebal); X.append(np.column_stack([x, yy, z]))
    X = np.array(X); m = len(X); P = X.reshape(-1, 3) * jm; P[:, 1] += K.ye; i, j = np.meshgrid(np.arange(m), np.arange(n - 1), indexing='ij'); a = (i * n + j).ravel(); b = (((i + 1) % m) * n + j).ravel(); F = np.vstack([np.stack([a, a + 1, b + 1], 1), np.stack([a, b + 1, b], 1)]); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); F = F[np.linalg.norm(fn, axis=1) > 1e-13]
    j = Jala(P, F, normal_jala(P, F), None); mid = P[(baris // 2) * n + n // 2]; 
    if j.N[(baris // 2) * n + n // 2][1] < 0: j.F = j.F[:, ::-1].copy(); j.N = -j.N
    return _tajam(j, 60)

def lencana(o, y, z_dari, warna='#d8b45a', r=.42, jenis='perisai', logam_=1.):
    """Lencana polos di depan topi (tanpa lambang resmi)."""
    jm = _kep(o).jm; K = o.K
    if jenis == 'perisai': P = poli_bulat([(-.36, .34), (-.36, -.10), (0, -.46), (.36, -.10), (.36, .34), (0, .42)], .08); j = ekstrusi(P * r / .42 * jm, .10 * jm, .04 * jm)
    else: j = bubut([(0, 0), (r * jm, 0), (r * jm, .05 * jm), (r * .84 * jm, .09 * jm), (r * .78 * jm, .06 * jm), (0, .10 * jm)], 24, sumbu=(0, 0, 1))
    return ubah(j, rotx(-.10), (0, K.ye + y * jm, z_dari * jm))

def peci(o, warna='#141416', tinggi=2.15, y=1.50, miring=-.05):
    a, b, c = ukur_kepala(o, y, .20); t = Topi(o); h = max(tinggi, o.K.atas - y + .35); br = [(y, a - .06, b - .06, c), (y + .02, a, b, c), (y + .5, a * .985, b * .985, c), (y + h * .72, a * .93, b * .95, c), (y + h * .94, a * .90, b * .93, c), (y + h, a * .86, b * .90, c), (y + h * .985, a * .80, b * .84, c), (y + h * .90, a * .52, b * .66, c), (y + h * .87, a * .2, b * .30, c)]
    j = kulit_topi(o, br, 48, miring=miring); K = o.K; t.tambah(j, kain(warna, .95, [(lambda P, i: np.abs(P[:, 1] - (K.ye + (y + .42) * K.jm) + (P[:, 2] - K.zt) * miring) - .010 * K.jm, '#2b2b30')], (), .10, K.jm / .031)); t.pasang_(256); return t
def topi_pet(o, warna='#3a4a66', warna_lidah=None, y=1.42, tinggi=1.75, lidah=1.95, kancing_=True, motif=(), jahit=True, miring=-.06, ukuran=512):
    """Topi pet (baseball) enam panel."""
    a, b, c = ukur_kepala(o, y, .18); t = Topi(o); K = o.K; jm = K.jm; h = max(tinggi, K.atas - y + .30); br = [(y - .02, a - .07, b - .07, c), (y, a, b, c), (y + .34, a * 1.005, b * 1.005, c)] + [(y + .34 + (h - .34) * np.sin(x), a * 1.005 * np.cos(x) ** .72, b * 1.005 * np.cos(x) ** .72, c - .10 * np.sin(x)) for x in np.radians([14, 28, 42, 55, 67, 78, 85.5])]
    j = kulit_topi(o, br, 60, miring=miring); C = np.array([0, 0, K.zt + (c - K.zt / jm) * jm]); jh = [lambda P, i: (np.abs(np.sin(3 * np.arctan2(P[:, 0], P[:, 2] - c * jm))) * np.hypot(P[:, 0], P[:, 2] - c * jm) / 3, P[:, 1]), lambda P, i: (np.abs(P[:, 1] - K.ye - (y + .30) * jm + (P[:, 2] - K.zt) * miring), P[:, 0] + P[:, 2])] if jahit else []
    t.tambah(j, kain(warna, .88, motif, jh, .07, jm / .031)); l = lidah_topi(o, y + .06, a, b, c, lidah, .62, 64, .055); l = ubah(l, t=(0, 0, 0)); cc = np.array([0, K.ye + y * jm, K.zt]); l = Jala(cc + (l.V - cc) @ rotx(miring).T, l.F, l.N @ rotx(miring).T, None); jl = [lambda P, i, q=q: (np.abs(P[:, 2] - c * jm - (b + q - .012 * (P[:, 0] / jm) ** 2 * 14) * jm), P[:, 0]) for q in (.45, .85, 1.25)]
    t.tambah(l, kain(warna_lidah or warna, .88, (), jl if jahit else (), .07, jm / .031))
    if kancing_: p = cc + rotx(miring) @ np.array([0, (h + .0) * jm, (c - .10) * jm - K.zt]); t.tambah(bola((.16 * jm, .09 * jm, .16 * jm), p, 14, 8), kain(warna_lidah or warna))
    t.pasang_(ukuran); return t
def topi_dinas(o, warna='#1f2c4d', pita_='#101418', lidah='#0c0d10', lis='#d8b45a', lencana_='#d8b45a', y=1.42, tinggi=1.5, lebar=1.16, atas=None, miring=-.07, kasar=.8, jenis_lencana='perisai', tali='#d8b45a'):
    """Topi dinas berpet keras (pilot, polisi, kapten, masinis, satpam): pita, badan mengembang, puncak datar, lidah mengilap, tali hias, lencana polos."""
    a, b, c = ukur_kepala(o, y, .18); t = Topi(o); K = o.K; jm = K.jm; h = max(tinggi, K.atas - y + .22); L = lebar; cc = np.array([0, K.ye + y * jm, K.zt]); R = rotx(miring); put = lambda j: Jala(cc + (j.V - cc) @ R.T, j.F, j.N @ R.T, None)
    t.tambah(put(kulit_topi(o, [(y - .02, a - .07, b - .07, c), (y, a, b, c), (y + .62, a, b, c), (y + .64, a - .08, b - .08, c)], 56, tutup_atas=False)), kain(pita_, kasar, [], (), .05, jm / .031)); naik = lambda ph: (0., .34 * np.cos(ph) * 1.0 + .0); br = [(y + .60, a + .015, b + .015, c), (y + .66, a + .03, b + .03, c)] + [(y + .66 + (h - .66) * q, a * (1 + (L - 1) * ss(q * 1.05)), b * (1 + (L - 1) * ss(q * 1.05)), c, (lambda ph, q=q: (0., .42 * q * np.cos(ph)))) for q in (.25, .5, .75, .92)] + [(y + h, a * L * .985, b * L * .985, c, lambda ph: (0., .42 * np.cos(ph))), (y + h + .035, a * L * .93, b * L * .93, c, lambda ph: (0., .41 * np.cos(ph))), (y + h + .03, a * L * .6, b * L * .6, c, lambda ph: (0., .27 * np.cos(ph))), (y + h + .0, a * L * .2, b * L * .2, c, lambda ph: (0., .09 * np.cos(ph)))]
    t.tambah(put(kulit_topi(o, br, 56)), kain(atas or warna, kasar, [], (), .06, jm / .031)); ps = np.radians(np.arange(0, 360, 6)); LS = np.column_stack([np.sin(ps) * a * L * .99, y + h - .02 + .42 * np.cos(ps), c + np.cos(ps) * b * L * .99]) * jm + (0, K.ye, 0); t.tambah(put(sapu(LS, lingkaran(.045 * jm, 6), tutup=True)), polos(lis or warna, .5, .3 if lis else 0.))
    l = lidah_topi(o, y + .10, a, b, c, 1.55, .85, 66, .05, .30); t.tambah(put(l), polos(lidah, .16, 0., .02))
    if tali: q = np.radians(np.linspace(-70, 70, 24)); T_ = np.column_stack([np.sin(q) * (a + .05), y + .15 + .0 * q, c + np.cos(q) * (b + .06)]) * jm + (0, K.ye, 0); t.tambah(put(sapu(T_, lingkaran(.055 * jm, 7))), logam(tali, .35)); [t.tambah(put(ubah(bola((.09 * jm, .09 * jm, .05 * jm), sisi=12, baris=7), t=T_[i])), logam(tali, .3)) for i in (0, -1)]
    if lencana_: t.tambah(put(lencana(o, y + .92, c + b * 1.055 + .03, lencana_, .36, jenis_lencana)), logam(lencana_, .28))
    t.pasang_(512); return t
def helm_proyek(o, warna='#f2c21c', garis_=None, y=1.50, miring=-.06, dalam='#2b2b2b'):
    """Helm proyek: batok dengan rusuk tengah, pinggiran keliling, pet pendek di depan, tali dagu."""
    a, b, c = ukur_kepala(o, y, .42); t = Topi(o); K = o.K; jm = K.jm; h = max(2.2, K.atas - y + .42); rs = lambda q: (lambda ph: (0., .0)); br = [(y - .10, a + .02, b + .02, c), (y - .12, a + .42, b + .50, c + .05, lambda ph: (.52 * np.clip(np.cos(ph), 0, 1) ** 3, -.10 * np.clip(np.cos(ph), 0, 1) ** 2)), (y - .04, a + .46, b + .54, c + .05, lambda ph: (.54 * np.clip(np.cos(ph), 0, 1) ** 3, -.10 * np.clip(np.cos(ph), 0, 1) ** 2)), (y + .05, a + .16, b + .18, c + .02, lambda ph: (.10 * np.clip(np.cos(ph), 0, 1) ** 3, 0)), (y + .20, a + .04, b + .04, c)]
    for x in np.radians([10, 22, 34, 46, 58, 69, 79, 86]):
        s_ = np.cos(x) ** .62; rusuk = lambda ph, s_=s_, x=x: (0., .12 * np.exp(-((np.sin(ph) * (a + .04) * s_) / .24) ** 2) * ss((np.sin(x)) * 2) + .06 * np.exp(-((np.abs(np.sin(ph)) * (a + .04) * s_ - .85) / .13) ** 2) * ss(np.sin(x) * 2)); br.append((y + .20 + (h - .20) * np.sin(x), (a + .04) * s_, (b + .04) * s_, c, rusuk))
    j = kulit_topi(o, br, 96, miring=miring); mt = [(lambda P, i: np.abs(P[:, 0]) - .16 * jm, garis_)] if garis_ else []; t.tambah(j, polos(warna, .32, 0., .03, .03, mt)); al = kulit_topi(o, [(y - .10, a + .02, b + .02, c), (y + .5, a - .02, b - .02, c), (y + 1.5, a * .7, b * .7, c), (y + 1.9, .2, .2, c)], 32, miring=miring); t.tambah(al, polos(dalam, .9))
    t.pasang_(384); tl = K.telinga[0][0]; T = [(-(a + .02) * jm, K.ye + (y - .1) * jm, c * jm), (-(2.45) * jm, K.ye - .6 * jm, c * jm + .7 * jm), (-1.5 * jm, K.ye - 3.05 * jm, c * jm + 1.35 * jm), (0, K.ye - 3.72 * jm, c * jm + 1.75 * jm)]; T += [(-x, p, q) for x, p, q in T[:-1][::-1]]; return t
def topi_koki(o, warna='#f4f2ec', y=1.60, tinggi=4.3):
    a, b, c = ukur_kepala(o, y, .20); t = Topi(o); K = o.K; jm = K.jm; lp = lambda A, n=26: (lambda ph: (A * (np.abs(np.sin(ph * n / 2 + .4 * np.sin(3 * ph))) ** .7 - .5), 0.)); gb = lambda A, f=0.: (lambda ph: (A * (.6 * np.sin(5 * ph + 1 + f) + .4 * np.sin(8 * ph + 2.2 * f)) + .05 * (np.abs(np.sin(13 * ph)) - .5), .5 * A * np.sin(4 * ph + f)))
    br = [(y - .02, a - .07, b - .07, c), (y, a, b, c), (y + 1.35, a * 1.02, b * 1.02, c), (y + 1.42, a * 1.0, b * 1.0, c, lp(.05)), (y + 1.75, a * 1.13, b * 1.13, c, lp(.10)), (y + 2.5, a * 1.38, b * 1.36, c, gb(.10)), (y + 3.3, a * 1.46, b * 1.44, c - .05, gb(.16, 1.)), (y + 3.95, a * 1.28, b * 1.26, c - .08, gb(.18, 1.6)), (y + tinggi, a * .92, b * .90, c - .10, gb(.14, 2.)), (y + tinggi + .10, a * .5, b * .5, c - .10, gb(.08, 2.)), (y + tinggi + .02, a * .15, b * .15, c - .1)]
    t.tambah(kulit_topi(o, br, 96, miring=-.04), kain(warna, .92, (), [lambda P, i: (np.abs(P[:, 1] - K.ye - (y + 1.36) * jm), P[:, 0])], .05, jm / .031)); t.pasang_(512); return t
def caping(o, warna='#cfa862', y=1.72, r=6.0, tinggi=3.9, tali='#7a4a2a'):
    """Caping anyaman bambu kerucut."""
    a, b, c = ukur_kepala(o, y, .16); t = Topi(o); K = o.K; jm = K.jm; w = lin(warna); q = np.linspace(0, 1, 9); br = [(y - .06, r * .985, r * .985, c)] + [(y + tinggi * (u ** 1.10), r * (1 - u) + .03, r * (1 - u) + .03, c) for u in q[:-1]] + [(y + tinggi + .02, .10, .10, c)]
    def ct(P, N, px, i):
        n = len(P); X, Z = P[:, 0], P[:, 2] - c * jm; R_ = np.hypot(X, Z); ph = np.arctan2(X, Z); A = ph * 36 / np.pi; B_ = R_ / (.0085 * jm / .031); s1 = np.sin(np.pi * (A + B_)), np.sin(np.pi * (B_ - A)); g = np.maximum(np.abs(s1[0]), np.abs(s1[1])); cek = (np.floor(A + B_) + np.floor(B_ - A)) % 2; v = derau(np.stack([np.floor(A + B_) * 3.1, np.floor(B_ - A) * 2.7, 0 * A], 1), 4); cc_ = np.tile(w, (n, 1)) * (.72 + .30 * cek + .14 * v + .20 * (g - .7))[:, None]; tp = np.exp(-((R_ - r * jm * .985) / (.10 * jm)) ** 2); cc_ = campur(cc_, w * (.55, .45, .32), .7 * tp); cc_ = campur(cc_, w * (.6, .5, .36), .7 * np.exp(-(R_ / (.35 * jm)) ** 2)); return dict(warna=cc_, kasar=np.full(n, .72), logam=np.zeros(n))
    def tg(P): X, Z = P[:, 0], P[:, 2] - c * jm; R_ = np.hypot(X, Z); A = np.arctan2(X, Z) * 36 / np.pi; B_ = R_ / (.0085 * jm / .031); return .0007 * (np.abs(np.sin(np.pi * (A + B_))) * ((np.floor(A + B_) + np.floor(B_ - A)) % 2) + np.abs(np.sin(np.pi * (B_ - A))) * (1 - (np.floor(A + B_) + np.floor(B_ - A)) % 2))
    t.tambah(kulit_topi(o, br, 72, miring=-.05), ct, tinggi=tg); al = [(y - .06, r * .985, r * .985, c)] + [(y - .10 + tinggi * (u ** 1.10) * .96, r * (1 - u) * .985 + .02, r * (1 - u) * .985 + .02, c) for u in np.linspace(.03, .97, 6)]; jd = kulit_topi(o, al, 48, miring=-.05); jd.F = jd.F[:, ::-1].copy(); jd.N = -jd.N; t.tambah(jd, ct, kepadatan=.7); t.pasang_(768); f = Medan().tambah(tengkorak(o)).nilai
    T = [(-2.55, 1.6, .2), (-2.6, -.2, .5), (-2.05, -2.0, 1.1), (-1.2, -3.35, 1.5), (0, -3.85, 1.75)]; T += [(-x, p, q) for x, p, q in T[:-1][::-1]]; P = np.array([(x * jm, K.ye + p * jm, K.zt + q * jm) for x, p, q in T]); pita(o, P, .010, .0016, tali, f=f, naik=.001, tulang='kepala', nama='tali_caping'); return t
def topi_ember(o, warna='#d8c79a', pita_='#3a5f9c', y=1.40, tinggi=1.85, pinggir=1.25):
    a, b, c = ukur_kepala(o, y, .22); t = Topi(o); K = o.K; jm = K.jm; tinggi = max(tinggi, K.atas - y + .20); w = lambda A: (lambda ph: (A * .4 * np.sin(3 * ph + 1), A * np.sin(2 * ph + .7) + A * .5 * np.sin(5 * ph))); br = [(y + .02, a - .02, b - .02, c), (y - .62, a + pinggir - .02, b + pinggir - .02, c, w(.09)), (y - .58, a + pinggir + .03, b + pinggir + .03, c, w(.09)), (y - .28, a + pinggir * .5, b + pinggir * .5, c, w(.04)), (y + .06, a + .03, b + .03, c), (y + .5, a * .99, b * .99, c), (y + 1.3, a * .92, b * .93, c), (y + tinggi - .08, a * .84, b * .86, c), (y + tinggi, a * .78, b * .80, c), (y + tinggi + .06, a * .4, b * .42, c), (y + tinggi + .07, a * .1, b * .1, c)]
    jh = [lambda P, i, q=q: (np.abs(np.hypot(P[:, 0] / (a + q), (P[:, 2] - c * jm) / (b + q)) - jm) * a + 9 * (P[:, 1] > K.ye + (y - .02) * jm), P[:, 0] + P[:, 2]) for q in (.35, .62, .90, 1.12)]; t.tambah(kulit_topi(o, br, 64, miring=-.05), kain(warna, .92, [(lambda P, i: np.abs(P[:, 1] - K.ye - (y + .30) * jm + (P[:, 2] - K.zt) * -.05) - .20 * jm, pita_)] if pita_ else [], jh, .08, jm / .031)); t.pasang_(512); return t
def baret(o, warna='#b3252b', y=1.62, geser=.75):
    a, b, c = ukur_kepala(o, y, .20); t = Topi(o); K = o.K; jm = K.jm; g = geser; H_ = max(1., (K.atas - y + .12) / 1.35); br = [(y - .05, a - .05, b - .05, c), (y, a, b, c), (y + .26, a, b, c)] + [(y + .26 + dy * H_, a * s_, b * s_, c - .12 * q, (lambda ph, q=q: (g * q * .5 * np.clip(np.sin(ph), -1, 1) * 1.0 + .03 * np.sin(5 * ph) * q, -.55 * q * np.sin(ph)))) for dy, s_, q in ((.12, 1.14, .35), (.34, 1.26, .7), (.62, 1.24, .9), (.86, 1.08, 1.), (1.02, .76, .9), (1.08, .40, .7), (1.09, .1, .5))]
    t.tambah(kulit_topi(o, br, 56, miring=-.10), kain(warna, .95, (), (), .09, jm / .031)); t.tambah(pipa(np.array([(0 + .16, y + .24 + 1.09 * H_, c - .06), (.17, y + .40 + 1.09 * H_, c - .06), (.20, y + .54 + 1.09 * H_, c - .05)]) * jm + (0, K.ye, 0), .035 * jm, 7), kain(warna)); t.pasang_(384); return t
def helm_pemadam(o, warna='#e9b81f', y=1.50, lencana_='#c0c5ca', lis='#b8322c'):
    a, b, c = ukur_kepala(o, y, .42); t = Topi(o); K = o.K; jm = K.jm; h = max(2.2, K.atas - y + .42); ek = lambda A: (lambda ph: (A * np.clip(-np.cos(ph), 0, 1) ** 1.5 + .35 * np.clip(np.cos(ph), 0, 1) ** 2, -.32 * np.clip(-np.cos(ph), 0, 1) ** 1.5 * min(A / 1.15, 1) - .16 * np.clip(np.cos(ph), 0, 1) ** 2)); br = [(y - .06, a + .02, b + .02, c), (y - .24, a + .85, b + .95, c, ek(1.15)), (y - .15, a + .90, b + 1.0, c, ek(1.15)), (y + .0, a + .42, b + .46, c, ek(.4)), (y + .20, a + .06, b + .06, c)]
    for x in np.radians([10, 22, 34, 46, 58, 69, 79, 86]): s_ = np.cos(x) ** .60; br.append((y + .20 + (h - .20) * np.sin(x), (a + .05) * s_, (b + .05) * s_, c, lambda ph, s_=s_, x=x: (0., (.20 * np.exp(-((np.sin(ph) * (a + .04) * s_) / .17) ** 2) + .07 * np.exp(-((np.cos(ph + .0) * (b + .04) * s_) / .15) ** 2)) * ss(np.sin(x) * 2.2))))
    j = kulit_topi(o, br, 96, miring=-.07); t.tambah(j, polos(warna, .30, 0., .03, .03, [(lambda P, i: np.abs(P[:, 1] - K.ye - (y + .38) * jm + (P[:, 2] - K.zt) * -.07) - .10 * jm, lis, .35)])); al = kulit_topi(o, [(y - .06, a + .02, b + .02, c), (y + .5, a, b, c), (y + 1.5, a * .7, b * .7, c), (y + 1.9, .2, .2, c)], 32, miring=-.07); t.tambah(al, polos('#222222', .9))
    if lencana_: P = poli_bulat([(-.62, .75), (-.72, .1), (0, -.62), (.72, .1), (.62, .75), (0, .95)], .12) * jm; t.tambah(ubah(ekstrusi(P, .10 * jm, .04 * jm), rotx(-.22), (0, K.ye + (y + 1.25) * jm, (c + b + .10) * jm)), logam(lencana_, .3, motif=[(lambda P_, i: np.abs(d_poli(P_[:, 0], P_[:, 1] - K.ye - (y + 1.25) * jm, P) + .12 * jm) - .025 * jm, '#7a1e1c', .5, 0.)]))
    t.pasang_(512); return t
def topi_perawat(o, warna='#fbfbf8', tanda='#3a9a63'):
    a, b, c = ukur_kepala(o, 2.4, .42); t = Topi(o); K = o.K; jm = K.jm; q = np.radians(np.linspace(-78, 78, 28)); X = []
    for s_ in (0, 1): X += [np.column_stack([np.sin(q) * (a - .12 * u + (.10 if s_ == 0 else .0)), 2.15 + u * (1.35 - .55 * (np.abs(q) / q.max()) ** 2) + .0 * q, c + np.cos(q) * (b - .22 * u + (.10 if s_ == 0 else .0))]) for u in ((0, .25, .5, .75, 1.) if s_ == 0 else (1., .5, 0))]
    X = np.array(X); m, n = X.shape[:2]; P = X.reshape(-1, 3) * jm; P[:, 1] += K.ye; i, j = np.meshgrid(np.arange(m), np.arange(n - 1), indexing='ij'); a_ = (i * n + j).ravel(); b_ = (((i + 1) % m) * n + j).ravel(); F = np.vstack([np.stack([a_, a_ + 1, b_ + 1], 1), np.stack([a_, b_ + 1, b_], 1)]); N = normal_jala(P, F); 
    if N[2 * n + n // 2][2] < 0: F = F[:, ::-1].copy(); N = -N
    pl = lambda P, i: np.where(P[:, 2] > 0, np.minimum(np.maximum(np.abs(P[:, 0]) - .30 * jm, np.abs(P[:, 1] - K.ye - 2.85 * jm) - .10 * jm), np.maximum(np.abs(P[:, 0]) - .10 * jm, np.abs(P[:, 1] - K.ye - 2.85 * jm) - .30 * jm)), 1.); t.tambah(_tajam(Jala(P, F, N, None), 60), kain(warna, .9, [(pl, tanda), (lambda P, i: np.abs(P[:, 1] - K.ye - 2.28 * jm) - .035 * jm, tanda)], (), .04, jm / .031)); t.pasang_(256); return t
def ikat_kepala(o, warna='#f4f2ee', y=1.95, lebar=.030, tebal=.0032, miring=.10, simpul=None, f=None, motif=()):
    """Pita kepala; simpul = panjang ujung kain di belakang (m)."""
    K = _kep(o); jm = K.jm; k = o.mm * 1000; f = f or luar_rambut(o); P = keliling(o, (0, K.ye + y * jm, K.zt), (0, 1, -miring), f, n=48, jauh=.2); pita(o, P, lebar, tebal, warna, f=f, naik=.0012, tutup=True, halus=2, tulang='kepala', nama='ikat_kepala', motif=motif)
    if simpul:
        i = np.argmin(P[:, 2]); c = P[i]; w = lin(warna) if isinstance(warna, str) else warna; t = Topi(o); t.tambah(ubah(bola((.020 * k, .014 * k, .012 * k), c + (0, 0, -.006 * k), 16, 9)), kain(warna, .9))
        for sg in (-1, 1): Q = [c + np.array(p) * k for p in ((sg * .006, 0, -.012), (sg * .020, -.018, -.022), (sg * .026, -.3 * simpul - .02, -.024), (sg * .034, -simpul * .7, -.020), (sg * .030, -simpul, -.022))]; t.tambah(sapu(haluskan_jalur(Q, 5), persegi(.026 * k, .003 * k, .0012 * k, 1), atas=(0, .15, -1), skala=np.interp(np.linspace(0, 1, 21), [0, .15, 1], [.45, 1, 1.1])), kain(warna, .9, motif))
        t.pasang_(384)
def luar_rambut(o):
    """Medan kepala termasuk rambut."""
    ms = [b['medan'] for g in o.garmen if g['nama'] == 'rambut' for b in g['jala'][:1]]; tk = Medan().tambah(tengkorak(o))
    def f(P):
        d = tk.nilai(P)
        for m in ms: d = np.minimum(d, m.nilai(P, detail=False))
        return d
    return f
