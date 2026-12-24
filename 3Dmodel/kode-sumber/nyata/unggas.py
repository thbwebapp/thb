"""unggas.py v3.0 - burung nyata: badan berbulu bertumpuk (pola bulu pada tekstur dan relief), sayap berangka lengkap dengan bulu primer dan
sekunder satu per satu yang benar-benar melipat, ekor kipas, paruh berengsel, kaki bersisik dengan jari dan cakar.

Sayap: pose ikat = terbentang (bidang XZ). sayap_pose(f): f = 0 terlipat di sisi badan, 1 terbentang; kepakan ditambahkan pada bahu/siku/pergelangan."""
from mamalia import *
GAIT['dua'] = (dict(bk=0., bn=.5), .60)

# ---------------------------------------------------------------- pola bulu badan (bertumpuk seperti genting)
def pola_bulu(P, jalan, lebar, panjang, maju=False, tumpang=2.3, geser=0., lurus=True):
    """Letak titik pada lembar bulu badan: (u -1..1 melintang, v 0..1 memanjang, tepi 0..1, acak 0..1). maju = jalur dari ekor ke kepala.
    lurus = baris bulu diukur pada sumbu lurus ekor-kepala (tidak patah pada tikungan dada)."""
    if lurus:
        A, B = jalan.pusat[0], jalan.pusat[-1]; L = np.linalg.norm(B - A); d = (B - A) / L; pj = np.maximum.accumulate((jalan.pusat - A) @ d); pj = pj + np.arange(len(pj)) * 1e-7; s = np.clip((P - A) @ d, 0, L); at = np.cross(d, (1., 0, 0)); at = at / np.linalg.norm(at); tg = np.interp(s, pj, (jalan.pusat - A) @ at); X, Y = P[:, 0], (P - A) @ at - tg; rs = jalan.jari[:, :3].mean(1); sR = pj
    else: s, X, Y = posisi_lorong(jalan, P); L = np.linalg.norm(np.diff(jalan.pusat, axis=0), axis=1).sum(); s = s * L; rs = jalan.jari[:, :3].mean(1); sR = jalan.s * L
    s = (L - s) if maju else s; th = np.arctan2(X, Y); q = s / panjang + geser; i0 = np.floor(q); n = len(P); U, V, E, A = np.zeros(n), np.ones(n), np.zeros(n), np.zeros(n); belum = np.ones(n, bool)
    for k in (np.ceil(tumpang), np.ceil(tumpang) - 1, 1, 0):
        r = i0 - k; sr = np.clip((r + .5 - geser) * panjang, 0, L); R = np.interp(sr if not maju else L - sr, sR, rs); Nc = np.maximum(np.round(TAU * R / lebar), 4); c = th / TAU * Nc + .5 * (r % 2); kk = np.round(c); u = (c - kk) * 2; v = (q - r) / tumpang; bt = np.where(v > .5, np.sqrt(np.maximum(1 - ((v - .5) / .5) ** 2, 0)), 1.) * 1.12; e = 1 - np.abs(u) / np.maximum(bt, 1e-6); m = belum & (v >= 0) & (v < 1) & (e > 0); h = np.sin(r * 127.1 + np.mod(kk, Nc) * 311.7) * 43758.5453; U[m], V[m], E[m], A[m] = u[m], v[m], np.minimum(e, 1)[m], (h - np.floor(h))[m]; belum &= ~m
    return U, V, E, A
def kat_unggas(jalan, warna_fn, lebar, panjang, maju=False, kontras=.35, relief=.0012, kasar=.80, halus=None, batang=.15, tumpang=2.3):
    """Bulu badan burung. warna_fn(P, N, px, info, b) dengan b = (u, v, tepi, acak). halus(P) -> 0..1 = bagian berbulu halus tanpa pola lembar (kepala)."""
    def isi(P): return pola_bulu(P, jalan, lebar, panjang, maju, tumpang)
    def serat(P, b): u, v, e, a = b; return .5 + .5 * np.sin((v * 26 + np.abs(u) * 9) * 2.6 + a * 20)
    def cat(P, N, px, info):
        b = isi(P); u, v, e, a = b; w = warna_fn(P, N, px, info, b); r = {}
        if isinstance(w, dict): r = w; w = r['warna']
        h = np.clip(halus(P), 0, 1) if halus is not None else 0.; g = helai_bulu(P, 2, lebar * .10, 7, 3); k = kontras * (1 - h) * r.get('bulu', 1.); sh = (1 - k * .75 * (1 - np.clip(v * 1.9, 0, 1)) ** 1.4) * (1 - k * .55 * np.exp(-(e / .10) ** 2)) * (1 + k * .5 * (a - .5)) * (1 + .06 * k * (serat(P, b) - .5)) * (1 + k * batang * np.exp(-(u / .07) ** 2)); sh = sh * (1 + .30 * h * (g - .5)); return dict(warna=np.clip(w * sh[:, None], 0, 1), kasar=np.clip(r.get('kasar', np.full(len(P), kasar)), .05, 1), logam=r.get('logam', np.zeros(len(P))))
    def tg(P):
        b = isi(P); u, v, e, a = b; h = np.clip(halus(P), 0, 1) if halus is not None else 0.; return relief * ((1 - h) * (.95 * v * ss(e / .10) + .035 * serat(P, b)) + h * .35 * helai_bulu(P, 2, lebar * .10, 7, 3))
    return cat, tg

