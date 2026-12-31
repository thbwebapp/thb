# pratinjau.py - merender GLB dengan three.js (Chromium tanpa layar): lembar cek, potret, klip MP4.
import base64, functools, http.server, io, json, os, shutil, subprocess, sys, threading
DIR = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.expanduser("~/.cache/tiga"); VERSI = "0.187.0"


def alat(validator=True):
    """Unduh three.js dan gltf-validator sekali (npm, ±15 detik)."""
    os.makedirs(CACHE, exist_ok=True)
    if not os.path.exists(f"{CACHE}/node_modules/three/build/three.module.js"): print("Memasang three.js dan gltf-validator (sekali) …", flush=True); subprocess.run(f"npm init -y >/dev/null 2>&1; npm i --no-audit --no-fund three@{VERSI} gltf-validator@2.0.0-dev.3.10 >/dev/null 2>&1", shell=True, cwd=CACHE, check=True)
    return f"{CACHE}/node_modules"
def alat_padat():
    """alat pengecil GLB (gltf-transform, meshoptimizer, sharp), sekali saja"""
    alat(); q = ["@gltf-transform/core", "@gltf-transform/extensions", "@gltf-transform/functions", "meshoptimizer", "sharp"]
    if not all(os.path.isdir(f"{CACHE}/node_modules/{n}") for n in q): print("Memasang alat pengecil GLB (sekali) …", flush=True); subprocess.run("npm i --no-audit --no-fund @gltf-transform/core@4 @gltf-transform/extensions@4 @gltf-transform/functions@4 meshoptimizer sharp >/dev/null 2>&1", shell=True, cwd=CACHE, check=True)
    return f"{CACHE}/node_modules"
def padat(masuk, keluar, mode="penuh", mutu=82):
    """kecilkan GLB; mode ringkas = WebP + 16 bit (tanpa pembaca tambahan), penuh = ditambah meshopt (perlu MeshoptDecoder)"""
    tmp = keluar + ".tmp"; subprocess.run(["node", DIR + "/padat.mjs", masuk, tmp, mode, str(mutu)], check=True, env={**os.environ, "MODUL": alat_padat()}, stdout=subprocess.DEVNULL); a, b = os.path.getsize(masuk), os.path.getsize(tmp); os.replace(tmp, keluar); print(f"{keluar}  {a // 1024} KB -> {b // 1024} KB ({mode})"); return keluar


class Layar:
    def __init__(s, folder="/"):
        from playwright.sync_api import sync_playwright
        nm = alat()
        class H(http.server.SimpleHTTPRequestHandler):
            def translate_path(q, p):
                p = p.split("?")[0]
                return f"{nm}/three{p[6:]}" if p.startswith("/three/") else p[4:] if p.startswith("/glb/") else DIR + p
            def log_message(q, *a): pass
        H.extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", ".glb": "model/gltf-binary"}
        s.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=s.srv.serve_forever, daemon=True).start(); s.pw = sync_playwright().start(); s.b = s.pw.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); s.p = s.b.new_page(viewport={"width": 640, "height": 640}); s.log = []; s.p.on("console", lambda m: m.type in ("error", "warning") and "GPU stall" not in m.text and "GL Driver" not in m.text and s.log.append(m.text[:200])); s.p.on("pageerror", lambda e: s.log.append("GALAT " + str(e)[:300])); s.p.goto(f"http://127.0.0.1:{s.srv.server_port}/lihat.html"); s.p.wait_for_function("window.siap", timeout=60000)
    def muat(s, glb): return s.p.evaluate("(u) => muat(u)", "/glb" + os.path.abspath(glb) + f"?{os.path.getmtime(glb)}")
    def foto(s, **k):
        from PIL import Image
        k = {"w": 420, "h": 520, "az": 25, "el": 8, **k}; d = s.p.evaluate("(k) => { jepret(k); return document.querySelector('canvas').toDataURL('image/png'); }", k); return Image.open(io.BytesIO(base64.b64decode(d.split(",")[1]))).convert("RGBA")
    def tutup(s): s.b.close(); s.pw.stop(); s.srv.shutdown()


def alas(im, w="#e3ecf3"):
    from PIL import Image
    o = Image.new("RGBA", im.size, w); o.alpha_composite(im); return o.convert("RGB")


def lembar(glb, keluar, L=None, u=(300, 380), wajah=True):
    """Lembar cek: empat arah + wajah + tiga saat dari tiap klip."""
    from PIL import Image, ImageDraw
    m = L or Layar(); I = m.muat(glb); kl = [k for k in I["klip"]]; tinggi = I["max"][1] - I["min"][1]; lebar = max(I["max"][0] - I["min"][0], I["max"][2] - I["min"][2]); W, H = u if tinggi > lebar * .8 else (u[1], u[0]); K = [("depan", dict(az=0)), ("3/4", dict(az=35)), ("samping", dict(az=90)), ("belakang", dict(az=180)), ("3/4 kiri", dict(az=-35, el=25))] + ([("wajah", dict(az=12, el=3, zum=3.0, tengah=[0, .36, 0]))] if wajah else [])
    for n, d in kl: K += [(f"{n} {int(f * 100)}%", dict(az=40, el=10, klip=n, t=d * f)) for f in (.2, .5, .8)]
    kol = 9 if W < H else 7; F = [(n, alas(m.foto(w=W, h=H, **k))) for n, k in K]; o = Image.new("RGB", (kol * W, -(-len(F) // kol) * H), "#e3ecf3"); g = ImageDraw.Draw(o)
    for i, (n, f) in enumerate(F): o.paste(f, (i % kol * W, i // kol * H)); g.text((i % kol * W + 8, i // kol * H + 6), n, fill="#22303c", font_size=20)
    o.save(keluar, quality=88); L or m.tutup(); return m.log


def periksa(glb):
    nm = alat(); r = subprocess.run(["node", "-e", f"const v=require('{nm}/gltf-validator'),fs=require('fs');v.validateBytes(new Uint8Array(fs.readFileSync(process.argv[1])),{{maxIssues:20}}).then(r=>console.log(JSON.stringify({{e:r.issues.numErrors,w:r.issues.numWarnings,m:r.issues.messages.slice(0,8).map(x=>x.code+' '+x.pointer+' '+x.message)}})))", glb], capture_output=True, text=True); return json.loads(r.stdout) if r.stdout.strip() else dict(e=1, w=0, m=[r.stderr[-300:]])


def video(glb, keluar, daftar, w=1280, h=720, fps=30, latar="#dfe9f2", putar=10):
    """Klip MP4 dari GLB. daftar = [(nama klip, detik atau None, sudut kamera)]."""
    from PIL import Image
    L = Layar(); I = L.muat(glb); K = dict(I["klip"]); salah = [n for n, _, _ in daftar if n not in K]
    if salah: L.tutup(); raise SystemExit(f"PERBAIKI: klip {', '.join(salah)} tidak ada. Pilihan: {', '.join(K)}")
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", keluar], stdin=subprocess.PIPE); L.p.evaluate("(w) => latar(w)", latar)
    for n, d, az in daftar:
        d = d or max(3.0, K[n]); N = int(d * fps)
        for i in range(N): b = L.p.evaluate("(k) => { jepret(k); return document.querySelector('canvas').toDataURL('image/jpeg', .94); }", dict(w=w, h=h, az=az + putar * (i / N - .5), el=8, klip=n, t=(i / fps) % K[n])); p.stdin.write(base64.b64decode(b.split(",")[1]))
    p.stdin.close(); p.wait(); L.tutup(); return keluar
