"""mesin.py v3.0 - benda dan kendaraan nyata: rangka tulang + bagian keras berbevel, baut, rantai bermata, lilitan, ban berkembang,
pelek, kaca tembus pandang, lampu, dan bodi kendaraan dari SDF (cangkang berongga dengan jendela dan pintu yang benar-benar terpotong)."""
from air import *
from inti import Tm
from benda import _luas
class Mesin(Hewan):
    def tambah(s, j, cat, tulang='akar', kepadatan=1., tinggi=None, dua=False, bayang=True): s.keras(j, cat, tulang, kepadatan, dua, tinggi, bayang); return s
    def sdf(s, M, res, segitiga, cat, tulang='akar', kepadatan=1., tinggi=None, dua=False, h_normal=None, rapikan=2, sisa=0., bayang=True):
        if h_normal: M.h_normal = h_normal
        j = dari_medan(M, res, segitiga, rapikan=rapikan); j.medan = M
        if sisa: V, F = buang_serpihan(j.V, j.F, sisa); j = Jala(V, F, M.normal(V, res * .35), None); j.medan = M
        for q, sg in (SISI.items() if dua else (('kiri', 1),)):
            x = j if sg > 0 else cermin(j)
            s.b.tambah(x, cat, tulang=(tulang % q) if '%s' in tulang else tulang, kepadatan=kepadatan, tinggi=tinggi, bayang=bayang)
        return j
    def kaca(s, j, tulang='akar', warna='#cfe3ea', tembus=.28, kasar=.04, dua_sisi=False, nama=None, logam=0.):
        """Bagian tembus pandang; bahan dipakai bersama bila warna dan tembusnya sama."""
        s.bk = getattr(s, 'bk', {}); k = (warna, tembus, kasar, dua_sisi); b = s.bk.setdefault(k, Bahan(nama or 'kaca%d' % (len(s.bk) + 1), warna, kasar, logam, tembus=tembus, dua_sisi=dua_sisi))
        for x in (j if isinstance(j, (list, tuple)) else [j]): q = Jala(x.V, x.F, x.N, b, None if b.t_warna is None else x.UV); q.tulang = tulang; s.b.bening.append(q)
        return s
    def nyala(s, j, tulang='akar', warna='#fff4cf', pancar='#ffe9a8', kasar=.35):
        s.bn = getattr(s, 'bn', {}); b = s.bn.setdefault((warna, str(pancar)), Bahan('nyala%d' % (len(s.bn) + 1), warna, kasar, 0., pancar=pancar))
        for x in (j if isinstance(j, (list, tuple)) else [j]): q = Jala(x.V, x.F, x.N, b); q.tulang = tulang; s.b.bening.append(q)
        return s
    def klip(s, nama, D, f, loop=True): raise NotImplementedError
def klip(h, nama, D, f, loop=True):
    """f(t, u) -> (R, T)."""
    h.tambah_klip(nama, D, lambda t: h.fk(*f(t, t / D)), loop)
def ke_sumbu(arah, acuan=(0, 1, 0)):
    """Matriks yang membawa z lokal ke 'arah' dan y lokal sedekat mungkin ke 'acuan'."""
    z = satuan(arah); a = np.asarray(acuan, float); a = np.array([0, 0, 1.]) if abs(satuan(a) @ z) > .98 else a; y = satuan(a - (a @ z) * z); return np.stack([np.cross(y, z), y, z], 1)
def baut(c, arah, r, t=None, segi=6, cincin=True):
    """Kepala baut segi enam (atau bulat segi=0) + cincin penekan. c = letak permukaan, arah keluar."""
    t = t or r * .7; w = satuan(arah); c = np.asarray(c, float); J = []
    if cincin: J.append(silin(c - w * r * .1, c + w * t * .22, r * 1.38, bevel=r * .08, sisi=16, n=1))
    if segi: J.append(ubah(ekstrusi(lingkaran(r, segi), t, r * .14, n=1), ke_sumbu(w, (.3, .9, .2)), c + w * (t * .5 + t * .18)))
    else: J.append(ubah(bubut([(r, 0), (r, t * .25), (r * .86, t * .62), (r * .5, t * .9), (0, t)], 16, tajam=50), ke_sumbu(w) @ rotx(np.pi / 2), c + w * t * .1))
    return gabung(J)
