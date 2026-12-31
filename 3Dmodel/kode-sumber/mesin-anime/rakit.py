# rakit.py - bagian + cat -> atlas tekstur, bayangan sudut (AO), kelopak mata & mulut (morph), proporsi tokoh
import time, io, copy; from dasar import *; import lukis as C; from lukis import rgb, lerp, garis_mata_, Y_MULUT; from bagian import ambil
import xatlas, numba, trimesh; from PIL import Image; from scipy import ndimage
@numba.njit
def raster(U, T, IDX, BR, t0, n):
    for t in range(len(T)):
        a, b, c = U[T[t, 0]], U[T[t, 1]], U[T[t, 2]]; D = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(D) < 1e-12: continue
        x0 = max(0, int(min(a[0], b[0], c[0]) - 1)); x1 = min(n - 1, int(max(a[0], b[0], c[0]) + 1)); y0 = max(0, int(min(a[1], b[1], c[1]) - 1)); y1 = min(n - 1, int(max(a[1], b[1], c[1]) + 1))
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                px, py = x + .5, y + .5; u = ((px - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (py - a[1])) / D; v = ((b[0] - a[0]) * (py - a[1]) - (px - a[0]) * (b[1] - a[1])) / D; w = 1 - u - v; m = min(u, v, w)
                if m >= -1e-4 or (m > -.08 and IDX[y, x] < 0): IDX[y, x] = t0 + t; BR[y, x, 0] = min(1, max(0, u)); BR[y, x, 1] = min(1, max(0, v))

def _jpg(im, q=88): f = io.BytesIO(); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(f, "JPEG", quality=q, subsampling=0 if q > 86 else 2); return f.getvalue()
def _ao(B, ns=56):
    from trimesh.ray.ray_pyembree import RayMeshIntersector
    MV = np.concatenate([b["V"] for b in B]); o = np.cumsum([0] + [len(b["V"]) for b in B]); MT = np.concatenate([b["T"] + i for b, i in zip(B, o)]); MN = np.concatenate([b["N"] for b in B]); mesh = trimesh.Trimesh(MV, MT, process=False); R = RayMeshIntersector(mesh); hit = np.zeros(len(MV)); GT = np.concatenate([np.full(len(b["T"]), bool(b.get("gantung"))) for b in B]); GV = np.concatenate([np.full(len(b["V"]), bool(b.get("gantung"))) for b in B])          # gantung=True: benda berayun (kepang, liontin) tidak meninggalkan bayangan tetap di baju
    for i in range(ns):
        u1, u2 = (i + .5) / ns, (i * .618034) % 1; r = math.sqrt(u1); loc = A(r * math.cos(TAU * u2), r * math.sin(TAU * u2), math.sqrt(1 - u1)); s = np.where(np.abs(MN[:, :1]) < .9, [[1, 0, 0]], [[0, 1, 0]]); s = np.cross(MN, s); s /= np.maximum(np.linalg.norm(s, axis=1, keepdims=True), 1e-9); bt = np.cross(MN, s); d = s * loc[0] + bt * loc[1] + MN * loc[2]; og = MV + MN * .0022; tr = R.intersects_first(og, d); ok = tr >= 0; D = np.full(len(MV), 9.0); c = mesh.triangles_center[tr[ok]]; D[ok] = np.linalg.norm(c - og[ok], axis=1); D[ok] = np.where(GT[tr[ok]] & ~GV[ok], 9.0, D[ok]); hit += np.clip(1 - D / .22, 0, 1) ** .6
    a = np.nan_to_num(1 - hit / ns, nan=.9)
    for b, i in zip(B, o): q = a[i:i + len(b["V"])]; b["ao"] = rapikan(q[:, None], b["T"], 2)[:, 0] if len(q) > 60 else q
def _kelopak():
    """kelopak mata (kedip) dan mulut terbuka: jaring kecil yang bersembunyi di balik kulit lalu maju saat morph = 1"""
    def z(xy):
        P = np.column_stack([xy, np.full(len(xy), .16)])
        for _ in range(70): P[:, 2] -= np.clip(TK.kulit(P), -.01, .02) * .85
        return P[:, 2]
    L = []; ar = lambda V, D, T: T if np.cross((V + D)[T[:, 1]] - (V + D)[T[:, 0]], (V + D)[T[:, 2]] - (V + D)[T[:, 0]])[:, 2].sum() > 0 else T[:, ::-1]
    for m, nm in ((0, "kedip_kanan"), (1, "kedip_kiri")):
        P_, Q_ = garis_mata_(m, 13); s_ = -1 if m == 0 else 1; lr = np.linspace(-1, 1, 13); at_ = P_ + np.stack([s_ * .0022 * lr, .0052 - .0010 * lr], 1); bw = Q_ + np.stack([s_ * .0020 * lr, np.full(13, -.0010)], 1); nn, nb = 13, 7; V0, D = [], []; a0 = np.column_stack([at_, z(at_) - .0007])
        for i in range(nb): xy = at_ + (bw - at_) * i / (nb - 1); V0.append(a0); D.append(np.column_stack([xy, z(xy) + .0017 + .0022 * math.sin(math.pi * i / (nb - 1))]) - a0)
        V0, D = np.concatenate(V0), np.concatenate(D); L.append(dict(morf=nm, jenis="kelopak", V=V0, D=D, T=ar(V0, D, kisi(nb, nn)))); V0, D = [], []
        for q, dz in ((-.0008, .0024), (.0012, .0030), (.0028, .0020)): xy = bw + A(0, -q + .0008) * np.sin(np.linspace(.25, math.pi - .1, nn))[:, None]; V0.append(a0); D.append(np.column_stack([xy, z(xy) + dz]) - a0)
        V0, D = np.concatenate(V0), np.concatenate(D); L.append(dict(morf=nm, jenis="bulu", V=V0, D=D, T=ar(V0, D, kisi(3, nn))))
    if TK.WAJAH.get("mulut"):                                             # mulut terbuka: rongga gelap, gigi atas, lidah
        nx, X = 15, np.linspace(-1, 1, 15); y0 = Y_MULUT; w0, w1 = .0100, .0135; at_ = lambda x: y0 + .0036 - .0014 * x ** 2; bw = lambda x: y0 + .0036 - .0190 * np.sqrt(np.clip(1 - np.abs(x) ** 2.4, 0, 1)) - .0014 * x ** 2; xy0 = np.column_stack([X * w0, np.full(nx, y0)]); a0 = np.column_stack([xy0, z(xy0) - .0030]); R_ = [("#5a1f26", 0), ("#ffffff", .06), ("#fff6ee", .24), ("#3a0f16", .27), ("#6a1c26", .52), ("#e07a78", .62), ("#d9686a", .90), ("#7a2a2e", 1)]
        V0, D, W = [], [], []
        for w, v in R_: xy = np.column_stack([X * w1, at_(X) + (bw(X) - at_(X)) * v]); V0.append(a0); D.append(np.column_stack([xy, z(xy) + .0020]) - a0); W.append(np.tile(rgb(w) ** 2.2, (nx, 1)))
        V0, D = np.concatenate(V0), np.concatenate(D); L.append(dict(morf="mulut_buka", jenis="mulut", V=V0, D=D, T=ar(V0, D, kisi(len(R_), nx)), warna=np.concatenate(W)))
        E_ = np.r_[X, X[::-1][1:-1]]; yy = np.r_[at_(X), bw(X[::-1])[1:-1]]; c = A(0, y0 - .008); P0 = np.column_stack([E_ * w1, yy]); n = len(P0); V0, D = [], []                   # garis bibir
        for q, dz in ((0, .0028), (.0015, .0024)): d_ = P0 - c; d_ /= np.linalg.norm(d_, axis=1, keepdims=True); xy = P0 + d_ * q; a1 = np.column_stack([E_ * w0, np.full(n, y0)]); a1 = np.column_stack([a1, z(a1) - .0030]); V0.append(a1); D.append(np.column_stack([xy, z(xy) + dz]) - a1)
        V0, D = np.concatenate(V0), np.concatenate(D); L.append(dict(morf="mulut_buka", jenis="bulu", V=V0, D=D, T=ar(V0, D, kisi(2, n, True))))
    return L

# ---------------------------------------------------------------- proporsi
def proporsi(D):
    """UKURAN -> geser sendi dan titik lewat bobot kulit; bagian yang bersambung tetap bersambung. kepala, kaki, badan, lengan, bahu, pinggul, tebal = pengali (1 = tubuh baku: tinggi 1,5 m, kepala 1/5,3 tubuh)."""
    u = {**dict(kepala=1, kaki=1, badan=1, lengan=1, bahu=1, pinggul=1, tebal=1), **{k: v for k, v in TK.UKURAN.items() if k != "tinggi"}}; S = {}; Q = {}
    def lurus(d, p, t): d = nrm(np.asarray(d, float)); return np.eye(3) * t + np.outer(d, d) * (p - t)
    for n in TL:
        if n == "akar": S[n] = np.eye(3)
        elif n in TK.KAKU: S[n] = np.eye(3)                              # benda kaku: pedang, sarung, kepang, zirah tidak ikut memanjang
        elif n == "pinggul": S[n] = np.diag([u["pinggul"], (u["badan"] + u["kaki"]) / 2, 1 + (u["pinggul"] - 1) * .5])
        elif n == "badan": S[n] = np.diag([u["bahu"], u["badan"], 1 + (u["bahu"] - 1) * .5])
        elif n == "kepala": S[n] = np.eye(3) * u["kepala"]
        elif n.startswith(("paha", "betis")): S[n] = np.diag([u["tebal"], u["kaki"], u["tebal"]])
        elif n.startswith("kaki_"): S[n] = np.eye(3)
        elif n.startswith("kain_"): S[n] = np.diag([u["pinggul"], u["kaki"], 1 + (u["pinggul"] - 1) * .5])
        elif n.startswith(("lengan_atas", "lengan_bawah")): S[n] = lurus(ARAH[n.split("_")[2]], u["lengan"], u["tebal"])
        elif n.startswith("tangan"): S[n] = np.eye(3)
        elif n.startswith("lengan_baju"): S[n] = np.eye(3) * u["lengan"]
        else: S[n] = S[INDUK[n]]
    yk = YA + (L - YA) * u["kaki"]; Q["akar"] = A(0, 0, 0); Q["pinggul"] = A(0, yk + (POS["pinggul"][1] - L) * S["pinggul"][1, 1], 0)
    for n in TL:
        if n not in Q: p = INDUK[n]; Q[n] = Q[p] + S[p] @ (POS[n] - POS[p])
    if any(abs(v - 1) > 1e-6 for v in u.values()):
        M = np.stack([S[n] for n in TL]); I = np.stack([np.linalg.inv(S[n]).T for n in TL]); P0, P1 = np.stack([POS[n] for n in TL]), np.stack([Q[n] for n in TL])
        def ubah(V, W): d = V[:, None] - P0[None]; return np.einsum("ij,ijk->ik", W, np.einsum("jkl,ijl->ijk", M, d) + P1[None])
        for b in D["B"]:
            O, X = [], []
            for i in range(0, len(b["V"]), 4000): q = slice(i, i + 4000); O.append(ubah(b["V"][q], b["W"][q])); N = np.einsum("ij,jkl,il->ik", b["W"][q], I, b["N"][q]); X.append(N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9))
            b["V"], b["N"] = np.concatenate(O), np.concatenate(X)
        for l in D["LID"]: l["V"] = Q["kepala"] + (l["V"] - POS["kepala"]) * u["kepala"]; l["D"] = l["D"] * u["kepala"]
        D["PEGAS"] = [(n, S[n] @ e, *r) for n, e, *r in TK.PEGAS]; D["KAIN"] = [(n, S[n] @ e, *r) for n, e, *r in TK.KAIN]
    D["POS"] = Q; tp = max(b["V"][:, 1].max() for b in D["B"] if b["nama"].startswith(("kulit", "rambut", "poni"))); D["skala"] = TK.UKURAN.get("tinggi", tp) / tp; D["tinggi"] = tp * D["skala"]; return D

