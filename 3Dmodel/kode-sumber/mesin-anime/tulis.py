# tulis.py - penulis GLB (kulit bertulang, tekstur, garis tepi, morph wajah, simpul efek berskala). skala = pengali ukuran akhir
from dasar import *; import json, struct
class GLB:
    def __init__(s, nama, skala=1.0): s.skala, s.sudah = float(skala), False; s.nama, s.bin, s.bv, s.ac, s.mat, s.img, s.tex, s.mesh, s.node, s.anim, s.ext = nama, bytearray(), [], [], [], [], [], [], [], [], set()
    def _bv(s, b, tgt=None, stride=None):
        while len(s.bin) % 4: s.bin.append(0)
        s.bv.append(dict(buffer=0, byteOffset=len(s.bin), byteLength=len(b), **({"target": tgt} if tgt else {}), **({"byteStride": stride} if stride else {}))); s.bin.extend(b); return len(s.bv) - 1
    def aks(s, a, tipe, ct, tgt=None, batas=False, nor=False, stride=None, n=None):
        o = dict(bufferView=s._bv(a.tobytes(), tgt, stride), componentType=ct, count=n or len(a), type=tipe); 
        if nor: o["normalized"] = True
        if batas: b = a.reshape(len(a), -1); o["min"], o["max"] = [float(x) for x in b.min(0)], [float(x) for x in b.max(0)]
        s.ac.append(o); return len(s.ac) - 1
    def gambar(s, data, mime="image/jpeg", ulang=False):
        s.img.append(dict(bufferView=s._bv(data), mimeType=mime)); s.tex.append(dict(source=len(s.img) - 1, sampler=1 if ulang else 0)); return len(s.tex) - 1
    def bahan(s, nama, warna=(1, 1, 1, 1), tex=None, pijar=None, tex_pijar=None, kasar=.8, logam=0.0, unlit=False, blend=False, dua=False, kuat_pijar=None):
        m = dict(name=nama, pbrMetallicRoughness=dict(baseColorFactor=[float(x) for x in warna], metallicFactor=logam, roughnessFactor=kasar))
        if tex is not None: m["pbrMetallicRoughness"]["baseColorTexture"] = dict(index=tex)
        if pijar: m["emissiveFactor"] = [float(x) for x in pijar]
        if tex_pijar is not None: m["emissiveTexture"] = dict(index=tex_pijar)
        if kuat_pijar: m.setdefault("extensions", {})["KHR_materials_emissive_strength"] = dict(emissiveStrength=kuat_pijar); s.ext.add("KHR_materials_emissive_strength")
        if unlit: m.setdefault("extensions", {})["KHR_materials_unlit"] = {}; s.ext.add("KHR_materials_unlit")
        if blend: m["alphaMode"] = "BLEND"
        if dua: m["doubleSided"] = True
        s.mat.append(m); return len(s.mat) - 1
    def prim(s, V, N, T, mat, uv=None, W=None, morph=None, warna=None):
        n = len(V); at = dict(POSITION=s.aks((V * s.skala).astype(np.float32), "VEC3", 5126, 34962, True))
        if N is not None: N = np.nan_to_num(N); q_ = np.linalg.norm(N, axis=1, keepdims=True); N = np.where(q_ < 1e-6, [[0, 1, 0]], N / np.maximum(q_, 1e-9)); s.ext.add("KHR_mesh_quantization"); at["NORMAL"] = s.aks(np.pad(np.round(np.clip(N, -1, 1) * 127).astype(np.int8), ((0, 0), (0, 1))), "VEC3", 5120, 34962, False, True, 4)
        if uv is not None: at["TEXCOORD_0"] = s.aks(np.round(np.clip(uv, 0, 1) * 65535).astype(np.uint16), "VEC2", 5123, 34962, False, True)
        if warna is not None: at["COLOR_0"] = s.aks(np.round(np.clip(warna, 0, 1) * 255).astype(np.uint8), "VEC4", 5121, 34962, False, True)
        if W is not None:
            J = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, J, 1); w[w < .008] = 0; w /= w.sum(1, keepdims=True); q = np.round(w * 255).astype(int); q[np.arange(n), q.argmax(1)] += 255 - q.sum(1); J = np.where(q > 0, J, 0); at["JOINTS_0"] = s.aks(J.astype(np.uint8), "VEC4", 5121, 34962); at["WEIGHTS_0"] = s.aks(q.astype(np.uint8), "VEC4", 5121, 34962, False, True)
        big = n > 65534; o = dict(attributes=at, indices=s.aks(T.astype(np.uint32 if big else np.uint16).ravel(), "SCALAR", 5125 if big else 5123, 34963), material=mat)
        if morph: o["targets"] = [dict(POSITION=s.aks((d * s.skala).astype(np.float32), "VEC3", 5126, 34962, True)) for d in morph]
        return o
    def simpan(s, path, skin, extras):
        pk = sorted({x for m in s.mesh for p in m["primitives"] for x in [p["material"]] + [q["material"] for q in p.get("extensions", {}).get("KHR_materials_variants", {}).get("mappings", [])]}); mp = {a: i for i, a in enumerate(pk)}; s.mat = [s.mat[a] for a in pk]
        for m in s.mesh:
            for p in m["primitives"]:
                p["material"] = mp[p["material"]]
                for q in p.get("extensions", {}).get("KHR_materials_variants", {}).get("mappings", []): q["material"] = mp[q["material"]]
        J = dict(asset=dict(version="2.0", generator="model-3d-anime 1.7", extras=extras), scene=0, scenes=[dict(name=s.nama, nodes=skin["akar_scene"])], nodes=s.node, meshes=s.mesh, materials=s.mat, skins=[skin["skin"]], accessors=s.ac, bufferViews=s.bv, buffers=[dict(byteLength=0)])
        if s.img: J.update(images=s.img, textures=s.tex, samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)])
        if s.anim: J["animations"] = s.anim
        if getattr(s, "varian", None): J["extensions"] = dict(KHR_materials_variants=dict(variants=[dict(name=v) for v in s.varian]))
        if s.ext: J["extensionsUsed"] = sorted(s.ext); r = [e for e in s.ext if e == "KHR_mesh_quantization"]; r and J.update(extensionsRequired=r)
        while len(s.bin) % 4: s.bin.append(0)
        J["buffers"][0]["byteLength"] = len(s.bin); j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
        with open(path, "wb") as f: f.write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(s.bin))); f.write(struct.pack("<II", len(j), 0x4E4F534A)); f.write(j); f.write(struct.pack("<II", len(s.bin), 0x004E4942)); f.write(s.bin)
        return 28 + len(j) + len(s.bin)
def simpul_tulang(g):
    """tulis simpul tulang; semua rotasi awal = identitas"""
    for n in TL: p = INDUK[n]; t = (POS[n] - (POS[p] if p else 0)) * g.skala; g.node.append(dict(name=n, translation=[float(x) for x in t]))
    for n in TL:
        c = [IX[k] for k in TL if INDUK[k] == n]
        if c: g.node[IX[n]]["children"] = c
    IB = np.tile(np.eye(4, dtype=np.float32), (len(TL), 1, 1)); IB[:, 3, :3] = [-POS[n] * g.skala for n in TL]
    return dict(joints=list(range(len(TL))), inverseBindMatrices=g.aks(IB, "MAT4", 5126), skeleton=0)
