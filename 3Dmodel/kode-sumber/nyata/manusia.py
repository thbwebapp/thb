"""manusia.py v3.0 - orang nyata: tubuh anatomi dengan jari beruas, wajah, mata, rambut; pakaian dan alat ditambahkan lewat modul lain.

Rangka (63 tulang, nama lama tetap ada): akar, pinggul, badan, dada, leher, kepala, rahang, mata_*, kelopak_atas_*, kelopak_bawah_*,
bahu_*, lengan_atas_*, lengan_atas2_*, lengan_bawah_*, lengan_bawah2_*, tangan_*, ibu_jari1-3_*, telunjuk1-3_*, jari_tengah1-3_*, jari_manis1-3_*,
kelingking1-3_*, paha_*, betis_*, kaki_*, ujung_kaki_* (x = kanan/kiri)."""
import numpy as np
from panggang import *
import dasar as D

SISI = {'kanan': -1, 'kiri': 1}; JARI = ('ibu_jari', 'telunjuk', 'jari_tengah', 'jari_manis', 'kelingking')

def contoh(tek, uv):
    """Ambil nilai tekstur topeng (bilinear), uv asal kiri bawah."""
    h, w = tek.shape; x = np.clip(uv[:, 0] * w - .5, 0, w - 1.001); y = np.clip((1 - uv[:, 1]) * h - .5, 0, h - 1.001); i, j = x.astype(int), y.astype(int); u, v = x - i, y - j; T = tek.astype(float) / 255
    return (T[j, i] * (1 - u) + T[j, i + 1] * u) * (1 - v) + (T[j + 1, i] * (1 - u) + T[j + 1, i + 1] * u) * v

def garis(P2, seg):
    """Jarak titik 2D ke banyak ruas garis meruncing: seg = (n, 6) [x0, y0, x1, y1, r0, r1]. Mengembalikan jarak bertanda terkecil."""
    d = np.full(len(P2), 1e3)
    for x0, y0, x1, y1, r0, r1 in seg:
        e = np.array([x1 - x0, y1 - y0]); q = P2 - (x0, y0); t = np.clip((q @ e) / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.hypot(q[:, 0] - t * e[0], q[:, 1] - t * e[1]) - (r0 + (r1 - r0) * t))
    return d

