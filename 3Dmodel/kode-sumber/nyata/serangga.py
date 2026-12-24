"""serangga.py v3.0 - hewan beruas (serangga, laba-laba, kepiting, udang): rangka luar keras, tiap ruas kaki punya tulang sendiri dengan IK,
mata majemuk, sungut beruas, sayap selaput berurat."""
from air import *
from PIL import Image, ImageDraw
import io
def kat_kitin(warna_fn, kasar=.30, bintik=.10, sk=.02, lubang=.0, seed=3):
    """Kulit luar keras mengilap; lubang = dalam relief bintik kecil."""
    f = warna_fn if callable(warna_fn) else (lambda P, N, px, info, c=lin(warna_fn): np.tile(c, (len(P), 1)))
    def cat(P, N, px, info):
        w = f(P, N, px, info); r = w if isinstance(w, dict) else dict(warna=w); v = fbm(P / sk, 3, seed); d = fbm(P / (sk * .22), 2, seed + 4); return dict(warna=np.clip(r['warna'] * (1 + bintik * v + bintik * .5 * d)[:, None], 0, 1), kasar=np.clip(r.get('kasar', np.full(len(P), kasar)) + .10 * v + .05 * d, .05, 1), logam=np.zeros(len(P)))
    return cat, (None if not lubang else (lambda P: -lubang * ss((fbm(P / (sk * .30), 2, seed + 9) - .25) / .15)))
def cat_majemuk(warna, kedua=None, sk=.012, kasar=.14, arah=(0, 1, 0)):
    """Mata majemuk: kisi segi enam halus."""
    a, b = lin(warna), lin(kedua or warna); d = satuan(arah)
    def cat(P, N, px, info): e1, e2, c = voronoi(P / sk, 5, .22); g = np.clip((e2 - e1) / .22, 0, 1); t = ss(N @ d * .8 + .5); return dict(warna=np.clip(campur(np.tile(a, (len(P), 1)), b, t) * (.62 + .38 * g)[:, None], 0, 1), kasar=np.full(len(P), kasar) + .15 * (1 - g), logam=np.zeros(len(P)))
    return cat, (lambda P: sk * .07 * np.clip((lambda q: q[1] - q[0])(voronoi(P / sk, 5, .22)) / .30, 0, 1))
