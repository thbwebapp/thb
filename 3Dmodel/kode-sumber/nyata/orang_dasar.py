"""orang_dasar.py v3.2.3 - bahan bersama untuk model orang: wajah beragam, bulu wajah, motif batik, stetoskop, anting, gelang, jam, dan klip pegang alat."""
from alat import *
import inspect
from scipy.ndimage import gaussian_filter1d as _g1

_GESER = [('nose/nose-width1', 'decr', 'incr', .45), ('nose/nose-scale-horiz', 'decr', 'incr', .35), ('nose/nose-point-width', 'decr', 'incr', .4), ('nose/nose-hump', 'decr', 'incr', .3), ('nose/nose-scale-vert', 'decr', 'incr', .35), ('mouth/mouth-scale-horiz', 'decr', 'incr', .3), ('mouth/mouth-upperlip-volume', 'decr', 'incr', .4), ('mouth/mouth-lowerlip-volume', 'decr', 'incr', .4), ('chin/chin-width', 'decr', 'incr', .4), ('chin/chin-height', 'decr', 'incr', .3), ('chin/chin-prominent', 'decr', 'incr', .3), ('eyes/l-eye-scale', 'decr', 'incr', .28), ('eyes/l-eye-trans', 'in', 'out', .25), ('eyes/l-eye-eyefold', 'down', 'up', .4), ('cheek/l-cheek-volume', 'decr', 'incr', .4), ('cheek/l-cheek-bones', 'decr', 'incr', .35), ('head/head-scale-horiz', 'decr', 'incr', .3), ('eyebrows/eyebrows-trans', 'down', 'up', .35), ('ears/l-ear-scale', 'decr', 'incr', .3)]
def wajah(seed, bentuk=None, anak=False, **over):
    """Ukuran wajah acak yang wajar (tetap menarik) dari satu angka seed. bentuk: 'oval','round','square','rectangular','diamond','triangular'."""
    g = np.random.default_rng(seed); d = {}
    for n, a, b, m in _GESER: x = float(np.clip(g.normal(0, .5), -1, 1)) * m; d['%s-%s' % (n, b if x > 0 else a)] = abs(x)
    b = bentuk or ('oval', 'round', 'oval', 'square', 'diamond')[g.integers(5)]
    if anak: d['eyes/l-eye-scale-incr'] = .30; d['cheek/l-cheek-volume-incr'] = .35; d.pop('cheek/l-cheek-volume-decr', None); d.pop('cheek/l-cheek-bones-incr', None)
    d['head/head-' + b] = .35 + .25 * g.random(); d['eyes/l-eye-scale-incr'] = d.get('eyes/l-eye-scale-incr', 0) + .14; d.pop('eyes/l-eye-scale-decr', None); d.update({k_.replace('__', '/').replace('_', '-'): v for k_, v in over.items()}); return d

