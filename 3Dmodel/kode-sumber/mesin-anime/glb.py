# glb.py - bentuk + gerak + efek -> satu berkas GLB
from dasar import *; from tulis import *; import efek; from muka import PIPIH
def bahan_semua(g, TX):
    tk, tp, tw, tr = g.gambar(TX["kain"]), g.gambar(TX["pijar"]), g.gambar(TX["wajah"]), g.gambar(TX["rambut"]); M = {}
    M["kain"] = g.bahan("kain", tex=tk, pijar=(1, 1, 1), tex_pijar=tp, kasar=.86)
    M["tipis"] = g.bahan("kain_tipis", warna=(1, 1, 1, .46), tex=tk, kasar=.70, blend=True); M["licin"] = g.bahan("licin", tex=tk, pijar=(1, 1, 1), tex_pijar=tp, kasar=.36); M["kilap"] = g.bahan("permata_logam", tex=tk, pijar=(1, 1, 1), tex_pijar=tp, kasar=.30, logam=.15); M["cahaya"] = g.bahan("cahaya", warna=(*linear(TK_CAHAYA[0]), 1), pijar=tuple(linear(TK_CAHAYA[0])), kasar=.6, kuat_pijar=1.6)
    M["wajah"] = g.bahan("kulit_wajah", warna=(PIPIH[0],) * 3 + (1,), tex=tw, pijar=(PIPIH[1],) * 3, tex_pijar=tw, kasar=.82); M["rambut"] = g.bahan("rambut", tex=tr, kasar=.62); M["bulu"] = g.bahan("bulu_mata", warna=(*linear(BULU[0]), 1), kasar=.8); M["mulut"] = g.bahan("mulut", kasar=.7); M["garis"] = g.bahan("garis_tepi", warna=(.008, .010, .026, 1), unlit=True, kasar=1); return M
TK_CAHAYA, BULU = ["#ffd27a"], ["#18162a"]
def selubung(b):
    """garis tepi satu bagian: titik digeser keluar searah normal"""
    i, bl = las(b["V"]); V, T, W = b["V"][i], bl[b["T"]], b["W"][i]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]; _, _, N, _ = normal_halus(V, T); e = np.stack([np.linalg.norm(V[T[:, k]] - V[T[:, (k + 1) % 3]], axis=1) for k in range(3)], 1).max(1); ls = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1); T = T[ls / np.maximum(e * e, 1e-12) > (.10 if b["nama"] != "kulit_blk" else .004)]; T = T if b.get("tanpa_garis") is None else T[~np.asarray(b["tanpa_garis"])[i][T].any(1)]          # segitiga setipis jarum dibuang dari garis tepi: bila terbalik saat badan menekuk, tampak sebagai coretan hitam
    return V + N * b["garis"] * (1 if b.get("skala_garis") is None else np.asarray(b["skala_garis"])[i][:, None]), T, W
def prim_wajah(g, D, M):
    P = []; MF = list(dict.fromkeys(l["morf"] for l in D["LID"]))          # wajah: kelopak, bulu mata, mulut (morph)
    for l in D["LID"]:
        n = len(l["V"]); nol = np.zeros_like(l["D"]); mo = [l["D"] if q == l["morf"] else nol for q in MF]; N = np.tile(A(0, .15, .98), (n, 1)); j = l["jenis"]; uv = np.tile([.03, .50], (n, 1)) if j == "kelopak" else None; cv = np.tile([.99, .93, .93, 1], (n, 1)) if j == "kelopak" else np.column_stack([l["warna"], np.ones(n)]) if j == "mulut" else None; P.append(g.prim(l["V"], N, l["T"], M[dict(kelopak="wajah", bulu="bulu", mulut="mulut")[j]], uv, satu(n, "kepala"), mo, cv))
    return MF, P
def tubuh(D, garis=True, nama="tokoh"):
    BULU[0] = D["WAJAH"].get("garis_mata", BULU[0]); g = GLB(nama, D["skala"]); sk = simpul_tulang(g); [g.node[IX[n]].update(scale=[1e-4] * 3) for n, f in TK.SKALA.items() if not f(0)]; M = bahan_semua(g, D["TX"]); G = {}
    for b in D["B"]:
        m = "wajah" if b["tex"] == "wajah" else "rambut" if b["tex"] == "rambut" else D["KILAP"].get(b["warna"], "kain"); G.setdefault(m, []).append(b)
    P = []
    GG = []
    for m, L_ in G.items():                                               # pecah agar indeks cukup 16 bit
        c = []; k = 0
        for x in L_:
            if k + len(x["V"]) > 65000: GG.append((m, c)); c, k = [], 0
            c.append(x); k += len(x["V"])
        GG.append((m, c))
    for m, L_ in GG:
        o = np.cumsum([0] + [len(b["V"]) for b in L_]); P.append(g.prim(np.concatenate([b["V"] for b in L_]), np.concatenate([b["N"] for b in L_]), np.concatenate([b["T"] + i for b, i in zip(L_, o)]), M[m], None if m == "cahaya" else np.concatenate([b["uv"] for b in L_]), np.concatenate([b["W"] for b in L_]), warna=np.concatenate([b["cv"] for b in L_])))
    akar = [0]; g.mesh.append(dict(name="tubuh", primitives=P)); g.node.append(dict(name="tubuh", mesh=len(g.mesh) - 1, skin=0)); akar.append(len(g.node) - 1)
    if garis:                                                             # garis tepi: selubung terbalik
        VV, TT, WW, o = [], [], [], 0
        for b in D["B"]:
            if b["garis"]: V, T, W = selubung(b); VV.append(V); TT.append(T[:, ::-1] + o); WW.append(W); o += len(V)
        g.mesh.append(dict(name="garis_tepi", primitives=[g.prim(np.concatenate(VV), None, np.concatenate(TT), M["garis"], W=np.concatenate(WW))])); g.node.append(dict(name="garis_tepi", mesh=len(g.mesh) - 1, skin=0)); akar.append(len(g.node) - 1)
    MF, P = prim_wajah(g, D, M)                                           # wajah: kelopak, bulu mata, mulut (morph)
    g.mesh.append(dict(name="wajah", primitives=P, weights=[0] * len(MF), extras=dict(targetNames=MF))); g.node.append(dict(name="wajah", mesh=len(g.mesh) - 1, skin=0)); akar.append(len(g.node) - 1); g.iwajah = len(g.node) - 1; g.morf = MF; return g, sk, akar, M

