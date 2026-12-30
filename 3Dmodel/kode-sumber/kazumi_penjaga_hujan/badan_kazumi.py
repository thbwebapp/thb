# Kazumi penjaga hujan - badan, baju, payung (rancangan orisinal). Memakai mesin halus3d/orang3d.
import sys, glob
sys.path.insert(0, glob.glob('/root/.claude/skills/synced/*/model-3d-rig/scripts')[0])
from halus3d import *
import orang3d as O3
from orang3d import SISI, _campur
HALUS_AWAN = 0; MIRING = 28.0                                   # genggaman diagonal: gagang condong 28 derajat ke arah jari
NR, HNG, RUS, TO, TC = 10, .80, .50, 66.0, 5.0  # rusuk payung: jumlah, tinggi engsel, panjang, sudut buka, sudut tutup
RH, RS, AJ, BJ, EJ = .013, .019, .22, .24, .010

OPSI = dict(nama="kazumi_penjaga_hujan", umur="remaja", kelamin="p", tinggi=1.58, kulit="#e6b184", mata="#1c7c86",
            rambut=dict(gaya="bob", warna="#a7bbd1"), baju=dict(jenis="kaos", warna="#f5eddd"), bawahan=dict(jenis="celana", warna="#2b4263"),
            sepatu="#7b4a2a", ekspresi="yakin")


# ---------------------------------------------------------------- jaring langsung
def langsung(m, mat, V, T, N, J, W=None, nama=""):
    P = m.permukaan(nama=nama); V = np.asarray(V, float); J = np.asarray(J, int); n = len(V)
    if J.ndim == 1: J = np.pad(J[:, None], ((0, 0), (0, 3))); W = np.zeros((n, 4)); W[:, 0] = 1
    P.B = [dict(m=mat, j="x")]; P.langsung = (V, np.asarray(T, int), np.asarray(N, float), W, J); return P

def putaran(prof, n=20, R=np.eye(3), c=(0, 0, 0)):
    """Benda putar dari profil [(r, y), ...] (bawah ke atas), normal halus; titik kembar = tepi tajam."""
    pr = np.asarray(prof, float); V, N, T = [], [], []; k = len(pr); d = np.gradient(pr, axis=0)
    for i in range(k):                                                      # normal satu sisi pada titik kembar
        a = pr[i] - pr[i - 1] if i and np.abs(pr[i] - pr[i - 1]).max() > 1e-9 else None; b = pr[i + 1] - pr[i] if i < k - 1 and np.abs(pr[i + 1] - pr[i]).max() > 1e-9 else None
        d[i] = sum(x / np.linalg.norm(x) for x in (a, b) if x is not None)
    for i in range(k):
        for j in range(n + 1):
            f = TAU * j / n; nn = A(d[i][1], -d[i][0]); nn = nn / max(np.linalg.norm(nn), 1e-9); V.append((pr[i][0] * math.cos(f), pr[i][1], pr[i][0] * math.sin(f))); N.append((nn[0] * math.cos(f), nn[1], nn[0] * math.sin(f)))
    for i in range(k - 1):
        for j in range(n):
            a, b, c_, e = i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1
            T += [(a, c_, b), (b, c_, e)]
    V, N, T = np.array(V), np.array(N), np.array(T); ar = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1); T = T[ar > 1e-12]
    return V @ R.T + np.asarray(c), T, N @ R.T

def gabung(L):
    V, T, N, J, o = [], [], [], [], 0
    for v, t, n, j in L: V.append(v); T.append(t + o); N.append(n); J.append(np.full(len(v), j)); o += len(v)
    return np.concatenate(V), np.concatenate(T), np.concatenate(N), np.concatenate(J)


# ---------------------------------------------------------------- payung kertas
def _sendi_jari(th): t = math.radians(th); return RH + AJ * math.sin(t) - EJ * math.cos(t), -AJ * math.cos(t) - EJ * math.sin(t)      # titik temu jari dan rusuk
def cincin_d(th): a, b = _sendi_jari(th); x = a - RS; return -b + math.sqrt(BJ ** 2 - x * x), x
def jari_sudut(th): d, x = cincin_d(th); return math.degrees(math.atan2(d + _sendi_jari(th)[1], x))

