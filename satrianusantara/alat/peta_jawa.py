# peta_jawa.py - medan Pulau Jawa dan Madura. Jalankan: python3 alat/peta_jawa.py  (hasil di data/)
import os, sys, json; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from medan import *
pantai = json.load(open(f"{D}/pantai_indonesia.json"))
def dekat(P): c = np.mean(P, 0); return 104.6 < c[0] < 114.62 and -9.0 < c[1] < -5.7
polis = [P for P in pantai if dekat(P)]
m = Medan("jawa", -1130, -430, 1000, 460)
m.daratan(polis); m.pulau(105.42, -6.10, 36); m.pulau(105.33, -6.74, 42); m.dasar()
# gunung (letak asli, tinggi diperkecil)
m.gunung(105.42, -6.10, 20, 24, 6, 4, 1.5, benih=1)                      # Krakatau
m.gunung(106.86, -6.86, 46, 66, 7, 5, benih=2)                           # Salak-Gede
m.gunung(107.60, -6.80, 34, 58, 14, 6, 1.2, lebar=1.7, benih=3)          # Tangkuban Parahu (perahu terbalik)
m.gunung(108.33, -7.02, 52, 58, 8, 6, benih=4)                           # Ciremai
m.gunung(109.16, -7.26, 60, 66, 7, 5, benih=5)                           # Slamet
m.tebing(109.80, -7.16, 46, 34, 15, 1)                                   # Dataran Tinggi Dieng
m.gunung(110.03, -7.36, 40, 40, 4, 3, benih=6)                           # Sindoro-Sumbing
m.gunung(110.62, -7.50, 62, 62, 12, 12, benih=7); m.lava = [xz(110.62, -7.50)]  # Merapi
m.gunung(110.90, -6.66, 26, 42, 6, 4, benih=8)                           # Muria
m.gunung(111.32, -7.66, 54, 62, 5, 3, benih=9)                           # Lawu
m.gunung(112.02, -7.98, 34, 42, 9, 7, benih=10)                          # Kelud
m.gunung(113.02, -8.02, 66, 58, 8, 6, 1.6, benih=11)                     # Bromo-Semeru
m.gunung(113.92, -8.12, 50, 50, 13, 10, benih=12)                        # Raung-Ijen
for i, (a, b, rx, rz, t, p) in enumerate([(105.35, -6.98, 26, 12, 9, 20), (106.35, -7.28, 40, 14, 10, 5), (107.95, -7.55, 44, 12, 9, -5), (110.70, -8.10, 60, 11, 9, -8), (111.70, -8.25, 50, 10, 9, -3), (112.75, -8.40, 40, 9, 8, 0), (114.42, -8.72, 16, 8, 7, 0), (107.2, -7.2, 18, 14, 12, 30), (111.75, -7.25, 26, 10, 9, 8), (113.35, -7.80, 16, 9, 7, 0)]): m.tebing(a, b, rx, rz, t, 10 + i, p)
# sungai: Citarum, Serayu, Bengawan Solo, Brantas
m.sungai([(107.30, -7.02), (107.22, -6.60), (107.28, -6.28), (107.25, -5.85)], 4.5)
m.sungai([(109.55, -7.42), (109.30, -7.56), (109.08, -7.68), (109.05, -7.85)], 4)
m.sungai([(110.98, -7.80), (110.96, -7.40), (111.35, -7.18), (111.80, -7.10), (112.20, -7.10), (112.62, -6.92), (112.80, -6.75)], 5)
m.sungai([(112.20, -7.72), (112.10, -7.45), (112.45, -7.33), (112.80, -7.42), (113.05, -7.50)], 5)
# tempat penting
T = m.tempat
T("genting", 105.475, -6.7375, 17, 2.4, tepi=8); T("ujung_kulon", 105.33, -6.74, 20, 2.6, tepi=14); m.tebing(105.255, -6.795, 10, 8, 6.5, 40, 0, None); T("karuhun", 106.33, -6.62, 30, lantai=11); T("tangkuban", 107.60, -6.80, 9, tepi=6); T("cirebon", 108.45, -6.72, 26, lantai=11, dz=6)
T("dieng", 109.80, -7.16, 26, lantai=9); T("borobudur", 110.14, -7.70, 34, lantai=26, dx=-14, dz=4); T("prambanan", 110.58, -7.93, 34, lantai=28); T("sendang", 110.85, -7.16, 24, lantai=8)
T("merapi", 110.62, -7.50, 7, tepi=4); T("alas_jati", 111.55, -7.06, 20, tepi=10); T("majapahit", 112.42, -7.62, 56, 7.5, lantai=40, tepi=18); T("tuban", 111.98, -6.93, 24, 2.6, lantai=13, tepi=10)
T("ponorogo", 111.46, -7.96, 18, lantai=9); T("bromo", 112.86, -7.76, 18, tepi=10); T("baluran", 114.30, -7.86, 26, 4.0); T("blambangan", 114.30, -8.22, 22, 3.2, lantai=11); T("alas_purwo", 114.30, -8.58, 27, 6.0, lantai=20, tepi=9)
P = lambda n, dx=0, dz=0: (m.poi[n]["x"] + dx, m.poi[n]["z"] + dz); G = lambda a, b: xz(a, b)
m.jalan_raya([P("ujung_kulon"), G(105.75, -6.72), P("karuhun"), G(106.80, -6.42), G(107.28, -6.42), G(107.95, -6.45), P("cirebon"), G(108.90, -6.95), G(109.45, -7.00), G(109.98, -7.02), G(110.40, -7.10), P("sendang"), G(111.20, -7.30), G(111.62, -7.45), G(111.95, -7.62), P("majapahit"), G(112.85, -7.62), G(113.30, -7.86), G(113.75, -7.80), P("baluran"), G(114.36, -8.05), P("blambangan"), G(114.32, -8.42), P("alas_purwo")])
m.jalan_raya([G(109.45, -7.00), G(109.62, -7.10), P("dieng")], 2.2); m.jalan_raya([G(110.40, -7.10), G(110.30, -7.42), P("borobudur"), G(110.36, -7.86), P("prambanan"), G(110.92, -7.92), P("ponorogo"), G(111.72, -7.80), G(111.95, -7.62)], 2.4)
m.jalan_raya([P("sendang"), G(111.20, -7.02), P("alas_jati"), G(111.78, -6.98), P("tuban"), G(112.20, -7.22), P("majapahit")], 2.2); m.jalan_raya([G(110.40, -7.10), G(110.50, -7.28), G(110.57, -7.36)], 2.0); m.jalan_raya([G(107.28, -6.42), G(107.42, -6.60), G(107.52, -6.70)], 2.0); m.jalan_raya([G(112.85, -7.62), P("bromo")], 2.0)
# sawah berundak
for a, b, rx, rz, p in [(106.60, -6.98, 26, 12, 20), (107.95, -6.75, 26, 16, 0), (109.62, -7.50, 24, 12, 10), (110.30, -7.60, 18, 12, 0), (111.12, -7.42, 24, 10, 0), (112.50, -7.98, 26, 12, 0), (113.50, -8.05, 18, 12, 0), (106.55, -6.55, 14, 10, 0)]: m.terasering(a, b, rx, rz, putar=p)
del m.poi["genting"]
m.lahan([(105.45, -6.80, 70, 50, "hutan"), (106.4, -7.05, 60, 30, "hutan"), (108.6, -7.4, 80, 30, "hutan"), (111.55, -7.05, 58, 24, "hutan"), (114.32, -8.62, 48, 34, "hutan"), (113.2, -8.25, 60, 18, "hutan"), (114.28, -7.86, 40, 30, "savana"), (113.40, -7.85, 40, 16, "savana"), (112.88, -7.80, 30, 20, "abu"), (110.62, -7.50, 40, 46, "abu"), (112.42, -7.62, 62, 60, "terbuka"), (110.14, -7.70, 40, 40, "terbuka"), (110.58, -7.93, 40, 38, "terbuka"), (106.33, -6.62, 34, 34, "terbuka"), (105.42, -6.10, 30, 30, "abu"), (113.95, -8.10, 24, 24, "abu")])
m.warna(lambda X: np.clip(.95 - (X + 1000) / 2000 * .75, .12, 1))
m.tulis(f"{D}/../data")
if __name__ == "__main__" and len(sys.argv) > 1:
    Image.fromarray(m.C).save("/tmp/jawa_warna.png"); gz, gx = np.gradient(m.H, 2.0); s = np.clip(.62 + (-gx * .5 - gz * .5) * .55, 0, 1); K = (np.asarray(Image.fromarray(m.C).resize((m.nx, m.nz))) * s[..., None] * 1.3).clip(0, 255).astype(np.uint8); K[m.H < 0] = (70, 130, 170); im = Image.fromarray(K); d = ImageDraw.Draw(im)
    for n, p in m.poi.items(): x, y = (p["x"] - m.x0) / 2, (p["z"] - m.z0) / 2; d.ellipse([x - 3, y - 3, x + 3, y + 3], fill="red"); d.text((x + 4, y - 5), f"{n} {p['h']}", fill="white")
    im.resize((m.nx * 2, m.nz * 2)).save("/tmp/jawa_relief.png")
