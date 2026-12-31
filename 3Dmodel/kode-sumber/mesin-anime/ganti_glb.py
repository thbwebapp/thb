# ganti_glb.py - 5 kostum ganti warna untuk GLB apa pun (tokoh dari mesin lain): warna bahan dan gambarnya diubah, jaring, rangka, dan gerakan dipakai bersama
# Pakai: kostum_glb("kaizen.glb", "kaizen_kostum.glb", [dict(nama="...", bahan={"kain_tunik": [("#asal", "#baru"), ...], "emas": "#hex"}), ...])
import io, json, struct, sys, copy, numpy as np; from PIL import Image
def baca(f): b = open(f, "rb").read(); n = struct.unpack_from("<I", b, 12)[0]; return json.loads(b[20:20 + n]), bytearray(b[28 + n:])
def tulis(f, G, B):
    while len(B) % 4: B.append(0)
    G["buffers"] = [dict(byteLength=len(B))]; j = json.dumps(G, separators=(",", ":"), ensure_ascii=False).encode(); j += b" " * (-len(j) % 4)
    with open(f, "wb") as h: h.write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(B))); h.write(struct.pack("<II", len(j), 0x4E4F534A)); h.write(j); h.write(struct.pack("<II", len(B), 0x004E4942)); h.write(B)
def gambar(G, B, i): v = G["bufferViews"][G["images"][i]["bufferView"]]; o = v.get("byteOffset", 0); return Image.open(io.BytesIO(bytes(B[o:o + v["byteLength"]]))).convert("RGB")
def warna_utama(f, n=4):
    """daftar warna pokok tiap bahan bergambar, untuk mengisi pasangan asal -> baru"""
    from scipy.cluster.vq import kmeans2; G, B = baca(f)
    for m in G["materials"]:
        t = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
        if t: a = np.asarray(gambar(G, B, G["textures"][t["index"]]["source"]).resize((96, 96))).reshape(-1, 3) / 255; c, l = kmeans2(a, n, seed=1, minit="++"); print(m["name"], " ".join("#%02x%02x%02x(%d%%)" % (*[int(x * 255) for x in q], 100 * np.mean(l == k)) for k, q in enumerate(c) if np.mean(l == k) > .04))
def kostum_glb(masuk, keluar, K, lebar=.12):
    from ganti_kostum import ganti_warna; from lukis import rgb; G, B = baca(masuk); lin = lambda h: [float(x) for x in np.where(rgb(h) <= .04045, rgb(h) / 12.92, ((rgb(h) + .055) / 1.055) ** 2.4)]; nm = {m["name"]: i for i, m in enumerate(G["materials"])}; peta = {}
    for k, q in enumerate(K, 1):
        for n, w in q["bahan"].items():
            m = copy.deepcopy(G["materials"][nm[n]]); p = m.setdefault("pbrMetallicRoughness", {})
            if isinstance(w, str): p["baseColorFactor"] = lin(w) + [p.get("baseColorFactor", [1, 1, 1, 1])[3]]
            else:
                a = np.asarray(gambar(G, B, G["textures"][p["baseColorTexture"]["index"]]["source"])) / 255; h, _ = ganti_warna(w, lebar)(n, a.reshape(-1, 3), 0); o = io.BytesIO(); Image.fromarray((h.reshape(a.shape) * 255).astype(np.uint8)).save(o, "PNG")
                while len(B) % 4: B.append(0)
                G["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=o.tell())); B.extend(o.getvalue()); G["images"].append(dict(name=f"{n}_kostum_{k}", bufferView=len(G["bufferViews"]) - 1, mimeType="image/png")); G["textures"].append(dict(source=len(G["images"]) - 1, sampler=G["textures"][p["baseColorTexture"]["index"]].get("sampler", 0))); p["baseColorTexture"] = {**p["baseColorTexture"], "index": len(G["textures"]) - 1}
            G["materials"].append(m); peta.setdefault(nm[n], {})[k] = len(G["materials"]) - 1
    for me in G["meshes"]:
        for p in me["primitives"]:
            q = peta.get(p.get("material"))
            if q: p.setdefault("extensions", {})["KHR_materials_variants"] = dict(mappings=[dict(material=p["material"], variants=[v for v in range(len(K) + 1) if v not in q])] + [dict(material=m, variants=[k]) for k, m in q.items()])
    G.setdefault("extensions", {})["KHR_materials_variants"] = dict(variants=[dict(name="Asli")] + [dict(name=q["nama"]) for q in K]); G["extensionsUsed"] = sorted(set(G.get("extensionsUsed", [])) | {"KHR_materials_variants"}); G["asset"].setdefault("extras", {})["kostum"] = ["Asli"] + [q["nama"] for q in K]; tulis(keluar, G, B); return keluar
if __name__ == "__main__": warna_utama(sys.argv[1])
