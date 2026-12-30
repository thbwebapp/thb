# rakit.py - bentuk + lukisan -> atlas tekstur, bayangan sudut (AO), kelopak mata; hasil disimpan di rakit.pkl
import pickle, time, io, sys; from dasar import *; from dasar import _poli2; import cat as C, bentuk as BB; from cat import rgb, lerp, R2; import xatlas, numba, trimesh; from PIL import Image; from scipy import ndimage
t0 = time.time(); B = BB.B; UK = 1024 if RINGAN else 2048; PKL = 'rakit_ringan.pkl' if RINGAN else 'rakit.pkl'
POLOS = dict(rongga="#12070d", gigi="#62c9bd", hitam="#1b1c22", emas_tua="#7d5f3e", juban="#f1f1f6", rok="#3a3f4b", dalam="#1c4a55", putih="#ecedf4", obiage="#5fb3a2", tali_obi="#69a892", rumbai="#3f938a", tali_lentera="#9c927a", emas="#a98848", cahaya="#fff0b0", rumbai_emas="#a89058", ketat="#2a8078", pelindung="#22626c", tali_kaki="#a0937b", kulit_tubuh="#fae3d6", sandal="#4a362d", tali_sandal="#349289", kuku="#20707a", permata="#46cfd0")
PJ = dict(cahaya=(1.0, .80, .36), gigi=(.04, .20, .18), permata=(.02, .10, .10))
ATLAS = ("haori", "kimono_atas", "kimono_bawah", "kerah", "obi", "pita", "topeng")
# ---- pisahkan bagian dalam haori dan rongga mulut
def ambil(b, m, **x): T = b["T"][m]; u, r = np.unique(T, return_inverse=True); q = {**b, **x}; q.update(V=b["V"][u], N=b["N"][u], W=b["W"][u], T=r.reshape(-1, 3), uv=None if b["uv"] is None else b["uv"][u]); q.pop("dalam", None); return q
L = []
for b in B:
    if b["nama"] == "haori": m = b["dalam"][b["T"]].sum(1) == 3; L += [ambil(b, ~m), ambil(b, m, nama="haori_dalam", warna="dalam", garis=0)]; b["dalam"] = None
    elif b["nama"] == "kulit":
        c = b["V"][b["T"]].mean(1); m = (BB.tengkorak(c) < -.004) & (c[:, 1] < 1.2755) & (c[:, 2] > -.01); L += [ambil(b, m, nama="rongga", warna="rongga", tex="kain", garis=0)]; b = ambil(b, ~m); c = b["V"][b["T"]].mean(1); bl_ = c[:, 2] < -.004
        for q, s in ((ambil(b, ~bl_), 0), (ambil(b, bl_, nama="kulit_blk"), 1)): V = q["V"]; q["uv"] = np.stack([(V[:, 0] + .13) / .26 if not s else np.full(len(V), .02), (1.435 - np.clip(V[:, 1], 1.157, 1.433)) / .28], 1); L.append(q)
    else: L.append(b)
B = L
# ---- rambut: u memakai lajur per helai, v = tinggi
k = 0
for b in B:
    if b["tex"] == "rambut":
        V = b["V"]
        if b["nama"] in ("rambut_dasar", "kepang"): u = np.abs(((np.degrees(np.arctan2(V[:, 0], V[:, 2])) / 45 * 1.0) % 2) - 1) * .8 + .1; kol = 3
        else: u = np.clip(b["uv"][:, 0], .02, .98); kol = k % 8; k += 1
        b["uv"] = np.stack([(kol + u) / 8, np.clip((1.52 - V[:, 1]) / .36, .003, .997)], 1)