def mata_rantai(jalur, r=.004, L=.030, w=.020, sisi=6, n=5):
    """Rantai bermata lonjong yang saling mengait sepanjang garis (daftar titik)."""
    P = np.asarray(jalur, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); f = PchipInterpolator(d, P) if len(P) > 2 else (lambda q: P[0] + (P[1] - P[0]) * (np.asarray(q)[..., None] / d[-1])); m = max(1, int(round(d[-1] / (L - 2 * r)))); st = d[-1] / m; J = []; a, b = w / 2 - r, L / 2 - w / 2; K = [(a * np.cos(t), b + a * np.sin(t)) for t in np.linspace(0, np.pi, n)] + [(a * np.cos(t), -b + a * np.sin(t)) for t in np.linspace(np.pi, TAU, n)]
    for i in range(m): c = f(st * (i + .5)); T = satuan(f(min(st * (i + 1), d[-1])) - f(st * i)); R = ke_sumbu(T, (0, 0, 1) if abs(T[2]) < .9 else (1, 0, 0)) @ rotz(np.pi / 2 * (i % 2)); J.append(ubah(sapu([(x, 0, y) for x, y in K], lingkaran(r, sisi), tutup=True), R, c))
    return gabung(J)
def lilitan(a, b, r, kawat=.003, putaran=6, sisi=6, n=14):
    """Lilitan tali/rotan mengelilingi batang dari a ke b."""
    a, b = np.asarray(a, float), np.asarray(b, float); R = ke_sumbu(b - a); t = np.linspace(0, 1, putaran * n + 1); P = a + (b - a) * t[:, None] + (np.stack([np.cos(TAU * putaran * t), np.sin(TAU * putaran * t), 0 * t], 1) * (r + kawat * .8)) @ R.T; return sapu(P, lingkaran(kawat, sisi))
def ring(c, arah, R, r, sisi=32, k=8, elips=(1, 1)):
    a = np.linspace(0, TAU, sisi + 1)[:-1]; Q = ke_sumbu(arah); return sapu(np.asarray(c, float) + (np.stack([np.cos(a), np.sin(a), 0 * a], 1) * R) @ Q.T, lingkaran(r, k, elips), tutup=True, atas=satuan(arah))
def ban(R, lebar, r_dalam, sisi=48, alur=3, dalam=.05, bahu=.16, lengkung=.05):
    """Ban sebagai bubutan mengelilingi sumbu x (pusat di titik asal): alur keliling asli, dinding samping menggembung."""
    w = lebar / 2; h = R - r_dalam; P = [(r_dalam, w * .74), (r_dalam + h * .16, w * .90), (r_dalam + h * .45, w * 1.02), (r_dalam + h * .72, w * 1.0), (R - h * bahu, w * .93), (R - h * bahu * .30, w * .82)]; tr = w * .80; e = dalam * h; K = []
    if alur: 
        x = np.linspace(tr, -tr, alur + 2)[1:-1]; g = tr / (alur + 1) * .22; y0 = lambda q: R - lengkung * h * (q / tr) ** 2
        K = [(y0(tr), tr)]
        for q in x: K += [(y0(q + g), q + g), (y0(q) - e, q + g * .6), (y0(q) - e, q - g * .6), (y0(q - g), q - g)]
        K += [(y0(tr), -tr)]
    else: K = [(R - lengkung * h * (q / tr) ** 2, q) for q in np.linspace(tr, -tr, 7)]
    L = P + K + [(a, -b) for a, b in P[::-1]] + [(r_dalam - h * .03, -w * .60), (r_dalam - h * .03, w * .60)]; return bubut([(a, b) for a, b in L], sisi, (0, 0, 0), (1, 0, 0), tajam=35, tutup=True)
def kembang(R, lebar, m=44, dalam=.004, miring=.55, celah=.20, pusat=(0, 0, 0)):
    """Relief blok telapak ban (dipakai sebagai 'tinggi'): alur miring berselang di permukaan luar."""
    c = np.asarray(pusat, float)
    def f(P): Q = (P - c) * (1, 1, 1); r = np.hypot(Q[:, 1], Q[:, 2]); a = np.arctan2(Q[:, 2], Q[:, 1]); u = a / TAU * m + np.abs(Q[:, 0]) / lebar * miring * 2; d = np.abs(u % 1 - .5) * 2; return -dalam * ss((d - (1 - celah)) / .10) * ss((r - R * .945) / (R * .012)) * ss((np.abs(Q[:, 0]) - lebar * .08) / (lebar * .03))
    return f