def janggut(o, jenis='kumis', warna=None, tebal=1., lebar=1.):
    """'kumis', 'kumis_tebal', 'jenggot' (dagu), 'lebat' (kumis + jenggot penuh), 'tipis' (hanya cat)."""
    K = getattr(o, 'K', None) or Kepala(o); o.K = K; jm = K.jm; k = o.mm * 1000; w = o.warna_rambut if warna is None else lin(warna); dt = o.d; F_, FT_ = dt['F'][dt['G'] == 0], dt['FT'][dt['G'] == 0]; yb_ = o.V[np.unique(F_[contoh(dt['topeng_lips'], dt['VT'][FT_].mean(1)) > .5])][:, 1]; ym = ((yb_.min() + yb_.max()) / 2 - K.ye) / jm
    def d_kumis(P): x, y = np.abs(P[:, 0]) / jm / lebar, K.y(P); yc = ym + .50 - .30 * x ** 1.6; h = .21 * np.clip(1.22 - x, 0, 1) ** .55 + .02; return np.maximum(np.abs(y - yc) - h, x - 1.18) * jm
    def d_jenggot(P): x, y = np.abs(P[:, 0]) / jm, K.y(P); atas = np.interp(x, [0, .35, .75, 1.05, 1.5, 2.1, 2.6], [ym - .52, ym - .55, ym - .48, ym + .25, ym + .55, ym + 1.6, ym + 2.9]); d = np.maximum(y - atas, -(y - (ym - 2.6)) ); return np.where(P[:, 2] > K.zt - .1 * jm, d, 1.) * jm
    def d_dagu(P): x, y = np.abs(P[:, 0]) / jm, K.y(P); return np.maximum(np.maximum(y - (ym - .50 - .10 * x), x - .95), (ym - 2.3) - y) * jm
    ds = {'kumis': [d_kumis], 'kumis_tebal': [d_kumis], 'jenggot': [d_dagu], 'lebat': [d_kumis, d_jenggot], 'tipis': [d_kumis, d_jenggot]}[jenis]; dr = lambda P: np.min([d(P) for d in ds], 0)
    def cat_kulit(P, N, px, info, c): a = np.clip(.5 - (dr(P) + .10 * jm * (derau(P / (.0022 * k), 3))) / (.22 * jm), 0, 1) * (N[:, 2] > -.4) * (contoh(o.d['topeng_lips'], info['uv0']) < .3); c['warna'] = campur(c['warna'], w * 1.0, (.42 if jenis == 'tipis' else .72) * a); c['kasar'] = np.maximum(c['kasar'], .62 * a); return c
    o.wajah.append(cat_kulit)
    if jenis == 'tipis': return
    tk = tengkorak(o); tipis = jenis in ('kumis', 'kumis_tebal'); T = {'kumis': .10, 'kumis_tebal': .19, 'jenggot': .30, 'lebat': .40}[jenis] * jm * tebal; ar = lambda P: np.arctan2(P[:, 0], K.y(P) * jm - (ym + 1.1) * jm)
    def helai(P): x = P[:, 0] / jm; y = K.y(P); u = np.where(d_kumis(P) < d_dagu(P), x * 9 + y * 3 * np.sign(x), ar(P) * 9); v = np.where(d_kumis(P) < d_dagu(P), y * 1.4 - np.abs(x) * .8, np.hypot(x, y - ym - 1)); return bukit(np.stack([u * 2.2, v * .9, u * 0], 1), 2, 4)
    def fn(P): j = -dr(P) / jm; t = T * ss(np.clip(j / (.13 if tipis else .34), 0, 1)) * (1. + .35 * ss((ym - 1.3 - K.y(P)) / .8) * (jenis == 'lebat')); return Medan().tambah(tk).nilai(P) - t - .0011 * k * (helai(P) - .5) * ss(j / .2) + (.0003 if tipis else .0008) * k
    lo, hi = K.titik(-2.9, ym - 3.0, -.2), K.titik(2.9, ym + 3.0, 4.2); M = Medan().tambah(bebas(fn, lo, hi)); V, F = jala_medan(M, (.0013 if tipis else .0026) * k, lo, hi); V, F = potong(V, F, lambda P: np.maximum(dr(P) + .02 * jm, -(Medan().tambah(tk).nilai(P)) - .0004 * k)); V, F = bersihkan(V, F)
    if len(F) == 0: return
    V, F = kurangi(V, F, 900 if jenis != 'lebat' else 1900, tepi=True); F = arah_luar(V, F, M); N = M.normal(V, h=.0010 * k); Wb = bobot_dari(V, o.V, o.Wb, k=4); J, W = empat(Wb)
    def cat(P, Nn, px, i): g = helai(P) * .6 + .4 * bukit(np.stack([P[:, 0] / (.0010 * k), P[:, 1] / (.006 * k), P[:, 2] / (.004 * k)], 1), 2, 9); return dict(warna=w * (.62 + .75 * g)[:, None], kasar=np.full(len(P), .7), logam=np.zeros(len(P)))
    o.garmen.append(dict(nama='janggut', sembunyi=None, jala=[dict(j=Jala(V, F, N, None, None, J, W), cat=cat, medan=None, kepadatan=1.6, tutup=False)]))

