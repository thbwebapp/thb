"""air.py v3.0 - hewan air: ikan bertulang sejati, hiu, lumba-lumba, paus. Badan satu lorong dengan rantai tulang dari moncong ke ekor,
sirip sebagai hidrofoil (hiu, paus) atau selaput berjari-jari (ikan), dan gerak renang berombak."""
from reptil import *
from inti import Tm
def sirip(bagian, acuan=(0, 0, 1), bulat=(.03, .012), n=60, pangkat=2.7):
    """Sirip tebal: bagian = [((x, y, z), setengah lebar bilah, setengah tebal)] dari pangkal ke ujung; acuan = arah lebar bilah."""
    return lorong([(p, w, t, t, pangkat) for p, w, t in bagian], bulat, n=n, acuan=acuan)
def kat_licin(warna_fn, kasar=.38, bintik=.05, sk=.03, relief=None):
    """Kulit licin hewan laut."""
    def cat(P, N, px, info):
        w = warna_fn(P, N, px, info); r = w if isinstance(w, dict) else dict(warna=w); v = fbm(P / sk, 3, 5); return dict(warna=np.clip(r['warna'] * (1 + bintik * v)[:, None], 0, 1), kasar=np.clip(r.get('kasar', np.full(len(P), kasar)) + .05 * v, .05, 1), logam=np.zeros(len(P)))
    return cat, relief
class HewanAir(Reptil):
    def rangka_air(s, badan, depan, kepala, rahang, ekor):
        """badan = akar (y, z); depan = titik ke arah kepala; ekor = titik ke arah ekor."""
        q = lambda a: np.array((0, *a) if len(a) == 2 else a, float); s.tulang('badan', None, q(badan)); s.nd = s.deret('dada', 'badan', [q(a) for a in depan]); s.tulang('kepala', (['badan'] + s.nd)[-1], q(kepala)); s.nl = []
        if rahang is not None: s.tulang('rahang', 'kepala', q(rahang))
        s.ne = s.deret('ekor', 'badan', [q(a) for a in ekor]); s.zb = q(badan)[2]; s.kk = {}; return s
    def tag_badan(s, akhir_ekor, lebar=.5):
        f = s.ruas_bobot(['badan'] + s.nd, s.r.pos['kepala'], lebar); b = s.ruas_bobot(['badan'] + s.ne, np.array((0, *akhir_ekor), float), lebar); z = s.zb; return lambda V: np.where(V[:, 2:] > z, f(V), b(V))
    def renang(s, u, a_kepala, a_ekor, fase=3.2, sumbu_=1, pangkat=1.5, kepala=.4, titik=None):
        """Gelombang renang: sudut dunia tiap ruas membesar ke ekor dan berjalan ke belakang. sumbu_ 1 = kiri-kanan (ikan), 0 = naik-turun (paus)."""
        zs = {n: s.r.pos[n][2] for n in ['badan'] + s.nd + ['kepala'] + s.ne}; z1, z0 = max(zs.values()), min(zs.values()); th = {}
        for n, z in zs.items(): e = (z1 - z) / (z1 - z0); th[n] = (a_kepala + (a_ekor - a_kepala) * e ** pangkat) * np.sin(TAU * u - fase * e)
        th['kepala'] *= kepala; R = {}; rot = (rotx, roty)[sumbu_]
        for n in zs: p = s.r.induk[n]; R[n] = rot(th[n] - (th[p] if p in th else 0.))
        return R
def gigi_hiu(p, arah, normal, L, w, tebal=.32):
    """Gigi segitiga pipih."""
    p, d = np.asarray(p, float), satuan(arah); return duri([p - d * L * .25, p + d * L * .45, p + d * L], w / 2, w * .03, 8, 3, elips=(1, tebal), atas=satuan(normal))
def tetes(rg, m, r, sebar_, tinggi):
    """Kumpulan tetes air acak (bola kecil lonjong)."""
    J = []
    for _ in range(m): c = np.array([rg.normal() * sebar_, rg.uniform(-.5, .5) * tinggi, rg.normal() * sebar_]); q = r * rg.uniform(.5, 1.3); J.append(bola((q, q * rg.uniform(1.0, 1.5), q), tuple(c), 8, 6))
    return gabung(J)
