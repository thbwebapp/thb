"""rambut.py v3.0 - gaya rambut nyata dari medan jarak: volume, garis rambut alami, helai pada relief dan warna.
gaya: 'pendek', 'cepak', 'belah', 'ikal', 'sanggul', 'kuncir', 'bob', 'panjang', 'kepang', 'botak_tepi' (rambut tipis di sisi, untuk lansia)."""
from manusia import *

def tengkorak(o, h=.004, halus=.0045):
    """Medan kepala tanpa telinga (untuk rambut, topi, kerudung)."""
    if hasattr(o, '_tk'): return o._tk
    d = o.d; F, FT = d['F'][d['G'] == 0], d['FT'][d['G'] == 0]; uvc = d['VT'][FT].mean(1); C = o.V[F].mean(1); m = (C[:, 1] > o.J['joint-neck'][1] - .06 * o.k * .1 * 10 * .1) & (np.abs(C[:, 0]) < .13 * o.mm * 1000) & (contoh(d['topeng_ears'], uvc) < .12) & ~((uvc[:, 0] > .765) & (uvc[:, 1] < .145)) & ~((uvc[:, 0] < .16) & (uvc[:, 1] > .53) & (uvc[:, 1] < .65))
    f = F[m]; f = np.vstack([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])]; u, r = np.unique(f, return_inverse=True); V, F2, _ = tutup_lubang(o.V[u], r.reshape(-1, 3)); o._tk = medan_jala(V, F2, h, .035, .05, halus); return o._tk

class Kepala:
    """Koordinat kepala: phi (0 = depan, 90 derajat = telinga), y dalam satuan jm (setengah jarak mata) dari garis mata."""
    def __init__(s, o):
        s.o, s.jm, s.ye = o, o.jm, o.y_mata; d = o.d; F, FT = d['F'][d['G'] == 0], d['FT'][d['G'] == 0]; u = np.unique(F[contoh(d['topeng_ears'], d['VT'][FT].mean(1)) > .5]); T = o.V[u]; T = T[T[:, 0] > 0]
        s.zt = (T[:, 2].min() + T[:, 2].max()) / 2; s.telinga = (T.min(0), T.max(0)); s.yt = (T[:, 1].max() - s.ye) / s.jm; s.yb = (T[:, 1].min() - s.ye) / s.jm; s.atas = (o.puncak - s.ye) / s.jm; s.C = np.array([0, s.ye + 1.0 * s.jm, s.zt + .15 * s.jm]); s.R = o.puncak - s.C[1]
    def phi(s, P): return np.degrees(np.arctan2(np.abs(P[:, 0]), P[:, 2] - s.zt))
    def y(s, P): return (P[:, 1] - s.ye) / s.jm
    def titik(s, x, y, z): return np.array([x * s.jm, s.ye + y * s.jm, s.zt + z * s.jm])

GARIS = {'pria': [(0, 2.30), (18, 2.36), (34, 2.30), (47, 1.95), (56, 1.25), (63, .55), (70, -.15), (78, -.30), (84, .15), (90, .62), (101, .66), (112, .45), (121, -.45), (133, -1.5), (150, -1.95), (180, -2.0)],
         'wanita': [(0, 2.35), (20, 2.36), (36, 2.12), (48, 1.70), (57, 1.05), (64, .55), (71, .10), (78, .05), (84, .30), (90, .62), (101, .66), (112, .45), (121, -.45), (133, -1.5), (150, -2.1), (180, -2.2)],
         'tua': [(0, 3.05), (18, 3.0), (34, 2.6), (47, 2.1), (56, 1.35), (63, .55), (70, -.10), (78, -.25), (84, .15), (90, .62), (101, .66), (112, .45), (121, -.45), (133, -1.4), (150, -1.8), (180, -1.85)]}