def anting(o, warna='#d8b04a', r=.0045, jenis='bulat'):
    K = getattr(o, 'K', None) or Kepala(o); k = o.mm * 1000; b = Bahan('anting', warna, .22, 1.); lo, hi = K.telinga; d = o.d; F, FT = d['F'][d['G'] == 0], d['FT'][d['G'] == 0]; u = np.unique(F[contoh(d['topeng_ears'], d['VT'][FT].mean(1)) > .5]); T = o.V[u]; T = T[T[:, 0] > 0]; q = T[np.argsort(T[:, 1])[:10]]; c = q[np.argmax(q[:, 0])] + (.001 * k, .004 * k, 0)
    for sg in (-1, 1):
        p = c * (sg, 1, 1); j = bola(r * k, p, 12, 8) if jenis == 'bulat' else gabung(bola(r * .7 * k, p, 12, 8), sapu(lingkaran(.009 * k, 20) @ np.array([[0, 0, 1.], [0, 1., 0]]) + p + (0, -.010 * k, 0), lingkaran(.0011 * k, 6), tutup=True)); j.bahan = b; o.jala.append(j.kaku(o.r.idx['kepala']))
def gelang(o, sisi='kiri', u=1.90, lebar=.008, tebal=.0035, warna='#d8b04a', logam_=1., kasar=.25, f=None, n=26):
    """Gelang/pita/jam di lengan pada letak u (1 siku .. 2 pergelangan)."""
    B = o.B; k = B.k; a, b, c = B.p[sisi]; w = satuan(c - b); p = b + (c - b) * (u - 1); f = f or luar(o, kepala=False); P = keliling(o, p, w, f, acuan=np.cross(w, (0, 0, 1.)), n=n, jauh=.09 * k); d = P - p; r = np.linalg.norm(d, axis=1, keepdims=True); N = d / r; j = sapu(p + N * (r + tebal * .5 * k + .0006 * k), persegi(lebar * k, tebal * k, min(lebar, tebal) * .4 * k, 2), atas=N, tutup=True); j.bahan = Bahan('gelang', warna, kasar, logam_); J, W = empat(B.bobot(p[None])); j.J, j.W = np.tile(J, (len(j.V), 1)), np.tile(W, (len(j.V), 1)); o.jala.append(j); return p, w, float(r.mean())
def jam_tangan(o, sisi='kiri', tali='#26282c', muka='#f2f0e8', u=1.90):
    """Jam tangan: tali + kepala jam di punggung pergelangan."""
    B = o.B; k = B.k; p, w, r = gelang(o, sisi, u, .016, .0028, tali, 0., .7); n = -o.normal_telapak(sisi); n = satuan(n - (n @ w) * w); S, _ = sinar(luar(o, kepala=False), (p + n * .08 * k)[None], -n[None]); R = np.stack([np.cross(n, w), n, w], 1); b = Benda('jam'); mk = lambda P, i: np.where(P[:, 1] > .0060, np.minimum(np.abs(np.hypot(P[:, 0], P[:, 2]) - .0118) - .0004, np.minimum(np.maximum(np.abs(P[:, 0]) - .0006, np.abs(P[:, 2] - .0040) - .0045), np.maximum(np.abs(P[:, 2] - .001) - .0006, np.abs(P[:, 0] - .0030) - .0034))), 1.); b.tambah(bubut([(0, 0), (.0165, 0), (.0172, .0025), (.0168, .0062), (.0150, .0072), (.0140, .0064), (0, .0064)], 28), logam('#b8bec4', .22, motif=[(lambda P, i: np.where(P[:, 1] > .0058, np.hypot(P[:, 0], P[:, 2]) - .0139, 1.), muka, .25, 0.), (mk, '#1d1f22', .4, 0.)])); b.rakit(192)
    for j in b.jala: q = Jala(S[0] + n * .0022 * k + (j.V * k) @ R.T, j.F, j.N @ R.T, j.bahan, j.UV); J, W = empat(B.bobot(p[None])); q.J, q.W = np.tile(J, (len(q.V), 1)), np.tile(W, (len(q.V), 1)); o.jala.append(q)