# ---------------------------------------------------------------- lembar bulu (sayap, ekor)
def bahan_bulu(fns, nama='bulu', H=256, W=96, kasar=.62, seed=2, ringkas=86):
    """Satu bahan berisi K jenis bulu berjajar; fn(u -1..1, v 0..1) -> warna linear (n, 3)."""
    K = len(fns); v, u = np.mgrid[0:H, 0:W]; v = (v + .5) / H; u = ((u + .5) / W * 2 - 1) / .94; C, Nn = [], []
    for k, fn in enumerate(fns):
        p = np.abs(u) * 5.5 + v * 46; st = bukit(np.stack([p.ravel() * 1.4, u.ravel() * .6 + 9 * k, v.ravel() * 1.5], 1), 2, seed + k).reshape(H, W); c = fn(u.ravel(), v.ravel()).reshape(H, W, 3); bt = np.exp(-(u / .055) ** 2); pg = .72 + .28 * np.clip(v * 4, 0, 1); C.append(np.clip(c * ((.78 + .40 * st) * pg)[..., None] * (1 + .35 * bt)[..., None] + .02 * bt[..., None], 0, 1)); gx = np.gradient(nd.gaussian_filter(st, .6), axis=1) * 2.6 - 1.2 * u * bt * 8 / 3; gy = np.gradient(nd.gaussian_filter(st, .6), axis=0) * 2.6; N = np.stack([-gx, gy, np.ones_like(gx)], -1); Nn.append(N / np.linalg.norm(N, axis=-1, keepdims=True))
    b = Bahan(nama, '#ffffff', kasar, 0., t_warna=jpeg(ke_srgb(np.concatenate(C, 1)), ringkas, 0), t_normal=jpeg(np.concatenate(Nn, 1) * .5 + .5, 84, 0), dua_sisi=True); b.K = K; return b
def lembar_bulu(akar, arah, normal, L, w, bahan, jenis=0, n=7, camber=.10, lentur=.10, profil=None, warna=None, sapuan=0., lipat=.10):
    """Satu bulu: akar, arah batang, normal permukaan atas. camber = lengkung ujung ke bawah; sapuan = lengkung batang menyamping; profil = [(v, lebar relatif)]."""
    d = satuan(arah); nm = np.asarray(normal, float); nm = satuan(nm - (nm @ d) * d); s = np.cross(d, nm); v = np.linspace(0, 1, n + 1); pf = np.interp(v, *(profil or ([0, .06, .25, .7, .88, .97, 1], [.12, .30, .80, 1., .86, .45, .12]))) * w / 2; c = np.asarray(akar, float) + d * (v * L)[:, None] - nm * (camber * L * v ** 2.2)[:, None] + s * (sapuan * L * v ** 2)[:, None]; V, U = [], []
    for a in (-1, 0, 1): V.append(c + s * (pf * a)[:, None] - nm * (np.abs(a) * pf * lipat * 2)[:, None]); U.append(np.column_stack([(jenis + .5 + .47 * a) / bahan.K * np.ones(n + 1), v]))
    r = np.arange(n); F = np.vstack([np.vstack([np.stack([k * (n + 1) + r, k * (n + 1) + r + 1, (k + 1) * (n + 1) + r + 1], 1), np.stack([k * (n + 1) + r, (k + 1) * (n + 1) + r + 1, (k + 1) * (n + 1) + r], 1)]) for k in (0, 1)]); V, U = np.vstack(V), np.vstack(U); N = normal_jala(V, F)
    if (N @ nm).mean() < 0: F = F[:, ::-1].copy(); N = -N
    return Jala(V, F, N, bahan, U, C=None if warna is None else np.tile(warna, (len(V), 1)))
def cermin_bulu(j): q = cermin(j); q.bahan = j.bahan; q.UV = j.UV; q.C = j.C; return q
def bingkai_xy(d, n): d = satuan(d); n = np.asarray(n, float); n = satuan(n - (n @ d) * d); return np.stack([d, n, np.cross(d, n)], 1)