def payung(m):
    p, d, dp, pn, tg = m.pegang["kanan"]; c, s_ = math.cos(math.radians(MIRING)), math.sin(math.radians(MIRING)); y = dp * c + d * s_; x = d * c - dp * s_; R = np.stack([x, y, np.cross(x, y)], 1); X = lambda q: p + np.asarray(q) @ R.T
    m.tulang("payung", "tangan_kanan", p, R); do, _ = cincin_d(TO); m.tulang("payung_cincin", "payung", X((0, HNG - do, 0)), R); ry_ = [360 * i / NR for i in range(NR)]
    for i, f in enumerate(ry_): F = ry(f); m.tulang(f"payung_rusuk_{i + 1}", "payung", X(F @ A(RH, HNG, 0)), R @ F)
    for i, f in enumerate(ry_): F = ry(f); m.tulang(f"payung_jari_{i + 1}", "payung_cincin", X(F @ A(RS, HNG - do, 0)), R @ F)
    ix = {n: i for i, n in enumerate(m.tl)}; W = m.warna
    W("kayu_payung", "#8a5530", .55); W("gagang", "#4b2a1c", .5); W("emas", "#e3b04b", .32, .75); W("kertas_luar", "#d9583d", .72); W("kertas_krem", "#fbeecf", .75); W("kertas_dalam", "#f0a27c", .8); W("tali", "#e3b04b", .7)
    ip, ic = ix["payung"], ix["payung_cincin"]; P_ = lambda pr, n=20: putaran(pr, n, R, p)
    langsung(m, "kayu_payung", *gabung([(*P_([(0, .06), (.0085, .06), (.0085, .06), (.0080, HNG - .02), (.0080, HNG - .02), (0, HNG - .02)], 14), ip)]), nama="batang")
    langsung(m, "gagang", *gabung([(*P_([(0, -.128), (.012, -.127), (.0165, -.120), (.0160, -.108), (.0135, -.09), (.0135, .0), (.0135, .05), (.0150, .068), (.0140, .076), (.0085, .078)], 18), ip)]), nama="gagang")
    langsung(m, "emas", *gabung([(*P_([(.0136, -.104), (.0185, -.101), (.0185, -.096), (.0136, -.093)], 18), ip), (*P_([(.0140, .072), (.0180, .075), (.0180, .082), (.0082, .086)], 18), ip), (*P_([(.030, HNG - .008), (.034, HNG + .002), (.024, HNG + .020), (.012, HNG + .032), (.0095, HNG + .050), (.0125, HNG + .060), (.0095, HNG + .072), (0, HNG + .082)], 20), ip), (*putaran([(.0085, -.020), (.019, -.018), (.0215, -.010), (.0215, .010), (.019, .014), (.0085, .016)], 20, R, X((0, HNG - do, 0))), ic)]), nama="logam_payung")
    # rusuk + jari penyangga (kayu tipis)
    L = []; sg = lambda a, b, r, r2, F: putaran([(0, 0), (r, 0), (r, 0), (r2, np.linalg.norm(b - a)), (r2, np.linalg.norm(b - a)), (0, np.linalg.norm(b - a))], 6, R @ F @ arah(b - a, (0, 0, 1)), X(F @ a)); to = math.radians(TO); u = A(math.sin(to), -math.cos(to), 0); nr = A(math.cos(to), math.sin(to), 0)
    for i, f in enumerate(ry_):
        F = ry(f); h = A(RH, HNG, 0) - nr * .0065; L.append((*sg(h, h + u * (RUS + .006), .0042, .0030, F), ix[f"payung_rusuk_{i + 1}"])); L.append((*sg(A(RS, HNG - do, 0), A(RH, HNG, 0) + u * AJ - nr * EJ, .0034, .0026, F), ix[f"payung_jari_{i + 1}"]))
    langsung(m, "kayu_payung", *gabung(L), nama="rusuk")
    # kertas: panel datar antar rusuk, dipotong menurut gambar (tetes hujan, gelang krem)
    na, nb = 10, 20; dl = math.pi / NR; r0, r1 = .030, RUS; V, T = [], []; ps = np.linspace(r0, r1, nb + 1)
    for i in range(NR):
        o = len(V)
        for a in range(na + 1):
            for b in range(nb + 1): V.append((i * 2 * dl + 2 * dl * a / na, ps[b], 0.0))
        for a in range(na):
            for b in range(nb): q = o + a * (nb + 1) + b; T += [(q, q + 1, q + nb + 2), (q, q + nb + 2, q + nb + 1)]
    V, T = np.array(V), np.array(T); lk = lambda Q: ((Q[..., 0] / (2 * dl)) % 1.0 * 0 + (Q[..., 0] - np.floor(np.clip(Q[..., 0] / (2 * dl), 0, NR - 1e-9)) * 2 * dl - dl)) * Q[..., 1] * .95
    def tetes(Q):
        t, r = lk(Q), Q[..., 1]; v = (r - .215) / .125; w = np.where(v < .66, .029 * np.clip(v / .66, 0, 1) ** 1.35, .029 * np.sqrt(np.clip(1 - ((v - .66) / .34) ** 2, 0, 1))); return np.where((v < 0) | (v > 1), np.maximum(np.abs(t), .001) + np.where(v < 0, -v, v - 1) * .1, np.abs(t) - w)
    gelang = lambda Q: np.abs(Q[..., 1] - .425) - .013; pusat = lambda Q: Q[..., 1] - .085; tepi = lambda Q: .487 - Q[..., 1]; V0, T0 = V.copy(), T.copy()
    for g in (tetes, gelang, pusat, tepi): V, T = potong_di(V, T, g)
    C = V[T].mean(1); mt = np.full(len(T), "kertas_luar", object)
    for g, w in ((tetes, "kertas_krem"), (gelang, "kertas_krem"), (pusat, "kertas_krem"), (tepi, "emas_kertas")): mt[g(C) < 0] = w
    W("emas_kertas", "#e3b04b", .6)
    def bentuk(Q, dn):
        """(sudut, jarak sepanjang rusuk) -> titik, normal, bobot."""
        k = np.floor(np.clip(Q[:, 0] / (2 * dl), 0, NR - 1e-9)).astype(int); f = np.clip(Q[:, 0] / (2 * dl) - k, 0, 1); ct = lambda i: np.stack([np.cos(i * 2 * dl), np.zeros(len(Q)), -np.sin(i * 2 * dl)], 1); a, b = ct(k), ct(k + 1); r = (RH + Q[:, 1] * math.sin(to))[:, None]; lk_ = (1 - .035 * (Q[:, 1] / RUS) ** 3 * np.sin(math.pi * f))[:, None]; q = (a * (1 - f[:, None]) + b * f[:, None]) * r * lk_; q[:, 1] = HNG - Q[:, 1] * math.cos(to) - .006 * np.sin(math.pi * f) * (Q[:, 1] / RUS)
        md = (a + b) / 2; md /= np.linalg.norm(md, axis=1, keepdims=True); bl = a * (1 - f[:, None]) + b * f[:, None]; bl /= np.linalg.norm(bl, axis=1, keepdims=True); n = md * .55 + bl * .45; n = n / np.linalg.norm(n, axis=1, keepdims=True) * math.cos(to); n[:, 1] = math.sin(to); n /= np.linalg.norm(n, axis=1, keepdims=True)
        J = np.zeros((len(Q), 4), int); J[:, 0] = ix["payung_rusuk_1"] + k; J[:, 1] = ix["payung_rusuk_1"] + (k + 1) % NR; Wt = np.zeros((len(Q), 4)); fs = f; Wt[:, 0] = 1 - fs; Wt[:, 1] = fs; J[Wt == 0] = 0; return X(q + n * dn), n @ R.T, J, Wt
    def arah_benar(v, t, n): fn = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); return t if (np.einsum("ij,ij->i", fn, n[t[:, 0]])).sum() > 0 else t[:, ::-1]
    v, n, J, Wt = bentuk(V, .0012)
    for w in dict.fromkeys(mt): t = arah_benar(v, T[mt == w], n); us, inv_ = np.unique(t, return_inverse=True); langsung(m, w, v[us], inv_.reshape(-1, 3), n[us], J[us], Wt[us], "kertas")
    v, n, J, Wt = bentuk(V0, -.0012); t = arah_benar(v, T0, -n); langsung(m, "kertas_dalam", v, t, -n, J, Wt, "kertas_dalam")
    # rumbai kecil di ujung gagang
    W("rumbai", "#1f8f96", .8); langsung(m, "rumbai", *gabung([(*putaran([(0, -.196), (.0105, -.194), (.0085, -.170), (.0050, -.152), (.0070, -.146), (.0050, -.138), (.0022, -.134), (.0022, -.124)], 12, R, p), ip)]), nama="rumbai")

