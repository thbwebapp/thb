# alat_uji.py - pembuka game di Chromium untuk uji (perlu server.py dan pip playwright). #uji membuka window.SN.
import os
import sys, time
from playwright.sync_api import sync_playwright
class Uji:
    def __init__(s, W=1100, H=620, uji=True, sentuh=False):
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); s.g=s.b.new_context(viewport=dict(width=W,height=H),has_touch=sentuh,is_mobile=sentuh).new_page(); s.log=[]; s.g.on('console',lambda m:('GPU stall' in m.text or 'favicon' in m.text) or s.log.append(m.type+': '+m.text[:700])); s.g.on('pageerror',lambda e:s.log.append('E: '+str(e)[:900]+' '+str(getattr(e,'stack',''))[:500])); s.g.on('requestfailed',lambda r:s.log.append('RF '+r.url)); s.g.set_default_timeout(180000)
        s.g.goto('http://127.0.0.1:8123/index.html'+('#uji' if uji else '')); s.tunggu('window.SN && window.SN.siap')
    def e(s,k,*a): return s.g.evaluate(k,*a)
    def tunggu(s,k,t=180):
        a=time.time()
        while time.time()-a<t:
            if s.e('() => !!('+k+')'): return True
            time.sleep(.15)
        print('HABIS WAKTU',k); s.cetak(); return False
    def cetak(s): [print(' ',x) for x in s.log]; s.log.clear()
    def foto(s,f): s.g.screenshot(path=f,type='jpeg',quality=86)
    def mulai(s,data='SN.dataBaru()'): return s.e('async () => { SN.G.r.setAnimationLoop(null); try { await SN.mulai('+data+'); return "ok"; } catch (e) { return e.stack; } }')
    def gambar(s): s.e('() => { const G = SN.G, k = G.kamera, q = G.mode === "dialog" ? G.dialog.kam : G.mode === "adegan" ? G.adegan.kam : null; if (q) { k.position.copy(q.p); k.lookAt(q.l); } else for (let i = 0; i < 40; i++) G.pemain.kamera(k, .05); while (G.medan.perbarui(k.position.x, k.position.z, G.mutu.jauh, 40)); G.ui.tik(.05, k, innerWidth, innerHeight); SN.gambar(q && G.mode === "adegan" ? q.l : G.pemain.pos); SN.gambar(q && G.mode === "adegan" ? q.l : G.pemain.pos); }')
    def tutup(s): s.cetak(); s.b.close(); s.p.stop()