def cat_ban(warna='#1d1d1f', R=.3, lebar=.2, pusat=(0, 0, 0), debu=.25, m=44, dalam=.004, miring=.55):
    c, w0 = np.asarray(pusat, float), lin(warna); g = kembang(R, lebar, m, dalam, miring, pusat=pusat)
    def cat(P, N, px, info): Q = P - c; r = np.hypot(Q[:, 1], Q[:, 2]); n = len(P); v = fbm(P / .02, 3, 4); w = np.tile(w0, (n, 1)) * (1 + .12 * v)[:, None]; b = g(P) / dalam; w = w * (1 + .45 * b)[:, None]; w = campur(w, lin('#6a6156'), debu * ss((r - R * .94) / (R * .04)) * np.clip(.55 + .9 * v, 0, 1) * (1 + b)); s = np.abs(((r / R) * 1.0 - .80)); w = w * (1 - .15 * np.exp(-(s / .006) ** 2))[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .86) + .06 * v, logam=np.zeros(n))
    return cat, g
def pelek(r, lebar, palang=5, sisi=1, lubang=True, tebal=.9):
    """Pelek palang: tabung luar (bubut) + palang + pusat + mur. Sumbu x, muka luar menghadap +x*sisi. Hasil (daftar bagian cat pelek, daftar mur)."""
    w = lebar / 2; o = w * tebal; B = bubut([(r * 1.00, w * .98), (r * 1.03, w * .92), (r * .985, w * .80), (r * .93, w * .62), (r * .90, -w * .4), (r * .97, -w * .85), (r * 1.02, -w * .95), (r * 1.0, -w), (r * .93, -w * .90), (r * .86, -w * .4), (r * .86, w * .55), (r * .925, w * .86)], 44, (0, 0, 0), (1, 0, 0), tajam=40, tutup=True); J = [B]
    for i in range(palang):
        a = TAU * i / palang; q = [(r * .16, -r * .115), (r * .55, -r * .085), (r * .92, -r * .135), (r * .92, r * .135), (r * .55, r * .085), (r * .16, r * .115)]; e = ekstrusi(poli_bulat(q, r * .03, 2), w * .34, w * .07, n=1); J.append(ubah(e, np.array([[0, 0, 1.], [np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0]]), (o * .62, 0, 0)))
    J.append(silin((-w * .3, 0, 0), (o * .86, 0, 0), r * .25, r * .21, bevel=r * .03, sisi=28)); M = [baut((o * .80, np.cos(a) * r * .155, np.sin(a) * r * .155), (1, 0, 0), r * .032, cincin=False) for a in np.linspace(0, TAU, 6)[:-1]] + [silin((o * .80, 0, 0), (o * .95, 0, 0), r * .085, r * .075, bevel=r * .015, sisi=20)]
    if sisi < 0: J, M = [cermin(x) for x in J], [cermin(x) for x in M]
    return J, M
def geser_(J, c): return [ubah(x, None, c) for x in (J if isinstance(J, (list, tuple)) else [J])]
def roda(h, tulang, c, R, lebar, cat_pelek, r_dalam=.62, palang=5, sisi=1, alur=3, m=44, cat_mur=None, cakram=True, dalam=None, miring=.55):
    """Roda lengkap pada tulang (poros x di c)."""
    c = np.asarray(c, float); rd = R * r_dalam; J, Mr = pelek(rd, lebar * .92, palang, sisi); cb, tb = cat_ban(R=R, lebar=lebar, pusat=c, m=m, dalam=dalam or R * .014, miring=miring); h.tambah(ubah(ban(R, lebar, rd, alur=alur), None, c), cb, tulang, tinggi=tb, kepadatan=.9); h.tambah(gabung(geser_(J, c)), cat_pelek, tulang, kepadatan=.8); h.tambah(gabung(geser_(Mr, c)), cat_mur or logam('#aab0b5', .30), tulang, kepadatan=.7)
    if cakram: h.tambah(ubah(bubut([(rd * .20, .004), (rd * .72, .004), (rd * .72, -.004), (rd * .20, -.004)], 36, (0, 0, 0), (1, 0, 0), tajam=30, tutup=True), None, c + (-sisi * lebar * .06, 0, 0)), logam('#8b9096', .34, arah=None), tulang, kepadatan=.6)