def sudut_payung(b):
    """b = 0 tertutup .. 1 terbuka -> {tulang: M4}."""
    th = TC + (TO - TC) * b; do = cincin_d(TO)[0]; O = {"payung_cincin": E(t=(0, do - cincin_d(th)[0], 0))}; r = M4(rz(th - TO)); j = M4(rz(jari_sudut(th) - jari_sudut(TO)))
    for i in range(1, NR + 1): O[f"payung_rusuk_{i}"] = r; O[f"payung_jari_{i}"] = j
    return O


# ---------------------------------------------------------------- badan dan baju
def badan(m, o):
    U = m.U; s, g, bw, L, T, yb, lp, yl, ya, yn = (U[k] for k in ("s", "g", "bw", "L", "T", "yb", "lp", "yl", "ya", "yn")); dd = .112 * g; W = m.warna
    W("baju", o["baju"]["warna"], .85); W("bawahan", o["bawahan"]["warna"], .9); W("sepatu", o["sepatu"], .5); W("sol", "#3b2317", .8); W("kerah", o["baju"]["warna"], .85); W("kulit_gelap", "#5a3420", .55); W("emas", "#e3b04b", .32, .75)
    W("rompi", "#ffffff", .8); W("lis_lengan", "#1c8f97", .85); W("lis", "#e3b04b", .6); W("sabuk", "#e9a63a", .8); W("sabuk_tua", "#bf7f22", .8)
    m.pegang = {}; m.genggam = {"kanan"}; m.gaya = dict(baju="kaos", bawahan="celana", lengan="pendek")
    # tangan + lengan bawah; tangan kanan menggenggam diagonal
    P = m.permukaan(h=.0052 * s, segitiga=4600, nama="lengan"); ra, rb_, rc = .041 * g, .036 * g, .0285 * g; tm = math.tan(math.radians(MIRING))
    for n, sd in SISI:
        b1, b2, b3 = m.sendi[n]; d = (b3 - b2) / np.linalg.norm(b3 - b2); dp = A(0, 0, 1); tg = .086 * s; t = f"tangan_{n}"; P.tambah(kapsul(b1 + (b2 - b1) * .35, b2, ra, rb_), f"lengan_atas_{n}", "kulit", .02 * s); P.tambah(kapsul(b2, b3, rb_, rc), f"lengan_bawah_{n}", "kulit", .02 * s)
        k = b3 + d * tg * .55; x = np.cross(d, dp); P.tambah(elips(k, (tg * .20, tg * .56, tg * .42), np.stack([x, d, np.cross(x, d)], 1)), t, "kulit", .022 * s); gg = n in m.genggam; pn = rz(sd * 38) @ A(-sd, 0, 0); m.pegang[n] = (k + d * tg * .20 + pn * tg * .27, d, dp, pn, tg)
        for z, p in ((-.27, .74), (-.09, .86), (.09, .83), (.27, .70)):
            a = k + d * tg * (.30 + (z * 1.05 * tm if gg else 0)) + dp * z * tg * 1.05
            if gg: P.tambah(tabung([a, a + d * tg * .20 + pn * tg * .12, a + d * tg * .20 + pn * tg * .44, a - d * tg * .06 + pn * tg * .54, a - d * tg * .16 + pn * tg * .34], [tg * .125, tg * .125, tg * .118, tg * .110, tg * .100], .004), t, "kulit", .005 * s)
            else: P.tambah(tabung([a, a + d * tg * p * .45 + pn * tg * .03, a + d * tg * p * .80 + pn * tg * .10], [tg * .110, tg * .105, tg * .085], .004), t, "kulit", .006 * s)
        a = k - d * tg * .16 + dp * tg * .30; P.tambah(tabung([a, a + dp * tg * .20 + d * tg * .22 + pn * tg * .10, a + dp * tg * .17 + d * tg * .46 + pn * tg * .40] if gg else [a, a + dp * tg * .26 + d * tg * .20, a + dp * tg * .34 + d * tg * .52], [tg * .13, tg * .120, tg * .095], .004), t, "kulit", .010 * s)
    # pelindung lengan kulit
    Q = m.permukaan(h=.0050 * s, segitiga=1500, nama="pelindung")
    for n, sd in SISI:
        b1, b2, b3 = m.sendi[n]; v = b3 - b2; q = lambda u: b2 + v * u; Q.tambah(silinder(q(.36), q(.90), .0425 * g, .0360 * g, .005), f"lengan_bawah_{n}", "sepatu", 0); d = v / np.linalg.norm(v)
        for u, w in ((.40, "emas"), (.865, "emas")): Q.cat(Bentuk(lambda X, u=u, b2=b2, d=d, l=np.linalg.norm(v): np.abs((X - b2) @ d - u * l) - .0045 * s, np.minimum(b2, b3) - .06, np.maximum(b2, b3) + .06), w, None, 0)
    sepatu_bot(m); celana(m)
    O3._baju(m, o, "kaos", "pendek")
    for n, sd in SISI:                                                     # lis toska di ujung lengan baju
        b1, b2, _b = m.sendi[n]; d = (b2 - b1) / np.linalg.norm(b2 - b1); l = np.linalg.norm(b2 - b1) * .66; m.Pbaju.cat(Bentuk(lambda X, b1=b1, d=d, l=l: np.maximum(np.abs((X - b1) @ d - l + .012 * s) - .0065 * s, np.linalg.norm(X - b1 - ((X - b1) @ d)[..., None] * d, axis=-1) - .10), b1 - .3, b1 + .3), "lis_lengan", None, 0)
    m.Pbaju.potong(kotak((0, L + T * .20 - .5, 0), (1, .5, 1), .001), .006 * s)                              # ujung baju berhenti di balik selendang
    m.Pbaju.nt = 3800; rompi(m); payung(m); jepit(m)