class Orang:
    def __init__(s, nama, tinggi=1.68, jk=1., usia=.45, otot=.5, berat=.45, jangkung=.5, ras=(.12, 1., .08), detail=None, kulit='#b57d55', iris='#3b2415', bibir=None, alis=1., alis_tebal=1., rambut='#17110e', seed=1, senyum=.35, sol=.018, mulut_dalam=False, katup=.030):
        d = s.d = D.data(); s.nama, s.usia, s.jk, s.kulit, s.iris, s.seed = nama, usia, jk, lin(kulit), lin(iris), seed; s.warna_rambut = lin(rambut); s.bibir = lin(bibir) if bibir else None; s.alis, s.alis_tebal = alis, alis_tebal; s.mulut_dalam = mulut_dalam
        dt = dict(detail or {})
        if senyum: dt['expression/units/asian/mouth-corner-puller'] = dt.get('expression/units/asian/mouth-corner-puller', 0) + senyum; dt['mouth/mouth-angles-up'] = dt.get('mouth/mouth-angles-up', 0) + senyum * .5
        V = D.bentuk(jk, usia, otot, berat, jangkung, 0., ras, dt) * .1; badan = d['F'][d['G'] == 0]; u = np.unique(badan); y0, y1 = V[u][:, 1].min(), V[u][:, 1].max(); s.k = (tinggi - sol) / (y1 - y0); V = (V - (0, y0, 0)) * s.k + (0, sol, 0); s.tinggi, s.sol = tinggi, sol
        J = D.kubus(V); z0 = J['joint-pelvis'][2]; V[:, 2] -= z0; J = {a: b - (0, 0, z0) for a, b in J.items()}; s.V, s.J = V, J
        s.mm = tinggi / 1.70 * .001                              # satu "milimeter orang"
        s._rangka(); s._bobot()
        if katup:                                                # rapatkan bibir: putar rahang sedikit ke atas pada bentuk dasar
            w = s.Wb[:, s.r.idx['rahang']][:, None]; p = s.r.pos['rahang']; s.V = V = V + w * ((V - p) @ rotx(-katup).T + p - V)
        s.garmen, s.jala, s.tutup = [], [], []; s.atlas = None; s.klip = []; s.kepadatan = dict(kepala=2.5, tangan=1.7, kulit=1.0)
        s.mata = {q: J['joint-%s-eye' % a] for q, a in (('kanan', 'r'), ('kiri', 'l'))}; e = V[np.unique(d['F'][d['G'] == d['grup'].tolist().index('helper-l-eye')])]; s.r_mata = np.median(np.linalg.norm(e - e.mean(0), axis=1)); s.pusat_mata = {q: V[np.unique(d['F'][d['G'] == d['grup'].tolist().index('helper-%s-eye' % a)])].mean(0) for q, a in (('kanan', 'r'), ('kiri', 'l'))}
        s.y_mata = s.mata['kiri'][1]; s.jm = s.mata['kiri'][0]    # tinggi mata, setengah jarak antar mata
        s.puncak = V[u][:, 1].max(); s.wajah = []                 # lapisan cat tambahan wajah: fn(P, N, px, info, c) -> c
    # ------------------------------------------------ rangka dan bobot
    def _rangka(s):
        J = s.J; r = s.r = Rangka(); T = D.sendi(s.V); t = r.tulang; t('akar', None, (0, 0, 0)); t('pinggul', 'akar', J['joint-pelvis']); t('badan', 'pinggul', T['spine04'][0]); t('dada', 'badan', T['spine02'][0]); t('leher', 'dada', T['neck01'][0]); t('kepala', 'leher', T['neck03'][0]); t('rahang', 'kepala', T['jaw'][0])
        for q, a in (('kanan', 'R'), ('kiri', 'L')):
            e = T['eye.' + a][0]; t('mata_' + q, 'kepala', e); t('kelopak_atas_' + q, 'kepala', e); t('kelopak_bawah_' + q, 'kepala', e)
            t('bahu_' + q, 'dada', T['clavicle.' + a][0]); t('lengan_atas_' + q, 'bahu_' + q, T['upperarm01.' + a][0]); t('lengan_atas2_' + q, 'lengan_atas_' + q, T['upperarm02.' + a][0]); t('lengan_bawah_' + q, 'lengan_atas2_' + q, T['lowerarm01.' + a][0]); t('lengan_bawah2_' + q, 'lengan_bawah_' + q, T['lowerarm02.' + a][0]); t('tangan_' + q, 'lengan_bawah2_' + q, T['wrist.' + a][0])
            for i, n in enumerate(JARI):
                for k in (1, 2, 3): t('%s%d_%s' % (n, k, q), 'tangan_' + q if k == 1 else '%s%d_%s' % (n, k - 1, q), T['finger%d-%d.%s' % (i + 1, k, a)][0])
        for q, a in (('kanan', 'R'), ('kiri', 'L')):
            t('paha_' + q, 'pinggul', T['upperleg01.' + a][0]); t('betis_' + q, 'paha_' + q, T['lowerleg01.' + a][0]); t('kaki_' + q, 'betis_' + q, T['foot.' + a][0]); t('ujung_kaki_' + q, 'kaki_' + q, np.mean([T['toe%d-1.%s' % (i, a)][0] for i in range(1, 6)], 0))
        s.ujung = {(n, q): T['finger%d-3.%s' % (i + 1, a)][1] for i, n in enumerate(JARI) for q, a in (('kanan', 'R'), ('kiri', 'L'))}; s.T = T
    def _bobot(s):
        d = s.d; m = D.peta_tulang(); W = np.zeros((len(s.V), len(s.r.nama))); kol = np.array([s.r.idx[m[b]] for b in d['tulang'].tolist()]); np.add.at(W, (d['W_i'].astype(int), kol[d['W_j'].astype(int)]), d['W_v'].astype(float))
        t = W.sum(1); W[t < 1e-6, s.r.idx['pinggul']] = 1; s.Wb = W / W.sum(1, keepdims=True)
    def grup(s, n): return s.d['G'] == s.d['grup'].tolist().index(n)
    # ------------------------------------------------ kulit
    def kulit_jala(s):
        """Permukaan kulit yang tampak (yang tertutup pakaian/rambut dibuang), dibagi: kepala, tangan, lain."""
        d = s.d; F, FT = d['F'][d['G'] == 0], d['FT'][d['G'] == 0]; V = s.V; uvc = d['VT'][FT].mean(1); C = V[F].mean(1)
        dalam = (uvc[:, 0] > .765) & (uvc[:, 1] < .145)           # rongga mulut
        soket = (uvc[:, 0] < .16) & (uvc[:, 1] > .53) & (uvc[:, 1] < .65)
        keep = ~soket
        if s.mulut_dalam is None: keep &= ~dalam
        sem = np.zeros(len(V), bool)
        for g in s.garmen:
            if g.get('sembunyi') is None: continue
            sem |= g['sembunyi'](V)
        keep &= ~sem[F].all(1); F, FT, uvc, C = F[keep], FT[keep], uvc[keep], C[keep]; bag = np.where(uvc[:, 0] > .63, np.where(uvc[:, 1] > .14, 0, 0), 2); bag[(uvc[:, 1] < .2) & (uvc[:, 0] > .35) & (uvc[:, 0] < .775)] = 1; out = []
        for b, n in enumerate(('kepala', 'tangan', 'kulit')):
            f, ft = F[bag == b], FT[bag == b]
            if len(f) == 0: continue
            key = f.astype(np.int64) * 100000 + ft; u, inv = np.unique(key, return_inverse=True); inv = inv.reshape(-1, 4); vi = (u // 100000).astype(int); ti = (u % 100000).astype(int); t = np.vstack([inv[:, [0, 1, 2]], inv[:, [0, 2, 3]]]); ok = (t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2]); t = t[ok]; uv0 = d['VT'][ti]
            A3 = np.linalg.norm(np.cross(V[vi][t[:, 1]] - V[vi][t[:, 0]], V[vi][t[:, 2]] - V[vi][t[:, 0]]), axis=1).sum(); q = uv0[t]; A2 = np.abs((q[:, 1, 0] - q[:, 0, 0]) * (q[:, 2, 1] - q[:, 0, 1]) - (q[:, 2, 0] - q[:, 0, 0]) * (q[:, 1, 1] - q[:, 0, 1])).sum(); sk = np.sqrt(A3 / A2)
            out.append((n, vi, t, uv0, uv0 * (sk, -sk)))
        s.N_semua = normal_jala(V, np.vstack([d['F'][d['G'] == 0][:, [0, 1, 2]], d['F'][d['G'] == 0][:, [0, 2, 3]]])[np.repeat(True, 2 * (d['G'] == 0).sum())]); return out
    def warna_kulit(s, bagian):
        """Fungsi cat kulit: rona, pipi, bibir, alis, kuku, buku jari, pori."""
        d = s.d; k = s.mm * 1000; ey = s.y_mata; jm = s.jm; tua = np.clip((s.usia - .55) / .4, 0, 1); rng = np.random.default_rng(s.seed); alis = s._alis(rng) if s.alis else None; W = {q: s.J['joint-%s-hand' % a] for q, a in (('kanan', 'r'), ('kiri', 'l'))}
        buku = [s.r.pos['%s%d_%s' % (n, i, q)] for n in JARI for i in (1, 2, 3) for q in SISI]
        def cat(P, N, px, info):
            uv0 = info['uv0']; n = len(P); b = s.kulit; f1 = fbm(P / (.055 * k), 3, s.seed); f2 = fbm(P / (.0065 * k), 3, s.seed + 5); c = np.tile(b, (n, 1)) * (1 + .055 * f1 + .045 * f2)[:, None]; merah = np.zeros(n); kasar = np.full(n, .52) + .05 * f2; tg = None
            if bagian == 'kepala':
                x, y, z = P[:, 0], P[:, 1] - ey, P[:, 2]; ax = np.abs(x); depan = np.clip(N[:, 2] * 1.6 + .2, 0, 1)
                pipi = np.exp(-((ax - 1.28 * jm) / (.62 * jm)) ** 2 - ((y + 1.02 * jm) / (.55 * jm)) ** 2) * depan; hidung = np.exp(-(ax / (.42 * jm)) ** 2 - ((y + 1.12 * jm) / (.38 * jm)) ** 2) * depan; telinga = contoh(d['topeng_ears'], uv0); dagu = np.exp(-(ax / (.6 * jm)) ** 2 - ((y + 2.75 * jm) / (.4 * jm)) ** 2) * depan
                merah += .34 * pipi + .30 * hidung + .30 * telinga + .10 * dagu; kasar -= .07 * hidung + .05 * np.exp(-(ax / (1. * jm)) ** 2 - ((y - 1.5 * jm) / (.6 * jm)) ** 2) * depan
                kel = contoh(d['topeng_eyelids'], uv0); c = campur(c, b * (.74, .64, .60), .55 * kel); bib = np.clip(contoh(d['topeng_lips'], uv0) * 1.25 - .08, 0, 1); wb = s.bibir if s.bibir is not None else b * (.86, .56, .54); garis_b = 1 - .22 * np.clip(derau(P * (900, 60, 60) / k, 3), 0, 1); c = campur(c, wb * garis_b[:, None], .82 * bib); kasar = kasar * (1 - bib) + .36 * bib
                lipatan = np.exp(-((y + 1.0 * jm - .55 * (ax - jm)) / (.10 * jm)) ** 2) * 0
                gelap = (uv0[:, 0] > .765) & (uv0[:, 1] < .145); c = campur(c, lin('#4a1512'), .97 * gelap); c *= np.where(gelap, np.clip((z - (s.J['joint-mouth'][2] - 0 * k)) / (.012 * k), .12, 1), 1)[:, None]
                if s.jk > .6 and s.usia > .3: jn = np.clip(1 - np.abs(y + 2.35 * jm) / (1.35 * jm), 0, 1) * np.clip((z - .0 * jm) / (1.2 * jm), 0, 1) * (1 - bib); c = campur(c, b * (.80, .82, .86), .22 * jn)
                if alis is not None:
                    dk = depan * (y > .2 * jm) * (y < 1.45 * jm); m = dk > .15; a = np.zeros(n)
                    if m.any():
                        Q = np.stack([ax[m], y[m]], 1); sp = s._alis_sumbu(); t = np.clip((Q[:, 0] / jm - sp[0][0]) / (sp[0][-1] - sp[0][0]), 0, 1); yc = np.interp(t, np.linspace(0, 1, 5), sp[1]) * jm; lb = np.interp(t, [0, .12, .55, 1], [.085, .135, .105, .02]) * s.alis_tebal * (1.12 if s.jk > .5 else .78) * jm; dd = np.abs(Q[:, 1] - yc) / lb; luar = np.maximum(sp[0][0] * jm - Q[:, 0], Q[:, 0] - sp[0][-1] * jm)
                        dasar_ = np.clip(1.25 - dd, 0, 1) * np.clip(1 - luar / (.05 * jm), 0, 1) * np.interp(t, [0, .15, 1], [.45, 1, 1]); a[m] = np.clip(.60 * dasar_ + .55 * topeng(garis(Q, alis), px, 2.2) * np.clip(dasar_ * 3, 0, 1), 0, 1) * np.clip(dk[m] * 2, 0, 1)
                    c = campur(c, s.warna_rambut * 1.05 + .004, .88 * a); kasar = np.where(a > .3, .7, kasar)
                if tua > 0: c = c * (1 + .05 * tua * fbm(P / (.012 * k), 2, 9))[:, None]; bn = np.clip(derau(P / (.010 * k), 41) - .72, 0, 1) * 3; c = campur(c, b * (.62, .52, .46), .35 * tua * bn)
            else:
                D2 = np.min([np.linalg.norm(P - q, axis=1) for q in buku], 0) if bagian == 'tangan' else np.full(n, 1.)
                if bagian == 'tangan':
                    pg = np.zeros(n)
                    for q, sg in SISI.items(): n_t = s.normal_telapak(q); m = P[:, 0] * sg > 0; pg[m] = np.clip((N[m] @ n_t) * 1.5 + .1, 0, 1)
                    c = campur(c, campur(np.tile(b, (n, 1)), np.tile(lin('#e8b195'), (n, 1)), np.full(n, .55)), .72 * pg); merah += .16 * np.exp(-(D2 / (.0085 * k)) ** 2) + .10 * pg
                    ln = np.zeros(n)
                    for q in buku: r = np.linalg.norm(P - q, axis=1); ln = np.maximum(ln, np.exp(-(r / (.010 * k)) ** 2) * bukit(P / (.0021 * k), 1, 7))
                    c *= (1 - .20 * ln * (1 - .5 * pg))[:, None]; kuku = np.clip(contoh(d['topeng_fingernails'], uv0) * 1.6 - .25, 0, 1); c = campur(c, campur(np.tile(b, (n, 1)), np.tile(lin('#f3c6b6'), (n, 1)), np.full(n, .72)), .85 * kuku); kasar = kasar * (1 - kuku) + .25 * kuku
                else:
                    lutut = np.min([np.linalg.norm(P - s.r.pos['betis_' + q] - (0, 0, .03 * k), axis=1) for q in SISI], 0); siku = np.min([np.linalg.norm(P - s.r.pos['lengan_bawah_' + q], axis=1) for q in SISI], 0); c = campur(c, b * (.80, .72, .66), .30 * np.exp(-(lutut / (.05 * k)) ** 2) + .25 * np.exp(-(siku / (.045 * k)) ** 2)); kk = np.clip(contoh(d['topeng_toenails'], uv0) * 1.6 - .25, 0, 1); c = campur(c, lin('#efc4b4'), .75 * kk)
            c = campur(c, c * (1.10, .74, .68) + (.012, 0, 0), merah)
            if bagian == 'tangan' and getattr(s, 'cat_tangan', None):
                for q, (w_, ks_, mt_) in s.cat_tangan.items():
                    m = P[:, 0] * SISI[q] > 0
                    if m.any(): g = 1 + .05 * f1[m] - .16 * ln[m]; cw = w_ * g[:, None]; cw = mt_(P[m], N[m], px, cw) if mt_ else cw; c[m] = cw; kasar[m] = ks_
            r = dict(warna=c, kasar=np.clip(kasar, .2, 1), logam=np.zeros(n))
            if bagian == 'kepala':
                for fn in s.wajah: r = fn(P, N, px, info, r) or r
            return r
        kr = .00016 * k
        def tinggi(P): 
            h = kr * .28 * derau(P / (.0016 * k), 11)
            if bagian == 'kepala' and tua > 0: y = P[:, 1] - ey; ax = np.abs(P[:, 0]); dahi = np.clip(1 - np.abs(y - 1.75 * jm) / (.7 * jm), 0, 1) * np.clip(1 - ax / (1.5 * jm), 0, 1); mt = np.exp(-((ax - 1.95 * jm) / (.35 * jm)) ** 2 - (y / (.35 * jm)) ** 2); h = h - tua * .0009 * k * (dahi * bukit(np.stack([P[:, 0] / (.09 * k), P[:, 1] / (.0085 * k), P[:, 2] * 0], 1), 1, 21) ** 3 + .7 * mt * np.abs(np.sin((y + .5 * (ax - 1.9 * jm)) / (.0021 * k))) ** .5)
            return h
        return cat, tinggi
    def _alis_sumbu(s): return (np.array([.40, .75, 1.15, 1.55, 1.88]), np.array([.66, .80, .90, .82, .60]) if s.jk <= .5 else np.array([.66, .74, .80, .74, .56]))
    def _alis(s, rng):
        """Helai alis sebagai ruas-ruas kecil pada bidang wajah (x mutlak, y relatif mata)."""
        jm = s.jm; tb = s.alis_tebal * (1.0 if s.jk > .5 else .72); X, Y = s._alis_sumbu(); out = []
        for i in range(int(150 * (.8 + .4 * tb))):
            t = rng.random() ** .85; x = np.interp(t, np.linspace(0, 1, 5), X); y = np.interp(t, np.linspace(0, 1, 5), Y); lb = np.interp(t, [0, .15, .6, 1], [.10, .15, .11, .03]) * tb; o = rng.uniform(-1, 1) * lb; dx = np.interp(t, [0, .2, .6, 1], [.25, .9, 1, 1.]); dy = np.interp(t, [0, .2, .55, 1], [.95, .45, .02, -.55]) - .3 * o / max(lb, .02); L = rng.uniform(.16, .27); e = np.array([dx, dy]); e /= np.linalg.norm(e); a = np.array([x, y + o]); b = a + e * L; r = rng.uniform(.011, .017) * (.8 + .3 * tb); out.append([a[0], a[1], b[0], b[1], r, r * .25])
        return np.array(out) * jm
    def normal_telapak(s, q):
        """Arah keluar telapak pada pose ikat."""
        p = s.r.pos; w, a, b = p['tangan_' + q], p['telunjuk1_' + q], p['kelingking1_' + q]; n = np.cross(a - w, b - w); n /= np.linalg.norm(n); ib = p['ibu_jari3_' + q] - (a + b) / 2; return n if n @ ib > 0 else -n
    # ------------------------------------------------ mata
    def bola_mata(s, bahan=None):
        """Bola mata dengan kornea menonjol; iris dicat pada tekstur kecil."""
        if bahan is None: bahan = Bahan('mata', '#ffffff', .06, 0., t_warna=jpeg(s._tek_mata(), 92, 0))
        out = []; nu, nv = 22, 13
        for q in SISI:
            c, r = s.pusat_mata[q], s.r_mata; V, N, UV = [], [], []
            for i in range(nv):
                a = np.radians(np.interp(i, [0, 3, 6, nv - 1], [0, 18, 33, 96]))
                for j in range(nu):
                    b = 2 * np.pi * j / nu; dd = np.array([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)]); bj = .055 * np.clip(1 - (a / np.radians(31)) ** 2, 0, 1) ** 1.2; V.append(c + dd * r * (1 + bj)); N.append(dd); UV.append((.5 + dd[0] * .5, .5 - dd[1] * .5))
            F = []
            for i in range(nv - 1):
                for j in range(nu): a_, b_, c_, d_ = i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j; F += [(a_, d_, c_)] + ([(a_, c_, b_)] if i else [])
            V, F = np.array(V), np.array(F); j = Jala(V, F, normal_jala(V, F), bahan, np.array(UV)); j.kaku(s.r.idx['mata_' + q]); out.append(j)
        return out
    def _tek_mata(s, S=128):
        y, x = (np.mgrid[0:S, 0:S] + .5) / S * 2 - 1; r = np.hypot(x, y); th = np.arctan2(y, x); ri, rp = .47, .185; P = np.stack([th * 9, r * 0 + 1, r * 5], -1).reshape(-1, 3); sr = bukit(P, 2, s.seed).reshape(S, S); sk = np.array(lin('#f3efe9')); c = np.tile(sk, (S, S, 1)); c *= (1 - .16 * np.clip((r - .55) / .45, 0, 1))[..., None]; c[..., 1] *= 1 - .10 * np.clip((r - .6) / .4, 0, 1); c[..., 2] *= 1 - .12 * np.clip((r - .6) / .4, 0, 1)
        w = np.array(s.iris); iris = w * (.75 + 1.1 * sr[..., None] * np.clip(r / ri, 0, 1)[..., None]) * (1 - .55 * np.clip((r - ri * .8) / (ri * .2), 0, 1))[..., None]; m = np.clip((ri - r) * S / 2.4 + .5, 0, 1)[..., None]; c = c * (1 - m) + iris * m; m = np.clip((rp - r) * S / 2.4 + .5, 0, 1)[..., None]; c = c * (1 - m) + .004 * m; c *= (1 - .34 * np.clip((-y - .10) / .5, 0, 1))[..., None]
        for px, py, pr, k_ in ((-.15, -.17, .070, 1.), (.13, .14, .035, .35)): m = np.clip((pr - np.hypot(x - px, y - py)) * S / 2.6 + .5, 0, 1)[..., None] * k_; c = c * (1 - m) + m
        return ke_srgb(c)
    def gigi(s):
        """Gigi atas dan bawah sederhana (hanya terlihat bila mulut terbuka)."""
        if s.mulut_dalam is None: return []
        d = s.d; g = d['grup'].tolist(); out = []; bh = Bahan('gigi', '#efe9dc', .22)
        for n, b in (('helper-upper-teeth', 'kepala'), ('helper-lower-teeth', 'rahang')):
            f = d['F'][d['G'] == g.index(n)]; f = np.vstack([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); f = f[(f[:, 0] != f[:, 2]) & (f[:, 1] != f[:, 2])]; u, r = np.unique(f, return_inverse=True); r = r.reshape(-1, 3); v = s.V[u]; out.append(Jala(v, r, normal_jala(v, r), bh).kaku(s.r.idx[b]))
        return out
    def bulu_mata(s, atas=.42, bawah=.16):
        """Garis bulu mata tipis: lembar bantu disempitkan ke arah tepi kelopak, ikut tulang kelopak."""
        d = s.d; g = d['grup'].tolist(); out = []; bh = Bahan('bulu_mata', '#120c0a', .8, dua_sisi=True)
        for a, q in (('l', 'kiri'), ('r', 'kanan')):
            for lap, pj in (('2', atas), ('1', bawah)):
                f = d['F'][d['G'] == g.index('helper-%s-eyelashes-%s' % (a, lap))]
                if pj <= 0 or len(f) == 0: continue
                f = np.vstack([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); f = f[(f[:, 0] != f[:, 2]) & (f[:, 1] != f[:, 2])]; u, r = np.unique(f, return_inverse=True); r = r.reshape(-1, 3); v = s.V[u].copy(); c = s.pusat_mata[q]; dist = np.linalg.norm(v - c, axis=1); dek = np.argsort(dist)[:max(6, len(v) // 4)]; akar_ = v[dek]
                _, i = cKDTree(akar_).query(v); v = akar_[i] + (v - akar_[i]) * pj; J, W = empat(s.Wb[u]); out.append(Jala(v, r, normal_jala(v, r), bh, None, J, W))
        return out
    # ------------------------------------------------ perakitan
    def rakit(s, ukuran=1536, ukuran_normal=1024, q=82, tekstur=True, tambahan_ao=(), dua_sisi=True):
        from busana import buang_tertutup
        if hasattr(s, 'B'): buang_tertutup(s)
        A = s.atlas = Atlas(ukuran, 7); s.kulit_bag = []
        for n, vi, t, uv0, uvm in s.kulit_jala():
            J, W = empat(s.Wb[vi]); cat, tg = s.warna_kulit(n); A.bagian(Jala(s.V[vi], t, s.N_semua[vi], None, None, J, W), cat, tinggi=tg, kepadatan=s.kepadatan[n], uv=uvm, nama=n, info=dict(uv0=uv0))
        for g in s.garmen:
            for b in g.get('jala', []): A.bagian(b['j'], b['cat'], medan=b.get('medan'), tinggi=b.get('tinggi'), kepadatan=b.get('kepadatan', 1.), nama=g['nama'], info=b.get('info'), uv=b.get('uv'), buka=b.get('buka'), ekor=b.get('ekor'), tutup=b.get('tutup', True))
        A.kemas(); js, s.bahan = A.panggang(s.nama, q=q, ukuran_normal=ukuran_normal, alas=0., tambahan_ao=tambahan_ao); s.bahan.dua_sisi = dua_sisi; s.jala = js + s.gigi() + s.bola_mata() + s.bulu_mata(*(.34, .07) if s.jk > .5 else (.55, .10)) + s.jala; return s