def stetoskop(o, warna='#3a3f46', f=None):
    """Stetoskop melingkar di leher: selang karet, kepala logam di dada kanan, tangkai telinga di dada kiri."""
    B = o.B; k = B.k; f = f or luar(o, tempel=True); zn = o.J['joint-neck'][2]; yl = o.J['joint-neck'][1]; yd = B.y_dada; T = [(-.050 * k, yd - .035 * k, .20), (-.066 * k, yd + .04 * k, .19), (-.082 * k, B.y_bahu + .030 * k, zn + .075 * k), (-.080 * k, yl + .014 * k, zn - .030 * k), (0, yl + .004 * k, zn - .10 * k), (.080 * k, yl + .014 * k, zn - .030 * k), (.082 * k, B.y_bahu + .030 * k, zn + .075 * k), (.060 * k, yd + .045 * k, .19)]
    kj = next((b['j'] for g_ in o.garmen if g_['nama'].endswith('_kerah') for b in g_['jala'] if hasattr(b['j'], 'jalur')), None)
    if kj is not None: # jas: selang berbaring di atas kerah jas, lalu turun di atas kelepak
        Q, Nq = kj.jalur; m = Q[:, 1] > B.y_bahu + .022 * k; Q, Nq = Q[m], Nq[m]; Q, Nq = (Q, Nq) if Q[0, 0] < 0 else (Q[::-1], Nq[::-1]); a_ = np.linspace(0, len(Q) - 1, 9).astype(int); dp = lambda L_: (lambda S_, N_: [tuple(s_ + n_ * .0062 * k) for s_, n_ in zip(S_, N_)])(*di_depan(o, L_, f)); T = dp([(-.050 * k, yd - .035 * k), (-.062 * k, yd + .02 * k), (-.074 * k, yd + .07 * k)]) + [tuple(q) for q in Q[a_] + Nq[a_] * .0125 * k] + dp([(.074 * k, yd + .09 * k), (.060 * k, yd + .045 * k)])
    if kj is not None:
        P = haluskan_jalur(T, 8); 
        for _ in range(8): P = np.stack([_g1(P[:, c], 2., mode='nearest') for c in range(3)], 1); P = P + lereng(f, P, .004) * np.clip(.0052 * k - f(P), 0, .006 * k)[:, None]
        T = P
    j = pita(o, T, .0088, .0088, sisi=9, f=f, naik=.0065, bahan=Bahan('selang', warna, .45), sinari=kj is None, pusat_z=zn, rapat=1.6, proyek=kj is None, halus=8 if kj is None else 0); P, N = j.jalur; N = lereng(f, P, .006 * k) if N is None else N; bh = Bahan('logam_stetoskop', '#c3c8cd', .2, 1.); n = N[0]; R = bingkai((0, 1, 0), n); benda_tempel(o, [bubut([(0, -.002 * k), (.0200 * k, -.002 * k), (.0215 * k, .001 * k), (.0205 * k, .006 * k), (.0140 * k, .0090 * k), (.0100 * k, .0130 * k), (0, .0140 * k)], 26, sumbu=(0, 0, 1))], bh, P[0] + (0, -.018 * k, 0) - n * .004 * k, R)
    e, n = P[-1], N[-1]
    for sg in (-1, 1): Q = haluskan_jalur([e, e + np.array([sg * .012, -.022, .0]) * k, e + np.array([sg * .020, -.055, .0]) * k, e + np.array([sg * .014, -.088, .0]) * k, e + np.array([sg * .004, -.100, .004]) * k], 5); D_ = f(Q); g = lereng(f, Q, .004); Q = Q + g * np.maximum(.0052 * k - D_, 0)[:, None]; q = sapu(Q, lingkaran(.0024 * k, 8)); q.bahan = bh; J, W = empat(B.bobot(Q[2][None])); q.J, q.W = np.tile(J, (len(q.V), 1)), np.tile(W, (len(q.V), 1)); o.jala.append(q); t = bola(.0052 * k, Q[-1], 10, 7); t.bahan = Bahan('ujung_telinga', '#1d1f22', .6); t.J, t.W = np.tile(J, (len(t.V), 1)), np.tile(W, (len(t.V), 1)); o.jala.append(t)

# ---------------------------------------------------------------- motif kain
def uv_kain(o, P):
    """Koordinat (u, v) meter di atas badan/lengan untuk motif kain."""
    B = o.B; k = B.k; a = B.aw(P) > .5; U, R, A = B.lengan(P); L = np.linalg.norm(B.p['kiri'][1] - B.p['kiri'][0]); ph = np.arctan2(P[:, 0], P[:, 2] - .0); return np.where(a, A * .055 * k, ph * .155 * k), np.where(a, U * L, P[:, 1])
