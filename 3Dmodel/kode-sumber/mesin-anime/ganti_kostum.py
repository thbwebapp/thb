# ganti_kostum.py - satu tokoh, banyak kostum dalam satu GLB: rangka, gerakan, wajah, dan jurus dipakai bersama; kostum ganti warna berbagi jaring yang sama, kostum bentuk baru membawa jaring dan tulang kainnya sendiri
# Pakai: tulis kostum.py di folder tokoh berisi KOSTUM = [dict(id, nama, ganti=[(warna asal, warna baru), ...]) | dict(id, nama, bentuk=fungsi)], lalu  anime.py kostum tokoh.py -o hasil
from dasar import *; import lukis as C; from lukis import rgb, lerp
_M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]]); _M2 = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]]); _I1, _I2 = np.linalg.inv(_M1), np.linalg.inv(_M2)
_li = lambda c: np.where(c <= .04045, c / 12.92, ((np.maximum(c, 0) + .055) / 1.055) ** 2.4); _sr = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
def oklab(c): return np.cbrt(np.maximum(_li(np.asarray(c, float)) @ _M1.T, 0)) @ _M2.T
def dari_oklab(l): return np.clip(_sr(((l @ _I2.T) ** 3) @ _I1.T), 0, 1)
def ganti_warna(pasangan, lebar=.085, kecuali=(), hanya=None, kulit=()):
    """[(hex asal, hex baru), ...] -> fungsi(nama cat, warna, pijar). Tiap titik mengikuti warna asal yang paling mirip (rona lebih berat daripada terang), jadi lipatan, bayangan, dan motif tetap ada; warna yang jauh dari semua daftar (kulit, logam yang tidak disebut) tidak berubah"""
    l0 = oklab(np.array([rgb(a) for a, _ in pasangan]))
    if not ((l0[:, 0] > .78) & (np.hypot(l0[:, 1], l0[:, 2]) < .035)).any(): pasangan = list(pasangan) + [("#f2eee8", "#f2eee8"), ("#d2ccc6", "#d2ccc6")]                  # putih dan krem tetap putih bila tidak disebut
    A0 = oklab(np.array([rgb(a) for a, _ in pasangan])); B0 = oklab(np.array([rgb(b) for _, b in pasangan])); bt = np.array([.42, 1.0, 1.0]); kul = oklab(rgb(TK.WAJAH["kulit"])[None])[0] if TK.WAJAH.get("kulit") else None
    def ubah(c):
        l = oklab(c); D = np.sqrt((((l[:, None] - A0[None]) * bt) ** 2).sum(2)); w = np.exp(-(D / lebar) ** 2) + 1e-12; S_ = w.sum(1); w = (w / S_[:, None]) ** 1.6; w = w / w.sum(1, keepdims=True); k = np.clip(D.min(1) / lebar, 0, 9); k = np.where(k < 1.25, 1.0, np.clip(1 - (k - 1.25) / .9, 0, 1)); rl = np.clip(l[:, 0], .02, 1)[:, None] / np.clip(A0[None, :, 0], .08, 1); L_ = (w * B0[None, :, 0] * np.where(rl < 1, rl, 1 + (rl - 1) * .6)).sum(1); sk = np.clip(rl, .35, 1.25); ab = (w[..., None] * (B0[None, :, 1:] * sk[..., None] + (l[:, None, 1:] - A0[None, :, 1:] * np.clip(rl, .5, 1.2)[..., None]) * .35)).sum(1)
        return dari_oklab(np.column_stack([l[:, 0] * (1 - k) + L_ * k, l[:, 1:] * (1 - k[:, None]) + ab * k[:, None]]))
    def f(nama, c, e):
        if nama in kecuali or (hanya and nama not in hanya) or nama in ("kulit", "kulit_tubuh"): return c, e
        c = np.atleast_2d(c); h = np.concatenate([ubah(c[i:i + 100000]) for i in range(0, len(c), 100000)]) if len(c) else c; e2 = e
        if kul is not None and (nama.startswith(("tangan", "kulit_")) or nama in kulit): l = oklab(c); q = np.clip(l[:, 0] / kul[0], .3, 1.1)[:, None]; ks = 1 - np.clip((np.hypot(*(l[:, 1:] - kul[1:] * q).T) - .020) / .012, 0, 1); ks = ks * (l[:, 0] > .48); h = lerp(h, c, ks)                  # kulit yang ikut tergambar pada sarung tangan atau dada terbuka tidak berubah
        if isinstance(e, np.ndarray) and e.ndim == 2:                      # titik yang menyala: kulit dibiarkan, garis menyala ikut berganti rona
            nyala = e.max(1) > .02; l = oklab(np.clip(c + e * .5, 0, 1)); ks = nyala & (np.hypot(*(l[:, 1:] - kul[1:]).T) < .045) & (l[:, 0] > .45) if kul is not None else nyala & False; h[ks] = c[ks]; g_ = nyala & ~ks; e2 = e.copy()
            if g_.any(): m = e[g_].max(1, keepdims=True); e2[g_] = ubah(np.clip(e[g_] / m, 0, 1)) * m
        return h, e2
    return f

