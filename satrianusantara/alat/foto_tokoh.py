# foto_tokoh.py - gambar wajah (dialog) dan badan penuh (teka-teki bayangan). Perlu server lokal di folder game: python3 alat/foto_tokoh.py http://127.0.0.1:8123
import sys, os, base64, glob
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)) + '/..'; N = [os.path.basename(f)[:-4] for f in sorted(glob.glob(D + '/model/tokoh/*.glb'))]; pilih = sys.argv[2:]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); g = b.new_page(viewport=dict(width=500, height=500)); g.on('pageerror', lambda e: print('E', e)); g.on('console', lambda m: 'GPU' in m.text or print(m.text[:300])); g.goto(sys.argv[1] + '/alat/foto_tokoh.html'); g.wait_for_function('window.siap', timeout=60000)
    for n in pilih or N: open(f'{D}/gambar/{n}.webp', 'wb').write(base64.b64decode(g.evaluate('(n) => foto(n, false, 256, 256)', n).split(',')[1]))
    for n in ['gatotkaca', 'srikandi', 'timun_mas', 'buto_ijo', 'cakil', 'klana', 'petani']:
        if not pilih or n in pilih: open(f'{D}/gambar/badan_{n}.webp', 'wb').write(base64.b64decode(g.evaluate('(n) => foto(n, true, 330, 420)', n).split(',')[1]))
    b.close()