class Artropoda(Reptil):
    def __init__(s, nama): super().__init__(nama); s.kk = {}; s.nl = []; s.ne = []; s.lk = {}
    def ruas(s, M, res, segitiga, cat, tulang, dua=False, kepadatan=1., tinggi=None, h_normal=None, detail=False):
        """Satu bagian keras dari Medan pada satu tulang."""
        if isinstance(cat, tuple): cat, tinggi = cat[0], tinggi or cat[1]
        if h_normal: M.h_normal = h_normal
        j = dari_medan(M, res, segitiga, detail=detail); j.medan = M; 
        for q, sg in (SISI.items() if dua else (('kiri', 1),)):
            x = j if sg > 0 else cermin(j); 
            if sg < 0: x.medan = None
            s.b.tambah(x, cat, tulang=(tulang % q) if '%s' in tulang else tulang, kepadatan=kepadatan, tinggi=tinggi)
        return j
    def kaki(s, no, induk, P, r, cat, nama='kaki', res=None, segitiga=(240, 220, 160), cakar=None, duri_=None, cat2=None, pipih=1., ik=True):
        """Sepasang kaki tiga ruas (femur, tibia, tarsus). P = 4 titik sisi kiri; r = tiga daftar jari-jari (pangkal .. ujung) tiap ruas."""
        P = np.asarray(P, float); nm = ['%s%d_%s_%%s' % (nama, no, x) for x in ('femur', 'tibia', 'tarsus')]
        for q, sg in SISI.items():
            X = P * (sg, 1, 1); par = induk % q if '%s' in induk else induk
            for n, p in zip(nm, X): s.r.tulang(n % q, par, p); par = n % q
            if ik: s.kk[('k' if sg > 0 else 'n') + str(no)] = KakiSebar([n % q for n in nm], X)
        s.lk[no] = P
        for i in range(3):
            a, b = P[i], P[i + 1]; R_ = np.asarray(r[i], float); T = [a + (b - a) * t for t in np.linspace(0, 1, len(R_))]; M = Medan().tambah(urat(T, R_, 6) if pipih == 1 else lorong([(tuple(t_), r_ / pipih ** .5, r_ * pipih ** .5) for t_, r_ in zip(T, R_)], (R_[0] * .8, R_[-1] * .8), acuan=satuan(np.cross(b - a, (0, 1, 0))))); s.ruas(M, res or R_.max() * .42, segitiga[i], (cat2 or cat) if i == 2 else cat, nm[i], dua=True, kepadatan=.8)
        if cakar:
            e = P[3]; d = satuan(P[3] - P[2]); sd = satuan(np.cross(d, (0, 1, 0)))
            for g in (-1, 1): s.keras(duri([e - d * cakar[1], e + d * cakar[0] * .55 + sd * g * cakar[0] * .35, e + d * cakar[0] * .95 + sd * g * cakar[0] * .30 + (0, -cakar[0] * .30, 0)], cakar[1], cakar[1] * .12, 6, 3), cat_tanduk('#1b120c', None, sk=.02, kasar=.35), nm[2], dua=True, kepadatan=.6)
        if duri_:
            J = {1: [], 0: []}; rg = np.random.default_rng(no + 5)
            for i, m, L in duri_:
                a, b = P[i], P[i + 1]; d = satuan(b - a); R_ = r[i]
                for k in range(m): t = (k + .7) / (m + .4); an = rg.uniform(0, TAU); u = satuan(np.cross(d, (.3, 1, .2))); w = np.cross(d, u); n = u * np.cos(an) + w * np.sin(an); p = a + (b - a) * t + n * np.interp(t, np.linspace(0, 1, len(R_)), R_) * .8; J.setdefault(i, []).append(duri([p, p + n * L * .6 + d * L * .3, p + n * L * .8 + d * L * .8], L * .10, L * .012, 5, 2))
            for i, L_ in J.items():
                if L_: s.keras(gabung(L_), cat_tanduk('#2a1a10', None, sk=.02), nm[i], dua=True, kepadatan=.4)
        return nm
    def istirahat_semua(s, geser): 
        for kd, K in s.kk.items(): K.A0 = K.P[2] + np.asarray(geser(kd), float)
    def sungut(s, nama, induk, titik, r, cat, m=None, tulang_=4, gada=1.0, ruas_=12, segitiga=500):
        """Sungut beruas: jala lentur dengan 'tulang_' tulang. gada = pembesaran ujung."""
        T = np.asarray(titik, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]); f = CubicSpline(d, T, bc_type='natural') if len(T) > 2 else PchipInterpolator(d, T); nm = []; par = induk
        for i in range(tulang_): n = '%s%d_%%s' % (nama, i + 1); s.pasang(n, par, f(d[-1] * i / tulang_)); par = n; nm.append(n)
        t = np.linspace(0, 1, ruas_ * 4 + 1); P = f(t * d[-1]); jr = np.interp(t, [0, .7, 1], [r[0], r[1], r[1] * gada]) * (1 - .22 * np.abs(np.cos(np.pi * t * ruas_)) ** 6); j = sapu(P, lingkaran(1., 7), skala=np.maximum(jr, 1e-4), tajam=80)
        for q, sg in SISI.items(): s.b.tambah(j if sg > 0 else cermin(j), cat[0] if isinstance(cat, tuple) else cat, tulang=s.ruas_bobot([n % q for n in nm], T[-1] * (sg, 1, 1), .4), kepadatan=.5)
        s.sgt = nm; return nm
    # ---- gerak
    def berdiri(s, R, T=None, geser=None, tambahan=None, lepas=()): R = dict(R); T = T or {}; s.pose_sebar(R, T, geser or {}, lepas); R = gab(R, tambahan) if tambahan else R; return s.fk(R, T)
    def langkah6(s, u, S, tinggi_, fase=None, duty=.56, arah=(0, 0, 1), lipat=.35):
        """Sasaran semua kaki pada fase u. fase: {kode: fase}; bawaan = langkah tiga-tiga (serangga)."""
        out = {}; ar = np.asarray(arah, float)
        for kd in s.kk:
            f = (fase or {}).get(kd, (.5 if (kd[0] == 'k') ^ (int(kd[1:]) % 2 == 0) else 0.)); z, y, v, st = jejak(u + 1 - f, duty, S, tinggi_); b = np.sin(np.pi * v) if 0 < v < 1 else 0.; g = ar * z; out[kd] = (g[0], y, g[2], lipat * b * (1 if ar[2] else 0), 0.)
        return out
