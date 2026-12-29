# kartu "Bersambung" 5 detik: python3 ../bersama/penutup_ep.py latar.png '{"ep":2,"malam":24,"nama":"LARAS","judul":"Gong yang Kehilangan Suara","potret":"laras","warna":"#3f63a8","tanya":"..."}' [detik uji]
import sys,os,json,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); W,H=1920,1080; J=lambda s: ImageFont.truetype(D+'/judul.ttf',s); B=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf' if os.path.exists('/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf') else D+'/judul.ttf',s)
o=json.loads(sys.argv[2]); uji=float(sys.argv[3]) if len(sys.argv)>3 else None; lama=o.get('lama',5.0); FPS=30 if int(os.path.basename(os.getcwd())[2:4])<5 else 24; eo=lambda u: 1-(1-min(1,max(0,u)))**3; c=tuple(int(o['warna'][k:k+2],16) for k in (1,3,5))
bg=Image.open(sys.argv[1]).convert('RGB').crop((210,95,1710,939)).resize((W,H)).filter(ImageFilter.GaussianBlur(16)); bg=Image.fromarray((np.array(bg)*.55+np.array([8,8,26])*.4).clip(0,255).astype(np.uint8))
def bulat(f,d,z=1.,dy=0,cincin=10):
    s=2; X=d*s; im=Image.open(f'{D}/muka/{f}_besar.png').convert('RGBA'); q=Image.new('RGBA',(X,X)); r=ImageDraw.Draw(q); r.ellipse((0,0,X-1,X-1),fill=(255,226,160,255)); g=cincin*s; yy,xx=np.mgrid[0:X,0:X]; t=np.clip(np.hypot(xx-X/2,yy-X*.42)/(X*.6),0,1)[...,None]; w=(np.array([255,214,140])*(1-t)+np.array(c)*.55*t).astype(np.uint8); m=Image.new('L',(X,X)); ImageDraw.Draw(m).ellipse((g,g,X-1-g,X-1-g),fill=255); q.paste(Image.fromarray(w),(0,0),m); n=int(X*z); im=im.resize((n,n),Image.LANCZOS); lay=Image.new('RGBA',(X,X)); lay.paste(im,((X-n)//2,(X-n)//2+int(dy*X)),im); q.paste(lay,(0,0),Image.fromarray(np.minimum(np.array(m),np.array(lay)[...,3]))); return q.resize((d,d),Image.LANCZOS)
P=bulat(o['potret'],600,1.0,.06); G=bulat('gulita_kecil',150,1.1,.04,5)
tx=Image.new('RGBA',(1100,620)); d=ImageDraw.Draw(tx); d.rounded_rectangle((0,10,360,74),14,fill=c+(255,)); d.text((180,42),'BERSAMBUNG',font=J(36),fill='white',anchor='mm'); d.text((0,130),(f"Episode {o['ep']}   ·   Malam ke-{o['malam']}" if o['ep']<26 else 'Malam bulan purnama   ·   25 pendekar'),font=B(42),fill='#ffe3a0',anchor='lm'); f=J(150)
while d.textlength(o['nama'],font=f)>1040: f=J(f.size-6)
d.text((4,262),o['nama'],font=f,fill=(0,0,0,130),anchor='lm'); d.text((-2,256),o['nama'],font=f,fill='#ffc24a',anchor='lm'); d.text((0,372),o['judul'],font=J(58),fill='white',anchor='lm')
tn=Image.new('RGBA',(1700,170)); d=ImageDraw.Draw(tn); d.rounded_rectangle((70,24,70+175+d.textlength(o['tanya'],font=B(38)),146),28,fill=(14,12,34,190)); tn.paste(G,(0,8),G); d.text((190,85),o['tanya'],font=B(38),fill='white',anchor='lm')
N=int(round(lama*FPS)); p=None if uji else subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','8M','-bufsize','16M','-profile:v','high','-g',str(2*FPS),'-threads','1','-pix_fmt','yuv420p','-r',str(FPS),'kerja/klip/end.mp4'],stdin=subprocess.PIPE)
def a_(im,k): q=im.copy(); q.putalpha(Image.fromarray((np.array(q)[...,3]*k).astype(np.uint8))); return q
for i in ([int(uji*FPS)] if uji else range(N)):
    t=i/FPS; im=bg.copy(); e=eo((t-.05)/.6); q=a_(P,e); im.paste(q,(1190+int(60*(1-e)),190),q); e=eo((t-.2)/.55); q=a_(tx,e); im.paste(q,(130-int(60*(1-e)),230),q); e=eo((t-.9)/.5); q=a_(tn,e); im.paste(q,(120,850+int(40*(1-e))),q); z=np.array(im).astype(np.float32)*min(1,t/.35)*min(1,max(0,(lama-.04-t)/.6))
    if uji: Image.fromarray(z.astype(np.uint8)).save('kerja/end.jpg',quality=92); break
    p.stdin.write(z.astype(np.uint8).tobytes())
if p: p.stdin.close(); assert p.wait()==0