class Unggas(Hewan):
    def __init__(s, nama): super().__init__(nama); s.kk = {}; s.lipat_ = {}; s.bulu_ = []; s.ek_ = []
    kaki4 = Berkaki4.kaki4; tag_kaki = Berkaki4.tag_kaki; pose_kaki = Berkaki4.pose_kaki; langkah = Berkaki4.langkah; berdiri = Berkaki4.berdiri
    def rangka_std(s, badan, dada, leher, kepala, rahang, ekor, kaki, nama_kaki=('paha_%s', 'betis_%s', 'tarsus_%s', 'kaki_%s')):
        q = lambda a: np.array((0, *a) if len(a) == 2 else a, float); s.tulang('badan', None, q(badan)); s.tulang('dada', 'badan', q(dada)); s.nl = s.deret('leher', 'dada', [q(a) for a in leher]); s.tulang('kepala', s.nl[-1], q(kepala)); s.tulang('rahang', 'kepala', q(rahang)); s.tulang('ekor', 'badan', q(ekor)); s.kaki4(None, kaki, nama_belakang=nama_kaki, induk_belakang='badan') if kaki is not None else None; s.tb = s.ruas_bobot(['badan', 'dada'], q(leher[0]), .5); s.tl_ = s.ruas_bobot(s.nl, q(kepala), .5); return s
    # ------------------------------------------------ sayap
    def sayap(s, S, L, primer, sekunder, bahan, sudut=(25, 20, 12), np_=10, ns=10, w_p=.2, w_s=.26, tertial=3, penutup=(.46, .27), jenis=(0, 1, 2), lipat=None, tebal=None, cat_lengan=None, induk='dada', sk_tutup=1.0, res=None, bawah=True, sapuan_p=.06, bahu=None):
        """S = bahu kiri; L = (lengan atas, lengan bawah, tangan) m. primer/sekunder = (panjang dalam, panjang luar[, puncak]) m. jenis = kolom bahan untuk (primer, sekunder, penutup).
        lipat = dict(n=normal luar, turun=sudut turun rad, elipat=(arah lengan atas), kipas=(tertial, sekunder luar, primer dalam, primer luar) rad)."""
        a1, a2, a3 = np.radians(sudut); S = np.asarray(S, float); E = S + L[0] * np.array([np.cos(a1), 0, -np.sin(a1)]); W = E + L[1] * np.array([np.cos(a2), 0, np.sin(a2)]); H = W + L[2] * np.array([np.cos(a3), 0, -np.sin(a3)]); s.sy = dict(S=S, E=E, W=W, H=H); up = np.array([0, 1., 0]); lp = dict(n=(1, .35, 0), turun=.22, atas=(.04, -.30, -.95), bawah=(.05, .10, 1.), tangan=(-.02, -.20, -1.), kipas=(.16, .02, -.02, -.10)); lp.update(lipat or {}); s.lp = lp
        s.pasang('lengan_atas_%s', induk, S); s.pasang('lengan_bawah_%s', 'lengan_atas_%s', E); s.pasang('tangan_%s', 'lengan_bawah_%s', W); nf = satuan(lp['n']); D = {}; bl = []                                # bl: (nama, induk, akar, arah buka, panjang, lebar, jenis, urut)
        for i in range(tertial): t = (i + .6) / tertial; bl.append(('tertial%d' % (i + 1), 'lengan_atas_%s', lerp(S, E, .35 + .60 * t), 98 - 2 * i, sekunder[0] * (.72 + .20 * t), w_s, jenis[1], i))
        for i in range(ns): t = (i + .4) / ns; bl.append(('sekunder%d' % (i + 1), 'lengan_bawah_%s', lerp(E, W, t), 92 - 16 * t, sekunder[0] + (sekunder[1] - sekunder[0]) * t, w_s, jenis[1], tertial + i))
        for i in range(np_):
            t = i / (np_ - 1.); pk = primer[2] if len(primer) > 2 else .75; l = primer[0] + (primer[1] - primer[0]) * (1 - abs(t - pk) / max(pk, 1 - pk)) if len(primer) > 2 else lerp(primer[0], primer[1], t); bl.append(('primer%d' % (i + 1), 'tangan_%s', lerp(W, H, (i + .35) / np_), 72 - (72 - 9) * t ** .92, float(l), w_p, jenis[0], tertial + ns + i))
        nb = len(bl); s.bl = bl; tb = tebal or L[1] * .06
        for nm, ind, akar, sd, l, w, jn, k in bl:
            th = np.radians(sd); d = np.array([np.cos(th), 0, -np.sin(th)]); s.pasang(nm + '_%s', ind, akar); D[nm] = d; y0 = np.array([0, (.0009 * (nb - k) - .012 * tb) * (L[1] / .12), 0]); J = [lembar_bulu(akar + y0, d, up, l, l * w, bahan, jn, 7, sapuan=sapuan_p if nm.startswith('primer') else 0.)]
            for c, (pc, dy) in enumerate(zip(penutup, (.30, .62))): J.append(lembar_bulu(akar + y0 + up * tb * dy - d * tb * (.2 + .3 * c), d, up, l * pc * sk_tutup, l * w * (.92 - .06 * c), bahan, jenis[2], 4, camber=.05))
            if bawah: J.append(lembar_bulu(akar + y0 - up * tb * .35, d, up, l * .40, l * w * .9, bahan, jenis[2], 4, camber=-.02))
            for q, sg in SISI.items():
                for j in J: s.bulu_.append(((j if sg > 0 else cermin_bulu(j)), nm + '_' + q))
        # pose terlipat: rotasi tiap tulang relatif terhadap induk 'dada'
        b = satuan(np.array([0, -np.sin(lp['turun']), -np.cos(lp['turun'])])); b = satuan(b - (b @ nf) * nf); u_ = np.cross(nf, b); u_ = u_ if u_[1] > 0 else -u_; ar = lambda f: b * np.cos(f) + u_ * np.sin(f); G = {}; fr = lambda d0, d1: bingkai_xy(d1, nf) @ bingkai_xy(d0, up).T; pr = lambda d: satuan(np.asarray(d, float) - (np.asarray(d, float) @ nf) * nf)
        G['lengan_atas'] = fr(E - S, pr(lp['atas'])); G['lengan_bawah'] = fr(W - E, pr(lp['bawah'])); G['tangan'] = fr(H - W, pr(lp['tangan'])); kp = lp['kipas']
        for nm, ind, akar, sd, l, w, jn, k in bl:
            if nm.startswith('tertial'): f = kp[0]
            elif nm.startswith('sekunder'): f = lerp(kp[0], kp[1], (k - tertial) / (ns - 1.))
            else: f = lerp(kp[2], kp[3], (k - tertial - ns) / (np_ - 1.))
            G[nm] = fr(D[nm], ar(float(f)))
        s.lipat_ = {'lengan_atas': G['lengan_atas'], 'lengan_bawah': G['lengan_atas'].T @ G['lengan_bawah'], 'tangan': G['lengan_bawah'].T @ G['tangan']}
        for nm, ind, *_ in bl: s.lipat_[nm] = G[ind[:-3]].T @ G[nm]
        # bulu skapular: menutup pangkal lengan saat sayap terlipat (menempel di badan)
        nn = satuan(nf + np.array([0, .35, 0])); La = np.linalg.norm(s.lp and (E - S))
        for r in range(3):
            for c in range(3):
                p = S + b * La * (-.16 + .26 * r) + u_ * La * (.02 + .17 * c) + nf * La * (.075 - .050 * c + .010 * (2 - r)); dd = satuan(b + u_ * (.10 - .06 * c)); j = lembar_bulu(p, dd, nn, La * (.62 + .05 * r), La * .25, bahan, jenis[2], 4, camber=.10)
                for q, sg in SISI.items(): s.bulu_.append(((j if sg > 0 else cermin_bulu(j)), induk))
        # bulu dada samping: menutup lipatan bahu dan pergelangan
        if s.kulit_:
            Mk = s.kulit_[0].medan; jb = jenis[2] if bahu is None else bahu
            for r in range(3):
                for c in range(4):
                    p = di_kulit(Mk, S + b * La * (-.58 + .24 * r) + u_ * La * (-.46 + .27 * c + .06 * (r % 2)), La * .02)[0]; Nk = Mk.normal(p[None], detail=False)[0]; bt = satuan(b - Nk * (b @ Nk)); j = lembar_bulu(p, satuan(bt + Nk * .20), Nk, La * .62, La * .32, bahan, jb, 4, camber=.12)
                    for q, sg in SISI.items(): s.bulu_.append(((j if sg > 0 else cermin_bulu(j)), induk))
        # lengan berdaging + selaput depan
        if cat_lengan is not None:
            A = Medan(); r = tb; bbt = s.ruas_bobot(['lengan_atas_kiri', 'lengan_bawah_kiri', 'tangan_kiri'], H + (H - W) * .1, .3); A.tambah(lorong([(tuple(S - (E - S) * .12), r * 1.35, r * 1.5, r * 1.5), (tuple(lerp(S, E, .5)), r * 1.05, r * 1.35, r * 1.2), (tuple(E), r * .9, r * 1.1, r * 1.0), (tuple(lerp(E, W, .5)), r * .85, r * 1.05, r * .95), (tuple(W), r * .72, r * .9, r * .8), (tuple(H), r * .40, r * .45, r * .4)], (r * .6, r * .6), datar=True, acuan=(0, 1., 0)), r * .5)
            j = dari_medan(A, res or r * .36, 900)
            for q, sg in SISI.items(): s.b.tambah(j if sg > 0 else cermin(j), cat_lengan[0], tulang=s.ruas_bobot(['lengan_atas_' + q, 'lengan_bawah_' + q, 'tangan_' + q], (H + (H - W) * .1) * (sg, 1, 1), .3), kepadatan=.8, tinggi=cat_lengan[1])
            # selaput depan (patagium): segitiga bahu-siku-pergelangan, menutup celah saat sayap terlipat
            na, nb2 = 8, 11; a_, b_ = np.meshgrid(np.linspace(.0, 1, na), np.linspace(-.04, 1.04, nb2), indexing='ij'); cek_ = 1 - .13 * np.sin(np.pi * np.clip(b_, 0, 1)) * a_ ** 2; Pt = E + (a_ * cek_)[..., None] * ((1 - b_)[..., None] * (S - E) + b_[..., None] * (W - E)); dome = r * (.95 * (1 - a_) + .55 * a_ + .55 * np.sin(np.pi * np.clip(b_, 0, 1)) * np.sin(np.pi * np.clip(a_, 0, 1))); At = (Pt + np.stack([0 * dome, dome, 0 * dome], -1)).reshape(-1, 3); Bw = (Pt - np.stack([0 * dome, dome * .7, 0 * dome], -1)).reshape(-1, 3); q_ = np.arange((na - 1) * nb2).reshape(na - 1, nb2)[:, :-1].ravel(); Fg = np.vstack([np.stack([q_, q_ + 1, q_ + nb2 + 1], 1), np.stack([q_, q_ + nb2 + 1, q_ + nb2], 1)]); n0 = na * nb2; tp = np.arange(nb2 - 1) + (na - 1) * nb2; Fs = np.vstack([Fg, Fg[:, ::-1] + n0, np.stack([tp, tp + 1, tp + 1 + n0], 1), np.stack([tp, tp + 1 + n0, tp + n0], 1)]); Vs = np.vstack([At, Bw]); Ns = normal_jala(Vs, Fs)
            if Ns[n0 // 2, 1] < 0: Fs = Fs[:, ::-1].copy(); Ns = -Ns
            pt_ = Jala(Vs, Fs, Ns, None); e1, e2 = (S - E)[[0, 2]], (W - E)[[0, 2]]; Mi = np.linalg.inv(np.stack([e1, e2], 1))
            for q, sg in SISI.items():
                def bp(V, sg=sg, q=q): al = ((V * (sg, 1, 1) - E)[:, [0, 2]]) @ Mi.T; be = np.clip(al[:, 1] / np.maximum(al.sum(1), 1e-6), 0, 1); w = ss(be); Wb = np.zeros((len(V), len(s.r.nama))); Wb[:, s.r.idx['lengan_atas_' + q]] = 1 - w; Wb[:, s.r.idx['lengan_bawah_' + q]] = w; return Wb
                s.b.tambah(pt_ if sg > 0 else cermin(pt_), cat_lengan[0], tulang=bp, kepadatan=.8, tinggi=cat_lengan[1])
        return s
    def sayap_pose(s, f, kepak=(0, 0, 0), sapu=0., putar_=0., q=None, rentang=1., siku=0.):
        """f = 0 terlipat .. 1 terbentang. kepak = (bahu, siku, pergelangan) rad ke atas; sapu = bahu ke belakang (+) / depan (-); putar_ = puntir bidang sayap; siku = tekukan tambahan saat naik."""
        R = {}
        for k, sg in SISI.items():
            if q and k != q: continue
            mr = lambda A: A if sg > 0 else np.diag([-1, 1, 1.]) @ A @ np.diag([-1, 1, 1.]); f_ = float(np.clip(f, 0, 1))
            for nm, A in s.lipat_.items():
                B = slerp(A, np.eye(3), f_) if f_ < 1 else np.eye(3)
                if nm == 'lengan_atas': B = rotz(kepak[0]) @ roty(sapu) @ rotx(putar_) @ B
                elif nm == 'lengan_bawah': B = B @ rotz(kepak[1]) @ roty(-siku)
                elif nm == 'tangan': B = B @ rotz(kepak[2]) @ roty(siku * 1.1)
                elif nm.startswith('primer') and (rentang != 1. or siku): i = int(nm[6:]); B = B @ roty((1 - rentang) * -.06 * i + siku * .05 * i)
                elif nm.startswith(('sekunder', 'tertial')) and siku: B = B @ roty(-siku * .35)
                R[nm + '_' + k] = mr(B)
        return R
    # ------------------------------------------------ ekor kipas
    def ekor(s, akar, L, w, bahan, n=6, sebar=.34, jenis=1, camber=.03, turun=.0, luar=.92, tutup=True, jenis_tutup=2, profil=None, lebar_akar=.35, datar=0., n_ruas=6):
        """n bulu tiap sisi (indeks 0 tengah). sebar = sudut bulu terluar saat dibuka penuh; pose ikat = setengah terbuka."""
        akar = np.asarray(akar, float); akar = np.array([0, *akar]) if len(akar) == 2 else akar; s.ek = dict(n=n, sebar=sebar)
        for i in range(n):
            t = i / max(n - 1., 1); a = sebar * .5 * (t if n > 1 else 0) + .02; p = akar + np.array([w * lebar_akar * (t + .08), -.0010 * (L / .12) * i, 0]); nm = 'bulu_ekor%d' % (i + 1); s.pasang(nm + '_%s', 'ekor', p); d = np.array([np.sin(a), -np.sin(turun), -np.cos(a)]); l = L * lerp(1, luar, t); J = [lembar_bulu(p, d, (datar * t, 1, 0), l, w, bahan, jenis, n_ruas, camber=camber, profil=profil)]
            if tutup: J.append(lembar_bulu(p + (0, .0022 * (L / .12), .10 * L), d, (0, 1, 0), l * .48, w * .95, bahan, jenis_tutup, 4, camber=camber)); J.append(lembar_bulu(p + (0, -.0030 * (L / .12), .08 * L), d, (0, 1, 0), l * .42, w * .95, bahan, jenis_tutup, 4, camber=-camber))
            for q, sg in SISI.items():
                for j in J: s.bulu_.append(((j if sg > 0 else cermin_bulu(j)), nm + '_' + q))
        return s
    def ekor_pose(s, buka=0., naik=0., goyang=0., puntir=0.):
        """buka 0 = rapat, .5 = pose ikat, 1 = kipas penuh."""
        R = {'ekor': euler((-naik, goyang, puntir))}; n, sb = s.ek['n'], s.ek['sebar']
        for q, sg in SISI.items():
            for i in range(n): R['bulu_ekor%d_%s' % (i + 1, q)] = roty(-sg * sb * (buka - .5) * i / max(n - 1., 1))
        return R
    # ------------------------------------------------ paruh
    def paruh(s, atas, bawah, cat_a, cat_b=None, bulat=(.002, .001), kail=None, lubang=None, res=None, segitiga=(700, 500), kait_k=None):
        """atas/bawah = penampang lorong [(y, z), rx, r_atas, r_bawah, pangkat]. kail = titik-titik ujung melengkung [(y, z), r]."""
        A = Medan().tambah(lorong(atas, bulat)); w = max(b[1] for b in atas)
        if kail: A.tambah(urat([(0, *p) for p, _ in kail], [r for _, r in kail]), kait_k or w * .35)
        if lubang: dua(lambda sg: A.kurang(elips(cr_x(lubang[0], sg), lubang[1]), w * .06))
        s.keras(dari_medan(A, res or w * .13, segitiga[0]), cat_a, 'kepala', kepadatan=1.2)
        if bawah: B = Medan().tambah(lorong(bawah, bulat)); s.keras(dari_medan(B, res or w * .13, segitiga[1]), cat_b or cat_a, 'rahang', kepadatan=1.)
        return s
    def tarsus(s, r, cat, tinggi=None, atas=.35, segitiga=460, taji=None):
        """Kaki bersisik dari atas pergelangan sampai pangkal jari. r = jari-jari tarsus."""
        K = s.pb; a = K[2] + satuan(K[1] - K[2]) * np.linalg.norm(K[1] - K[2]) * atas; j = dari_medan(Medan().tambah(urat([a, K[2], lerp(K[2], K[3], .5), K[3] + (0, r * .1, 0)], [r * 1.10, r * 1.25, r, r * 1.22]), r * .6), r * .30, segitiga)
        for q, sg in SISI.items(): s.b.tambah(j if sg > 0 else cermin(j), cat, tulang=s.ruas_bobot(['betis_' + q, 'tarsus_' + q, 'kaki_' + q], K[4] * (sg, 1, 1), .25), tinggi=tinggi)
        return s
    def celana(s, M, B, k=.012, lebar=.3):
        """Paha dan betis berbulu dari penampang [((x, y, z), rx, rdepan, rbelakang)]."""
        for q, sg in SISI.items(): M.tambah(lorong([((sg * b[0][0], *b[0][1:]), *b[1:]) for b in B], (B[0][1] * .5, B[-1][1])), k, s.tag_kaki('b', q, lebar))
    # ------------------------------------------------ kaki dan jari bersisik
    def jari_kaki(s, r, pj, cat, cakar='#2a2420', pc=.5, sudut=(-.55, 0, .55), belakang=.55, induk='kaki_%s', naik=.0, tinggi=None, selaput=None, tebal_cakar=.62, lengkung_cakar=.75):
        """Tiga jari depan (sudut) + satu jari belakang; pj = panjang jari tengah. Tiap jari dua ruas bertulang + cakar. selaput = cat selaput renang."""
        T, U = s.pb[3], s.pb[4]; c = np.array([T[0], r * 1.05, T[2]]); ujung = []; s.njari = []
        for i, a in enumerate(tuple(sudut) + (np.pi,)):
            l = pj * (1. if abs(a) < .1 else belakang if i == len(sudut) else .84); d = np.array([np.sin(a), 0, np.cos(a)]); nm = 'jari%d' % (i + 1); k = r * (1. if i < len(sudut) else .9); p = [c + d * r * .5, c + d * l * .52 + (0, r * .15, 0), c + d * l * .92 - (0, r * .25, 0)]; jari_ruas(s, nm, induk, p, k, cat, res=k * .36, segitiga=260, pangkal=.30, sk_uj=.74, tinggi=tinggi); s.njari.append(nm); e = p[-1]; ujung.append(p); s.keras(duri([e - d * k * .3 + (0, k * .15, 0), e + d * l * pc * .30 + (0, k * .30, 0), e + d * l * pc * .55 - (0, k * lengkung_cakar, 0)], k * tebal_cakar, k * .06, 9, 4, elips=(.8, 1.1)), cat_tanduk(cakar, None, sk=k, kasar=.35), nm + 'b_%s', dua=True, kepadatan=.6)
        if selaput is not None:                                                # selaput antarjari
            for i in range(len(sudut) - 1):
                A, B = ujung[i], ujung[i + 1]; P0 = [c, A[1], lerp(A[1], A[2], .96)]; P1 = [c, B[1], lerp(B[1], B[2], .96)]; g = []; m = 6
                for u in np.linspace(0, 1, 6):
                    f = u * 2; k = min(int(f), 1); a_, b_ = lerp(P0[k], P0[k + 1], f - k), lerp(P1[k], P1[k + 1], f - k)
                    for v in np.linspace(0, 1, m): q = lerp(a_, b_, v); q = q + (c - q) * (.09 * 4 * v * (1 - v) * u ** 3); q[1] = q[1] * .80; g.append(q)
                V = np.array(g); q = np.arange(5 * m).reshape(5, m)[:, :-1].ravel(); F = np.vstack([np.stack([q, q + 1, q + m + 1], 1), np.stack([q, q + m + 1, q + m], 1)]); N = normal_jala(V, F); F, N = (F[:, ::-1], -N) if N[:, 1].mean() < 0 else (F, N); tb = r * .16; j = Jala(np.vstack([V + (0, tb, 0), V - (0, tb, 0)]), np.vstack([F, F[:, ::-1] + len(V)]), np.vstack([N, -N]), None)
                for q_, sg in SISI.items(): n1, n2 = [s.njari[i] + x + '_' + q_ for x in 'ab'], [s.njari[i + 1] + x + '_' + q_ for x in 'ab']; f1, f2 = s.ruas_bobot([induk % q_] + n1, A[2] * (sg, 1, 1), .3), s.ruas_bobot([induk % q_] + n2, B[2] * (sg, 1, 1), .3); a0, b0 = A[2] * (sg, 1, 1), B[2] * (sg, 1, 1); s.b.tambah(j if sg > 0 else cermin(j), selaput, tulang=(lambda V, f1=f1, f2=f2, a0=a0, b0=b0, c0=c * (sg, 1, 1): (lambda da, db: f1(V) * (db / (da + db + 1e-9))[:, None] + f2(V) * (da / (da + db + 1e-9))[:, None])(np.linalg.norm(np.cross(V - c0, satuan(a0 - c0)), axis=1), np.linalg.norm(np.cross(V - c0, satuan(b0 - c0)), axis=1))), kepadatan=.7)
        return s
    def jari_pose(s, tutup=0., q=None):
        """tutup 0 = menapak datar, 1 = mencengkeram."""
        R = {}
        for k in (SISI if q is None else (q,)):
            for i, nm in enumerate(s.njari): v = tutup * (1 if i < len(s.njari) - 1 else -1); ax = euler((.55 * v, 0, 0)); R[nm + 'a_' + k] = ax; R[nm + 'b_' + k] = euler((.85 * v, 0, 0))
        return R
    def rakit(s, *a, **k):
        super().rakit(*a, **k)
        for j, nm in s.bulu_: s.jala.append(j.kaku(s.r.idx[nm]))
        return s
    # ------------------------------------------------ klip
    def stabil(s, R, T, dz=0., dy=0.):
        return R
    def klip_diam(s, D=3., napas=.002, toleh=.5, extra=None, nama='Diam', angguk=.05, ekor=.03, lompat_kepala=True):
        """Burung menoleh cepat lalu diam sejenak."""
        kt = np.array([0, .12, .16, .40, .44, .66, .70, .93, .97, 1.]) * D; kx = np.array([0, 0, .8, .8, -.35, -.35, -1., -1., 0, 0]); ky = np.array([0, 0, .3, .3, -.6, -.6, .4, .4, 0, 0]); fx, fy = PchipInterpolator(kt, kx), PchipInterpolator(kt, ky)
        def f(t):
            u = t / D; b = np.sin(TAU * 2 * u); T = {'badan': np.array([0, napas * .5 * b, 0])}; a, c = float(fx(t)) * toleh, float(fy(t)) * angguk; R = {n: euler((c * .4 / len(s.nl), a * .35 / len(s.nl), 0)) for n in s.nl}; R['kepala'] = euler((c, a * .65, -.12 * a)); R = gab(R, s.kedipan(t, D), {'dada': rotx(-.006 * b)}); 
            if s.lipat_: R.update(s.sayap_pose(.012 * (1 + b)))
            if s.ek_ is not None and hasattr(s, 'ek'): R.update(s.ekor_pose(.04 + .03 * b, ekor * b))
            if extra: extra(t, u, R, T)
            return s.berdiri(R, T)
        s.tambah_klip(nama, D, f); return s
    def klip_jalan(s, D=.9, S=.1, h=.02, naik=.004, goyang=.05, angguk=.35, nama='Jalan', extra=None, belakang=(.30, .75, 1.0), guling=.03, dasar=None, cengkeram=.55, maju_kepala=None):
        """Jalan burung: kepala diam lalu maju cepat (dua kali tiap putaran)."""
        nl = s.nl; mk = maju_kepala if maju_kepala is not None else S * .42
        def f(t):
            u = t / D; p = (2 * u) % 1.; z = (.5 - p / .62) if p < .62 else (-.5 + ss((p - .62) / .38)); T = {'badan': np.array([0, naik * np.cos(TAU * 2 * (u - .10)), 0])}; R = {'badan': euler((0, goyang * np.cos(TAU * u), guling * np.sin(TAU * u))), 'dada': euler((0, -goyang * .8 * np.cos(TAU * u), -guling * .8 * np.sin(TAU * u)))}; k = z * mk / max(np.linalg.norm(s.r.pos['kepala'] - s.r.pos[nl[0]]), 1e-3)
            for i, n in enumerate(nl): R[n] = rotx(k * (1. if i == 0 else .35))
            R['kepala'] = rotx(-k * (1 + .35 * (len(nl) - 1))); R = gab(R, s.kedipan(t, D, [D * .5]) if D > .8 else {}, {'ekor': rotx(-.03 * np.cos(TAU * 2 * u))})
            if s.lipat_: R.update(s.sayap_pose(.01))
            if hasattr(s, 'ek'): R = gab(R, {n: v for n, v in s.ekor_pose(.05).items() if n != 'ekor'})
            sas = s.langkah(u, 'dua', S, h, belakang=belakang)
            if hasattr(s, 'njari'):
                for kd, q in (('bk', 'kiri'), ('bn', 'kanan')): v = GAIT['dua']; ph = (u + 1 - v[0][kd]) % 1.; a = 0 if ph < v[1] else np.sin(np.pi * (ph - v[1]) / (1 - v[1])); R.update(s.jari_pose(cengkeram * a, q))
            if dasar: R = gab(dasar, R)
            if extra: extra(t, u, R, T)
            return s.berdiri(R, T, sas)
        s.tambah_klip(nama, D, f); return s
    def klip_kunci(s, nama, D, kunci_, loop=True, extra=None, lepas=()):
        """Kunci: {tulang: (rx, ry, rz), 'T:tulang': ..., 'K:bk': (dz, dy, a3, a4), 'sayap': f, 'ekor': (buka, naik, goyang), 'cengkeram': c, 'mulut': rad}."""
        khusus = ('K:', 'sayap', 'ekor', 'cengkeram', 'mulut'); ks = [(t, {n: v for n, v in p.items() if not n.startswith(khusus)}) for t, p in kunci_]; tt = [t for t, _ in kunci_]; kk = {}
        for kd in s.kk:
            X = np.array([np.pad(np.atleast_1d(np.asarray(p.get('K:' + kd, (0, 0, 0, 0)), float)), (0, 4))[:4] for _, p in kunci_])
            if np.abs(X).max() > 0: kk[kd] = PchipInterpolator(tt, X)
        g = jalur_pose(ks); sk = {n: PchipInterpolator(tt, np.array([np.pad(np.atleast_1d(np.asarray(p.get(n, d), float)), (0, 3))[:3] for _, p in kunci_])) for n, d in (('sayap', 0.), ('ekor', (.05, 0, 0)), ('cengkeram', 0.), ('mulut', 0.))}
        def f(t):
            R, T = g(t); R = gab(R, s.kedipan(t, D)); w = float(sk['sayap'](t)[0])
            if s.lipat_: R.update(s.sayap_pose(w))
            if hasattr(s, 'ek'): R.update(s.ekor_pose(*sk['ekor'](t)))
            if hasattr(s, 'njari'): R.update(s.jari_pose(float(sk['cengkeram'](t)[0])))
            R['rahang'] = rotx(float(sk['mulut'](t)[0]))
            if extra: extra(t, t / D, R, T)
            return s.berdiri(R, T, {kd: tuple(q(t)) for kd, q in kk.items()}, lepas=lepas)
        s.tambah_klip(nama, D, f, loop); return s
    def tunduk(s, ujung, y, dasar, atas=2.2, extra=None):
        """Kalikan pose 'dasar' (dict rad) sampai titik ujung paruh mencapai tinggi y. Mengembalikan dict pose kunci."""
        q = np.array([0, *ujung]) if len(ujung) == 2 else np.asarray(ujung, float); po = lambda k: {n: (tuple(np.asarray(v, float) * k) if np.ndim(v) else v * k) for n, v in dasar.items()}
        def tg(k): p = po(k); R, T = jalur_pose([(0, p), (1, p)])(0); W = s.r.fk(R, T); return (W['kepala'] @ np.append(q - s.r.pos['kepala'], 1))[1]
        A = np.linspace(0, atas, 60); H = np.array([tg(a) for a in A]); i = np.flatnonzero(H < y); a = A[i[0]] if len(i) else A[H.argmin()]; return {**po(a), **(extra or {})}
    def terbang(s, p, kuat=1., badan=-.10, kaki=(1.25, -1.1, .5), leher=None, ekor=(.55, .05), naik_=.10, sapu=0.):
        """Rotasi terbang pada fase kepakan p. kaki = (paha, betis, tarsus) terlipat ke belakang."""
        c = np.cos(TAU * p); up = ss((np.sin(TAU * p + np.pi) + .10) / 1.05); R = s.sayap_pose(1., ((.62 * c + .10) * kuat, .26 * np.cos(TAU * (p - .07)) * kuat, .34 * np.cos(TAU * (p - .14)) * kuat), sapu=sapu + .14 * np.sin(TAU * p), putar_=-.10 * np.sin(TAU * p) * kuat, siku=.60 * up * kuat, rentang=1 - .25 * up); R['badan'] = rotx(badan + .03 * np.sin(TAU * p)); R.update(s.ekor_pose(ekor[0] + .10 * c, ekor[1] + .05 * np.sin(TAU * p)))
        for q in SISI: R['paha_' + q] = rotx(kaki[0]); R['betis_' + q] = rotx(kaki[1]); R['tarsus_' + q] = rotx(kaki[2]); R.update(s.jari_pose(.7, q) if hasattr(s, 'njari') else {})
        for n, v in (leher or {}).items(): R[n] = rotx(v)
        return R, np.array([0, -naik_ * np.cos(TAU * (p - .04)) * kuat, 0])