def sepatu_bot(m):
    U = m.U; s, lp, g, yl, ya = (U[k] for k in ("s", "lp", "g", "yl", "ya")); f = 1.06; U["zjari"] = .040 * s * f + .105 * s * f; U["ztumit"] = -.062 * s * f; yt = ya + (yl - ya) * .56; U["yt"] = yt
    P = m.permukaan(h=.0072 * s, segitiga=3600, nama="sepatu")
    for n, sd in SISI:
        x = sd * lp; t = f"kaki_{n}"; z = .040 * s * f; b = f"betis_{n}"
        P.tambah(elips((x, .050 * s, z + .040 * s * f), (.050 * s, .042 * s, .076 * s)), t, "sepatu", .02 * s); P.tambah(elips((x, .055 * s, -.010 * s), (.048 * s, .050 * s, .058 * s)), t, "sepatu", .035 * s); P.tambah(kapsul((x, .07 * s, -.004), (x, ya + .035 * s, -.002), .048 * g, .049 * g), t, "sepatu", .03 * s)
        P.tambah(kapsul((x, ya + .045 * s, -.002), (x, yt - .03 * s, .003), .049 * g, .058 * g), b, "sepatu", .03 * s); P.tambah(silinder((x, yt - .055 * s, .003), (x, yt, .003), .0655 * g, .0700 * g, .007), b, "kulit_gelap", .003)
        P.tambah(kotak((x, .013 * s, z * .72), (.054 * s, .013 * s, .102 * s), .012 * s).dan(elips((x, .013 * s, z * .74), (.057 * s, .06 * s, .116 * s))), t, "sol", .003)
        P.tambah(torus((x, ya + .050 * s, -.002), .0500 * g, .0085 * s, (6, 0, 0), 1.25), b, "kulit_gelap", .003); P.tambah(kotak((x + sd * .0, ya + .050 * s, .0575 * g), (.0135 * s, .0125 * s, .006 * s), .003), b, "emas", 0)