# ---------------------------------------------------------------- utama
def _ganti(G, y, x, nm, c, e):
    for j, g_ in (TK.GANTI or {}).items(): G[j][0][y, x], G[j][1][y, x] = g_(nm, np.broadcast_to(np.asarray(c, float), (len(y), 3)), e)
def rakit(lihat=None):
    t0 = time.time(); B = TK.B; UK = TK.UK or (1024 if RINGAN else 2048)
    if not TK.RAMBUT: C.warna_rambut()
    if not TK.WAJAH: C.wajah()
    kurang = sorted({b["warna"] for b in B if b["tex"] == "kain" and b["warna"] not in TK.POLOS and b["warna"] not in TK.LUKIS})
    if kurang: raise SystemExit("PERBAIKI: warna belum diberi cat: " + ", ".join(kurang) + "  -> cat_polos(" + kurang[0] + '="#...") atau cat_kanvas / cat_fungsi')
    for b in B: b["W"] = lebarkan(b["W"]); b["W"] = b["W"] / b["W"].sum(1, keepdims=True)
    k = 0; y0, y1 = TK.RAMBUT["y0"], TK.RAMBUT["y1"]
    for b in B:                                                           # rambut: u = lajur per helai, v = tinggi
        if b["tex"] != "rambut": continue
        V = b["V"]
        if b["nama"] in ("rambut_dasar", "kepang"): u = np.abs(((np.degrees(np.arctan2(V[:, 0], V[:, 2])) / 45) % 2) - 1) * .8 + .1; kol = 3
        else: u = np.clip(b["uv"][:, 0], .02, .98); kol = k % 8; k += 1
        b["uv"] = np.stack([(kol + u) / 8, np.clip((y1 - V[:, 1] - (b["naik_warna"](V) if b.get("naik_warna") else 0)) / (y1 - y0), .003, .997)], 1)
    _ao(B)
    AT = [b for b in B if b["tex"] == "kain" and b["warna"] in TK.LUKIS]; IDX = np.full((UK, UK), -1, np.int32); BR = np.zeros((UK, UK, 2), np.float32); base = np.full((UK, UK, 3), .5, np.float32); pij = np.zeros((UK, UK, 3), np.float32); isi = 0; GT_ = {j: [base.copy(), pij.copy()] for j in (TK.GANTI or {})}                 # kostum ganti warna: gambar kain lain untuk jaring yang sama
    if AT:
        at = xatlas.Atlas(); [at.add_mesh((b["V"] * b["rapat"]).astype(np.float32), b["T"].astype(np.uint32), b["N"].astype(np.float32)) for b in AT]; co = xatlas.ChartOptions(); co.max_iterations = 2; co.normal_deviation_weight = 1.2; co.max_cost = 3.0; po = xatlas.PackOptions(); po.resolution = int(UK * .97); po.padding = 5; po.bilinear = True; po.create_image = False; at.generate(co, po); isi = at.utilization; nt = 0; sk = UK * .97 / max(at.width, at.height)
        for k, b in enumerate(AT):
            vm, idx, uv = at[k]; U = uv.copy(); U = (U * [at.width, at.height] if U.max() <= 1.001 else U) * sk; raster(U.astype(np.float64), idx.astype(np.int64), IDX, BR, nt, UK); nt += len(idx)
            for q in ("V", "N", "W", "ao", "uv2"):
                if b.get(q) is not None: b[q] = b[q][vm]
            b["T"] = idx.astype(int); b["uv"] = U / UK; b["TA"] = nt - len(idx)
        for b in AT:
            ys, xs = np.nonzero((IDX >= b["TA"]) & (IDX < b["TA"] + len(b["T"]))); t = IDX[ys, xs] - b["TA"]; br = BR[ys, xs].astype(float); w3 = np.stack([1 - br.sum(1), br[:, 0], br[:, 1]], 1); T = b["T"][t]; P = np.einsum("ij,ijk->ik", w3, b["V"][T]); N = np.einsum("ij,ijk->ik", w3, b["N"][T]); f = TK.LUKIS[b["warna"]]
            for i in range(0, len(P), 200000): q = slice(i, i + 200000); b["uvp"] = None if b.get("uv2") is None else np.einsum("ij,ijk->ik", w3[q], b["uv2"][T[q]]); h = f(P[q], N[q], b); c, e = h if isinstance(h, tuple) else (h, 0); base[ys[q], xs[q]] = c; pij[ys[q], xs[q]] = e; _ganti(GT_, ys[q], xs[q], b["warna"], c, e)
    kosong = IDX < 0
    if AT: dt, (iy, ix) = ndimage.distance_transform_edt(kosong, return_indices=True); base = base[iy, ix]; pij = np.where((dt < 12)[..., None], pij[iy, ix], 0); GT_ = {j: [x[iy, ix], np.where((dt < 12)[..., None], y[iy, ix], 0)] for j, (x, y) in GT_.items()}
    pal_ = {}; pakai = sorted({b["warna"] for b in B if b["tex"] == "kain" and b["warna"] not in TK.LUKIS}); sz = 12 if RINGAN else 24; hp = sz // 2; free = ndimage.minimum_filter(kosong.astype(np.uint8), sz + 6); taken = np.zeros_like(kosong); cand = np.argwhere(free)[::97]
    for nm in pakai:                                                      # petak warna polos di sela atlas; petak lebar supaya warna tidak bocor saat jauh
        for y, x in cand:
            if min(y, x) < sz or max(y, x) > UK - sz or taken[max(0, y - sz):y + sz, max(0, x - sz):x + sz].any(): continue
            q = np.s_[y - hp:y + hp + 1, x - hp:x + hp + 1]; cp_, ep_ = rgb(TK.POLOS[nm]), TK.PIJAR.get(nm, (0, 0, 0)); base[q], pij[q] = cp_, ep_; taken[q] = True; [(GT_[j][0].__setitem__(q, np.asarray(g_(nm, cp_[None], 0)[0])[0]), GT_[j][1].__setitem__(q, ep_)) for j, g_ in (TK.GANTI or {}).items()]; pal_[nm] = ((x + .5) / UK, (y + .5) / UK); break
    assert len(pal_) == len(pakai), "palet warna tidak muat: kecilkan rapat salah satu bagian bermotif"
    for b in B:
        if b["warna"] in pal_ and b["tex"] == "kain": b["uv"] = np.tile(pal_[b["warna"]], (len(b["V"]), 1))
        a = np.ones(len(b["V"])) if TK.KILAP.get(b["warna"]) == "cahaya" else sst(b["ao"], .02, .86); q = lerp(A(.80, .60, .64) if b["tex"] == "wajah" or b["warna"].startswith("kulit") else A(.34, .33, .50), np.ones(3), a); m = TK.MOD[b["warna"]](b["V"], b["N"]) if b["warna"] in TK.MOD else 1.0; b["cv"] = np.concatenate([np.clip(q * m, 0, 1), np.ones((len(b["V"]), 1))], 1)
        if callable(b.get("tanpa_garis")): b["tanpa_garis"] = b["tanpa_garis"](b["V"])                 # lipatan dalam siku dan sejenisnya: tanpa garis tepi
        if callable(b.get("skala_garis")): b["skala_garis"] = b["skala_garis"](b["V"])                 # pengali tebal garis tepi per titik
        for x in [x for x in b if x not in ("nama", "V", "T", "N", "W", "uv", "cv", "tex", "warna", "garis", "tanpa_garis", "skala_garis")]: b.pop(x)
    LID = _kelopak(); K = TK.WAJAH["K"].beku(); wim = np.asarray(Image.fromarray((K.im[0] * 255).astype(np.uint8)).resize((1024, 1024), 3)) / 255; pk = np.asarray(Image.fromarray((np.clip(pij, 0, 1) * 255).astype(np.uint8)).resize((512, 512) if RINGAN else (1024, 1024), 1)) / 255; rm = TK.RAMBUT["im"]
    TX = dict(kain=_jpg(base, 92 if TK.UK else 82 if RINGAN else 87), pijar=_jpg(pk, 82), wajah=_jpg(wim, 80 if RINGAN else 90), rambut=_jpg(rm[::2, ::2] if RINGAN else rm, 86))
    kecil_ = lambda x: _jpg(np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8)).resize((512, 512) if RINGAN else (1024, 1024), 1)) / 255, 82); TXG = {j: (_jpg(x, 92 if TK.UK else 86), kecil_(y)) for j, (x, y) in GT_.items()}
    if lihat: Image.open(io.BytesIO(TX["kain"])).save(lihat)
    kl = TK.WAJAH["kulit"]; D = dict(B=B, TX=TX, TXG=TXG, LID=LID, KILAP=dict(TK.KILAP), WAJAH={k: v for k, v in TK.WAJAH.items() if k != "K"}, EFEK=dict(TK.EFEK), TL=list(TL), INDUK=dict(INDUK), PEGAS=list(TK.PEGAS), KAIN=list(TK.KAIN), BATAS=dict(TK.BATAS), TEGAK=set(TK.TEGAK), topeng=TK.topeng, GENGGAM=dict(TK.GENGGAM), PUTAR=dict(TK.PUTAR)); proporsi(D); print(f"bentuk: {sum(len(b['T']) for b in B)} segitiga, atlas terisi {isi:.0%}, tinggi {D['tinggi']:.2f} m, {time.time() - t0:.0f} dtk"); return D