def tutup_lengkung(P): return P
def sayap_jala(depan, belakang, bahan, C=None, n=18, m=8, camber=.0, tebal=0., lipit=0., alfa=None):
    """Bidang sayap dari garis tepi depan dan tepi belakang (titik x, y, z). UV: u sepanjang sayap, v dari tepi depan (0) ke belakang (1)."""
    ln = lambda T, t: (lambda d: PchipInterpolator(d / d[-1], T)(t))(np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))])); A, B = np.asarray(depan, float), np.asarray(belakang, float); u = np.linspace(0, 1, n); a, b = ln(A, u), ln(B, u); v = np.linspace(0, 1, m); V = (a[:, None] * (1 - v[None, :, None]) + b[:, None] * v[None, :, None]); e1 = a[-1] - a[0]; e2 = (b - a)[n // 2]; nm = satuan(np.cross(e1, e2)); nm = nm if nm[1] >= 0 else -nm; V = V + nm * (camber * np.sin(np.pi * v)[None, :, None] * np.linalg.norm(b - a, axis=1)[:, None, None] + lipit * np.sin(v * 22)[None, :, None] * np.sin(np.pi * u)[:, None, None]); U = np.stack(np.meshgrid(u, v, indexing='ij'), -1).reshape(-1, 2); V = V.reshape(-1, 3); r = np.arange((n - 1) * m).reshape(n - 1, m)[:, :-1].ravel(); F = np.vstack([np.stack([r, r + 1, r + m + 1], 1), np.stack([r, r + m + 1, r + m], 1)]); N = normal_jala(V, F)
    if (N @ nm).mean() < 0: F = F[:, ::-1].copy(); N = -N
    return Jala(V, F, N, bahan, U * .998 + .001, C=None if C is None else np.tile(np.asarray(C, float), (len(V), 1)))
def png_rgba(C, A):
    """C (H, W, 3) sRGB 0..1, A (H, W) 0..1 -> byte PNG."""
    im = Image.fromarray((np.clip(np.dstack([C, A]), 0, 1) * 255).astype(np.uint8), 'RGBA'); f = io.BytesIO(); im.save(f, 'PNG', optimize=True); return f.getvalue()
def tekstur_urat(garis, W=768, H=256, sel=None, warna_urat='#3a2c1c', warna_selaput='#dfe9ee', alfa=(.20, .95), noda=(), lebar=3., super_=2):
    """Tekstur sayap tembus: garis = [(titik (u, v) ..., tebal)] urat; sel = (jumlah, tebal) kisi sel; noda = [(u, v, ru, rv, warna, alfa)]."""
    S = super_; im = Image.new('L', (W * S, H * S), 0); d = ImageDraw.Draw(im)
    for P, t in garis: Q = np.asarray(P, float); q = np.linspace(0, len(Q) - 1, 40); X = PchipInterpolator(np.arange(len(Q)), Q)(q) if len(Q) > 2 else Q; d.line([(float(x * W * S), float(y * H * S)) for x, y in X], fill=255, width=max(1, int(t * lebar * S)), joint='curve')
    A = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(float) / 255
    if sel: y, x = np.mgrid[0:H, 0:W]; a, b, c = voronoi(np.stack([x.ravel() / W * sel[0] * 2.6, y.ravel() / H * sel[0], 0 * x.ravel()], 1), 3, .75); A = np.maximum(A, np.clip(1 - (b - a) / sel[1], 0, 1).reshape(H, W) * .75)
    y, x = np.mgrid[0:H, 0:W]; u, v = (x + .5) / W, (y + .5) / H; C = np.array(ke_srgb(lin(warna_selaput)))[None, None] * (1 - A[..., None]) + np.array(ke_srgb(lin(warna_urat)))[None, None] * A[..., None]; al = alfa[0] + (alfa[1] - alfa[0]) * A
    for cu, cv, ru, rv, w, a_ in noda: m = np.clip((1 - np.hypot((u - cu) / ru, (v - cv) / rv)) * 8, 0, 1); C = C * (1 - m[..., None]) + np.array(ke_srgb(lin(w)))[None, None] * m[..., None]; al = al * (1 - m) + a_ * m
    return png_rgba(C, al)
def bulu_halus(M, titik, arah, L, w, warna, seed=1, warna2=None, n=2, lengkung=.2, jatuh=(0, -1, 0), tebal=.5, acak=.4): return jumbai(titik, arah, L, w, warna, tebal=tebal, n=n, lengkung=lengkung, jatuh=jatuh, seed=seed, acak=acak, ujung=.1, warna2=warna2, bahan=bahan_serat('bulu_kitin', 3, 5, .6, .25), gelap_pangkal=.8)
def titik_acak(j, m, seed=1, pilih=None):
    """Titik acak merata pada jala j: (P, N)."""
    rg = np.random.default_rng(seed); F = j.F; V, N = j.V, j.N; A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); 
    if pilih is not None: A = A * pilih(V[F].mean(1), N[F].mean(1))
    i = rg.choice(len(F), m, p=A / A.sum()); r = rg.random((m, 2)); s = np.sqrt(r[:, :1]); b = np.hstack([1 - s, s * (1 - r[:, 1:]), s * r[:, 1:]]); return (V[F[i]] * b[..., None]).sum(1), satuan_baris((N[F[i]] * b[..., None]).sum(1))