def celana(m):
    U = m.U; s, g, L, T, lp, yl, ya, yt = (U[k] for k in ("s", "g", "L", "T", "lp", "yl", "ya", "yt")); dd = .112 * g; yp = L + T * .13; P = m.permukaan(h=.0092 * s, segitiga=3400, nama="bawahan"); m.Pbawah = P
    P.tambah(elips((0, L + .022 * s, -.004 * s), (lp + .072 * g, .092 * s, dd * .98)), "pinggul", "bawahan", .03 * s); P.tambah(kapsul((-lp * .5, yp, 0), (lp * .5, yp, 0), .085 * g), "pinggul", "bawahan", .05 * s)
    for n, sd in SISI:
        x = sd * lp; x2 = x * 1.03; P.tambah(kapsul((x, L - .01 * s, 0), (x2, yl, .004 * s), .084 * g, .076 * g), f"paha_{n}", "bawahan", .032 * s); P.tambah(kapsul((x2, yl, .004 * s), (x2, yt + .055 * s, .003), .076 * g, .077 * g), f"betis_{n}", "bawahan", .010 * s); P.tambah(elips((x2, yt + .040 * s, .003), (.080 * g, .050 * s, .084 * g)), f"betis_{n}", "bawahan", .012 * s)
    P.potong(kotak((0, yt - .5, 0), (1, .5 - .004 * s, 1), .001), .012 * s)