def pasang_efek(g, akar):
    if not efek.EF: return {}
    mt = g.bahan("efek", unlit=True, blend=True, dua=True, kasar=1); S0 = [efek.KECIL] * 3; ix = {}; bagi = {}
    mp = g.bahan("efek_padat", unlit=True, kasar=1) if any(k.startswith("efek_padat") for k in efek.EF) else mt                      # efek_padat_* = benda bercahaya yang tidak tembus pandang (naga petir)
    for k, (V, T, C_) in efek.EF.items():
        q = id(efek.EF[k][0])
        if q not in bagi: g.mesh.append(dict(name=k, primitives=[g.prim(V, None, T, mp if k.startswith("efek_padat") else mt, warna=C_)])); bagi[q] = len(g.mesh) - 1
        g.node.append(dict(name=k, mesh=bagi[q], scale=S0)); ix[k] = len(g.node) - 1
    g.node.append(dict(name="efek", children=list(ix.values()))); akar.append(len(g.node) - 1); return ix
def tulis_klip(g, H_, ixe):
    for nama, v in H_.items():
        t, fr, N = v["t"].astype(np.float32), v["W"], len(v["t"]); ch, sm = [], []; wk = {}
        def waktu(k): 
            b = tuple(k); 
            if b not in wk: wk[b] = g.aks(t[list(k)], "SCALAR", 5126, None, True)
            return wk[b]
        def jalur(node, path, D_, eps, tipe):
            if path == "rotation":
                D_ = D_.copy()
                for i in range(1, len(D_)): D_[i] = -D_[i] if D_[i] @ D_[i - 1] < 0 else D_[i]
            k = np.array([0, N - 1]) if np.abs(D_ - D_[0]).max() < eps else jarang(t.astype(float), D_, eps); sm.append(dict(input=waktu(k), output=g.aks(D_[k].astype(np.float32), tipe, 5126), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=node, path=path)))
        for n in TL:
            p = INDUK[n]; Ls = [w[n] if p is None else inv(w[p]) @ w[n] for w in fr]; R_ = np.array([kuat(l[:3, :3]) for l in Ls]); T_ = np.array([l[:3, 3] for l in Ls]) * g.skala; r0 = (POS[n] - (POS[p] if p else 0)) * g.skala
            if np.abs(np.abs(R_ @ A(0, 0, 0, 1)) - 1).max() > 1e-7 or n in ("akar",): jalur(IX[n], "rotation", R_, 6e-4, "VEC4")
            if np.abs(T_ - r0).max() > 2e-4: jalur(IX[n], "translation", T_, 2.5e-4, "VEC3")
        for n, f in TK.SKALA.items():                                      # benda yang muncul / hilang: pedang di sarung dan di tangan (pindah seketika)
            s = np.array([1.0 if f(h) else 1e-4 for h in v["hunus"]], np.float32); k = np.r_[0, np.nonzero(np.diff(s))[0] + 1]; k = k if len(k) > 1 else np.array([0, N - 1]); sm.append(dict(input=waktu(k), output=g.aks(np.repeat(s[k][:, None], 3, 1), "VEC3", 5126), interpolation="STEP")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=IX[n], path="scale")))
        kd = np.stack([v["mulut"] if q == "mulut_buka" else v["kedip"] for q in g.morf], 1).astype(np.float32); k = np.array([0, N - 1]) if kd.max() < 1e-3 else np.arange(N); sm.append(dict(input=waktu(k), output=g.aks(np.round(np.clip(kd[k], 0, 1) * 255).astype(np.uint8).ravel(), "SCALAR", 5121, nor=True), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=g.iwajah, path="weights")))
        O = efek.gerak_efek(nama, v)
        for e, i in ixe.items():
            if e in O: a, b, c = O[e]; a, c = a * g.skala, c * g.skala; jalur(i, "translation", a, 6e-4, "VEC3"); jalur(i, "rotation", b, 2e-3, "VEC4"); jalur(i, "scale", c, 2e-3, "VEC3")
            else: jalur(i, "scale", np.full((N, 3), efek.KECIL), 1, "VEC3")
        g.anim.append(dict(name=nama, channels=ch, samplers=sm, **(lambda x: dict(extras=x) if x else {})({**({"peralihan": True} if nama in TK.PINDAH else {}), **(dict(zip(("maju", "jauh"), map(float, TK.PANDANG[nama]))) if nama in TK.PANDANG else {})})))
