#!/usr/bin/env python3
"""anime.py - perintah pembuat model 3D anime
  python3 anime.py buat tokoh.py -o hasil [--ringan]   bentuk + rig + gerakan -> hasil/<nama>.glb (dan <nama>_ringan.glb), lalu diperiksa
  python3 anime.py gerak tokoh.py -o hasil [Klip,Klip] hanya gerakan (memakai bentuk yang tersimpan, +-15 detik)
  python3 anime.py arah hasil/x.glb                    lembar 8 arah + wajah + tangan  -> x_arah.jpg
  python3 anime.py wajah hasil/x.glb                   wajah dari dekat: 4 arah, kedip, mulut terbuka -> x_wajah.jpg
  python3 anime.py lembar hasil/x.glb                  tiga saat dari tiap gerakan     -> x_gerak.jpg
  python3 anime.py saat hasil/x.glb Tendang 0:.2:.4:.6 [sudut]   bingkai pilihan satu gerakan -> x_Tendang.jpg
  python3 anime.py dekat hasil/x.glb Pukul 0.36 tangan_kanan [zum 5]     foto dekat satu tulang dari 6 arah -> x_dekat.jpg
  python3 anime.py cek hasil/x.glb ...                 validator glTF, pergelangan, telapak, sambungan
  python3 anime.py kaki tokoh.py -o hasil Tendang      angka lutut, telapak tumpu, laju kaki tiap 0,05 dtk
  python3 anime.py halaman hasil/x.glb -o hasil/halaman [--judul "..."]   halaman penampil (index.html + model.glb)
  python3 anime.py foto hasil/x.glb [Klip t]           pratinjau 400 x 400 untuk koleksi -> x.jpg
  python3 anime.py video hasil/x.glb x.mp4 Pukul Tendang ...            klip MP4"""
import sys, os, subprocess, importlib.util, pickle, json, struct, time
D_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D_); sys.dont_write_bytecode = True
def pasang():
    q = [p for m, p in (("numpy", "numpy"), ("scipy", "scipy"), ("skimage", "scikit-image"), ("fast_simplification", "fast-simplification"), ("PIL", "pillow"), ("skia", "skia-python"), ("xatlas", "xatlas"), ("numba", "numba"), ("trimesh", "trimesh"), ("embreex", "embreex")) if importlib.util.find_spec(m) is None]
    if q: print("Memasang", *q, "(sekali) ...", flush=True); subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", *q], check=True)
def opsi(a, n, d=None):
    if n in a: i = a.index(n); v = a[i + 1]; del a[i:i + 2]; return v
    return d
def muat_tokoh(f):
    s = importlib.util.spec_from_file_location("tokoh", f); m = importlib.util.module_from_spec(s); sys.modules["tokoh"] = m; sys.path.insert(1, os.path.dirname(os.path.abspath(f))); s.loader.exec_module(m); return m
def buat(f, o, hanya_gerak=False, klip=None):
    import warnings; warnings.filterwarnings("ignore"); t0 = time.time(); m = muat_tokoh(f); import numpy as np, dasar; from dasar import TK, RINGAN; nm = getattr(m, "BERKAS", None) or m.NAMA.lower().replace("-", "_").replace(" ", "_"); os.makedirs(o + "/.simpan", exist_ok=True); pk = f"{o}/.simpan/{nm}{'_ringan' if RINGAN else ''}.pkl"; TK.UKURAN.update(getattr(m, "UKURAN", {})); TK.EFEK.update(getattr(m, "EFEK", {}))
    if not hanya_gerak: import rakit; m.bentuk(); D = rakit.rakit(f"{o}/.simpan/{nm}_atlas.jpg"); pickle.dump(D, open(pk, "wb"))
    elif not os.path.exists(pk): sys.exit("PERBAIKI: belum ada bentuk tersimpan, jalankan 'buat' dulu")
    else: D = pickle.load(open(pk, "rb"))
    import gerak, efek, glb, klip as KL; gerak.siap(D); m.gerak(); H = gerak.hitung(hanya=klip); H = {k[0]: H[k[0]] for k in TK.KLIP if k[0] in H}; efek.bangun(efek.perlu(H), TK.EFEK, H); [efek.EF.update({n: v}) for n, v in getattr(m, "EFEK_SENDIRI", {}).items()]; glb.TK_CAHAYA[0] = TK.EFEK.get("cahaya", glb.TK_CAHAYA[0]); g, sk, akar, M = glb.tubuh(D, True, nm); glb.tulis_klip(g, H, glb.pasang_efek(g, akar)); keluar = f"{o}/{nm}{'_ringan' if RINGAN else ''}.glb"
    n = g.simpan(keluar, dict(skin=sk, akar_scene=akar), dict(nama=m.NAMA, versi=m.VERSI, tinggi=round(D["tinggi"], 3), wajah=D["WAJAH"].get("ringkas", ""), warna=TK.EFEK.get("utama", "#8a7cff"), warna2=TK.EFEK.get("percik", "#ffe08a"), kecepatan={k: round(float(v) * D["skala"], 2) for k, v in KL.KEC.items() if k in H})); print(f"{keluar}  {n // 1024} KB  klip: {', '.join(H)}  tulang: {len(dasar.TL)}  {time.time() - t0:.0f} dtk"); return keluar