def rompi(m):
    U = m.U; s, g, bw, L, T, yb, lp, yl = (U[k] for k in ("s", "g", "bw", "L", "T", "yb", "lp", "yl")); dd = .112 * g; B = [q for q in m.Pbaju.B if q["j"] == "+" and not q["t"].startswith("lengan")]; m.torso = Permukaan(.01); m.torso.B = [q for q in B if not (q["b"].hi[1] - q["b"].lo[1] < .05 * s)]
    tor, pen = m.torso.medan, m.Pbaju.medan; lo = np.min([q["b"].lo for q in B], 0) - .05; hi = np.max([q["b"].hi for q in B], 0) + .05; w1 = lp + .076 * g; yw = L + T * .24; yh = yl + (L - yl) * .30; P = m.permukaan(h=.0058 * s, segitiga=12000, nama="rompi"); P.ikut = m.Pbaju; j, tb = .0125 * s, .0060 * s
    # lubang lengan: kapsul di sekeliling lengan + batas bahu; lubang leher: silinder
    lb = [kapsul(m.sendi[n][0] + (m.sendi[n][1] - m.sendi[n][0]) * .27, m.sendi[n][1], .088 * g, .10 * g) for n, _ in SISI]
    lubang = lambda X: smin(smin(lb[0](X), lb[1](X), .001), np.maximum(bw * .95 - np.abs(X[..., 0]), yb - T * .20 - X[..., 1]), .03 * s)
    atas = Bentuk(lambda X: -smin(-np.maximum(np.abs(pen(X) - j + tb * .5) - tb, L + T * .10 - X[..., 1]), lubang(X), .009 * s), (-.3, L + T * .10, -.25), (.3, yb + .09 * s, .25)); pz = (dd + .010 * s) / w1 * 1.06; tl = .0085 * s
    ekor = bubut([(bw * .80 + .002 * s, yw + .03 * s), (w1 * 1.05, L + .055 * s), (w1 * 1.15, L - .02 * s), (w1 * 1.26, (L + yh) / 2), (w1 * 1.36, yh), (w1 * 1.36 - tl, yh), (w1 * 1.26 - tl, (L + yh) / 2), (w1 * 1.15 - tl, L - .02 * s), (w1 * 1.05 - tl, L + .055 * s), (bw * .80 - tl, yw + .03 * s)], (0, 0, 0), None, .0022, pz)
    buka = lambda X: np.maximum(np.abs(X[..., 0]) - np.where(X[..., 1] > yw, .012 * s + np.clip(X[..., 1] - yw, 0, 9) * .150, .012 * s + np.clip(yw - X[..., 1], 0, 9) * .30), -X[..., 2])      # belahan depan
    leher = Bentuk(lambda X: np.hypot(X[..., 0], (X[..., 2] - .002 * s) / 1.0) - .069 * g, (-.1, yb - .06, -.1), (.1, yb + .2, .1)); bx = (A(-1, yh - .1, -1), A(1, yb + .2, 1)); bk = Bentuk(buka, (-1, yh - .1, 0), (1, yb + .2, 1))
    P.tambah(atas, "badan", "rompi", 0); P.tambah(ekor, "pinggul", "rompi", .012 * s); P.potong(bk, .009 * s); P.potong(leher, .009 * s); m.rok = dict(P=P, y0=L - .02 * s, y1=yh, lp=lp); m.Prompi = P
    P.cat(Bentuk(lambda X: buka(X) - .0115 * s, *bx), "lis", None, .5); P.cat(Bentuk(lambda X: X[..., 1] - (yh + .015 * s), *bx), "lis", None, 0); P.cat(Bentuk(lambda X: np.maximum(lubang(X) - .0100 * s, yb - T * .62 - X[..., 1]), *bx), "lis", None, 1); P.cat(Bentuk(lambda X: np.maximum(leher(X) - .0100 * s, yb - .05 * s - X[..., 1]), *bx), "lis", None, 1)
    m.uv_rompi = dict(n=4, y0=yh - .012 * s, h=.360 * s, pz=.72)
    # selendang pinggang + simpul di pinggul kiri dan dua juntai bertulang
    S = m.permukaan(h=.0072 * s, segitiga=2600, nama="selendang"); S.ikut = m.Pbaju; y0, y1 = L + T * .13, L + T * .36; ym = (y0 + y1) / 2; hb = (y1 - y0) / 2; f = Bentuk(lambda X: np.abs(tor(X) - .0215 * s) - .0095 * s + .0045 * s * np.cos((X[..., 1] - ym) / hb * math.pi * 2.0), lo, hi); S.tambah(f.dan(kotak((0, ym, 0), (.6, hb, .6), .004)), "badan", "sabuk", 0)
    for u in (-.36, .30): S.cat(Bentuk(lambda X, u=u: np.abs(X[..., 1] - ym - u * hb - .10 * X[..., 0]) - .0028 * s, *bx), "sabuk_tua", None, .5)
    xs = np.linspace(.05, .5, 500); tt = tor(np.stack([xs, np.full(500, ym), np.full(500, .02 * s)], 1)); xk = float(xs[np.argmax(tt > .030 * s)]); K = A(xk, ym - .004 * s, .02 * s)
    J = m.permukaan(h=.0058 * s, segitiga=2200, nama="juntai"); J.tambah(elips(K, (.026 * s, .030 * s, .028 * s)), "pinggul", "sabuk", 0); m.juntai = []
    for i, (dz, pj, dx) in enumerate(((.034, .30, .014), (-.026, .25, .020))):
        a = K + A(.002 * s, -.012 * s, dz * .35 * s); b = K + A(dx * s + .020 * s, -.02 * s - pj * .45 * s, dz * s); c = K + A(dx * s + .034 * s, -.02 * s - pj * s, dz * 1.35 * s); n1, n2 = f"juntai_{i + 1}a", f"juntai_{i + 1}b"; m.tulang(n1, "pinggul", a); m.tulang(n2, n1, b); m.juntai += [n1, n2]
        J.tambah(kapsul(a, b, .014 * s, .021 * s, (.42, 1.0)), n1, "sabuk", .012 * s); J.tambah(kapsul(b, c, .021 * s, .026 * s, (.36, 1.0)), n2, "sabuk", .006 * s); J.cat(Bentuk(lambda X, c=c, sg=(1 if dz > 0 else -1), zc=K[2] + .004 * s: np.maximum(X[..., 1] - c[1] - .012 * s, -(X[..., 2] - zc) * sg), c - .3, c + .3), "sabuk_tua", None, .5)