def cat_mobil(warna, kasar=.22, logam_=.0, motif=(), kotor=.25): return polos(warna, kasar, logam_, .015, .05, motif, kotor)
def asap_bola(rg, m=5, r=.05): return gabung([bola(tuple(np.array([1, .92, 1]) * r * rg.uniform(.6, 1.1)), tuple(rg.normal(size=3) * r * .55), 11, 7) for _ in range(m)])
def tersembunyi(R, T, n): R[n] = np.eye(3) * .001
def cat_bata(uv, warna='#a4513a', nat='#b8ab98', L=.21, T=.065, g=.011, ragam=.28, dalam=.006, kasar=.90, seed=2, tambah=None, lumut=0.):
    """Pasangan bata ikatan bergeser. uv(P) -> (u, v) dalam meter. tambah(P, N, w, kasar) boleh mengubah warna akhir."""
    a, b = lin(warna), lin(nat)
    def sel(P):
        u, v = uv(P); r = np.floor(v / T); uu = u / L + .5 * (r % 2); c = np.floor(uu); du, dv = np.abs(uu - c - .5) * L, np.abs(v / T - r - .5) * T; d = np.maximum(du - (L - g) / 2, dv - (T - g) / 2); return d, np.sin(c * 12.9898 + r * 78.233 + seed) * 43758.5453 % 1.
    def cat(P, N, px, info):
        d, k = sel(P); n = len(P); v = fbm(P / .05, 3, seed); f = fbm(P / .012, 3, seed + 4); w = np.tile(a, (n, 1)) * (1 + ragam * (k - .5) * 2 * .6 + .16 * v + .12 * f)[:, None]; w = campur(w, a * .45, ss((k - .86) / .05) * .6); m = ss((d + .001) / .003); w = campur(w, b * 1., m) * (1 + .10 * f * m)[:, None]
        if lumut: w = campur(w, lin('#5d6b3a'), lumut * ss((v - .02) / .25) * ss((.9 - info['ao']) * 3 + .2))
        r = dict(warna=np.clip(w, 0, 1), kasar=np.clip(kasar + .05 * f, 0, 1), logam=np.zeros(n)); return tambah(P, N, r) if tambah else r
    return cat, (lambda P: (lambda q: dalam * (1 - ss((q[0] + .002) / .004)) + dalam * .35 * (q[1] - .5) + .0012 * fbm(P / .012, 2, seed + 4))(sel(P)))
def cat_batu(warna='#9a958a', sk=.22, kasar=.92, relief=.012, seed=3, nat='#5e5a52'):
    """Susunan batu alam tak beraturan."""
    a, b = lin(warna), lin(nat)
    def cat(P, N, px, info): d1, d2, c = voronoi(P / sk, seed, .8); e = np.clip((d2 - d1) / .10, 0, 1); f = fbm(P / .03, 4, seed + 2); v = fbm(P / .2, 3, seed + 5); w = np.tile(a, (len(P), 1)) * (1 + .30 * (c - .5) + .22 * f + .10 * v)[:, None]; w = campur(np.tile(b, (len(P), 1)), w, e); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(kasar + .06 * f, 0, 1), logam=np.zeros(len(P)))
    return cat, (lambda P: (lambda q: relief * np.clip((q[1] - q[0]) / .16, 0, 1) ** .6 + relief * .25 * fbm(P / .03, 3, seed + 2))(voronoi(P / sk, seed, .8)))
def rangka_bidang(titik, r, cat, h, tulang, **k): h.tambah(sapu(titik, r), cat, tulang, **k)
# ---------------------------------------------------------------- bodi kendaraan dari SDF
def cangkang(M, t, dalam=None):
    """Kulit setebal t dari medan M (berongga di dalam). dalam = kotak (lo, hi) daerah yang dirongga; di luar itu tetap pejal."""
    lo, hi = M.kotak(); e = .002
    def f(P):
        d = M.nilai(P, detail=False); r = -(d + t)
        if dalam is not None: a, b = np.asarray(dalam[0], float), np.asarray(dalam[1], float); q = np.maximum(np.maximum(a - P, P - b).max(1), d + t); r = -q
        return np.maximum(d, r)
    return bebas(f, lo - e, hi + e)
def tambal(M, prisma_, masuk=.010, tebal=.006, susut=0.):
    """Lempeng yang mengikuti kulit luar M di dalam daerah prisma (kaca, lensa lampu): masuk = kedalaman dari kulit."""
    Q = Medan().tambah(prisma_); lo, hi = M.kotak(); lo, hi = np.maximum(lo, prisma_.lo) - .002, np.minimum(hi, prisma_.hi) + .002
    def f(P): d = M.nilai(P, detail=False) + masuk; return np.maximum(np.maximum(d, -(d + tebal)), Q.nilai(P) + susut)
    return Medan().tambah(bebas(f, lo, hi))
