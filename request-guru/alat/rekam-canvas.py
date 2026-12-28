# rekam-canvas.py - merekam animasi canvas (HTML dengan fungsi mulai(opsi) dan gambar(t)) menjadi MP4 H.264 dan PNG siap unggah Instagram.
# Pakai: python3 rekam-canvas.py ucapan-animasi.html keluaran.mp4 '{"ukuran":"feed"}' [--musik musik.wav] [--logo logo.png] [--diam detik keluaran.png] [--cek 0,2,5 folder]
import sys, json, glob, base64, subprocess, pathlib, argparse, mimetypes
from playwright.sync_api import sync_playwright
p = argparse.ArgumentParser(); p.add_argument("html"); p.add_argument("keluar"); p.add_argument("opsi", nargs="?", default="{}"); p.add_argument("--musik"); p.add_argument("--logo"); p.add_argument("--fps", type=int, default=30)
p.add_argument("--diam", nargs=2, action="append", default=[]); p.add_argument("--cek", nargs=2); a = p.parse_args(); o = json.loads(a.opsi)
if a.logo: o["logo"] = f"data:{mimetypes.guess_type(a.logo)[0]};base64," + base64.b64encode(open(a.logo, "rb").read()).decode()
f = lambda n: (glob.glob(f"/root/.claude/skills/**/{n}", recursive=True) + glob.glob(f"/mnt/skills/**/{n}", recursive=True))[0]
CSS = "".join(f"@font-face{{font-family:'{k}';font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f(n),'rb').read()).decode()})}}" for k, n, w in [("Judul", "FredokaTHB-SangatTebal.ttf", 800), ("Judul", "FredokaTHB-Tebal.ttf", 600), ("Isi", "NunitoTHB-Tebal.ttf", 700)])
AMBIL = "([t,m])=>{gambar(t);return document.getElementById('c').toDataURL(m,.97).split(',')[1]}"
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.on("pageerror", lambda e: print("GALAT", e)); pg.goto(pathlib.Path(a.html).resolve().as_uri()); pg.add_style_tag(content=CSS); W, H, D = pg.evaluate("o=>mulai(o)", o)
    amb = lambda t, m="image/png": base64.b64decode(pg.evaluate(AMBIL, [t, m]))
    for t, k in a.diam: pathlib.Path(k).write_bytes(amb(float(t)))
    if a.cek:
        d = pathlib.Path(a.cek[1]); d.mkdir(parents=True, exist_ok=True)
        for t in a.cek[0].split(","): (d / f"{float(t):05.2f}.jpg").write_bytes(amb(float(t), "image/jpeg"))
    if a.keluar != "-":
        n = round(D * a.fps); c = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(a.fps), "-i", "-"] + (["-i", a.musik] if a.musik else []) + ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"] + (["-c:a", "aac", "-b:a", "192k", "-ar", "48000"] if a.musik else []) + ["-t", str(D), "-movflags", "+faststart", a.keluar]
        ff = subprocess.Popen(c, stdin=subprocess.PIPE)
        for i in range(n): ff.stdin.write(amb(i / a.fps, "image/jpeg"))
        ff.stdin.close(); sys.exit(ff.wait() or print(f"LULUS: {a.keluar} {W}x{H} {D} detik {n} bingkai"))
