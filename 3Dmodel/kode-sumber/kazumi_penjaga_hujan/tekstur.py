# Motif batik mega mendung (digambar sendiri) + pemasangan tekstur ke bahan GLB.
import io, json, math, struct, numpy as np
from PIL import Image

def awan_batik(W=512, H=512, lebar=.205, tinggi=.320, ss=2):
    """Ubin berulang: satu awan per kolom, dua baris berselang. Pita warna bertingkat dari tepi ke tengah."""
    w, h = W * ss, H * ss; x = (np.arange(w) + .5) / w * lebar; y = (np.arange(h) + .5) / h * tinggi; X, Y = np.meshgrid(x, y); d = np.full(X.shape, 9.0)
    BL = [(-.052, .010, .017), (-.034, -.006, .023), (-.006, -.022, .029), (.027, -.012, .025), (.050, .006, .018), (-.018, .010, .020), (.012, .013, .021), (.034, .013, .015)]
    EK = [((-.052, .016), (-.086, .024), .011, .0022), ((.050, .013), (.088, .021), .012, .0022), ((-.030, .020), (-.058, .034), .009, .0018), ((.030, .020), (.060, .034), .009, .0018)]
    def satu(cx, cy, f, k):
        nonlocal d
        for ix in (-1, 0, 1):
            for iy in (-1, 0, 1):
                u, v = (X - cx - ix * lebar) / k * f, (Y - cy - iy * tinggi) / k; e = np.full(X.shape, 9.0)
                for a, b, r in BL: e = np.minimum(e, np.hypot(u - a, v - b) - r)
                for p, q, r0, r1 in EK: px, py = q[0] - p[0], q[1] - p[1]; t = np.clip(((u - p[0]) * px + (v - p[1]) * py) / (px * px + py * py), 0, 1); e = np.minimum(e, np.hypot(u - p[0] - t * px, v - p[1] - t * py) - (r0 + (r1 - r0) * t))
                d = np.minimum(d, e * k)
    satu(lebar * .30, tinggi * .27, 1, 1.02); satu(lebar * .80, tinggi * .77, -1, 1.02)
    from scipy.ndimage import distance_transform_edt as EDT, gaussian_filter as GF; sy, sx = tinggi / h, lebar / w; mk = np.tile(d < 0, (3, 3)); dd = EDT(~mk, (sy, sx)) - EDT(mk, (sy, sx)); d = GF(dd, 3 * ss)[h:2 * h, w:2 * w]        # pita mengikuti garis luar awan
    C = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float); I = np.empty((h, w, 3)); I[:] = C("#178b95")
    for t, c in ((.0050, "#0f6d7c"), (0, "#0b4763"), (-.0042, "#1e7f9c"), (-.0100, "#4db3bd"), (-.0165, "#98dacf"), (-.0235, "#e9f7ee")): I[d < t] = C(c)
    return Image.fromarray(I.astype(np.uint8)).resize((W, H), Image.LANCZOS)