def potongan(M, prisma_, celah=.004):
    """Bagian M di dalam prisma (pintu, kap), menyusut sebesar celah."""
    A, Q = M if isinstance(M, Medan) else Medan().tambah(M), Medan().tambah(prisma_); lo, hi = A.kotak(); lo, hi = np.maximum(lo, prisma_.lo) - .002, np.minimum(hi, prisma_.hi) + .002; return Medan().tambah(bebas(lambda P: np.maximum(A.nilai(P, detail=False), Q.nilai(P) + celah), lo, hi))
def garis_poli(P2, u=2, v=1, lebar=.004, dalam=.006, syarat=None, tutup=True):
    """Relief celah panel mengikuti garis poligon pada bidang (sumbu u, v)."""
    Q = np.asarray(P2, float)
    def d_(P):
        X = P[:, [u, v]]; e = np.full(len(P), 9.)
        for i in range(len(Q) if tutup else len(Q) - 1): a, b = Q[i], Q[(i + 1) % len(Q)]; w = b - a; t = np.clip(((X - a) @ w) / (w @ w), 0, 1); e = np.minimum(e, np.linalg.norm(X - a - t[:, None] * w, axis=1))
        return e + (0 if syarat is None else np.where(syarat(P), 0, 9.))
    return d_, (lambda P: -dalam * np.exp(-(d_(P) / lebar) ** 2))
def spatbor_potong(c, R, x0, x1): return silinder((x0, c[0], c[1]), (x1, c[0], c[1]), R, .012)
def setir(c, miring, R=.185, r=.0135):
    """Roda kemudi (lingkaran + tiga jari-jari + pusat): daftar jala (lingkar, jari-jari)."""
    n = np.array([0, np.sin(miring), -np.cos(miring)]); Q = ke_sumbu(n); L = ring(c, n, R, r, 40, 10); J = [sapu([np.asarray(c) + Q @ np.array([np.cos(a) * .04, np.sin(a) * .04, -.010]), np.asarray(c) + Q @ np.array([np.cos(a) * R, np.sin(a) * R, 0])], persegi(.030, .009, .003), atas=n) for a in (-np.pi / 2, .30, np.pi - .30)]; J.append(ubah(bubut([(R * .34, -.02), (R * .36, .0), (R * .30, .012), (0, .016)], 26, tajam=50), Q @ rotx(np.pi / 2), c)); return L, gabung(J)
def kursi(c, w=.46, d=.46, t=.58, sandar=.22, tebal=.10, kepala=True, tinggi_=.14):
    """Jok berkontur (dudukan, sandaran, sandaran kepala) sebagai Medan. c = tengah tepi belakang dudukan di permukaan duduk."""
    c = np.asarray(c, float); M = Medan(); M.tambah(kotak(c + (0, -tinggi_ / 2, d / 2), (w, tinggi_, d), .045)); R = rotx(-sandar); M.tambah(kotak(c + R @ np.array([0, t / 2, -tebal / 2]), (w * .96, t, tebal), .042, R), .02); [M.tambah(kapsul(c + (sg * w * .43, .012, .05), c + (sg * w * .43, .020, d - .05), .035), .03) for sg in (-1, 1)]; [M.tambah(kapsul(c + R @ np.array([sg * w * .42, .08, .002]), c + R @ np.array([sg * w * .40, t * .82, .002]), .032), .03) for sg in (-1, 1)]
    if kepala: M.tambah(kotak(c + R @ np.array([0, t + .10, -tebal * .55]), (w * .52, .13, .075), .035, R)); [M.tambah(kapsul(c + R @ np.array([sg * .055, t - .03, -tebal * .5]), c + R @ np.array([sg * .055, t + .06, -tebal * .55]), .007)) for sg in (-1, 1)]
    return M
def cat_jok(warna='#3a3f47', kedua=None, jahit=.09):
    a, b = lin(warna), lin(kedua or warna)
    def f(P, N, px, info): n = len(P); g = derau(np.stack([P[:, 0] / .0022, P[:, 1] / .0022, P[:, 2] / .0022], 1), 3); v = fbm(P / .05, 3, 4); w = campur(np.tile(a, (n, 1)), b, ss((.10 - np.abs(np.abs(P[:, 0]) % 9 - 0)) / .01) * 0); return dict(warna=np.clip(w * (1 + .10 * g + .08 * v)[:, None], 0, 1), kasar=np.full(n, .9), logam=np.zeros(n))
    return f