def jepit(m):
    """Jepit rambut tetes hujan di sisi kiri."""
    c, (rx_, ry_, rz_), hk = m.K["c"], m.K["r"], m.K["hk"]; m.warna("permata", "#2fb4c4", .12, .1); P = m.permukaan(h=hk * .011, segitiga=1200, kaku="kepala", nama="jepit"); Pr = next(p for p in m.P if p.nama == "rambut"); a0 = math.radians(52); dirn = A(math.sin(a0), 0, math.cos(a0)); y = c[1] + hk * .20
    t = np.linspace(.6, .02, 800); q = A(c[0], y, c[2]) + t[:, None] * dirn; i = int(np.argmax(Pr.medan(q) < 0)); q0 = q[i] + dirn * hk * .004; up = arah((0, 1, 0), dirn); r = ry(math.degrees(a0)) @ rx(-8)
    D = [(.050 * math.sin(f) * (abs(math.sin(f / 2)) ** 1.3), .068 * math.cos(f)) for f in np.linspace(0, TAU, 40, endpoint=False)]
    for skl, tb, w in ((1.32, .012, "emas"), (1.0, .022, "permata")): P.tambah(pelat([(x * hk * skl, y_ * hk * skl) for x, y_ in D], hk * tb, q0, r, tepi=hk * .009), None, w, 0)