def uv_kaki(o, P): ph = np.arctan2(P[:, 0], P[:, 2]); return ph * .16 * o.B.k, P[:, 1]
def batik(o, w1='#e9d3a1', w2='#5b2f18', s=.060, uv=None, gaya='bunga'):
    """Motif batik ciptaan sendiri: 'bunga' (kelopak + titik pada kisi belah ketupat), 'lereng' (garis miring + titik), 'sisik'."""
    uv = uv or uv_kain; k = o.B.k; s = s * k; c1, c2 = lin(w1), lin(w2)
    def kisi_(P): u, v = uv(o, P); a, b = (u + v) / s, (v - u) / s; return u, v, a - np.floor(a) - .5, b - np.floor(b) - .5, np.floor(a) + np.floor(b)
    def bunga(P, i): u, v, a, b, g = kisi_(P); r = np.hypot(a, b); t = np.arctan2(b, a); return (r - .27 - .10 * np.cos(4 * t)) * s * .7
    def inti_(P, i): u, v, a, b, g = kisi_(P); r = np.hypot(a, b); t = np.arctan2(b, a); return (r - .15 - .055 * np.cos(4 * t)) * s * .7
    def titik(P, i): u, v, a, b, g = kisi_(P); a2, b2 = np.abs(a) - .5, np.abs(b) - .5; return np.minimum(np.hypot(a2, b2) - .10, np.minimum(np.hypot(a2, b) - .045, np.hypot(a, b2) - .045)) * s * .7
    def garis_(P, i): u, v, a, b, g = kisi_(P); return (np.abs(np.minimum(.5 - np.abs(a), .5 - np.abs(b)) - .055) - .012) * s * .7
    def lereng_(P, i): u, v = uv(o, P); t = ((u * .8 + v) / s) % 1. - .5; return (np.abs(t + .06 * np.sin((v - u) / s * 6.28)) - .16) * s * .75
    def lereng_t(P, i): u, v = uv(o, P); t = ((u * .8 + v) / s + .5) % 1. - .5; q = ((v - .8 * u) / s * 1.6) % 1. - .5; return np.minimum(np.hypot(t, q * .6) - .11, 9.) * s * .75
    def lereng_u(P, i): u, v = uv(o, P); t = ((u * .8 + v) / s) % 1. - .5; q = ((v - .8 * u) / s * 1.6) % 1. - .5; return (np.hypot(t, q * .62) - .075) * s * .75
    if gaya == 'lereng': return [(lereng_, c1), (lereng_t, c1), (lereng_u, c2)]
    if gaya == 'sisik':
        def ss1(P, i): u, v = uv(o, P); b = v / (s * .5); j = np.floor(b); a = u / s + .5 * (j % 2); x, y = a - np.floor(a) - .5, b - j; return (np.abs(np.hypot(x, y * .62) - .42) - .035) * s
        def ss2(P, i): u, v = uv(o, P); b = v / (s * .5); j = np.floor(b); a = u / s + .5 * (j % 2); x, y = a - np.floor(a) - .5, b - j; return (np.hypot(x, (y - .22) * .62) - .10) * s
        return [(ss1, c1), (ss2, c1)]
    return [(garis_, c1), (bunga, c1), (inti_, c2), (titik, c1)]
def bintik(o, warna, s=.045, r=.0055, uv=None):
    uv = uv or uv_kain; s = s * o.B.k; r = r * o.B.k
    def f(P, i): u, v = uv(o, P); b = v / (s * .866); j = np.floor(b); a = u / s + .5 * (j % 2); return np.hypot((a - np.floor(a) - .5) * s, (b - j - .5) * s * .866) - r
    return [(f, warna)]
def belang(o, warna, tebal=.022, jarak=.044, geser=0.):
    k = o.B.k
    def f(P, i): B = o.B; a = B.aw(P) > .5; U, R, A = B.lengan(P); L = np.linalg.norm(B.p['kiri'][1] - B.p['kiri'][0]); v = np.where(a, U * L, P[:, 1] + geser * k); return np.abs((v / (jarak * k)) % 1. - .5) * jarak * k - tebal * k / 2
    return [(f, warna)]