def rapikan_tepi(V, F, eps, putaran=8):
    """Satukan sisi tepi terbuka yang lebih pendek dari eps (hasil potongan) agar pitanya hemat segitiga."""
    for _ in range(putaran):
        E = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); n = len(V); k = E[:, 0] * n + E[:, 1]; E = E[~np.isin(k, E[:, 1] * n + E[:, 0])]
        if not len(E): break
        L = np.linalg.norm(V[E[:, 0]] - V[E[:, 1]], axis=1); o = np.argsort(L); o = o[L[o] < eps]
        if not len(o): break
        kunci = np.zeros(n, bool); m = np.arange(n); nx = dict(zip(E[:, 0].tolist(), E[:, 1].tolist())); pv = dict(zip(E[:, 1].tolist(), E[:, 0].tolist())); c = 0
        for i in o:
            a, b = int(E[i, 0]), int(E[i, 1])
            if kunci[a] or kunci[b]: continue
            p, q = pv.get(a, a), nx.get(b, b); w = V[b] - V[a]; u1, u2 = satuan(V[a] - V[p]), satuan(V[q] - V[b])
            if u1 @ u2 < .80: continue
            m[b] = a; V = V.copy() if c == 0 else V; V[a] = (V[a] + V[b]) / 2; kunci[[a, b, p, q]] = True; c += 1
        if not c: break
        F = m[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
    u, r = np.unique(F, return_inverse=True); return V[u], r.reshape(-1, 3)
class KulitBodi:
    """Kulit bodi dari satu jala halus yang dipotong persis: panel, pintu, kaca, dan lensa memakai permukaan yang sama sehingga menyambung rapi."""
    def __init__(s, M, res, segitiga, fokus=(), belah_=.09):
        V, F = jala_medan(M, res, detail=False); V, F = kurangi(V, F, segitiga, fokus=fokus); V = tempel(V, M, 3, detail=False, maks=res); F = arah_luar(V, F, M); V, F = bersihkan(V, F, 1e-6)
        if belah_: V, F = belah(V, F, lambda V, F: belah_, lambda P: tempel(P, M, 2, detail=False), 5)
        s.M, s.V, s.F = M, V, F
    halus, sisa = .040, .32
    def ambil(s, syarat, masuk=0., halus=None):
        """Potongan kulit dengan syarat(P) < 0. masuk = digeser ke dalam. Segitiga dihaluskan hanya di dekat garis potong. Hasil Jala."""
        e = halus or s.halus; V, F = belah(s.V, s.F, lambda V, F: (lambda q: np.maximum(e, np.abs(syarat(V[F].mean(1))) * 1.6 - e))(0), lambda P: tempel(P, s.M, 2, detail=False), 6); V, F = potong(V, F, syarat); V, F = bersihkan(V, F, 1e-6); V, F = rapikan_tepi(V, F, e * .55); V, F = kurangi(V, F, max(int(len(F) * s.sisa), 60), tepi=True, agg=3); V, F = bersihkan(V, F, 1e-6); E = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); q = len(V); E = E[~np.isin(E[:, 0] * q + E[:, 1], E[:, 1] * q + E[:, 0])]; b = np.ones(q, bool); b[E.ravel()] = False; V[b] = tempel(V[b], s.M, 2, detail=False, maks=e); N = s.M.normal(V, 2e-3, detail=False); return Jala(V - N * masuk, F, N, None)
def balik(j): return Jala(j.V, j.F[:, ::-1].copy(), -j.N, None)
def bibir(j, t, miring=0.):
    """Pita tebal di sepanjang tepi terbuka jala j, masuk sedalam t."""
    F = j.F; E = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); n = len(j.V); k = E[:, 0] * n + E[:, 1]; kb = E[:, 1] * n + E[:, 0]; E = E[~np.isin(k, kb)]
    if not len(E): return None
    T = np.zeros((n, 3)); d = satuan_baris(j.V[E[:, 1]] - j.V[E[:, 0]]); np.add.at(T, E[:, 0], d); np.add.at(T, E[:, 1], d); S = satuan_baris(np.cross(satuan_baris(T), j.N)); u, inv = np.unique(E, return_inverse=True); inv = inv.reshape(-1, 2); m = len(u); A = j.V[u]; B = A - j.N[u] * t + S[u] * miring; V = np.vstack([A, B]); N = np.vstack([S[u], S[u]]); f = np.vstack([np.stack([inv[:, 0], inv[:, 1], inv[:, 1] + m], 1), np.stack([inv[:, 0], inv[:, 1] + m, inv[:, 0] + m], 1)]); fn = np.cross(V[f[:, 1]] - V[f[:, 0]], V[f[:, 2]] - V[f[:, 0]]); b = (fn * N[f].sum(1)).sum(1) < 0; f[b] = f[b][:, ::-1]; return Jala(V, f, N, None)