def rambut(m, o, q):
    """Bob pendek berlapis: helai-helai meruncing, belah samping, poni menyapu."""
    hk = m.U["hk"]; rx_, ry_, rz_ = m.K["r"]; t = "kepala"; m.gaya_rambut = "bob"; P = m.permukaan(h=hk * .0175, segitiga=7000, kaku=t, nama="rambut"); tb = hk * .030
    batok = elips(q(0, .13, -.04), (rx_ + tb, ry_ * .92 + tb, rz_ + tb)).atau(elips(q(0, -.16, -.30), (rx_ * 1.07, ry_ * .62, rz_ * .80)), hk * .06); P.tambah(batok.kurang(elips(q(0, -.30, 1.10), (rx_ * .98, ry_ * .92, rz_ * .98))).kurang(kotak(q(0, -1.42, .3), (rx_ * 2, ry_ * .80, rz_ * 2), .02)), t, "rambut", 0)
    def jalur(f0, f1, a0, a1, bawah, R=1.13, lentik=0.0, n=26, z0=-.04):
        """Helai dari ubun-ubun (sudut a0 dari atas) menyusuri kepala ke arah f, lalu jatuh mulus sampai y = bawah."""
        L = []; ub = .60; y1 = .12 + R * .95 * math.cos(math.radians(a1))
        for i in range(n):
            u = i / (n - 1); f = math.radians(f0 + (f1 - f0) * ss(u / .7)); a = math.radians(a0 + (a1 - a0) * min(1, u / ub)); y = .12 + R * .95 * math.cos(a); x, z = R * math.sin(a) * math.sin(f), R * math.sin(a) * math.cos(f)
            if u > ub: v = (u - ub) / (1 - ub); y = y1 + (bawah - y1) * v; k = 1 - .13 * v ** 2 + lentik * v ** 3; x *= k; z *= k
            L.append(q(x, y, z + z0))
        return lengkung(L, 26)
    def helai(titik, r): n = len(titik); u = np.linspace(0, 1, n); jj = r * np.interp(u, [0, .2, .6, .8, .92, 1], [.50, .92, 1.0, .84, .58, .26]); P.tambah(tabung(titik, list(jj * hk), 0), t, "rambut", hk * .030)
    LK = [(-150, -.66, .115), (-118, -.60, .120), (-90, -.66, .115), (118, -.62, .120), (150, -.68, .115), (90, -.70, .115), (180, -.64, .125)]
    for f, y, r in LK: helai(jalur(f * .9 if abs(f) < 180 else 180, f, 12, 92, y, 1.09, .03), r)
    for f, y, r in ((-165, -.80, .10), (165, -.78, .10), (-134, -.78, .10), (134, -.80, .10), (-104, -.80, .10), (104, -.82, .10)): helai(jalur(f, f, 40, 95, y, 1.01, .02), r)
    helai(jalur(-42, -66, 12, 84, -.70, 1.10, .0), .105); helai(jalur(44, 66, 12, 84, -.76, 1.10, .0), .105)      # pembingkai wajah
    # poni menyapu dari belahan kiri
    B = A(.34, 1.03, .06)
    for x1, y1, r in ((-.86, .02, .105), (-.60, .17, .110), (-.27, .26, .110), (.04, .33, .095), (.74, .16, .100)):
        z1 = 1.10 * math.sqrt(max(0, 1 - (x1 / 1.16) ** 2 - ((y1 - .12) / 1.10) ** 2)); T_ = []
        for u in np.linspace(0, 1, 26):
            p = B * (1 - u) + A(x1, y1, z1) * u; c = A(0, .12, -.02); e = p - c; e[1] += .16 * math.sin(math.pi * u); e = e / math.sqrt(e[0] ** 2 + (e[1] / .95) ** 2 + e[2] ** 2) * (1.085 + .05 * math.sin(math.pi * u)); T_.append(q(*(c + e)))
        helai(T_, r)


def bobot_bahu(m):
    """Baju dan rompi di atas dada mengikuti badan, bukan lengan, supaya bahu tidak terpelintir atau saling menembus."""
    asli, bw = m._bobot, m.U["bw"]
    def baru(p, V, T, TB):
        W, J = asli(p, V, T, TB)
        if p.nama not in ("baju", "rompi"): return W, J
        n = len(m.tl); D = np.zeros((len(V), n)); np.add.at(D, (np.arange(len(V))[:, None], J), W); u = np.clip((np.abs(V[:, 0]) - bw * .68) / (bw * .52), 0, 1); u = u * u * (3 - 2 * u)
        for sd, _ in SISI: a, h, b = m.ix[f"lengan_atas_{sd}"], m.ix[f"bahu_{sd}"], m.ix["badan"]; k = D[:, a] * (1 - u); D[:, a] -= k; D[:, h] += k * .35; D[:, b] += k * .65
        J = np.argsort(-D, 1)[:, :4]; W = np.take_along_axis(D, J, 1); W /= W.sum(1, keepdims=True); J[W == 0] = 0; return W, J
    m._bobot = baru


def buat():
    O3.rambut = rambut; m = O3.orang(dict(OPSI), bd=badan); bobot_bahu(m); return m