def rakit_satu(f, o, k):
    import warnings; warnings.filterwarnings("ignore"); m = muat_tokoh(f); from dasar import TK; import ganti_kostum as GK; TK.UKURAN.update(getattr(m, "UKURAN", {})); TK.EFEK.update(getattr(m, "EFEK", {})); pickle.dump(GK.rakit_kostum(m, f, k), open(f"{o}/.simpan/kostum_{k}.pkl", "wb"))
def kostum(f, o, hanya=None, klip=None):
    """asli + semua kostum dari kostum.py dalam satu GLB ringan. hanya = nomor kostum yang dibangun ulang (yang lain dari simpanan)"""
    import warnings; warnings.filterwarnings("ignore"); t0 = time.time(); os.makedirs(o + "/.simpan", exist_ok=True); os.environ["RINGAN"] = "1"; m = muat_tokoh(f); import dasar, ganti_kostum as GK; from dasar import TK; TK.UKURAN.update(getattr(m, "UKURAN", {})); TK.EFEK.update(getattr(m, "EFEK", {})); L_ = GK.muat_kostum(f); K = [0] + [i + 1 for i, q in enumerate(L_) if not q.get("ganti")]; pk = lambda k: f"{o}/.simpan/kostum_{k}.pkl"; bangun = [k for k in K if hanya is None or k in hanya or not os.path.exists(pk(k))]; jalan = []; gagal = 0
    for k in bangun:
        while sum(p.poll() is None for p in jalan) >= max(1, int(os.environ.get("KERJA", os.cpu_count() or 1))): time.sleep(.3)
        jalan.append(subprocess.Popen([sys.executable, os.path.abspath(__file__), "_kostum", f, str(k), "-o", o]))
    gagal = [k for k, p in zip(bangun, jalan) if p.wait()]
    if gagal: sys.exit(f"PERBAIKI: kostum {gagal} gagal dibangun")
    DD = {k: pickle.load(open(pk(k), "rb")) for k in K}; D, peta = GK.gabung_rangka(DD); nm = getattr(m, "BERKAS", None) or m.NAMA.lower().replace("-", "_").replace(" ", "_")
    import gerak, efek, glb, klip as KL; gerak.siap(D); KL.klip_siap("Diam") if klip == "Diam" else m.gerak(); H = gerak.hitung(hanya=klip.split(",") if klip else None); H = {q[0]: H[q[0]] for q in TK.KLIP if q[0] in H}; efek.bangun(efek.perlu(H), TK.EFEK, H); [efek.EF.update({n: v}) for n, v in getattr(m, "EFEK_SENDIRI", {}).items()]; glb.TK_CAHAYA[0] = TK.EFEK.get("cahaya", glb.TK_CAHAYA[0]); g, sk, akar, M = GK.tubuh_kostum(DD, D, peta, nm, L_); glb.tulis_klip(g, H, glb.pasang_efek(g, akar)); keluar = f"{o}/{nm}_kostum.glb"
    n = g.simpan(keluar, dict(skin=sk, akar_scene=akar), dict(nama=m.NAMA, versi=m.VERSI, tinggi=round(D["tinggi"], 3), wajah=D["WAJAH"].get("ringkas", ""), warna=TK.EFEK.get("utama", "#8a7cff"), warna2=TK.EFEK.get("percik", "#ffe08a"), kostum=["Asli"] + [q["nama"] for q in L_], kecepatan={k: round(float(v) * D["skala"], 2) for k, v in KL.KEC.items() if k in H})); print(f"{keluar}  {n // 1024} KB  kostum: {', '.join(q['nama'] for q in L_)}  tulang: {len(dasar.TL)}  {time.time() - t0:.0f} dtk"); gagal = cek([keluar])
    try: import pratinjau as P; P.padat(keluar, keluar, "penuh")
    except Exception as e: print("CATATAN: berkas kostum belum dikecilkan:", str(e)[:200])
    sys.exit(1 if gagal else 0)