def panel(h, K, syarat, cat, tulang, t=.03, cat_dalam=None, tinggi=None, dalam=.35, bayang=True, kepadatan=1.):
    """Satu panel bodi: kulit luar + bibir + lapisan dalam (lebih kasar)."""
    j = K.ambil(syarat); j.medan = getattr(K, 'relief', None); h.b.tambah(j, cat, tulang=tulang, tinggi=tinggi, bayang=bayang, kepadatan=kepadatan); b = bibir(j, t)
    if b is not None: h.b.tambah(b, cat, tulang=tulang, bayang=bayang, kepadatan=kepadatan * .6)
    if cat_dalam is not None: V, F = kurangi(j.V, j.F, int(len(j.F) * dalam), tepi=True, agg=3) if dalam < 1 else (j.V, j.F); N = K.M.normal(V, 2e-3, detail=False); h.b.tambah(Jala(V - N * t, F[:, ::-1].copy(), -N, None), cat_dalam, tulang=tulang, bayang=bayang, kepadatan=.4)
    return j
def sdf_(*b):
    """Fungsi jarak gabungan beberapa bentuk (min)."""
    M = [Medan().tambah(x) for x in b]; return lambda P: np.min([m.nilai(P) for m in M], 0)
def lubang_roda(c, R, x0, x1, y0):
    """Rongga roda: selubung silinder + dinding dalam (sisi x0), hanya di atas y0. Hasil Jala menghadap ke dalam."""
    a = np.linspace(0, TAU, 45)[:-1]; m = len(a); Y, Z = c[0] + np.cos(a) * R, c[1] + np.sin(a) * R; V = np.vstack([np.column_stack([np.full(m, x), Y, Z]) for x in (x0, x1)] + [np.column_stack([np.full(m, x0), Y, Z]), [[x0, c[0], c[1]]]]); N = np.vstack([np.column_stack([0 * a, -np.cos(a), -np.sin(a)])] * 2 + [np.tile((np.sign(x1 - x0), 0, 0), (m + 1, 1))]); i = np.arange(m); k = (i + 1) % m; F = np.vstack([np.stack([i, k, k + m], 1), np.stack([i, k + m, i + m], 1), np.stack([i + 2 * m, k + 2 * m, np.full(m, 3 * m)], 1)]); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); b = (fn * N[F].sum(1)).sum(1) < 0; F[b] = F[b][:, ::-1]; V, F, N = potong(V, F, lambda P: y0 - P[:, 1], (N,)); return Jala(V, F, satuan_baris(N), None)
def bilah_baling(R0, R1, lebar, pilin0, pilin1, tebal=.10, n=16, m=12, ujung=.55, sapuan=0.):
    """Bilah baling-baling terpuntir sepanjang +y, poros z. Hasil Jala tertutup."""
    V = []; S = np.linspace(0, 1, n)
    for s in S:
        r = R0 + (R1 - R0) * s; c = lebar * np.interp(s, [0, .12, .45, .80, .95, 1], [.45, .80, 1., .85, .62, ujung * .5]); a = pilin0 + (pilin1 - pilin0) * s; t = tebal * lebar * np.interp(s, [0, .2, 1], [1.8, 1., .45])
        for k in range(m): q = TAU * k / m; x, z = np.cos(q) * c / 2, np.sin(q) * t / 2 * (.75 + .25 * np.cos(q)); V.append((x * np.cos(a) - z * np.sin(a) + sapuan * s * s, r, x * np.sin(a) + z * np.cos(a)))
    V.append((0, R0, 0)); V.append((sapuan, R1 + lebar * .03, 0)); V = np.array(V); F = []
    for i in range(n - 1):
        for k in range(m): p, q, u, v = i * m + k, i * m + (k + 1) % m, (i + 1) * m + (k + 1) % m, (i + 1) * m + k; F += [(p, q, u), (p, u, v)]
    F += [(n * m, (k + 1) % m, k) for k in range(m)] + [(n * m + 1, (n - 1) * m + k, (n - 1) * m + (k + 1) % m) for k in range(m)]; F = np.array(F); N = normal_jala(V, F)
    if (V[F[:, 0]] * np.cross(V[F[:, 1]], V[F[:, 2]])).sum() < 0: F = F[:, ::-1].copy(); N = -N
    return Jala(V, F, N, None)