def rambut(o, gaya='pendek', warna=None, garis=None, tebal=1., kepadatan=1.25, segitiga=2600, sisir=0., seed=3, hiasan=None, naik=0., topi=None):
    K = Kepala(o); jm = K.jm; tk = tengkorak(o); warna = o.warna_rambut if warna is None else lin(warna); jn = garis or ('wanita' if o.jk < .5 else 'pria'); gx, gy = np.array(GARIS[jn], float).T; gy = gy + naik * (gx < 60)
    from scipy.interpolate import PchipInterpolator
    kur = PchipInterpolator(gx, gy); M = Medan().tambah(tk)
    def jarak_garis(P): return (kur(np.clip(K.phi(P), 0, 180)) - K.y(P)) * jm                       # < 0 di dalam daerah rambut
    par = {'pendek': (.62, .30), 'cepak': (.26, .15), 'belah': (.66, .30), 'ikal': (.80, .55), 'sanggul': (.36, .30), 'kuncir': (.34, .28), 'bob': (.58, .55), 'panjang': (.50, .46), 'kepang': (.34, .28), 'kuncir_dua': (.34, .28), 'botak_tepi': (.13, .24)}[gaya]
    Ta, Ts = par[0] * jm * tebal, par[1] * jm * tebal; kutub = satuan((.55 if gaya in ('belah', 'panjang', 'bob') else .12, .92, -.12 if gaya in ('belah',) else (-.35 if gaya not in ('sanggul', 'kuncir') else .75)))
    bh, extra, tul = [], [], []                                                                   # volume tambahan: (daftar bentuk, pusat arus, tulang)
    e1 = satuan(np.cross((0, 0, 1.), kutub)) if abs(kutub[2]) < .95 else np.array([1., 0, 0]); e2 = np.cross(kutub, e1)
    def koor(P):
        u = P - K.C; r = np.maximum(np.linalg.norm(u, axis=1), 1e-9); u = u / r[:, None]; th = np.arccos(np.clip(u @ kutub, -1, 1)); ps = np.arctan2(u @ e1, u @ e2); return ps + sisir * th, th
    def tebal_fn(P):
        y = K.y(P); a = ss((y - .6) / 2.2); t = Ts + (Ta - Ts) * a; j = -jarak_garis(P); f = K.phi(P); rp = (.70 + .95 * ss((62 - f) / 14)) * jm; t = t * np.clip(.07 + .93 * ss(np.clip(j / rp, 0, 1) ** .8), .05, 1); return t if topi is None else np.minimum(t, (topi[1] + .5 * np.clip(topi[0] - y, 0, 9)) * jm)
    amp = {'pendek': .0034, 'cepak': .0009, 'belah': .0026, 'ikal': .0052, 'botak_tepi': .0009}.get(gaya, .0016) * o.mm * 1000
    def helai(P):
        ps, th = koor(P); R = np.sin(th) + .25
        if gaya == 'ikal': q = P / (.0085 * o.mm * 1000); return amp * (bukit(q + .6 * np.stack([derau(q, 1), derau(q, 2), derau(q, 3)], 1), 2, seed) - .5)
        w = .5 * derau(np.stack([ps * 3, th * 2.5, th * 0], 1), seed + 1); g1 = bukit(np.stack([ps * 11 + w, th * 1.6, R * 0], 1), 2, seed); g2 = bukit(np.stack([ps * 42 + 2 * w, th * 2.2, R * 0], 1), 2, seed + 2)
        return amp * ((g1 - .5) * 1.1 + (g2 - .5) * .45) * np.clip(-jarak_garis(P) / (.4 * jm) + .25, .1, 1)
    def fn(P): return M_dasar.nilai(P, detail=False) - tebal_fn(P) - helai(P)
    M_dasar = Medan().tambah(tk); lo, hi = K.titik(-3.6, -2.9, -4.6), K.titik(3.6, K.atas + 1.6, 3.9); H = Medan().tambah(bebas(fn, lo, hi)); wg = o.Wb; r = o.r; kpl = r.idx['kepala']; potongan = lambda P: jarak_garis(P)
    def cap(H, potong_fn, seg, lo=None, hi=None):
        V, F = jala_medan(H, .0042 * o.mm * 1000, lo, hi); V, F = kurangi(V, F, seg); V = tempel(V, H, 2, maks=.004); F = arah_luar(V, F, H); V, F = potong(V, F, potong_fn); N = H.normal(V, h=.0012); return V, F, N
    jl = []; bawah = {'bob': -2.35, 'panjang': -6.4}.get(gaya)
    if gaya in ('bob', 'panjang'):                                # tirai rambut: samping dan belakang jatuh dari kepala
        yb = K.ye + bawah * jm; leher_z = o.J['joint-neck'][2]
        def tirai(P):
            y = K.y(P); q = np.clip((1.1 - y) / (1.1 - bawah), 0, 1); rx = (2.72 + (.18 if gaya == 'bob' else -.10) * ss(q * 1.6) + .10 * np.sin(q * 5)) * jm; rz0 = (2.62 - .55 * ss(q * 1.4)) * jm; cz = K.zt - (.25 + .35 * ss(q)) * jm; x, z = P[:, 0], P[:, 2] - cz
            d = (np.sqrt((x / rx) ** 2 + (z / rz0) ** 2) - 1) * min(rx.min(), rz0.min()); d = smax(d, (P[:, 1] - (K.ye + 1.3 * jm)), .02); d = smax(d, yb - P[:, 1], .012); ph = np.degrees(np.arctan2(np.abs(x), P[:, 2] - K.zt)); muka = ((74 if gaya == 'bob' else 80) - ph) / 40 * 1.2 * jm; dl = Medan().tambah(tk).nilai(P) ; return smax(smax(d, muka, .01), -(dl + .002), .006) - helai(P) * .8
        H = Medan().tambah(bebas(fn, lo, hi)).tambah(bebas(tirai, K.titik(-3.6, bawah - .3, -4.2), K.titik(3.6, 2., 1.2)), .022 * o.mm * 1000); potongan = lambda P: np.where(K.y(P) < 1.2, np.minimum(jarak_garis(P), np.where((tirai(P) < .008) & (K.phi(P) > 66), -.01, 1.)), jarak_garis(P)); lo = K.titik(-3.8, bawah - .4, -4.6)
    if topi is not None: pt0 = potongan; potongan = lambda P: np.maximum(pt0(P), (K.y(P) - topi[0] - .22) * jm)
    V, F, N = cap(H, potongan, segitiga); jl.append((V, F, N, H))
    if gaya == 'kuncir_dua':
        for sg, nm in ((-1, 'kanan'), (1, 'kiri')):
            pj = 3.9; a = K.titik(sg * 2.05, 1.55, -1.55); jalur2 = [a, a + np.array([sg * .75, .30, -.28]) * jm, a + np.array([sg * 1.35, -.55, -.35]) * jm, a + np.array([sg * 1.45, -1.9, -.15]) * jm, a + np.array([sg * 1.20, -pj, .10]) * jm]; jr2 = np.array([.30, .50, .66, .56, .10]) * jm; r.tulang('rambut_' + nm, 'kepala', jalur2[0]); r.tulang('rambut2_' + nm, 'rambut_' + nm, jalur2[2]); S = Medan().tambah(rantai(jalur2, jr2), .012); B2 = np.array(jalur2)
            def alir2(P, B2=B2, S=S): t = np.clip((B2[1, 1] - P[:, 1]) / (4 * jm), 0, 1); a_ = np.arctan2(P[:, 0] - np.interp(-P[:, 1], -B2[1:, 1], B2[1:, 0]), P[:, 2] - np.interp(-P[:, 1], -B2[1:, 1], B2[1:, 2])); return .0030 * o.mm * 1000 * (bukit(np.stack([a_ * 5 + .5 * derau(P * 40, 2), t * 2.2, t * 0], 1), 3, seed) - .5)
            S.geser(alir2); v, f = jala_medan(S, .0036 * o.mm * 1000); v, f = kurangi(v, f, 800); v = tempel(v, S, 2, maks=.004); f = arah_luar(v, f, S); jl.append((v, f, S.normal(v, h=.001), S)); o.ikat = getattr(o, 'ikat', []) + [(a + np.array([sg * .22, .10, -.05]) * jm, .40 * jm, sg)]
    if gaya in ('sanggul', 'kuncir', 'kepang'):
        if gaya == 'sanggul':
            c = K.titik(0, 1.35, -3.30); S = Medan().tambah(elips(c, np.array([1.05, .92, .82]) * jm)); ax = satuan((0, .35, -1.)); s1 = np.array([1., 0, 0]); s2 = np.cross(ax, s1)
            def ulir(P): u = P - c; a = np.arctan2(u @ s1, u @ s2); rr = np.linalg.norm(u - np.outer(u @ ax, ax), axis=1) / jm; return .0030 * o.mm * 1000 * (np.abs(np.sin(a * .5 + rr * 5.2 + .4 * derau(P / (.02 * jm / .03), 5))) ** .7 - .5) + .0008 * (bukit(np.stack([rr * 26 + a * 2, a * 1.5, a * 0], 1), 2, 9) - .5)
            S.geser(ulir); v, f = jala_medan(S, .0034 * o.mm * 1000); v, f = kurangi(v, f, 900); v = tempel(v, S, 2, maks=.004); f = arah_luar(v, f, S); jl.append((v, f, S.normal(v, h=.001), S))
        else:
            pj = 5.6 if gaya == 'kuncir' else 5.0; a = K.titik(0, 1.75, -2.75); jalur = [a, a + np.array([0, .35, -.95]) * jm, a + np.array([0, -.35, -1.75]) * jm, a + np.array([0, -1.9, -1.95]) * jm, a + np.array([0, -pj * .72, -1.62]) * jm, a + np.array([0, -pj, -1.25]) * jm]; jr = np.array([.34, .52, .66, .66, .46, .10]) * jm
            for i, n in enumerate(('rambut1', 'rambut2', 'rambut3')): r.tulang(n, 'kepala' if i == 0 else 'rambut%d' % i, jalur[[0, 2, 4][i]])
            S = Medan().tambah(rantai(jalur, jr), .012); B = np.array(jalur)
            def alir(P):
                t = np.clip((a[1] + .35 * jm - P[:, 1]) / ((pj + .3) * jm), 0, 1); a_ = np.arctan2(P[:, 0], P[:, 2] - np.interp(-P[:, 1], -B[1:, 1], B[1:, 2]))
                if gaya == 'kepang': return .006 * o.mm * 1000 * (np.abs(np.sin(t * 24 + np.sign(P[:, 0]) * np.abs(a_) * .0 + (P[:, 0] > 0) * 1.57)) ** .6 - .6) + .0006 * (bukit(np.stack([a_ * 14 + t * 30, t * 6, t * 0], 1), 2, 4) - .5)
                return .0032 * o.mm * 1000 * (bukit(np.stack([a_ * 5 + .5 * derau(P * 40, 2), t * 2.2, t * 0], 1), 3, seed) - .5)
            S.geser(alir); v, f = jala_medan(S, .0036 * o.mm * 1000); v, f = kurangi(v, f, 1300); v = tempel(v, S, 2, maks=.004); f = arah_luar(v, f, S); jl.append((v, f, S.normal(v, h=.001), S)); o.ikat = (a + np.array([0, .10, -.28]) * jm, .40 * jm)
            kt = elips(a + np.array([0, .10, -.28]) * jm, np.array([.40, .40, .20]) * jm)
    out = []
    for i, (V, F, N, HH) in enumerate(jl):
        V2, F2, N2, asal = (keliman(V, F, N, .0012, .004, 0.) if i == 0 else (V, F, N, np.arange(len(V))))
        Wb = np.zeros((len(V2), len(r.nama)))
        if i == 0:
            Wb[:, kpl] = 1
            if gaya == 'panjang': t = ss((-1.0 - K.y(V2)) / 4.2); Wb[:, kpl] = 1 - t; Wb[:, r.idx['dada']] = t
        elif gaya == 'sanggul': Wb[:, kpl] = 1
        elif gaya == 'kuncir_dua': nm = 'kanan' if V2[:, 0].mean() < 0 else 'kiri'; y0 = r.pos['rambut_' + nm][1]; t = (y0 + .35 * jm - V2[:, 1]) / (4.2 * jm); a1 = ss((np.abs(V2[:, 0]) - 2.1 * jm) / (.6 * jm)); a2 = ss((t - .22) / .35); Wb[:, kpl] = 1 - a1; Wb[:, r.idx['rambut_' + nm]] = a1 * (1 - a2); Wb[:, r.idx['rambut2_' + nm]] = a1 * a2
        else:
            t = np.clip((jalur[0][1] + .3 * jm - V2[:, 1]) / (5.6 * jm), 0, 1); a1 = ss((t - .02) / .22); a2 = ss((t - .30) / .25); a3 = ss((t - .62) / .25); Wb[:, kpl] = 1 - a1; Wb[:, r.idx['rambut1']] = a1 - a2; Wb[:, r.idx['rambut2']] = a2 - a3; Wb[:, r.idx['rambut3']] = a3
        J, W = empat(Wb); q = i
        def cat(P, Nn, px, info, i=i):
            ps, th = koor(P) if i == 0 else (np.arctan2(P[:, 0], P[:, 2] - jl[i][0][:, 2].mean()), (P[:, 1] - K.ye) / K.R); w = .5 * derau(np.stack([ps * 3, th * 2.5, th * 0], 1), seed + 1)
            if gaya == 'ikal': g = fbm(P / (.004 * o.mm * 1000), 3, 5) * .5 + .5
            elif i and gaya == 'sanggul': g = np.clip(HH_geser(P, i) / (.0030 * o.mm * 1000) + .6, 0, 1)
            else: g = .5 * bukit(np.stack([ps * 42 + 2 * w, th * 2.2, th * 0], 1), 2, seed + 2) + .5 * bukit(np.stack([ps * 150 + 5 * w, th * 3, th * 0], 1), 2, seed + 6)
            c = warna * (.55 + .95 * g)[:, None] + .010 * np.clip(g - .62, 0, 1)[:, None]; return dict(warna=c, kasar=np.clip(.62 - .22 * g, .3, 1), logam=np.zeros(len(P)))
        def HH_geser(P, i): return jl[i][3].geseran[0](P)
        def tg(P, i=i):
            ps, th = koor(P) if i == 0 else (np.arctan2(P[:, 0], P[:, 2] - jl[i][0][:, 2].mean()), (P[:, 1] - K.ye) / K.R)
            if gaya == 'ikal' or (i and gaya == 'sanggul'): return 0 * ps
            return .00055 * o.mm * 1000 * bukit(np.stack([ps * 150, th * 3, th * 0], 1), 2, seed + 6)
        out.append(dict(j=Jala(V2, F2, N2, None, None, J, W), cat=cat, medan=HH, tinggi=tg, kepadatan=kepadatan))
    def scalp(P, N, px, info, c):                                  # kulit kepala di bawah/di tepi rambut ikut gelap, tepinya berhelai
        if len(P) == 0: return c
        ps, th = koor(P); g = jarak_garis(P) + .10 * jm * (bukit(np.stack([ps * 60, th * 4, th * 0], 1), 2, 8) - .55); m = ((K.y(P) > -2.6) & (contoh(o.d['topeng_ears'], info['uv0']) < .3)); a = np.clip(.5 - g / (.16 * jm), 0, 1) * m; c['warna'] = campur(c['warna'], warna * .9, .93 * a); c['kasar'] = np.maximum(c['kasar'], .6 * a); return c
    o.wajah.append(scalp); aman = .30 * jm
    def sembunyi(V): return (jarak_garis(V) < -aman) & (K.y(V) > .55 if gaya not in ('x',) else True) & (np.abs(V[:, 0]) < K.telinga[0][0] + .004) | ((jarak_garis(V) < -aman) & (K.phi(V) > 125))
    def smb(V): m = (V[:, 1] > o.J['joint-neck'][1]) & sembunyi(V); return m
    o.garmen.append(dict(nama='rambut', sembunyi=smb, jala=out)); o.K = K; return o
