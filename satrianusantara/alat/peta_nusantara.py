# peta_nusantara.py - garis pantai sederhana seluruh Indonesia untuk layar peta (data/nusantara.json)
import json, os, pickle, sys, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(f"{D}/pantai_indonesia.json"))
def luas(P): P = np.array(P); x, y = P[:, 0], P[:, 1]; return abs((x * np.roll(y, -1) - y * np.roll(x, -1)).sum() / 2)
def dp(P, e):
    P = np.array(P, float)
    if len(P) < 4: return P
    a, b = P[0], P[-1]; d = b - a; L = np.hypot(*d); h = np.abs(d[0] * (P[:, 1] - a[1]) - d[1] * (P[:, 0] - a[0])) / L if L > 1e-9 else np.hypot(*(P - a).T); i = int(h.argmax())
    return np.concatenate([dp(P[:i + 1], e)[:-1], dp(P[i:], e)]) if h[i] > e else np.array([a, b])
def wil(c):
    x, y = c
    if 104.6 < x < 116.3 and -9 < y < -5.7 and not (x > 114.4 and y < -8.0 and x > 114.6): return "jawa"
    if 114.4 < x < 115.75 and y < -8: return "bali"
    if x < 109.2 and y > -6: return "sumatra"
    if x < 119.3 and y > -4.8 and not (118.7 < x and y < -2.0): return "kalimantan"
    if 115.7 < x < 125.6 and y < -7.7: return "nusa_tenggara"
    if 117.0 < x < 127.3 and y > -7.6 and not (x > 125.4 and y < 1.5): return "sulawesi"
    if x > 134.9 or (129.3 < x < 131.6 and -2.2 < y < .8) or (x > 131.6 and y > -4.5): return "papua"
    return "maluku"
O = {}
for P in I:
    if luas(P) < .012: continue
    e = .02 if luas(P) > 1 else .012; k = len(P) // 2; q = np.concatenate([dp(P[:k + 1], e)[:-1], dp(P[k:], e)]); O.setdefault(wil(np.mean(P, 0)), []).append([[round(float(a), 2), round(float(b), 2)] for a, b in q])
T = []
try:
    o = pickle.load(open(sys.argv[1], "rb"))
    for n in ("Malaysia", "Brunei", "Papua New Guinea", "Timor-Leste"):
        for P in o[n]:
            if luas(P) > .1 and np.mean(P, 0)[0] > 100: k = len(P) // 2; T.append([[round(float(a), 2), round(float(b), 2)] for a, b in np.concatenate([dp(P[:k + 1], .05)[:-1], dp(P[k:], .05)])])
except IndexError: T = json.load(open(f"{D}/../data/nusantara.json"))["tetangga"]
json.dump(dict(pulau=O, tetangga=T), open(f"{D}/../data/nusantara.json", "w"), separators=(",", ":")); print({k: len(v) for k, v in O.items()}, len(T), os.path.getsize(f"{D}/../data/nusantara.json") // 1024, "KB")