def tema(w1, w2):
    """warna halaman penampil dari warna EFEK tokoh: latar gelap senada, tombol, dan sorot"""
    import colorsys; f = lambda h: colorsys.rgb_to_hls(*[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); x = lambda h, l, s: "#%02x%02x%02x" % tuple(round(c * 255) for c in colorsys.hls_to_rgb(h, l, s)); h, l, s = f(w1); s = min(s, .62) if s > .08 else 0; g, m, t = f(w2)
    return dict(MALAM=x(h, .055, s * .75), AIR=x(h, .165, s * .8), CAHAYA=x(h, .38, s * .75), INK=x(h, .955, s), SOROT=x(g, max(m, .72), min(t, .9)), PUDAR=x(h, .80, s * .7), BAWAH=x(h, .05, s * .7), TOMBOL=x(h, .24, s * .75), AKSI=x(h, .46, s * .75), GELAP=x(h, .16, s * .7), TEPI=x(h, .56, s * .7), TERANG=x(h, .92, s), LANTAI=x(h, .21, s * .55), KILAU=x(h, .74, 1 if s else 0))
def baca(f): b = open(f, "rb").read(); n = struct.unpack_from("<I", b, 12)[0]; return json.loads(b[20:20 + n]), b[28 + n:]
def cek(F):
    """validator + pergelangan (tekuk <= 30, puntir <= 90) + telapak tidak menembus lantai + awal-akhir klip menyambung"""
    import numpy as np, pratinjau as P; gagal = 0
    def mat(q): x, y, z, w = q / np.linalg.norm(q); return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    for f in F:
        G, B = baca(f); N = G["nodes"]; S = []; v = P.periksa(f); S += [f"validator: {x}" for x in v["m"]] if v["e"] or v["w"] else []; ind = {c: i for i, n in enumerate(N) for c in n.get("children", [])}; ix = {n.get("name"): i for i, n in enumerate(N)}; rapat = []
        def ak(i, k): a = G["accessors"][i]; w = G["bufferViews"][a["bufferView"]]; return np.frombuffer(B, np.float32, a["count"] * k, w.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
        kaki = {s: N[ix[f"kaki_{s}"]] for s in ("kanan", "kiri")}; sk = 1.0; yk = 0; i = ix["kaki_kanan"]
        while i is not None: yk += N[i].get("translation", (0, 0, 0))[1]; i = ind.get(i)
        sk = yk / .085
        for an in G.get("animations", []):
            K = {}; akhir = 0
            for c in an["channels"]:
                p = c["target"]["path"]
                if p in ("rotation", "translation"): s = an["samplers"][c["sampler"]]; K[c["target"]["node"], p] = (ak(s["input"], 1)[:, 0], ak(s["output"], 4 if p == "rotation" else 3)); akhir = max(akhir, float(ak(s["input"], 1)[-1, 0]))
            def pada(i, p, t, d):
                if (i, p) not in K: return np.array(d, float)
                T, V = K[i, p]; j = int(np.clip(np.searchsorted(T, t) - 1, 0, max(0, len(T) - 2))); u = 0 if len(T) < 2 else float(np.clip((t - T[j]) / max(T[j + 1] - T[j], 1e-9), 0, 1)); return V[j] * (1 - u) + V[min(j + 1, len(V) - 1)] * u
            def dunia(i, t): M = np.eye(4); M[:3, :3] = mat(pada(i, "rotation", t, N[i].get("rotation", (0, 0, 0, 1)))); M[:3, 3] = pada(i, "translation", t, N[i].get("translation", (0, 0, 0))); return dunia(ind[i], t) @ M if i in ind else M
            for s in ("kanan", "kiri"):
                i = ix[f"tangan_{s}"]; ar = np.array(N[i]["translation"]); ar = ar / np.linalg.norm(ar); mk = [0, 0]
                for q in (K[i, "rotation"][1] if (i, "rotation") in K else []): D = mat(q); w = np.sqrt(max(0, 1 + np.trace(D))) / 2; x = np.array([D[2, 1] - D[1, 2], D[0, 2] - D[2, 0], D[1, 0] - D[0, 1]]) / max(4 * w, 1e-9); mk = np.maximum(mk, (np.degrees(np.arccos(np.clip(ar @ D @ ar, -1, 1))), np.degrees(2 * np.arctan2(abs(x @ ar), w))))
                if mk[0] > 30 or mk[1] > 90: S.append(f"pergelangan {s} pada {an['name']}: tekuk {mk[0]:.0f} puntir {mk[1]:.0f}")
            y = min((dunia(ix[f"kaki_{s}"], t) @ np.append(np.array(p) * sk, 1))[1] for t in np.linspace(0, akhir, 41) for s in ("kanan", "kiri") for p in ((0, -.085, .112), (0, -.085, -.062), (.035, -.085, .06), (-.035, -.085, .06))); rapat.append(f"{an['name']} {y * 100:+.1f}")
            if y < -.010 * sk: S.append(f"telapak menembus lantai {y * 100:.1f} cm pada {an['name']}")
            q0 = max([np.abs(np.abs((V[0] * V[-1]).sum()) - 1) for (i, p), (T, V) in K.items() if p == "rotation" and not N[i].get("name", "").startswith("efek")] + [0])
            if q0 > .004 and not an.get("extras", {}).get("peralihan"): S.append(f"awal dan akhir {an['name']} tidak menyambung")
        gagal += bool(S); print(("PERBAIKI " if S else "LULUS ") + f, f"{os.path.getsize(f) // 1024} KB", "| telapak terendah (cm): " + ", ".join(rapat)); [print("   -", x) for x in S]
    return gagal
def papan(glb, keluar, K, kol, w=330, h=430):
    from PIL import Image, ImageDraw; import pratinjau as P; L = P.Layar(); L.muat(glb); F = [(n, P.alas(L.foto(w=w, h=h, **k), "#dfe6ec")) for n, k in K]; o = Image.new("RGB", (kol * w, -(-len(F) // kol) * h), "#dfe6ec"); g = ImageDraw.Draw(o)
    for i, (n, f) in enumerate(F): o.paste(f, (i % kol * w, i // kol * h)); g.text((i % kol * w + 8, i // kol * h + 6), n, fill="#22303c", font_size=20)
    o.save(keluar, quality=90); print(keluar, *L.log[:3]); L.tutup(); return keluar
def utama(a):
    if not a or a[0] in ("-h", "--help"): print(__doc__); return
    p = a.pop(0); pasang(); o = opsi(a, "-o", "hasil"); klip_ = opsi(a, "--klip"); nol = lambda f, s: os.path.splitext(f)[0] + s
    if p == "buat":
        if os.environ.get("RINGAN"): buat(a[0], o); return
        r = "--ringan" in a; F = [buat(a[0], o)]
        if r: subprocess.run([sys.executable, os.path.abspath(__file__), "buat", a[0], "-o", o], env={**os.environ, "RINGAN": "1"}, check=True); F.append(F[0][:-4] + "_ringan.glb")
        sys.exit(1 if cek(F) else 0)
    if p == "_kostum": rakit_satu(a[0], o, int(a[1])); return
    if p == "kostum": kostum(a[0], o, [int(x) for x in a[1].split(",")] if len(a) > 1 else None, klip_); return
    if p == "gerak": buat(a[0], o, True, a[1].split(",") if len(a) > 1 else None)
    elif p == "arah": papan(a[0], nol(a[0], "_arah.jpg"), [(f"{z} derajat", dict(az=z, el=6)) for z in (0, 35, 90, 145, 180, 215, 270, 325)] + [("wajah", dict(az=0, el=2, zum=3.2, tengah=[0, .38, 0])), ("wajah 3/4", dict(az=38, el=4, zum=3.0, tengah=[0, .38, 0])), ("wajah samping", dict(az=90, el=2, zum=3.0, tengah=[0, .38, 0])), ("tangan kanan", dict(az=-30, el=0, zum=4, tengah=[-.22, .02, .02]))], 4)
    elif p == "wajah":
        q = lambda az, k=0, m=0: dict(az=az, el=1, zum=4.6, tulang="kepala", geser=[0, .135, 0], mimik=dict(kedip_kanan=k, kedip_kiri=k, mulut_buka=m)); papan(a[0], nol(a[0], "_wajah.jpg"), [(f"{z} derajat", q(z)) for z in (0, 30, -30, 90)] + [("kedip", q(15, 1)), ("setengah kedip", q(15, .5)), ("bicara", q(0, 0, 1)), ("sebadan", dict(az=20, el=5, mimik={}))], 4, 420, 440)
    elif p == "lembar": kl = [(x["name"], max(G["accessors"][s["input"]]["max"][0] for s in x["samplers"])) for G in [baca(a[0])[0]] for x in G["animations"]]; papan(a[0], nol(a[0], "_gerak.jpg"), [(f"{n} {t * d:.2f}", dict(az=35, el=8, klip=n, t=t * d)) for n, d in kl for t in (.2, .4, .6, .8)], 8, 280, 350)
    elif p == "saat": papan(a[0], nol(a[0], f"_{a[1]}.jpg"), [(f"{a[1]} {t}", dict(az=float(a[3]) if len(a) > 3 else 40, el=5, klip=a[1], t=float(t))) for t in a[2].split(":")], 6)
    elif p == "dekat": papan(a[0], nol(a[0], "_dekat.jpg"), [(f"{a[3]} {z}/{e}", dict(klip=a[1], t=float(a[2]), tulang=a[3], az=z, el=e, zum=float(a[4]) if len(a) > 4 else 5)) for z, e in ((0, 5), (60, 5), (-60, 5), (180, 5), (0, 65), (0, -55))], 3, 420, 380)
    elif p == "lemari":
        n_ = baca(a[0])[0]["asset"]["extras"]["kostum"]; kl = a[1] if len(a) > 1 else "Diam"; tt = [float(x) for x in a[2].split(":")] if len(a) > 2 else [.5]; az = [float(x) for x in a[3].split(":")] if len(a) > 3 else [20, 200]; papan(a[0], nol(a[0], f"_{kl}.jpg"), [(f"{i} {n}", dict(az=z, el=5, klip=kl, t=t, kostum=i)) for i, n in enumerate(n_) for t in tt for z in az], 2 * len(tt) * len(az) if len(tt) * len(az) < 5 else len(tt) * len(az), 300, 430)
    elif p == "cek": sys.exit(1 if cek(a) else 0)
    elif p == "kaki":
        m = muat_tokoh(a[0]); import math, numpy as np, gerak as R; from dasar import TK, YA; nm = getattr(m, "BERKAS", None) or m.NAMA.lower().replace("-", "_").replace(" ", "_"); R.siap(pickle.load(open(f"{o}/.simpan/{nm}.pkl", "rb"))); m.gerak(); f, d = next((k[2], k[1]) for k in TK.KLIP if k[0] == a[1]); p0 = {}
        sd = lambda W, n: math.degrees(math.acos(np.clip(R.nrm(W[f"betis_{n}"][:3, 3] - W[f"paha_{n}"][:3, 3]) @ R.nrm(W[f"kaki_{n}"][:3, 3] - W[f"betis_{n}"][:3, 3]), -1, 1)))
        for t in np.arange(0, d + .001, .05): W = R.pose(f(t)); print(f"{t:.2f}", *[f"| {n}: lutut {sd(W, n):4.0f} ujung {np.round((W[f'kaki_{n}'] @ np.array([0, -YA, .112, 1]))[:3] * 100, 1)} laju {np.linalg.norm(W[f'kaki_{n}'][:3, 3] - p0.get(n, W[f'kaki_{n}'][:3, 3])) / .05:4.1f} m/s" for n in ("kanan", "kiri")]); p0 = {n: W[f"kaki_{n}"][:3, 3] for n in ("kanan", "kiri")}
    elif p == "halaman":
        import shutil, html; G = baca(a[0])[0]; e = G["asset"]["extras"]; j = opsi(a, "--judul", e["nama"]); ks = opsi(a, "--kostum"); tg = "hasil/halaman" if o == "hasil" else o; os.makedirs(tg, exist_ok=True); s = open(D_ + "/halaman.html").read()
        for k, v in dict(**tema(e.get("warna", "#8a7cff"), e.get("warna2", "#ffe08a")), JUDUL=html.escape(j), VERSI=e["versi"], TINGGI=str(e["tinggi"]), BYTE=str(os.path.getsize(a[0])), KOSTUM=json.dumps(baca(ks)[0]["asset"]["extras"]["kostum"] if ks else [], ensure_ascii=False)).items(): s = s.replace("{{" + k + "}}", v)
        open(tg + "/index.html", "w").write(s); shutil.copy(a[0], tg + "/model.glb"); ks and shutil.copy(ks, tg + "/kostum.glb"); print(tg + "/index.html")
    elif p == "padat": import pratinjau as P; P.padat(a[0], a[1] if len(a) > 1 else a[0], a[2] if len(a) > 2 else "ringkas")
    elif p == "foto": import pratinjau as P; L = P.Layar(); L.muat(a[0]); k = dict(klip=a[1], t=float(a[2])) if len(a) > 2 else dict(klip="Diam", t=.5); P.alas(L.foto(w=400, h=400, az=28, el=6, **k), "#e3ecf3").save(nol(a[0], ".jpg"), quality=90); L.tutup(); print(nol(a[0], ".jpg"))
    elif p == "video": import pratinjau as P; print(P.video(a[0], a[1], [(n, None, 35) for n in a[2:]], 720, 900))
    else: sys.exit(__doc__)
if __name__ == "__main__": utama(sys.argv[1:])
