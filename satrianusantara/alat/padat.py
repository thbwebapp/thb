#!/usr/bin/env python3
"""padat.py - GLB -> GLB ringan untuk game: satu jaring tubuh (warna per titik + pola kain), satu jaring wajah (morph), angka dipadatkan.
  python3 alat/padat.py masuk.glb keluar.glb [--klip semua|tanpa|A,B,C] [--pola catatan.json] [--gerak]   (--gerak: hanya kerangka + klip)"""
import json, struct, sys, numpy as np
UK = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; N_ = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
POLA = dict(parang=1, kawung=2, lurik=3, mega=4, titik=5, poleng=6); MORPH = ["mulut_A", "mulut_C", "mulut_D", "mulut_E", "mulut_F", "tawa", "senyum", "cemberut", "kedip_kanan", "kedip_kiri", "alis_naik", "alis_marah", "alis_sedih"]
def srgb(c): c = np.clip(np.asarray(c, float), 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
def hexs(h): return [int(h[i:i + 2], 16) for i in (1, 3, 5)]
class Baca:
    def __init__(s, f):
        b = open(f, "rb").read()
        if f.endswith(".gltf"): import base64; s.J = json.loads(b); s.B = base64.b64decode(s.J["buffers"][0]["uri"].split(",")[1])
        else: n = struct.unpack_from("<I", b, 12)[0]; s.J = json.loads(b[20:20 + n]); s.B = b[28 + n:]
    def ak(s, i, nyata=True):
        a = s.J["accessors"][i]; n, t = N_[a["type"]], UK[a["componentType"]]
        if "bufferView" not in a: V = np.zeros((a["count"], n), t)
        else:
            v = s.J["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride"); uk = np.dtype(t).itemsize * n
            V = np.frombuffer(s.B, t, a["count"] * n, o).reshape(-1, n) if not st or st == uk else np.lib.stride_tricks.as_strided(np.frombuffer(s.B, np.uint8, offset=o)[:st * (a["count"] - 1) + uk], (a["count"], uk), (st, 1)).copy().view(t).reshape(-1, n)
        if nyata and a.get("normalized"): return np.maximum(V.astype(float) / np.iinfo(t).max, -1)
        return V.astype(float) if nyata else V
class Tulis:
    def __init__(s): s.b, s.bv, s.a = bytearray(), [], []
    def tambah(s, V, tipe, ct, tgt=None, norm=False, batas=False, langkah=None):
        while len(s.b) % 4: s.b.append(0)
        V = np.ascontiguousarray(V); s.bv.append(dict(buffer=0, byteOffset=len(s.b), byteLength=V.nbytes, **({"target": tgt} if tgt else {}), **({"byteStride": langkah} if langkah else {}))); s.b.extend(V.tobytes()); o = dict(bufferView=len(s.bv) - 1, componentType=ct, count=len(V), type=tipe)
        if norm: o["normalized"] = True
        if batas: q = V.reshape(len(V), -1)[:, :N_[tipe]]; o["min"], o["max"] = [x.item() for x in q.min(0)], [x.item() for x in q.max(0)]
        s.a.append(o); return len(s.a) - 1
def padat(masuk, keluar, klip="semua", catatan=None, gerak=False, skala=1.0):
    G = Baca(masuk); J = G.J; T = Tulis(); pola = (json.load(open(catatan)).get("pola", {}) if catatan else {}); nd = J["nodes"]; kulit = J["skins"][0] if "skins" in J else None
    urut = [i for i in range(len(nd)) if "mesh" not in nd[i]]; baru = {i: k for k, i in enumerate(urut)}; N = []
    for i in urut: n = {k: v for k, v in nd[i].items() if k in ("name", "translation", "rotation", "scale", "matrix")}; c = [baru[x] for x in nd[i].get("children", []) if x in baru]; c and n.update(children=c); N.append(n)
    akar = [baru[i] for i in urut if not any(i in x.get("children", []) for x in nd)]; ms, mshn = [], []
    if not gerak:
        jn = [i for i in range(len(nd)) if "mesh" in nd[i]]; semua = np.concatenate([G.ak(p["attributes"]["POSITION"]) for i in jn for p in J["meshes"][nd[i]["mesh"]]["primitives"]]); lo, hi = semua.min(0), semua.max(0); c = (lo + hi) / 2; S = float((hi - lo).max() / 2 * 1.02); q16 = lambda V: np.round(V * 32767).astype(np.int16)
        for i in jn:
            Me = J["meshes"][nd[i]["mesh"]]; wj = any("targets" in p for p in Me["primitives"]); P_, N_o, W_, J_, C_, K_, I_, o, Mt = [], [], [], [], [], [], [], 0, {k: [] for k in MORPH}; nt = Me.get("extras", {}).get("targetNames", [])
            for p in Me["primitives"]:
                a = p["attributes"]; V = G.ak(a["POSITION"]); mt = J["materials"][p["material"]]; pb = mt.get("pbrMetallicRoughness", {}); w = np.round(srgb(pb.get("baseColorFactor", [1, 1, 1, 1])[:3]) * 255); em = mt.get("emissiveFactor"); lg = pb.get("metallicFactor", 0); nama = mt.get("name", "")
                jj = G.ak(a["JOINTS_0"], False) if "JOINTS_0" in a else np.zeros((len(V), 4), int); ww = G.ak(a["WEIGHTS_0"]) if "WEIGHTS_0" in a else np.tile([1., 0, 0, 0], (len(V), 1)); P_.append(V); N_o.append(G.ak(a["NORMAL"])[:, :3]); J_.append(jj); W_.append(ww); C_.append(np.tile([*w, 255 if em else round(min(lg, .8) * 250)], (len(V), 1)))
                k = pola.get(nama); K_.append(np.tile([*hexs(k[1]), POLA[k[0]]] if k else [0, 0, 0, 0], (len(V), 1))); I_.append(G.ak(p["indices"], False).ravel().astype(int) + o); o += len(V)
                if wj:
                    for m in MORPH: Mt[m].append(G.ak(p["targets"][nt.index(m)]["POSITION"]) if m in nt else np.zeros((len(V), 3)))
            V, Nn, Jn, Wn, C, K, I = (np.concatenate(x) for x in (P_, N_o, J_, W_, C_, K_, I_)); Wb = np.round(Wn * 255).astype(int); Wb[np.arange(len(Wb)), Wb.argmax(1)] += 255 - Wb.sum(1); pad = lambda X: np.concatenate([X, np.zeros((len(X), 1), X.dtype)], 1)
            at = dict(POSITION=T.tambah(pad(q16((V - c) / S)), "VEC3", 5122, 34962, True, True, 8), NORMAL=T.tambah(pad(np.round(np.clip(Nn, -1, 1) * 127).astype(np.int8)), "VEC3", 5120, 34962, True, False, 4), _WARNA=T.tambah(C.astype(np.uint8), "VEC4", 5121, 34962), _POLA=T.tambah(K.astype(np.uint8), "VEC4", 5121, 34962), JOINTS_0=T.tambah(Jn.astype(np.uint8), "VEC4", 5121, 34962), WEIGHTS_0=T.tambah(Wb.astype(np.uint8), "VEC4", 5121, 34962, True))
            pr = dict(attributes=at, indices=T.tambah(I.astype(np.uint16 if len(V) < 65535 else np.uint32), "SCALAR", 5123 if len(V) < 65535 else 5125, 34963), material=0); m_ = dict(name="wajah" if wj else "tubuh", primitives=[pr])
            if wj: pr["targets"] = [dict(POSITION=T.tambah(pad(q16(np.concatenate(Mt[m]) / S)), "VEC3", 5122, 34962, True, True, 8)) for m in MORPH]; m_["extras"] = dict(targetNames=MORPH); m_["weights"] = [0] * len(MORPH)
            mshn.append(m_); N.append(dict(name=m_["name"], mesh=len(mshn) - 1, skin=0)); akar.append(len(N) - 1)
        if kulit: IB = G.ak(kulit["inverseBindMatrices"]).reshape(-1, 4, 4); jt = [baru[x] for x in kulit["joints"]]
        else: IB = np.eye(4)[None]; jt = [0]
        Q = np.eye(4); Q[:3, :3] *= S; Q[3, :3] = c; IB2 = np.einsum("ij,njk->nik", Q, IB)                      # susunan kolom: titik padat -> titik asli -> tulang
        sk = [dict(joints=jt, inverseBindMatrices=T.tambah(IB2.astype(np.float32).reshape(-1, 16), "MAT4", 5126))]
    an = []; pilih = None if klip == "semua" else [] if klip == "tanpa" else klip.split(",")
    for A_ in J.get("animations", []):
        if pilih is not None and A_["name"] not in pilih: continue
        ch, sm, wkt = [], [], {}
        for c_ in A_["channels"]:
            t = c_["target"]
            if t["path"] == "weights" or t.get("node") not in baru: continue
            s_ = A_["samplers"][c_["sampler"]]; tm = wkt.setdefault(s_["input"], None)
            if tm is None: tm = wkt[s_["input"]] = T.tambah(G.ak(s_["input"]).astype(np.float32), "SCALAR", 5126, batas=True)
            V = G.ak(s_["output"]); sm.append(dict(input=tm, output=T.tambah(np.round(np.clip(V, -1, 1) * 32767).astype(np.int16), "VEC4", 5122, norm=True) if t["path"] == "rotation" else T.tambah(V.astype(np.float32), "VEC3", 5126), interpolation=s_.get("interpolation", "LINEAR"))); ch.append(dict(sampler=len(sm) - 1, target=dict(node=baru[t["node"]], path=t["path"])))
        ch and an.append(dict(name=A_["name"], channels=ch, samplers=sm))
    O = dict(asset=dict(version="2.0", generator="satria padat 1.0"), scene=0, scenes=[dict(nodes=akar)], nodes=N, accessors=T.a, bufferViews=T.bv, buffers=[dict(byteLength=len(T.b))])
    if not gerak: O.update(meshes=mshn, skins=sk, materials=[dict(name="toon", pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=1))], extensionsUsed=["KHR_mesh_quantization"], extensionsRequired=["KHR_mesh_quantization"])
    if an: O["animations"] = an
    j = json.dumps(O, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); T.b.extend(b"\0" * (-len(T.b) % 4)); O["buffers"][0]["byteLength"] = len(T.b)
    open(keluar, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(T.b)) + struct.pack("<II", len(j), 0x4E4F534A) + j + struct.pack("<II", len(T.b), 0x004E4942) + bytes(T.b)); return (28 + len(j) + len(T.b)) // 1024
if __name__ == "__main__":
    a = sys.argv[1:]; op = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    print(a[1], padat(a[0], a[1], op("--klip", "semua"), op("--pola"), "--gerak" in a), "KB")
