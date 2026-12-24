"""foto.py hasil.jpg '[{shot},...]' [kolom] - foto cek model GLB (three.js, Chrome headless). Alamat file relatif terhadap ROOT (/home/claude)."""
import sys, os, json, io, subprocess, time, socket
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
ROOT = os.environ.get('RENDER_ROOT', '/home/claude'); HERE = os.path.dirname(os.path.abspath(__file__)); PORT = 8766
def server():
    s = socket.socket()
    try: s.connect(('127.0.0.1', PORT)); s.close(); return
    except OSError: pass
    subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '--directory', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1.0)
def main():
    out, shots = sys.argv[1], json.loads(sys.argv[2]); kol = int(sys.argv[3]) if len(sys.argv) > 3 else 2; server(); ims = []; errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox', '--disable-background-networking', '--disable-component-update', '--disable-sync'])
        pg = b.new_page(viewport={'width': 1024, 'height': 1024})
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('http://127.0.0.1:%d/%s' % (PORT, os.path.relpath(os.path.join(HERE, 'view.html'), ROOT))); pg.wait_for_function('window.ready === true', timeout=60000)
        for s in shots:
            names = pg.evaluate('s => window.render(s)', s); im = Image.open(io.BytesIO(pg.locator('canvas').screenshot())).convert('RGB')
            if s.get('title'): d = ImageDraw.Draw(im); d.rectangle([0, 0, 9 * len(s['title']) + 10, 22], fill='white'); d.text((5, 4), s['title'], fill=(20, 30, 50), font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14))
            ims.append(im)
        b.close()
    if os.environ.get('PISAH'):
        for i, im in enumerate(ims): im.save(os.environ['PISAH'] % i)
    if errs: print('kesalahan konsol:', errs[:4])
    w = max(i.width for i in ims); br = (len(ims) + kol - 1) // kol; S = Image.new('RGB', (min(kol, len(ims)) * w, br * w), 'white')
    for i, im in enumerate(ims): S.paste(im, ((i % kol) * w, (i // kol) * w))
    if S.width > 1900: S = S.resize((1900, int(S.height * 1900 / S.width)), Image.LANCZOS)
    S.save(out, quality=90); print('klip:', names, S.size)
main()
