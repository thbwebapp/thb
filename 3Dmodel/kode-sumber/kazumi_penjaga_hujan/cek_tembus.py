# Pemeriksaan: payung (kertas, batang) tidak menembus rambut, kepala, baju, kaki, atau lantai.
from gerak_kazumi import *
def cek(m, langkah=3):
    G = [g for g in m.G if g["nama"] not in ("batang", "gagang", "logam_payung", "rusuk", "kertas", "kertas_dalam", "rumbai")]; iw = {n: inv(m.W0[n]) for n in m.tl}; out = []
    KP = [g for g in m.G if g["nama"] in ("kertas",)]
    for nm, (tm, WW) in m.jejak.items():
        b = 0; pr = {}; ymin = 9
        for i in range(0, len(tm), langkah):
            W = WW[i]; S = np.stack([W[n] @ iw[n] for n in m.tl]); Pi = inv(W["payung"]); th = None; r1 = W["payung_rusuk_1"]; u = (inv(W["payung"]) @ r1)[:3, :3] @ rz(TO - 90 + 0) @ A(1, 0, 0); th = math.degrees(math.atan2(u[0], -u[1]))
            for g in KP: V = np.einsum("vk,vkij,vj->vi", g["W"], S[g["J"]], np.pad(g["V"], ((0, 0), (0, 1)), constant_values=1))[:, :3]; ymin = min(ymin, V[:, 1].min())
            for g in G:
                V = np.einsum("vk,vkij,vj->vi", g["W"], S[g["J"]], np.pad(g["V"], ((0, 0), (0, 1)), constant_values=1)); tg = np.zeros(len(V)); 
                for t in ("tangan_kanan",): tg += (g["W"] * (g["J"] == m.ix[t])).sum(1)
                q = (V @ Pi.T)[tg < .05]; r = np.hypot(q[:, 0], q[:, 2]); y = q[:, 1]
                s1 = ((r < .013) & (y > -.12) & (y < HNG)).sum()                                         # batang
                L = (HNG - y) / max(math.cos(math.radians(th)), .05); s2 = ((np.abs(r - RH - (HNG - y) * math.tan(math.radians(min(th, 88)))) < .010) & (L > .03) & (L < RUS)).sum() if th > 25 else ((r < .045) & (y > .32) & (y < HNG)).sum()
                if s1 + s2: pr[g["nama"]] = max(pr.get(g["nama"], 0), int(s1 + s2)); b += 1
        out.append((nm, pr, round(float(ymin), 2)))
    return out