# ---- AO
MV = np.concatenate([b["V"] for b in B]); o = np.cumsum([0] + [len(b["V"]) for b in B]); MT = np.concatenate([b["T"] + i for b, i in zip(B, o)]); MN = np.concatenate([b["N"] for b in B]); mesh = trimesh.Trimesh(MV, MT, process=False)
from trimesh.ray.ray_pyembree import RayMeshIntersector
R = RayMeshIntersector(mesh); rg = np.random.default_rng(3); ns = 56; hit = np.zeros(len(MV)); f = np.argsort(rg.random(ns))
for i in range(ns):
    u1, u2 = (i + .5) / ns, (i * .618034) % 1; r = math.sqrt(u1); loc = A(r * math.cos(TAU * u2), r * math.sin(TAU * u2), math.sqrt(1 - u1)); s = np.where(np.abs(MN[:, :1]) < .9, [[1, 0, 0]], [[0, 1, 0]]); s = np.cross(MN, s); s /= np.linalg.norm(s, axis=1, keepdims=True); bt = np.cross(MN, s); d = s * loc[0] + bt * loc[1] + MN * loc[2]; og = MV + MN * .0022; tr = R.intersects_first(og, d); ok = tr >= 0; D = np.full(len(MV), 9.0); c = mesh.triangles_center[tr[ok]]; D[ok] = np.linalg.norm(c - og[ok], axis=1); hit += np.clip(1 - D / .22, 0, 1) ** .6
AO = np.nan_to_num(1 - hit / ns, nan=.9)
for b, i in zip(B, o):
    a = AO[i:i + len(b["V"])]; E_ = b["T"]; 
    if len(a) > 60: a = rapikan(a[:, None], E_, 2)[:, 0]
    b["ao"] = a