def muat_kostum(f):
    """daftar KOSTUM dari kostum.py di folder tokoh"""
    import importlib, os, sys; p = os.path.join(os.path.dirname(os.path.abspath(f)), "kostum.py")
    if not os.path.exists(p): raise SystemExit("PERBAIKI: belum ada kostum.py di folder tokoh")
    return importlib.import_module("kostum").KOSTUM
def rakit_kostum(m, f, k):
    """bentuk kostum ke-k -> D. k = 0: tampilan asli sekaligus semua kostum ganti warna (jaring sama, hanya gambar kain berbeda)"""
    import rakit; L_ = muat_kostum(f); TK.UK = 1024 if k == 0 else 1280
    if k == 0: TK.UK = 1280; TK.GANTI = {j + 1: ganti_warna(q["ganti"], q.get("lebar", .085), q.get("kecuali", ()), q.get("hanya"), q.get("kulit", ())) for j, q in enumerate(L_) if q.get("ganti")}; m.bentuk()
    else: L_[k - 1]["bentuk"]()
    return rakit.rakit(f"/tmp/atlas_{k}.jpg")
def gabung_rangka(DD):
    """satukan tulang semua kostum: tulang yang sama dipakai bersama, tulang kain milik kostum tertentu ditambahkan (nama__k bila bentrok). DD = {k: D}. Mengembalikan D gabungan dan peta nama tulang tiap kostum"""
    D = dict(DD[0]); D["TL"] = list(D["TL"]); D["INDUK"] = dict(D["INDUK"]); D["POS"] = dict(D["POS"]); D["PEGAS"], D["KAIN"], D["TEGAK"], D["BATAS"] = list(D["PEGAS"]), list(D["KAIN"]), set(D["TEGAK"]), dict(D["BATAS"]); peta = {}
    for k, E in DD.items():
        if k == 0: continue
        nm = {}
        for n in E["TL"]:
            p = E["INDUK"][n]; p2 = nm.get(p, p); sama = n in D["TL"] and D["INDUK"][n] == p2 and np.abs(np.asarray(D["POS"][n]) - E["POS"][n]).max() < 2e-3
            if sama: nm[n] = n; continue
            q = n if n not in D["TL"] else f"{n}__{k}"; nm[n] = q; D["TL"].append(q); D["INDUK"][q] = p2; D["POS"][q] = E["POS"][n]
            for L_ in ("PEGAS", "KAIN"): D[L_] += [(q, *x[1:]) for x in E[L_] if x[0] == n]
            if n in E["TEGAK"]: D["TEGAK"].add(q)
            if n in E["BATAS"]: a, *r = E["BATAS"][n]; D["BATAS"][q] = (nm.get(a, a), *r)
        peta[k] = nm
    return D, peta
def bobot_gabung(b, nm, TLk, IXg, n):
    W = np.zeros((len(b["V"]), n)); [W.__setitem__((slice(None), IXg[nm[t]]), W[:, IXg[nm[t]]] + b["W"][:, i]) for i, t in enumerate(TLk) if i < b["W"].shape[1]]; return W