# ---------------------------------------------------------------- klip pegang alat
def pegang(g, kanan=None, kiri=None, ayun=.5):
    """Untuk klip Jalan: lengan yang memegang alat berayun kecil. kanan/kiri = dict(jari=G, tangan=..., lengan=...)."""
    def f(u):
        w = 2 * np.pi * u; e = {}
        for q, s_, ph in (('kanan', kanan, 0.), ('kiri', kiri, np.pi)):
            if not s_: continue
            if 'jari' in s_: e['jari_' + q] = s_['jari']
            if 'tangan' in s_: t = dict(s_['tangan']); t['di'] = np.asarray(t['di'], float) + (0, .008 * np.cos(2 * w + .4), -.018 * ayun * np.cos(w + ph)); e['tangan_' + q] = t
            elif 'lengan' in s_: a = dict(s_['lengan']); a['depan'] = a.get('depan', .06) - .30 * ayun * np.cos(w + ph); e['lengan_' + q] = a
        return e
    return f
def dasar_klip(g, kanan=None, kiri=None, D=4., Dj=1.10, ayun=.5, kuat=1., jalan_kw=None, **kw):
    """Diam + Jalan dengan alat di tangan."""
    e = dict(kw)
    for q, s_ in (('kanan', kanan), ('kiri', kiri)):
        if not s_: continue
        if 'jari' in s_: e['jari_' + q] = s_['jari']
        if 'tangan' in s_: e['tangan_' + q] = s_['tangan']
        elif 'lengan' in s_: e['lengan_' + q] = s_['lengan']
    g.diam(D, **e); jk = dict(jalan_kw or {}); g.jalan(Dj, kuat=kuat, pegang=pegang(g, kanan, kiri, ayun), **jk); g.dasar = e; return g.pose(**{**dict(kaki_kanan=dict(di=(-.105, None, -.012)), kaki_kiri=dict(di=(.108, None, .018))), **e})
def klip_jalur(g, nama, D, kunci_, hidup=.8, tapak=True, loop=False, tinggi=None):
    """Klip dari pose kunci [(t, pose)...] + lapisan hidup."""
    f = g.jalur(kunci_); return g.klip(nama, D, lambda t: g.hidup(f(t), t, D, hidup), loop, tapak, tinggi)
def lambai_titip(g, alat, sisi, dasar, K, D=4.4, nama='Lambai', pra=(0, .06, 0), badan=None, t_letak=.80, lambai_=2.3, buka=None, jarak=(0, 0, 0), arah=None, geser_ambil=None, **kw):
    """Melambai untuk orang yang tangannya memegang alat: alat dititipkan dulu (g.titip), tangan yang kosong melambai, lalu alat diambil lagi.
    K = pose saat alat tepat di tempat titipan, tanpa sasaran tangan 'sisi' (dihitung di sini); pra = jarak pendekatan sebelum dan sesudah menaruh, jarak = sisa jarak saat jari melepas supaya jari tidak menembus benda di dekatnya (m, dunia); arah = tambahan untuk g.ke_titipan (siku, telapak, jari); geser_ambil = detik alat baru ikut tangan setelah digenggam (saku: ditarik ke atas)."""
    e = lambda v: g.pose(K, **{'tangan_' + sisi: g.ke_titipan(alat, K, geser=v, **(arah or {}))}); Kt, Kp = e(jarak), e(np.asarray(pra, float) + jarak); w_ = .08 if not np.any(jarak) else (.15 if geser_ambil is None else .24); ga = 0. if geser_ambil is None else geser_ambil; bk = buka or g.genggaman(sisi, (.25, .30, .15), (.28, .32, .16), (.32, .36, .18), (.36, .40, .20), (-.05, .02, .02), oposisi=-.10); Kb = g.pose(Kt, **{'jari_' + sisi: bk}); t0 = t_letak + .18; t1 = t0 + lambai_
    ks = [(0, dasar), (t_letak - .24, Kp), (t_letak, Kt), (t0, Kb)] + g.kunci_lambai(Kb, lambai_, sisi, badan=badan or dasar, t0=t0, naik=.58, turun=.62, **kw)[1:] + [(t1 + .20, Kt), (t1 + .44, Kp), (D, dasar)]; f = g.jalur(ks)
    def fn(t): P = f(t); P['_kw'] = {**P['_kw'], 'titip_' + alat: ss((t - t_letak + .02) / w_) * ss((t1 + .20 + ga - t) / w_)}; return g.hidup(P, t, D, .6)
    return g.klip(nama, D, fn)