def roda_jari(h, tulang, c, R, lebar, m=32, cat_pelek=None, cat_ban_=None, r_pusat=.022, w_pusat=.070, kawat=.0013, kembang_=(60, .0016), rb=None):
    """Roda berjari-jari kawat menyilang (sepeda, becak): ban, pelek, jari-jari, pusat."""
    c = np.asarray(c, float); rb = rb or lebar; rp = R - rb * .92; cp = cat_pelek or logam('#d2d6d9', .16, .04); a = np.linspace(-2.35, 2.35, 11); P = [(R - rb * .5 + np.cos(q) * rb * .5, np.sin(q) * lebar * .5) for q in a]; cb, tb = cat_ban('#1c1c1e', R, lebar, tuple(c), .3, kembang_[0], kembang_[1], .4); h.tambah(bubut(P, 60, c, (1, 0, 0), tajam=60, tutup=True), cat_ban_ or cb, tulang, tinggi=tb, kepadatan=.8, bayang=False)
    h.tambah(bubut([(rp + rb * .16, lebar * .34), (rp + rb * .16, lebar * .42), (rp - rb * .10, lebar * .42), (rp - rb * .34, lebar * .26), (rp - rb * .34, -lebar * .26), (rp - rb * .10, -lebar * .42), (rp + rb * .16, -lebar * .42), (rp + rb * .16, -lebar * .34)], 60, c, (1, 0, 0), tajam=36, tutup=True), cp, tulang, kepadatan=.7, bayang=False); J = []
    for i in range(m):
        s = 1 if i % 2 else -1; a0 = TAU * i / m; a1 = a0 + (.62 if (i // 2) % 2 else -.62); p = c + (s * w_pusat * .5, np.cos(a1) * r_pusat, np.sin(a1) * r_pusat); q = c + (s * lebar * .04, np.cos(a0) * (rp - rb * .30), np.sin(a0) * (rp - rb * .30)); J.append(sapu([p, q], lingkaran(kawat, 4), ujung=False))
    h.tambah(gabung(J), cp, tulang, kepadatan=.25, bayang=False); h.tambah([silin(c - (w_pusat * .62, 0, 0), c + (w_pusat * .62, 0, 0), r_pusat * .55, bevel=.001, sisi=14)] + [bubut([(r_pusat * 1.25, -.0015), (r_pusat * 1.25, .0015), (r_pusat * .5, .0025), (r_pusat * .5, -.0025)], 24, c + (s * w_pusat * .5, 0, 0), (1, 0, 0), tajam=30, tutup=True) for s in (-1, 1)], cp, tulang, kepadatan=.6, bayang=False)
def rantai_sepeda(h, tulang, p1, r1, p2, r2, x, cat, n=64, p=.0127):
    """Rantai mengelilingi dua gir (tampak samping): pita berruas pada bidang x."""
    a, b = np.asarray(p1, float), np.asarray(p2, float); d = b - a; L = np.linalg.norm(d); f = np.arctan2(d[0], d[1]); g = np.arcsin((r1 - r2) / L); t1 = np.linspace(f + np.pi / 2 + g * 0 - 0, f + 3 * np.pi / 2, 18); t2 = np.linspace(f - np.pi / 2, f + np.pi / 2, 12); P = [(a[0] + np.sin(t) * r1, a[1] + np.cos(t) * r1) for t in t1] + [(b[0] + np.sin(t) * r2, b[1] + np.cos(t) * r2) for t in t2]; h.tambah(sapu([(x, y, z) for y, z in P], persegi(.0085, .0075, .002, 1), tutup=True, atas=(1, 0, 0)), cat, tulang, kepadatan=1.2, bayang=False)
def gir(c, r, gigi_, t=.004, lubang_=5):
    a = np.linspace(0, TAU, gigi_ * 4 + 1)[:-1]; k = np.arange(len(a)) % 4; q = np.where((k == 1) | (k == 2), r * 1.045, r * .955); P = np.stack([np.cos(a) * q, np.sin(a) * q], 1); L = [poli_bulat([(np.cos(TAU * i / lubang_ + b) * rr, np.sin(TAU * i / lubang_ + b) * rr) for rr, b in ((r * .42, -.36), (r * .78, -.46), (r * .78, .46), (r * .42, .36))], r * .06, 2) for i in range(lubang_)] if lubang_ else []; return ubah(ekstrusi(P, t, t * .2, lubang=L, n=1), np.array([[0, 0, 1.], [0, 1., 0], [-1., 0, 0]]), c)
def setang_putar(P, sumbu_, a): return putar(sumbu_, a)
