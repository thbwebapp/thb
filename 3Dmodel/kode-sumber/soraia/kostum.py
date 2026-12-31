# kostum.py - 5 kostum Soraia: ahli bintang yang teliti
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_soraia(); hiasan_kepala(); monokel()
def alat_(): bawaan()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="anggur_senja", nama="Senja Anggur", ganti=[("#202441", "#3a1226"), ("#4a496c", "#7a3a5a"), ("#2f324d", "#581e36"), ("#333752", "#5e2440"), ("#383a69", "#6a2048"), ("#696187", "#b0688a"), ("#25293e", "#3a1a2a"), ("#2b3049", "#44202f"), ("#1b1f38", "#30101f"), ("#2f3451", "#5c2038"), ("#2c3257", "#6a2442"), ("#262d4e", "#541a34"), ("#2d324e", "#5a2238"), ("#2f3453", "#5c2240")]),
    dict(id="fajar_emas", nama="Fajar Emas", ganti=[("#202441", "#7a4a1a"), ("#4a496c", "#c08a3a"), ("#2f324d", "#e8dcc4"), ("#333752", "#d8c6a0"), ("#383a69", "#f0c060"), ("#696187", "#fbe6b0"), ("#25293e", "#5a3a1e"), ("#2b3049", "#6a4626"), ("#1b1f38", "#4a2e16"), ("#2f3451", "#e2d4b4"), ("#2c3257", "#a86a24"), ("#262d4e", "#8a541c"), ("#2d324e", "#e6d8ba"), ("#2f3453", "#b0742a")]),
    dict(id="gaun_galaksi", nama="Gaun Galaksi", bentuk=pakai(lambda: s_gaun("#2f3270", "#1c1e4a", [pola("bintang", "#ffe08a", "#ffffff", .012, .056, 3), pola("titik", "#c9b8ff", None, .005, .030, 8)], "#c9a24a", "#c9a24a", .115, .190, gradasi="#6a4ab0", lebar=1.28, motif_atas=pola("titik", "#dfe4ff", None, .003, .022, 5, .8)))),
    dict(id="kebaya_langit", nama="Kebaya Langit Malam", bentuk=pakai(lambda: s_kebaya("#4a58b0", "#1f2148", pola("truntum", "#e8c96a", "#8a94e0", jarak=.050), "#dfe4ff", "#e8c96a", "#2a2c60", motif_atas=pola("bintang", "#dfe4ff", "#ffe08a", .011, .044, 5, .9)))),
    dict(id="seragam_bintang", nama="Seragam Klub Astronomi", bentuk=pakai(lambda: s_seragam("#2c3260", "#ffffff", "#c9a24a", ("rok", "#4a5290", None, True, "#23264a"), lambang=("bulan", "#ffe08a", "#ffffff"), pita_=True, kotak=("#6a72b8", "#ffe08a")))),
]