print("AO", round(time.time() - t0)); 
# ---- atlas
AT = [b for b in B if b["warna"] in ATLAS]; at = xatlas.Atlas()
for b in AT: at.add_mesh((b["V"] * b["rapat"]).astype(np.float32), b["T"].astype(np.uint32), b["N"].astype(np.float32))
co = xatlas.ChartOptions(); co.max_iterations = 2; co.normal_deviation_weight = 1.2; co.max_cost = 3.0; po = xatlas.PackOptions(); po.resolution = UK; po.padding = 5; po.bilinear = True; po.create_image = False; at.generate(co, po); print("atlas", at.width, at.height, at.atlas_count, "isi %.2f" % at.utilization, round(time.time() - t0))
IDX = np.full((UK, UK), -1, np.int32); BR = np.zeros((UK, UK, 2), np.float32)
@numba.njit(cache=True)
def raster(U, T, IDX, BR, t0, n):
    for t in range(len(T)):
        a, b, c = U[T[t, 0]], U[T[t, 1]], U[T[t, 2]]; D = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(D) < 1e-12: continue
        x0 = max(0, int(min(a[0], b[0], c[0]) - 1)); x1 = min(n - 1, int(max(a[0], b[0], c[0]) + 1)); y0 = max(0, int(min(a[1], b[1], c[1]) - 1)); y1 = min(n - 1, int(max(a[1], b[1], c[1]) + 1))
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                px, py = x + .5, y + .5; u = ((px - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (py - a[1])) / D; v = ((b[0] - a[0]) * (py - a[1]) - (px - a[0]) * (b[1] - a[1])) / D; w = 1 - u - v; m = min(u, v, w)
                if m >= -1e-4 or (m > -.08 and IDX[y, x] < 0): IDX[y, x] = t0 + t; BR[y, x, 0] = min(1, max(0, u)); BR[y, x, 1] = min(1, max(0, v))
TT, TP = [], []; nt = 0; sk = UK / max(at.width, at.height)
for k, b in enumerate(AT):
    vm, idx, uv = at[k]; U = uv.copy(); U = U * [at.width, at.height] if U.max() <= 1.001 else U; U = U * sk; raster(U.astype(np.float64), idx.astype(np.int64), IDX, BR, nt, UK); TT.append(vm[idx]); TP += [k] * len(idx); nt += len(idx)
    for q in ("V", "N", "W", "ao"): b[q] = b[q][vm]
    b["T"] = idx.astype(int); b["uv"] = U / UK; b["TA"] = nt - len(idx)
TP = np.array(TP); base = np.zeros((UK, UK, 3), np.float32); pij = np.zeros((UK, UK, 3), np.float32); print("raster", round(time.time() - t0))
K = dict(haori_depan=C.haori_depan(), haori_blk=C.haori_belakang(), ka=C.kimono_a(), kb=C.kimono_b(), obi=C.obi_(), pita=C.pita_(), topeng=C.topeng_())
def grs(d, r=.0007): return np.clip(1 - np.abs(d) / r, 0, 1)                                       # garis tipis di d = 0
for k, b in enumerate(AT):
    ys, xs = np.nonzero((IDX >= b["TA"]) & (IDX < b["TA"] + len(b["T"]))); t = IDX[ys, xs] - b["TA"]; br = BR[ys, xs].astype(float); w3 = np.stack([1 - br.sum(1), br[:, 0], br[:, 1]], 1); T = b["T"][t]; P = np.einsum("ij,ijk->ik", w3, b["V"][T]); N = np.einsum("ij,ijk->ik", w3, b["N"][T]); w = b["warna"]; e = np.zeros((len(P), 3)); x, y, z = P.T
    if w == "haori":
        dp = sst(N[:, 2], -.30, .30); c = lerp(K["haori_blk"].contoh(-x, y), K["haori_depan"].contoh(x, y), dp); e = lerp(K["haori_blk"].contoh(-x, y, 1), K["haori_depan"].contoh(x, y, 1), dp); d = np.concatenate([BB.bukaan(q) for q in np.array_split(P, 8)]); m = (d < .030) & ((np.abs(x) < .20)); c = np.where(m[:, None], c * 1.10 + .012, c); c = lerp(c, rgb("#0b2733"), .85 * grs(d - .030, .0010)); c = lerp(c, rgb("#0b2733"), .35 * grs(d - .0155, .0009)); h = y - BB.hem_haori(P); c = lerp(c, rgb("#0b2733"), .5 * grs(h - .010, .0009) * (np.abs(x) < .24))
    elif w == "kimono_atas": c, e = K["ka"].contoh(np.where(z > 0, x, -.2), y), K["ka"].contoh(np.where(z > 0, x, -.2), y, 1)
    elif w == "kerah": d = b["sisi"](P) + b["ins"]; c = np.tile(rgb("#38336f"), (len(P), 1)) * (1 - .25 * sst(d, .024, .036))[:, None]; q = (d < .0052) & (z > -.03); c[q] = rgb("#58b3a4"); q2 = (z <= -.03) & (y > BB.tinggi_kerah(P, 1.170) - .0045); c[q2] = rgb("#58b3a4"); c = lerp(c, rgb("#15132f"), .9 * grs(d - .0052, .0008) * (z > -.03))
    elif w == "kimono_bawah":
        th = np.arctan2(x, z - .002); u = th * .17; c, e = K["kb"].contoh(u, y), K["kb"].contoh(u, y, 1); hm = np.interp(.178 * np.sin(th), BB._hx, BB._hy) * sst(np.cos(th), -.2, .25) + .560 * (1 - sst(np.cos(th), -.2, .25)); h = y - hm; luar_ = np.einsum("ij,ij->i", N, np.stack([x, 0 * x, z], 1)) > 0; f = sst(-h, -.075, -.004) * .75; c = lerp(c, rgb("#9cc2ae"), f * .62); c = np.where((h < .0085)[:, None], c * .55 + rgb("#b9d3b4") * .45, c); c = lerp(c, rgb("#1a2440"), .9 * grs(h - .0090, .0009)); c = np.where(luar_[:, None], c, rgb("#26284f")); e = e * luar_[:, None]
    elif w == "obi": c = K["obi"].contoh(np.where(z > 0, x, -x), y)
    elif w == "pita": c = K["pita"].contoh(-x, y)
    elif w == "topeng":
        c, e = K["topeng"].contoh(np.arctan2(x, z) * .098, y), K["topeng"].contoh(np.arctan2(x, z) * .098, y, 1); d = np.concatenate([BB.mulut2(q[:, 0], q[:, 1]) for q in np.array_split(P, 4)]); fr = z > .05; g = (d > .0002) & (d < BB.LIP) & fr; c[g] = lerp(rgb("#c9a257"), rgb("#8d6a33"), sst(np.abs(d[g] / BB.LIP - .45), 0, .6)); c = lerp(c, rgb("#0a0a0d"), .9 * grs(d - BB.LIP - .0004, .0007) * fr); c[(d <= .0002) & fr] = rgb("#0d1a1e"); e[g | (d < .001) & fr] = 0
    base[ys, xs] = c; pij[ys, xs] = e
kosong = IDX < 0; _, (iy, ix) = ndimage.distance_transform_edt(kosong, return_indices=True); base = base[iy, ix]; dt = ndimage.distance_transform_edt(kosong); pij = np.where((dt < 12)[..., None], pij[iy, ix], 0)
# palet warna polos: cari petak kosong di pojok atlas
n = len(POLOS); sz = 12 if RINGAN else 24; hp = sz // 2; free = ndimage.minimum_filter(kosong.astype(np.uint8), sz + 6); pal_, taken = {}, np.zeros_like(kosong)
cand = np.argwhere(free); 
for nm, w in POLOS.items():
    for y, x in cand[::97]:
        if min(y, x) < sz or max(y, x) > UK - sz or taken[max(0, y - sz):y + sz, max(0, x - sz):x + sz].any(): continue
        base[y - hp:y + hp + 1, x - hp:x + hp + 1] = rgb(w); pij[y - hp:y + hp + 1, x - hp:x + hp + 1] = PJ.get(nm, (0, 0, 0)); taken[y - hp:y + hp + 1, x - hp:x + hp + 1] = True; pal_[nm] = ((x + .5) / UK, (y + .5) / UK); break
assert len(pal_) == n, "palet tidak muat"
for b in B:
    if b["warna"] in POLOS and b["tex"] == "kain": b["uv"] = np.tile(pal_[b["warna"]], (len(b["V"]), 1))
# ---- warna titik: AO + gradasi bagian polos
for b in B:
    a = b["ao"]; V = b["V"]; w = b["warna"]; a = sst(a, .02, .86) if w not in ("cahaya",) else np.ones(len(V)); q = lerp(A(.34, .33, .50), np.ones(3), a); m = np.ones((len(V), 3))
    if w == "pelindung": m = lerp(A(.72, .82, .90), A(1.18, 1.12, 1.08), sst(V[:, 1], .11, .33))
    elif w == "ketat": m = lerp(A(.95, 1, 1), A(.62, .72, .78), sst(V[:, 1], .42, .50)); m = lerp(m, A(1.0, .15, .27), sst(V[:, 1], .485, .515))                  # celana pendek gelap di balik rok
    elif w == "rok": m = lerp(A(1.15, 1.18, 1.24), A(.72, .72, .80), sst(V[:, 1], .45, .62))
    elif w == "kulit_tubuh": s_ = np.max([(V - SENDI[k][2]) @ ARAH[k] for k in ARAH], 0); m = np.where((V[:, 1] > .3)[:, None], lerp(np.ones(3), A(1, .86, .82), sst(s_, .07, .115)), lerp(A(1, .90, .87), np.ones(3), sst(V[:, 1], .035, .065)))
    elif w == "sandal": m = np.where((V[:, 1] > .0275)[:, None], A(1.45, 1.35, 1.25), A(.85, .82, .82))
    elif w == "permata": m = lerp(A(.35, .72, .80), A(1.5, 1.25, 1.2), sst(b["N"] @ A(.2, .75, .55), -.7, .9))
    elif w in ("rumbai", "rumbai_emas"): m = np.tile((.88 + .16 * np.cos(9 * np.arctan2(b["N"][:, 0], b["N"][:, 2])))[:, None], (1, 3))
    b["cv"] = np.concatenate([np.clip(q * m, 0, 1), np.ones((len(V), 1))], 1); b.pop("sisi", None); b.pop("dalam", None); b.pop("ao")
# ---- kelopak mata (morph kedip)
def z_muka(xy):
    P = np.column_stack([xy, np.full(len(xy), .16)])
    for _ in range(70): P[:, 2] -= np.clip(BB.kulit(P), -.01, .02) * .85
    return P[:, 2]
LID = []
for m, nm in ((0, "kanan"), (1, "kiri")):
    f = (lambda q: [R2(*p) for p in q]) if not m else (lambda q: [R2(1072 - x, y - 1) for x, y in q]); nn = 13; at_ = lengkung(np.array([[*p, 0] for p in f([(491, 499), (478, 467), (456, 448), (428, 442), (400, 447), (376, 460), (360, 468)])]), nn)[:, :2]; bw = lengkung(np.array([[*p, 0] for p in f([(491, 501), (472, 514), (445, 520), (415, 518), (390, 507), (374, 492), (360, 472)])]), nn)[:, :2]; nb = 7; V0, D = [], []
    for i in range(nb): xy = at_ + (bw - at_) * i / (nb - 1); a0 = np.column_stack([at_, z_muka(at_) - .0025]); a1 = np.column_stack([xy, z_muka(xy) + .0011 + .0012 * math.sin(math.pi * i / (nb - 1))]); V0.append(a0); D.append(a1 - a0)
    V0, D = np.concatenate(V0), np.concatenate(D); T = kisi(nb, nn); f_ = np.cross((V0 + D)[T[:, 1]] - (V0 + D)[T[:, 0]], (V0 + D)[T[:, 2]] - (V0 + D)[T[:, 0]]); T = T if f_[:, 2].sum() > 0 else T[:, ::-1]; LID.append(dict(sisi=nm, jenis="kelopak", V=V0, D=D, T=T))
    V0, D = [], []
    for g, dz in ((-.0010, .0016), (.0014, .0022), (.0034, .0012)): xy = bw + A(0, -g + .0008) * np.sin(np.linspace(.25, math.pi - .1, nn))[:, None]; a0 = np.column_stack([at_, z_muka(at_) - .0025]); V0.append(a0); D.append(np.column_stack([xy, z_muka(xy) + dz]) - a0)
    V0, D = np.concatenate(V0), np.concatenate(D); T = kisi(3, nn); T = T if (np.cross((V0 + D)[T[:, 1]] - (V0 + D)[T[:, 0]], (V0 + D)[T[:, 2]] - (V0 + D)[T[:, 0]])[:, 2].sum() > 0) else T[:, ::-1]; LID.append(dict(sisi=nm, jenis="bulu", V=V0, D=D, T=T))
def jpg(im, q=88): f = io.BytesIO(); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(f, "JPEG", quality=q, subsampling=0 if q > 86 else 2); return f.getvalue()
wj = C.wajah_(); wim = np.asarray(Image.fromarray((wj.im[0] * 255).astype(np.uint8)).resize((1024, 1024), 3)) / 255; pk = np.asarray(Image.fromarray((np.clip(pij, 0, 1) * 255).astype(np.uint8)).resize((512, 512) if RINGAN else (1024, 1024), 1)) / 255
TX = dict(kain=jpg(base, 82 if RINGAN else 87), pijar=jpg(pk, 82), wajah=jpg(wim, 80 if RINGAN else 90), rambut=jpg(C.rambut_()[::2, ::2] if RINGAN else C.rambut_(), 86)); print({k: len(v) // 1024 for k, v in TX.items()})
Image.open(io.BytesIO(TX["kain"])).save("atlas.jpg"); Image.open(io.BytesIO(TX["pijar"])).save("atlas_pijar.jpg")
for b in B: b.update({k: None for k in ("uv2",) if k in b})
pickle.dump(dict(B=B, POS=POS, TX=TX, LID=LID, PAL=pal_), open(PKL, "wb")); print("segitiga", sum(len(b["T"]) for b in B), "titik", sum(len(b["V"]) for b in B), round(time.time() - t0), "dtk")
