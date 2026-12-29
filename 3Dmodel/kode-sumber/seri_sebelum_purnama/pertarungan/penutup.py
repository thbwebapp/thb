# kartu penutup 6,5 detik: 25 wajah dan nama, per regu
import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1920,1080; F=lambda n,s: ImageFont.truetype(n,s); J=lambda s:F('judul.ttf',s); B=lambda s:F('/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf',s) if __import__('os').path.exists('/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf') else F('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
REGU=[('PENJAGA MALAM','#3f63a8',['damar','laras','bimo','ratri','ki_wungkal']),('PETARUNG KELILING','#4f8a3c',['jagat','mpu_gendis','sagara','tirta_baja','wulung']),('PENJELAJAH LAUT','#168399',['nala','rimau','karang','pipit','togar']),('PAHLAWAN KOCAK','#cf4636',['pak_rt_baja','kapten_kerupuk','mbak_kilat','dokter_kabel','si_mager']),('PERGURUAN RAHASIA','#7b4fb5',['lintang','gentala','suri','kakek_panca','arang'])]
NM=dict(pak_rt_baja='Pak RT\nBaja',kapten_kerupuk='Kapten\nKerupuk',mbak_kilat='Mbak\nKilat',dokter_kabel='Dokter\nKabel',si_mager='Si Mager',mpu_gendis='Mpu\nGendis',tirta_baja='Tirta Baja',ki_wungkal='Ki\nWungkal',kakek_panca='Kakek\nPanca')
XC=dict(dokter_kabel=212,bimo=160,ki_wungkal=165,kakek_panca=103,gentala=135,tirta_baja=127,damar=143)
def wajah(i,w,d=124):
    im=Image.open(f'kerja/muka/{i}.png').convert('RGBA'); s=3; D=d*s; bg=Image.new('RGBA',(D,D)); dr=ImageDraw.Draw(bg); c=tuple(int(w[k:k+2],16) for k in (1,3,5)); dr.ellipse((0,0,D-1,D-1),fill=(255,255,255,255)); g=5*s; dr.ellipse((g,g,D-1-g,D-1-g),fill=tuple(int(v*.45+255*.55) for v in c)+(255,)); z=D/255; im=im.resize((int(300*z),)*2,Image.LANCZOS); lay=Image.new('RGBA',(D,D)); lay.paste(im,(int(D/2-XC.get(i,150)*z),int(D/2-162*z)),im); m=Image.new('L',(D,D)); ImageDraw.Draw(m).ellipse((g,g,D-1-g,D-1-g),fill=255); bg.paste(lay,(0,0),Image.fromarray(np.minimum(np.array(m),np.array(lay)[...,3]))); return bg.resize((d,d),Image.LANCZOS)
def kolom(k):
    n,w,L=REGU[k]; im=Image.new('RGBA',(360,790)); d=ImageDraw.Draw(im); d.rounded_rectangle((6,64,354,784),22,fill=(10,12,30,150)); d.rounded_rectangle((0,0,360,58),16,fill=w); f=J(27); d.text((180,30),n,font=f,fill='white',anchor='mm')
    for j,i in enumerate(L): y=78+j*141; p=wajah(i,w); im.paste(p,(20,y),p); t=NM.get(i,i.replace('_',' ').title()); d.multiline_text((160,y+62),t,font=B(31),fill='white',anchor='lm',spacing=0)
    return im
def buat(latar,keluar='kerja/klip/end.mp4',lama=6.5,uji=None):
    bg=Image.open(latar).convert('RGB').resize((W,H)).filter(ImageFilter.GaussianBlur(14)); bg=Image.fromarray((np.array(bg)*.46+np.array([10,8,34])*.35).clip(0,255).astype(np.uint8)); C=[kolom(k) for k in range(5)]; tj=Image.new('RGBA',(W,190)); d=ImageDraw.Draw(tj); d.text((W/2+4,66),'PERTARUNGAN DI CANDI PURNAMA',font=J(76),fill=(0,0,0,150),anchor='mm'); d.text((W/2,62),'PERTARUNGAN DI CANDI PURNAMA',font=J(76),fill='#ffe3a0',anchor='mm'); d.text((W/2,136),'25 Tokoh Nusantara  -  Terima kasih sudah menonton!',font=B(34),fill='white',anchor='mm')
    N=int(lama*30); p=None if uji else subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',keluar],stdin=subprocess.PIPE); eo=lambda u: 1-(1-min(1,max(0,u)))**3; rg=np.random.default_rng(3); K=[(rg.uniform(0,W),rg.uniform(-H,H),rg.uniform(60,150),rg.uniform(0,6),rg.choice(['#ff5a6a','#ffd23f','#4ac8f0','#8af06a','#c88aff'])) for _ in range(70)]
    for f in ([int(uji*30)] if uji else range(N)):
        t=f/30; im=bg.copy(); d=ImageDraw.Draw(im)
        for x,y,v,a,c in K: yy=(y+v*t+H)%(2*H)-H*.1; q=8*abs(np.sin(a+t*4))+2; d.rectangle((x+20*np.sin(a+t),yy,x+20*np.sin(a+t)+14,yy+q),fill=c)
        e=eo(t/.45); a=tj.copy(); a.putalpha(Image.fromarray((np.array(a)[...,3]*e).astype(np.uint8))); im.paste(a,(0,int(22-40*(1-e))),a)
        for k,c in enumerate(C): e=eo((t-.25-k*.11)/.5); x=36+k*372; 
        for k,c in enumerate(C):
            e=eo((t-.25-k*.11)/.5)
            if e>0: im.paste(c,(36+k*372,int(236+500*(1-e))),c)
        z=np.array(im).astype(np.float32); h=min(1,max(0,(lama-.05-t)/.8)); z*=h
        if uji: Image.fromarray(z.astype(np.uint8)).save('/tmp/end.jpg',quality=92); return
        p.stdin.write(z.astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__': buat(sys.argv[1],uji=float(sys.argv[2]) if len(sys.argv)>2 else None)