def tubuh_kostum(DD, D, peta, nama, L_):
    """satu GLB berisi semua kostum. Simpul 'bersama' = kepala dan rambut; 'kostum_0' = asli; 'kostum_k' = kostum bentuk baru. Pemilihan lewat KHR_materials_variants (varian 0 = Asli): kostum yang tidak dipilih memakai bahan tak tampak, jadi pembaca glTF mana pun menampilkan tampilan asli"""
    from tulis import GLB, simpul_tulang; import glb as G_
    G_.BULU[0] = D["WAJAH"].get("garis_mata", G_.BULU[0]); g = GLB(nama, D["skala"]); sk = simpul_tulang(g); [g.node[IX[n]].update(scale=[1e-4] * 3) for n, f in TK.SKALA.items() if not f(0)]; M0 = G_.bahan_semua(g, D["TX"]); g.ext.add("KHR_materials_variants"); g.varian = ["Asli"] + [q["nama"] for q in L_]; nV = len(g.varian)
    tak = g.bahan("tak_tampak", warna=(1, 1, 1, 0), kasar=1); g.mat[tak].update(alphaMode="MASK", alphaCutoff=.5); bentuk = [k for k in DD if k]; ganti = [j for j in range(1, nV) if j not in DD]
    def kembar(M, tx):                                                     # bahan yang sama dengan gambar kain lain
        import copy; tk, tp = g.gambar(tx["kain"]), g.gambar(tx["pijar"]); R = {}
        for q in ("kain", "tipis", "licin", "kilap"):
            m = copy.deepcopy(g.mat[M[q]]); m["pbrMetallicRoughness"]["baseColorTexture"] = dict(index=tk); "emissiveTexture" in m and m.update(emissiveTexture=dict(index=tp)); g.mat.append(m); R[q] = len(g.mat) - 1
        return {**M, **R}
    MG = {j: kembar(M0, dict(kain=D["TXG"][j][0], pijar=D["TXG"][j][1])) for j in ganti}; MK = {k: kembar(M0, DD[k]["TX"]) for k in bentuk}
    def kunci(b): return (b["nama"], len(b["V"]), len(b["T"]), round(float(np.abs(b["V"]).sum()), 2), round(float(b["uv"].sum()), 1) if b["tex"] != "kain" else -1)
    ada = {k: {kunci(b) for b in E["B"] if b["tex"] != "kain"} for k, E in DD.items()}; sama = set.intersection(*ada.values()) if len(ada) > 1 else set(); n = len(D["TL"]); IXg = {t: i for i, t in enumerate(D["TL"])}
    def prim_(B, M, kil, nm, TLk, var):
        P = []; Gr = {}
        for b in B: Gr.setdefault("wajah" if b["tex"] == "wajah" else "rambut" if b["tex"] == "rambut" else kil.get(b["warna"], "kain"), []).append(b)
        for m, X in Gr.items():
            c, s_ = [], 0; GG = []
            for b in X:
                if c and s_ + len(b["V"]) > 65000: GG.append(c); c, s_ = [], 0
                c.append(b); s_ += len(b["V"])
            for c in GG + [c]: o = np.cumsum([0] + [len(b["V"]) for b in c]); P.append(var(g.prim(np.concatenate([b["V"] for b in c]), np.concatenate([b["N"] for b in c]), np.concatenate([b["T"] + i for b, i in zip(c, o)]), M[m], None if m == "cahaya" else np.concatenate([b["uv"] for b in c]), np.concatenate([bobot_gabung(b, nm, TLk, IXg, n) for b in c]), warna=np.concatenate([b["cv"] for b in c])), m))
        VV, TT, WW, o = [], [], [], 0
        for b in B:
            if b["garis"]: V, T, W = G_.selubung(b); VV.append(V); TT.append(T[:, ::-1] + o); WW.append(bobot_gabung(dict(V=V, W=W), nm, TLk, IXg, n)); o += len(V)
        if VV: P.append(var(g.prim(np.concatenate(VV), None, np.concatenate(TT), M["garis"], W=np.concatenate(WW)), "garis"))
        return P
    peta_ = lambda p, L__: p.update(extensions=dict(KHR_materials_variants=dict(mappings=[dict(material=a, variants=v) for a, v in L__ if v]))) or p
    idn = {t: t for t in DD[0]["TL"]}; akar = [0]
    def simpul(nm, P, **x): g.mesh.append(dict(name=nm, primitives=P, **x)); g.node.append(dict(name=nm, mesh=len(g.mesh) - 1, skin=0)); akar.append(len(g.node) - 1)
    B0 = DD[0]["B"]; simpul("bersama", prim_([b for b in B0 if b["tex"] != "kain" and kunci(b) in sama], M0, D["KILAP"], idn, DD[0]["TL"], lambda p, m: p)) if sama else None
    def var0(p, m): asli = p["material"]; return peta_(p, [(asli, [0] + ([j for j in ganti] if m not in ("kain", "tipis", "licin", "kilap") else []))] + ([(MG[j][m], [j]) for j in ganti] if m in ("kain", "tipis", "licin", "kilap") else []) + [(tak, bentuk)])
    simpul("kostum_0", prim_([b for b in B0 if not (b["tex"] != "kain" and kunci(b) in sama)], M0, D["KILAP"], idn, DD[0]["TL"], var0))
    for k in bentuk:
        def vark(p, m, k=k): asli = p["material"]; p["material"] = tak; return peta_(p, [(asli, [k]), (tak, [j for j in range(nV) if j != k])])
        simpul(f"kostum_{k}", prim_([b for b in DD[k]["B"] if not (b["tex"] != "kain" and kunci(b) in sama)], MK[k], DD[k]["KILAP"], peta[k], DD[k]["TL"], vark))
    MF, P = G_.prim_wajah(g, D, M0); g.mesh.append(dict(name="wajah", primitives=P, weights=[0] * len(MF), extras=dict(targetNames=MF))); g.node.append(dict(name="wajah", mesh=len(g.mesh) - 1, skin=0)); akar.append(len(g.node) - 1); g.iwajah = len(g.node) - 1; g.morf = MF; return g, sk, akar, M0
