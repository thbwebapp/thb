# kostum.py - 5 kostum Kirara: pendekar langit yang riang dan berani
from lemari import *; from tokoh import *
def dasar_(): warna(); kepala_()
def alat_(): (pedang_sayap(), tangan())                                        # pedang dan sarungnya dipakai semua jurus
def kaus_(w):
    for n, sd in SISI: X = titik_kaki(sd); padat("kaus_kaki", kapsul(X(0, .062, -.008), X(0, .200, -.008), .0275, .0350), .0042, 420, lambda V, sd=sd: w_kaki(V, sd), "kaus_bawah", garis=.0012)
    cat_polos(kaus_bawah=w)
def pakai(f, kaus=None): return lambda: (dasar_(), f(), kaus and kaus_(kaus), alat_())
ASAL = ("#173462", "#1f3e74", "#20437b", "#234a8a", "#234f96", "#2f66ae", "#316bb3", "#3a78c2", "#5a9cd8", "#72b2e1", "#8fc8ec", "#a6d6f2", "#cde8f8", "#58b8f2")
def rona_(W, x=()): return list(zip(ASAL, W)) + [("#c8a049", x[0] if x else "#c8a049"), ("#f0f4fa", x[1] if len(x) > 1 else "#f0f4fa"), ("#d4dde7", x[2] if len(x) > 2 else "#d4dde7"), ("#594638", "#594638")]
KOSTUM = [
    dict(id="fajar_jingga", nama="Fajar Jingga", ganti=rona_(("#5a1f2c", "#6e2733", "#7e2d38", "#8e343c", "#983a3e", "#b94d42", "#c05244", "#d06a4a", "#e8905c", "#f2aa6e", "#f9c48a", "#fcd6a4", "#fee8cc", "#ff8a5c"), ("#d8a84a", "#fdf4ea", "#f0dccb")), lebar=.060),
    dict(id="malam_bintang", nama="Malam Berbintang", ganti=rona_(("#14122e", "#1a173c", "#1f1b48", "#262156", "#2b2560", "#3a3180", "#413790", "#5346a6", "#7566c8", "#8f82da", "#a99ee8", "#c0b8f2", "#ddd8fb", "#c9a4ff"), ("#b9bfd4", "#e9e6f6", "#b9b4d6")), lebar=.060),
    dict(id="batik_mega", nama="Batik Mega Mendung", bentuk=pakai(lambda: s_batik("#1f4f92", [pola("mega", "#f2f8ff", "#6fb2e6", jarak=.108)], "#1e2c4a", True, True, "#e6c060", ("#2a2f45", "#171b2b", None, None, "#e6c060"), tangan_=False), "#1e2c4a")),
    dict(id="jaket_layang", nama="Jaket Klub Layang-layang", bentuk=pakai(lambda: s_varsity("#3f93d8", "#ffffff", "#ffc84a", "#fff6e0", ("panjang", "#35507e"), ("#3f93d8", "#ffffff", "#ffc84a"), True, ("sayap", "#ffffff", "#ffc84a"), False, ("sayap", "#ffffff", "#ffc84a")), "#ffffff")),
    dict(id="mantel_salju", nama="Mantel Salju Branjangan", bentuk=pakai(lambda: s_mantel("#e9eef5", ("#5aa9e0", "#ffffff"), ("panjang", "#33507c"), ("#7a5a40", "#3a2a20"), "#c9a04a", True, "#c8d9ea", tangan_=False, dalam="#33507c", lambang=("bulu", "#5aa9e0", "#c9a04a")))),
]
