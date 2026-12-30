# buat.py - rakit.pkl (+ gerak) -> GLB
import pickle, sys, json; from dasar import *; from dasar import _jarang; from tulis import *
def bahan_semua(g, TX, ringan=False):
    tk, tp, tw, tr = g.gambar(TX["kain"]), g.gambar(TX["pijar"]), g.gambar(TX["wajah"]), g.gambar(TX["rambut"]); M = {}
    M["kain"] = g.bahan("kain", tex=tk, pijar=(1, 1, 1), tex_pijar=tp, kasar=.86); M["topeng"] = g.bahan("topeng", tex=tk, pijar=(1, 1, 1), tex_pijar=tp, kasar=.36); M["kilap"] = g.bahan("permata_logam", tex=tk, pijar=(1, 1, 1), tex_pijar=tp, kasar=.30, logam=.15); M["cahaya"] = g.bahan("cahaya", warna=(1, .86, .5, 1), pijar=(1.0, .72, .30), kasar=.6, kuat_pijar=1.6)
    M["wajah"] = g.bahan("kulit_wajah", tex=tw, kasar=.72); M["rambut"] = g.bahan("rambut", tex=tr, kasar=.62); M["bulu"] = g.bahan("bulu_mata", warna=(*linear("#18162a"), 1), kasar=.8); M["garis"] = g.bahan("garis_tepi", warna=(.008, .010, .026, 1), unlit=True, kasar=1); return M
def tubuh(D, garis=True, nama="gadis_kunang_kunang"):
    POS.update(D["POS"]); g = GLB(nama); sk = simpul_tulang(g); M = bahan_semua(g, D["TX"]); G = {}
    for b in D["B"]:
        m = "wajah" if b["tex"] == "wajah" else "rambut" if b["tex"] == "rambut" else "topeng" if b["warna"] in ("topeng", "gigi") else "cahaya" if b["warna"] == "cahaya" else "kilap" if b["warna"] in ("permata", "emas", "emas_tua", "kuku") else "kain"; G.setdefault(m, []).append(b)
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
            if not b["garis"]: continue
            i, bl = las(b["V"]); V, T, W = b["V"][i], bl[b["T"]], b["W"][i]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]; _, _, N, _ = normal_halus(V, T); VV.append(V + N * b["garis"]); TT.append(T[:, ::-1] + o); WW.append(W); o += len(V)
        g.mesh.append(dict(name="garis_tepi", primitives=[g.prim(np.concatenate(VV), None, np.concatenate(TT), M["garis"], W=np.concatenate(WW))])); g.node.append(dict(name="garis_tepi", mesh=len(g.mesh) - 1, skin=0)); akar.append(len(g.node) - 1)
    P = []; W1 = None
    for l in D["LID"]:
        n = len(l["V"]); W = satu(n, "kepala"); nol = np.zeros_like(l["D"]); mo = [l["D"], nol] if l["sisi"] == "kanan" else [nol, l["D"]]; N = np.tile(A(0, .15, .98), (n, 1)); uv = np.tile([.03, .50], (n, 1)) if l["jenis"] == "kelopak" else None; P.append(g.prim(l["V"], N, l["T"], M["wajah" if l["jenis"] == "kelopak" else "bulu"], uv, W, mo, np.tile([.90, .80, .80, 1], (n, 1)) if l["jenis"] == "kelopak" else None))
    g.mesh.append(dict(name="wajah", primitives=P, weights=[0, 0], extras=dict(targetNames=["kedip_kanan", "kedip_kiri"]))); g.node.append(dict(name="wajah", mesh=len(g.mesh) - 1, skin=0)); akar.append(len(g.node) - 1); g.iwajah = len(g.node) - 1; return g, sk, akar, M

def pasang_efek(g, akar):
    import efek; mt = g.bahan("efek", unlit=True, blend=True, dua=True, kasar=1); S0 = [efek.KECIL] * 3; ix = {}; bagi = {}
    for k, (V, T, C_) in efek.EF.items():
        q = id(efek.EF[k][0])
        if q not in bagi: g.mesh.append(dict(name=k, primitives=[g.prim(V, None, T, mt, warna=C_)])); bagi[q] = len(g.mesh) - 1
        g.node.append(dict(name=k, mesh=bagi[q], scale=S0)); ix[k] = len(g.node) - 1
    g.node.append(dict(name="efek", children=list(ix.values()))); akar.append(len(g.node) - 1); return ix
def tulis_klip(g, H_, ixe):
    import efek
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
            k = np.array([0, N - 1]) if np.abs(D_ - D_[0]).max() < eps else _jarang(t.astype(float), D_, eps); sm.append(dict(input=waktu(k), output=g.aks(D_[k].astype(np.float32), tipe, 5126), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=node, path=path)))
        for n in TL:
            p = INDUK[n]; Ls = [w[n] if p is None else inv(w[p]) @ w[n] for w in fr]; R_ = np.array([kuat(l[:3, :3]) for l in Ls]); T_ = np.array([l[:3, 3] for l in Ls]); r0 = POS[n] - (POS[p] if p else 0)
            if np.abs(np.abs(R_ @ A(0, 0, 0, 1)) - 1).max() > 1e-7 or n in ("akar",): jalur(IX[n], "rotation", R_, 6e-4, "VEC4")
            if np.abs(T_ - r0).max() > 2e-4: jalur(IX[n], "translation", T_, 2.5e-4, "VEC3")
        kd = np.repeat(np.array(v["kedip"])[:, None], 2, 1).astype(np.float32); k = np.array([0, N - 1]) if kd.max() < 1e-3 else np.arange(N); sm.append(dict(input=waktu(k), output=g.aks(np.round(np.clip(kd[k], 0, 1) * 255).astype(np.uint8).ravel(), "SCALAR", 5121, nor=True), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=g.iwajah, path="weights")))
        O = efek.gerak_efek(nama, v)
        for e, i in ixe.items():
            if e in O: a, b, c = O[e]; jalur(i, "translation", a, 6e-4, "VEC3"); jalur(i, "rotation", b, 2e-3, "VEC4"); jalur(i, "scale", c, 2e-3, "VEC3")
            else: jalur(i, "scale", np.full((N, 3), efek.KECIL), 1, "VEC3")
        g.anim.append(dict(name=nama, channels=ch, samplers=sm))
if __name__ == "__main__":
    import gerak, efek; D = pickle.load(open("rakit_ringan.pkl" if RINGAN else "rakit.pkl", "rb")); POS.update(D["POS"]); hanya = sys.argv[2].split(",") if len(sys.argv) > 2 else None; H_ = gerak.hitung(hanya=hanya); pickle.dump(H_, open("gerak.pkl", "wb")); g, sk, akar, M = tubuh(D, not RINGAN); ixe = pasang_efek(g, akar); tulis_klip(g, H_, ixe); n = g.simpan(sys.argv[1] if len(sys.argv) > 1 else "uji.glb", dict(skin=sk, akar_scene=akar), dict(nama="Gadis Kunang-kunang", versi="1.1", tinggi=1.5, kecepatan=gerak.KEC)); print(n // 1024, "KB")
