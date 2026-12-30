import json, struct, sys, pickle, numpy as np
def M(q): x, y, z, w = q / np.linalg.norm(q); return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def ak(G, B, i): a = G["accessors"][i]; v = G["bufferViews"][a["bufferView"]]; return np.frombuffer(B, np.float32, a["count"] * 4, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, 4)
for f in sys.argv[1:]:
    b = open(f, "rb").read(); n = struct.unpack_from("<I", b, 12)[0]; G = json.loads(b[20:20 + n]); B = b[28 + n:]; N = G["nodes"]; R = {}
    for an in G.get("animations", []):
        for c in an["channels"]:
            nd = N[c["target"]["node"]]; nm = nd.get("name", ""); t = np.array(nd.get("translation", (0, 1, 0))); t = t / (np.linalg.norm(t) or 1); R0 = M(np.array(nd.get("rotation", (0, 0, 0, 1)), float))
            for q in (ak(G, B, an["samplers"][c["sampler"]]["output"]) if c["target"]["path"] == "rotation" and nm.startswith("tangan_") else []):
                D = M(q) @ R0.T; w = np.sqrt(max(0, 1 + np.trace(D))) / 2; v = np.array([D[2, 1] - D[1, 2], D[0, 2] - D[2, 0], D[1, 0] - D[0, 1]]) / max(4 * w, 1e-9); k = (nm[7:], an["name"]); R[k] = np.maximum(R.get(k, 0), (np.degrees(np.arccos(np.clip(t @ D @ t, -1, 1))), np.degrees(2 * np.arctan2(abs(v @ t), w))))
    S = [f"{s} {c}: tekuk {a:.0f} puntir {p:.0f}" for (s, c), (a, p) in R.items() if a > 30 or p > 90]; print(f, "TIDAK WAJAR " + "; ".join(S) if S else "pergelangan ok")
H = pickle.load(open("gerak.pkl", "rb")); A = lambda *v: np.array(v, float)
for k, v in H.items():
    y = []; 
    for w in v["W"]:
        for s in ("kanan", "kiri"): y.append(min((w[f"kaki_{s}"] @ np.append(p, 1))[1] for p in (A(0, -.085, .112), A(0, -.085, -.062), A(.04, -.085, .06), A(-.04, -.085, .06))))
    j = max(np.abs(v["W"][0][n] - v["W"][-1][n]).max() for n in v["W"][0]); print(f"{k:8s} telapak terendah {min(y) * 100:+.1f} cm  sambung {j:.3f}")