def simpan(o, id_, nama, info=None):
    d = os.environ.get('KELUAR', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keluar')); os.makedirs(d, exist_ok=True); return tulis(o, os.path.join(d, id_ + '.glb'), nama, info)

def ombak(P, n=1, ph=0.):
    """Gelombang mulus yang berulang pas dengan panjang klip (n putaran per +- 1 detik)."""
    D = P.get('D', 4.); m = max(1, round(n * D)); return np.sin(2 * np.pi * m * P.get('t', 0.) / D + ph)
def bendera_kibar(g, nama, a, cat, uk=(.36, .25), y0=.22, arah=(0, 0, -1), induk=None, nx=14, ny=8):
    """Kain bendera pada tiang alat 'nama': dua ruas tulang (nama_b1, nama_b2) yang berkibar lembut."""
    A = g.A[nama]; q = A['q']; k = g.k; R, c = A['R'], A['c']; L, H = uk; z = satuan(arah); x_ = np.cross((0, 1., 0), z); V = []; W1 = []
    for j in range(ny):
        for i in range(nx): u = i / (nx - 1); v = j / (ny - 1); V.append(np.array([0, y0 + v * H, 0]) + z * (.010 + u * L) + x_ * .010 * np.sin(u * 7 + v * 1.2) * u + np.array([0, -.020 * u * u, 0])); W1.append(u)
    V = np.array(V); W1 = np.array(W1); i, j = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1), indexing='ij'); p = (j * nx + i).ravel(); F = np.vstack([np.stack([p, p + 1, p + nx + 1], 1), np.stack([p, p + nx + 1, p + nx], 1)]); N = normal_jala(V, F); uv = np.column_stack([W1 * L, np.repeat(np.linspace(0, H, ny), nx)]); b = Benda('bendera'); b.tambah(Jala(V + N * .0007, F, N, None), cat, uv=uv); b.tambah(Jala(V - N * .0007, F[:, ::-1].copy(), -N, None), cat, uv=uv + (L * 1.2, 0)); b.rakit(256); n1, n2, n3 = nama + '_k1', nama + '_k2', nama + '_k3'
    for n, pr, u in ((n1, 'tangan_' + q, .0), (n2, n1, .36), (n3, n2, .70)): g.r.tulang(n, pr, c + R @ (np.array([0, y0 + H / 2, 0]) + z * (.010 + u * L)) * k)
    for j_ in b.jala:
        V0 = j_.V; u = np.clip((V0 @ z - .010) / L, 0, 1); a2 = ss((u - .18) / .36); a3 = ss((u - .52) / .36); J = np.zeros((len(u), 4), np.uint8); J[:, 0], J[:, 1], J[:, 2] = g.r.idx[n1], g.r.idx[n2], g.r.idx[n3]; W = np.zeros((len(u), 4)); W[:, 0], W[:, 1], W[:, 2] = 1 - a2, a2 - a3, a3; q_ = Jala(c + (V0 * k) @ R.T, j_.F, j_.N @ R.T, j_.bahan, j_.UV); q_.J, q_.W = J, W; g.o.jala.append(q_)
    ax = R @ np.array([0, 1., 0])
    for n, am, ph in ((n1, .16, 0.), (n2, .30, -1.1), (n3, .36, -2.2)): g.gantung[n] = lambda W, P, n=n, am=am, ph=ph: W[g.r.induk[n]][:3, :3] @ putar(ax, am * ombak(P, .9, ph) + .4 * am * ombak(P, 1.7, ph * 1.4))

def mulut(g):
    """Letak bibir (dalam satuan 'di' relatif tulang dada)."""
    o = g.o; d = o.d; F, FT = d['F'][d['G'] == 0], d['FT'][d['G'] == 0]; L = o.V[np.unique(F[contoh(d['topeng_lips'], d['VT'][FT].mean(1)) > .5])]; return (np.array([0, (L[:, 1].min() + L[:, 1].max()) / 2, L[:, 2].max()]) - g.r.pos['dada']) / g.k
def tiup(g, nama, sisi, tarik=.031, **kw):
    """Sasaran tangan yang membawa corong peluit ke bibir."""
    sg = SISI[sisi]; y = satuan((-sg * .55, .16, -.82)); return g.ik_alat(nama, mulut(g) - y * tarik + (0, 0, .001), y, telapak=(-sg * .5, -.55, -.5), jari=(-sg * .8, .25, -.5), siku=(sg, -.9, .1), **kw)