def kepak(h, p, A_, dasar=0., nama='sayap', n=2, lentur=.35, pilin=.35, tunda=.7, maju=0.):
    """Kepakan sayap bertulang n ruas: p = fase (putaran), A_ = amplitudo, dasar = sudut tengah (+ naik)."""
    R = {}
    for q, sg in SISI.items():
        R[nama + '1_' + q] = roty(sg * maju * np.cos(TAU * p)) @ rotz(sg * (dasar + A_ * np.sin(TAU * p))) @ rotx(-pilin * A_ * np.cos(TAU * p))
        for i in range(1, n): R[nama + '%d_%s' % (i + 1, q)] = rotz(sg * lentur * A_ * np.sin(TAU * p - tunda * i))
    return R
def pasang_sayap(h, j, nama, P, bahan, tulang_induk='dada', C=None):
    """Sayap kiri j + cerminnya pada rantai tulang nama1.. di titik-titik P."""
    par = tulang_induk; nm = []
    for i, p in enumerate(P[:-1]): n = '%s%d_%%s' % (nama, i + 1); h.pasang(n, par, p); par = n; nm.append(n)
    for q, sg in SISI.items(): x = j if sg > 0 else cermin(j); y = Jala(x.V, x.F, x.N, bahan, j.UV, C=j.C); y.J, y.W = empat(h.ruas_bobot([n % q for n in nm], np.asarray(P[-1], float) * (sg, 1, 1), .6)(x.V)); h.jala.append(y)
    return nm