def bahan_sirip(nama='sirip', tembus=.92, jari=10, kasar=.36, kontras=.45):
    """Selaput sirip berjari-jari bercabang: u = melintang jari, v = pangkal ke ujung. Abu-abu, diwarnai warna titik."""
    H, W = 256, 256; y, x = np.mgrid[0:H, 0:W]; v, u = (y + .5) / H, (x + .5) / W; f = (u * jari) % 1 - .5; b1, b2 = ss((v - .30) / .35), ss((v - .62) / .30); w = .085 - .035 * v; r = np.zeros((H, W))
    for a in (-1, 1):
        for b in (-1, 1): r = np.maximum(r, np.exp(-((f - a * .20 * b1 - b * .10 * b2) / w) ** 2))
    r = r * (1 - .22 * (((v * 34) % 1) < .22) * (v > .12)); g = fbm(np.stack([u.ravel() * 30, v.ravel() * 6, 0 * u.ravel()], 1), 3, 2).reshape(H, W); c = np.clip(1 - kontras + kontras * r + .05 * g, 0, 1); hh = nd.gaussian_filter(r, 1.0, mode='wrap'); gx = np.gradient(hh, axis=1) * 7; gy = np.gradient(hh, axis=0) * 3; N = np.stack([-gx, gy, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); b = Bahan(nama, '#ffffff', kasar, 0., t_warna=jpeg(ke_srgb(np.repeat(c[..., None], 3, -1)), 86, 0), t_normal=jpeg(N * .5 + .5, 86, 0), dua_sisi=True, tembus=tembus); b.jari = jari; return b
def sirip_tipis(h, pangkal, ujung, bahan, warna, warna2, tulang, n=7, jari=8, ombak=.0, alfa=(1., .80), tepi=0., m=None, fase=0.):
    """Sirip selaput: garis pangkal dan garis ujung (titik-titik dari jari pertama ke terakhir). tulang = [(v, nama)] sepanjang jari. ombak = kerut tepi (m), tepi = lekuk antarjari."""
    A, B = np.asarray(pangkal, float), np.asarray(ujung, float); m = m or jari * 2 + 1; ln = lambda T, t: (lambda d: PchipInterpolator(d / d[-1], T)(t))(np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))])) if len(T) > 1 else np.repeat(T, len(t), 0); u = np.linspace(0, 1, m); a, b = ln(A, u), ln(B, u); nm = np.cross(b[m // 2] - a[m // 2], b[-1] - b[0]); nm = satuan(nm if np.linalg.norm(nm) > 1e-9 else (1., 0, 0)); V, U, C, vv = [], [], [], []; w1, w2 = lin(warna) if isinstance(warna, str) else np.asarray(warna, float), lin(warna2) if isinstance(warna2, str) else np.asarray(warna2, float)
    for i in range(m):
        e = 1 - tepi * (.5 - .5 * np.cos(TAU * u[i] * jari)); k = np.linspace(0, e, n)
        for q in k: V.append(a[i] + (b[i] - a[i]) * q + nm * ombak * q ** 1.5 * np.sin(TAU * u[i] * jari * .5 + fase)); U.append((u[i] * jari / bahan.jari + .5 / bahan.jari, q * .98 + .01)); C.append(np.append(w1 * (1 - q) + w2 * q, alfa[0] * (1 - q) + alfa[1] * q)); vv.append(q)
    V = np.array(V); r = np.arange((m - 1) * n).reshape(m - 1, n)[:, :-1].ravel(); F = np.vstack([np.stack([r, r + 1, r + n + 1], 1), np.stack([r, r + n + 1, r + n], 1)]); j = Jala(V, F, normal_jala(V, F), bahan, np.array(U), C=np.array(C)); W = np.zeros((len(V), len(h.r.nama))); vv = np.array(vv); tv = [t for t, _ in tulang]
    for i, (t, nme) in enumerate(tulang): W[:, h.r.idx[nme]] += np.interp(vv, tv, np.eye(len(tv))[i])
    j.J, j.W = empat(W); h.jala.append(j); return j
def genting(u, v):
    """Susunan sisik genting. u bertambah ke arah ekor (1 = satu baris), v = melintang. Hasil (jarak ke tepi sisik 0..1, letak dalam sisik 0 pangkal..1 tepi bebas, nomor acak)."""
    k0 = np.floor(u); best = np.full(len(u), -1.); pos = np.zeros(len(u)); no = np.zeros(len(u)); isi = np.zeros(len(u), bool)
    for d in (2, 1, 0, -1):                                                     # baris paling depan (kepala) menutupi baris di belakangnya
        k = k0 - d; g = .5 * (k % 2)
        for e in (0, 1): c = np.floor(v - g) + g + e; q = np.hypot((u - k) / 1.55, (v - c) / .62); m = (~isi) & (q < 1) & (u - k > 0); best[m] = 1 - q[m]; pos[m] = q[m]; no[m] = (k[m] * 12.9898 + c[m] * 78.233) % 1.; isi |= m
    return np.where(isi, best, 0.), np.where(isi, pos, 1.), no
def dasar_y(h, W):
    """Titik terendah model pada pose W (sesudah rakit)."""
    M = np.stack([W[n] @ np.linalg.inv(Tm(*h.r.pos[n])) for n in h.r.nama]); return min(float((np.einsum('nk,nkij,nj->ni', j.W / np.maximum(j.W.sum(1, keepdims=True), 1e-9), M[j.J.astype(int)], np.hstack([j.V, np.ones((len(j.V), 1))]))[:, 1]).min()) for j in h.jala if j.J is not None)
