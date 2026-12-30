import sys, json, os, time
from gerak_kazumi import *
import tekstur, pratinjau as P
from gerak3d import cek_gerak
def main(out="hasil/karakter/kazumi_penjaga_hujan.glb", versi="1.0"):
    os.makedirs(os.path.dirname(out), exist_ok=True); m = buat(); m.info.update(jenis="orang", versi=versi); semua(m); m.bangun(); r = m.tulis(out); by = tekstur.pasang(out, "rompi", tekstur.awan_batik(), m.uv_rompi)
    # payung tidak boleh menembus lantai
    for nm, (tm, WW) in m.jejak.items(): y = min((W["payung"] @ A(0, HNG + .08, 0, 1))[1] for W in WW); y < .02 and print("   payung menyentuh lantai:", nm, round(y, 2))
    print("cek:", cek_gerak(m), P.periksa(out)); print(by // 1024, "KB", r["segitiga"], "segitiga", r["tulang"], "tulang")
    for nm, (tm, WW) in m.jejak.items(): v = max(np.linalg.norm(WW[i + 1][n][:3, 3] - WW[i][n][:3, 3]) for i in range(len(WW) - 1) for n in m.tl if not n.startswith("payung")) * 30; v > 7 and print("   tubuh cepat:", nm, round(v, 1))
    for g in m.G:
        w = lambda *n: (g["W"] * np.isin(g["J"], [m.ix[x] for x in n])).sum(1); q = (w("betis_kiri", "kaki_kiri") > .05) & (w("betis_kanan", "kaki_kanan") > .05); q.any() and print("   kaki menyatu:", g["nama"], int(q.sum()), g["V"][q].mean(0).round(2))
    import cek_tembus; [print("   tembus?", *x) for x in cek_tembus.cek(m) if x[1] or x[2] < .0]
    json.dump(dict(nama="Kazumi, Penjaga Hujan", versi=versi, jenis="orang", file=os.path.basename(out), kb=by // 1024, segitiga=r["segitiga"], tulang=m.tl, klip=[dict(nama=k[0], detik=round(k[1], 2), ulang=k[3]) for k in m.klip], kecepatan=m.info.get("kecepatan"), mimik=bool(m.F)), open(out[:-4] + ".json", "w"), ensure_ascii=False, indent=1); return m
if __name__ == "__main__":
    main(); L = P.Layar(); print(P.lembar("hasil/karakter/kazumi_penjaga_hujan.glb", "hasil/karakter/kazumi_penjaga_hujan_cek.jpg", L)); L.tutup()
