# hewan_ringan.py - hewan sekitar dalam mutu ringan untuk game. python3 alat/hewan_ringan.py KELUAR
import os, sys, json, glob; D = os.path.dirname(os.path.abspath(__file__)); M = (os.environ.get("M3D") or os.path.dirname((glob.glob("/root/.claude/skills/**/model-3d-rig/scripts/halus3d.py", recursive=True) + glob.glob("/mnt/**/model-3d-rig/scripts/halus3d.py", recursive=True))[0])); sys.path[:0] = [M, D]
import halus3d as h; import buat_model as B; from padat import padat
L = dict(kerbau=dict(tinggi=1.5), ayam={}, monyet={}, badak=dict(tinggi=1.55), harimau=dict(tinggi=1.0), merak={}, kupu_kupu={}, bangau={}, rusa=dict(tinggi=1.25), bebek={}, ikan={}, sapi=dict(tinggi=1.5, warna="#3a2a22", perut="#e9dfd0"), kucing={}, pipit={}, kura_kura={}, komodo={})
os.makedirs(sys.argv[1], exist_ok=True)
for n, x in L.items():
    asli = B.rakit; h.MUTU["normal"] = (1.8, .22)
    def rakit(o): 
        import halus3d as hh; m = None; a = hh.MUTU
        m = B.rakit(o, "ringan"); return m
    src = B.rakit.__globals__; o = {"jenis": "hewan", "hewan": n, "nama": n, **x}
    # rakit() menimpa MUTU; pasang mutu sendiri lewat kelas Model
    class Mm(h.Model):
        def __init__(s, *a, **k): super().__init__(*a, **k); s.mutu = (1.7, .20)
    import hewan3d; lama = hewan3d.Model; hewan3d.Model = Mm; m = B.rakit(o); hewan3d.Model = lama
    m.bangun(); p = f"{sys.argv[1]}/{n}_asli.glb"; r = m.tulis(p); k = padat(p, f"{sys.argv[1]}/{n}.glb"); os.remove(p); print(n, k, "KB", r["segitiga"], "segitiga", [c[0] for c in m.klip], m.info.get("kecepatan"), flush=True)