def pasang(glb, bahan, gambar, uv):
    """uv = dict(n = ubin mengelilingi badan, y0, h, pz). Menulis ulang GLB dengan TEXCOORD_0 dan gambar."""
    b = open(glb, "rb").read(); n = struct.unpack_from("<I", b, 12)[0]; J = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:]); im = [m["name"] for m in J["materials"]].index(bahan); jenis = {5121: np.uint8, 5120: np.int8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; nk = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
    def baca(i):
        a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; dt = jenis[a["componentType"]]; k = nk[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride", 0) or dt().itemsize * k
        return np.stack([np.frombuffer(bytes(B[o + c * dt().itemsize:o + c * dt().itemsize + st * (a["count"] - 1) + dt().itemsize]) , np.uint8) for c in ()]) if 0 else np.lib.stride_tricks.as_strided(np.frombuffer(bytes(B), np.uint8, st * a["count"] if o + st * a["count"] <= len(B) else len(B) - o, o)[:].copy(), (a["count"], dt().itemsize * k), (st, 1)).copy().view(dt).reshape(a["count"], k)
    def taruh(arr, tgt):
        while len(B) % 4: B.append(0)
        J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=arr.nbytes, **({"target": tgt} if tgt else {}))); B.extend(arr.tobytes()); return len(J["bufferViews"]) - 1
    for p in J["meshes"][0]["primitives"]:
        if p["material"] != im: continue
        A_ = {k: baca(i) for k, i in p["attributes"].items()}; T = baca(p["indices"]).reshape(-1, 3).astype(np.int64); V = A_["POSITION"]; u = np.arctan2(V[:, 0], V[:, 2] / uv["pz"]) / (2 * math.pi) * uv["n"]; v = 1 - (V[:, 1] - uv["y0"]) / uv["h"]
        t = u[T]; lompat = (t.max(1) - t.min(1)) > uv["n"] / 2; baru = {}; ex = []                                # jahitan di punggung: titik digandakan
        for i in np.flatnonzero(lompat):
            for c in range(3):
                q = T[i, c]
                if u[q] < 0:
                    if q not in baru: baru[q] = len(V) + len(ex); ex.append(q)
                    T[i, c] = baru[q]
        ex = np.array(ex, int); UV = np.concatenate([np.stack([u, v], 1), np.stack([u[ex] + uv["n"], v[ex]], 1)]).astype(np.float32)
        for k, i in p["attributes"].items():
            a = J["accessors"][i]; D = np.concatenate([A_[k], A_[k][ex]]); st = J["bufferViews"][a["bufferView"]].get("byteStride")
            if st: D = np.pad(D, ((0, 0), (0, st // D.itemsize - D.shape[1])))
            bv = taruh(D, 34962); st and J["bufferViews"][bv].update(byteStride=st); a.update(bufferView=bv, count=len(D)); a.pop("byteOffset", None)
        J["accessors"].append(dict(bufferView=taruh(UV, 34962), componentType=5126, count=len(UV), type="VEC2")); p["attributes"]["TEXCOORD_0"] = len(J["accessors"]) - 1; D = T.astype(np.uint16 if len(UV) < 65535 else np.uint32).ravel(); J["accessors"][p["indices"]].update(bufferView=taruh(D, 34963), count=len(D), componentType=5123 if D.dtype == np.uint16 else 5125)
    f = io.BytesIO(); gambar.quantize(64, dither=Image.Dither.NONE).save(f, "PNG", optimize=True); J["images"] = [dict(name="mega_mendung", mimeType="image/png", bufferView=taruh(np.frombuffer(f.getvalue(), np.uint8), None))]; J["samplers"] = [dict(magFilter=9729, minFilter=9729, wrapS=10497, wrapT=10497)]; J["textures"] = [dict(source=0, sampler=0)]; J["materials"][im]["pbrMetallicRoughness"]["baseColorTexture"] = dict(index=0)
    # buang potongan biner yang tidak dipakai lagi
    pakai = sorted({a["bufferView"] for a in J["accessors"] if "bufferView" in a} | {i["bufferView"] for i in J["images"]}); N = bytearray(); peta = {}
    for k in pakai:
        v = J["bufferViews"][k]
        while len(N) % 4: N.append(0)
        o = v.get("byteOffset", 0); peta[k] = len(peta); d = B[o:o + v["byteLength"]]; v["byteOffset"] = len(N); N.extend(d)
    J["bufferViews"] = [J["bufferViews"][k] for k in pakai]
    for a in J["accessors"]:
        if "bufferView" in a: a["bufferView"] = peta[a["bufferView"]]
    for i in J["images"]: i["bufferView"] = peta[i["bufferView"]]
    while len(N) % 4: N.append(0)
    J["buffers"] = [dict(byteLength=len(N))]; j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
    open(glb, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(N)) + struct.pack("<II", len(j), 0x4E4F534A) + j + struct.pack("<II", len(N), 0x004E4942) + bytes(N)); return 28 + len(j) + len(N)

if __name__ == "__main__": awan_batik().save("mega.png")
