# dasar.py - data tetap seri: suara tokoh, urutan episode, dan pembaca naskah ringkas. cerita.py tiap episode: from dasar import *; globals().update(episode(2,"""..."""))
W=lambda h: tuple(int(h[i:i+2],16) for i in (1,3,5))
ROBOT='highpass=f=120,chorus=.6:.9:38|52:.35|.3:.3|.35:1.6|2.0'; RAKSASA='highpass=f=45,equalizer=f=120:t=q:w=1:g=5,aecho=.8:.6:55|120:.28|.18'
_t=lambda nama,jenis,warna,sid,sp,p,eq=None: dict(nama=nama,jenis=jenis,warna=W(warna),suara=dict(sid=sid,sp=sp,p=p,**({'eq':eq} if eq else {})))
TOKOH=dict(panca=_t('Kakek Panca','kakek','#9fe0b4',6,.90,1.0),damar=_t('Damar','pria','#ffd070',8,1.03,1.10),laras=_t('Laras','wanita','#8fc4ff',3,.93,1.08),wungkal=_t('Ki Wungkal','kakek','#ffb07a',9,.95,.88),ratri=_t('Ratri','wanita','#c9b8ff',4,.96,1.14),bimo=_t('Bimo','pria','#e8b08a',9,1.0,.92),
 nala=_t('Nala','wanita','#ffa58a',0,1.02,1.02),togar=_t('Togar','pria','#7fe0c8',5,1.06,1.02),karang=_t('Karang','pria','#ff9a86',6,.84,.80,RAKSASA),rimau=_t('Rimau','anak_l','#8fd8ff',8,1.02,1.32),pipit=_t('Pipit','anak_p','#fff07a',0,.95,1.24),
 sagara=_t('Sagara','pria','#7fd0f5',7,1.02,1.06),jagat=_t('Jagat','pria','#ffb08a',9,1.0,.84),wulung=_t('Wulung','pria','#f0c48a',7,.98,.94),gendis=_t('Mpu Gendis','nenek','#ffc65c',4,.92,.99),tirta=_t('Tirta Baja','robot','#7fe6da',5,1.0,.96,ROBOT),
 kilat=_t('Mbak Kilat','wanita','#ff9cc4',1,1.10,1.04),kerupuk=_t('Kapten Kerupuk','pria','#ffe6a8',5,1.04,1.08),kabel=_t('Dokter Kabel','pria','#b8ff9a',7,1.10,1.14),mager=_t('Si Mager','pria','#cbb8ff',7,.80,.90),pakrt=_t('Pak RT Baja','pria','#a8e0b0',8,1.04,.92),
 suri=_t('Suri','wanita','#c8e88a',1,.98,.98),gentala=_t('Gentala','pria','#ffb0a0',6,.94,.93),arang=_t('Arang','pria','#ffb870',5,.96,.98),lintang=_t('Lintang','wanita','#a9bdf5',2,.96,1.02),
 gulita=_t('Gulita','anak_l','#d79cff',3,.86,1.26),gulita_besar=_t('Gulita','pria','#d79cff',6,.92,.74,RAKSASA),nenek=_t('Nenek','nenek','#ffcfa0',3,.84,.90),ayah=_t('Ayah Pipit','pria','#cfe0b0',9,1.0,1.0),anak=_t('Anak','anak_l','#ffe0b0',8,1.04,1.30),anak2=_t('Anak','anak_p','#ffd0d0',2,1.02,1.28),ibu=_t('Ibu','wanita','#ffd8b8',2,1.02,1.0),bapak=_t('Bapak','pria','#d8d8c0',8,1.04,.96),kakek=_t('Kakek','kakek','#d0d0d0',6,.96,1.06),mc=_t('Pembawa Acara','pria','#ffd060',7,1.10,1.02),semua=_t('Warga','pria','#ffe9a0',8,.98,1.0))
# (model potret, NAMA, judul, warna regu)
_w=['#3f63a8']*5+['#1f93a8']*5+['#5f9a4a']*5+['#d9503f']*5+['#8a5cc0']*5
EP=[(a,b,c,w) for (a,b,c),w in zip([('damar','DAMAR','Lampu Terakhir'),('laras','LARAS','Gong yang Kehilangan Suara'),('ki_wungkal','KI WUNGKAL','Palu yang Rindu Bintang'),('ratri','RATRI','Bintang Ketujuh'),('bimo','BIMO','Sumur Pantun'),('nala','NALA','Kapal di Atas Pasir'),('togar','TOGAR','Mutiara Paling Dalam'),('karang','KARANG','Raksasa yang Menjadi Rumah'),('rimau','RIMAU','Auman yang Terlalu Besar'),('pipit','PIPIT','Penangkap Petir'),('sagara','SAGARA','Tari yang Menghentikan Ombak'),('jagat','JAGAT','Tangan untuk Mengangkat'),('wulung','WULUNG','Di Balik Topeng Elang'),('mpu_gendis','MPU GENDIS','Klepon Terakhir'),('tirta_baja','TIRTA BAJA','Wasit yang Bingung'),('mbak_kilat','MBAK KILAT','Paket Salah Alamat'),('kapten_kerupuk','KAPTEN KERUPUK','Anti Remuk'),('dokter_kabel','DOKTER KABEL','Nasi untuk Semua'),('si_mager','SI MAGER','Juara Tidur'),('pak_rt_baja','PAK RT BAJA','Ronda Seorang Diri'),('suri','SURI','Anyaman yang Putus'),('gentala','GENTALA','Topeng untuk Bayangan'),('arang','ARANG','Pintu di Dinding Kosong'),('lintang','LINTANG','Kendi Penyimpan Suara'),('kakek_panca','KAKEK PANCA','Halaman yang Hilang')],_w)]
BACA={}
def episode(no,teks,tanya='Gulita bersembunyi di episode ini. Kamu menemukannya?',latar=None,baca=None):
    """teks: 's01 awal jeda akhir' lalu baris 'tokoh: kalimat'. Kunci kalimat = huruf shot + nomor (s01 -> a1, a2). 'tokoh: kalimat || cara baca'."""
    N=[]; S=[]; T={}
    for b in teks.strip().split('\n'):
        b=b.strip()
        if not b: continue
        if b[0]=='s' and b[1:3].isdigit() and (len(b)==3 or b[3]==' '):
            q=b.split(); a,j,k=([float(x) for x in q[1:]]+[.5,.4,.6][len(q)-1:])[:3]; L1=len(q)==2 and float(q[1])>2.5; S.append(dict(n=q[0],jenis='dunia',dialog=[],awal=a,jeda=j,akhir=k,kontras=.14,jenuh=1.04,wb=(1.,1.,1.),**({'masuk':.6} if q[0]=='s01' else {}),**({'dur':float(q[1])} if L1 else {})))
        elif b.startswith('dur '): S[-1]['dur']=float(b[4:])
        else:
            w,_,s=b.partition(':'); s,_,c=s.partition('||'); s=s.strip(); k=chr(96+int(S[-1]['n'][1:]))+str(len(S[-1]['dialog'])+1); c=c.strip() or s
            for x,y in {**BACA,**(baca or {})}.items(): c=c.replace(x,y)
            N.append((k,w.strip(),s,c)); S[-1]['dialog'].append(k); T[w.strip()]=TOKOH[w.strip()]
    m,nm,jd,_=EP[no-1]; nx=EP[no] if no<25 else None; f=f"Ep{no:02d} {nm.title().replace('Rt','RT')} - {jd}"
    return dict(JUDUL=f'{nm.title()}: {jd}',FILE=f,UKURAN=(1920,1080),BAHASA='id',BARIS_TOKOH='',KREDIT=[''],LATAR_KREDIT='s01',LAMA_KREDIT=5.0,TOKOH=T,NASKAH=N,SHOT=S,NO=no,
      LANJUT=dict(latar=latar or (S[-1]['n'],1.5),ep=no+1,malam=25-no,nama=nx[1],judul=nx[2],potret=nx[0],warna=nx[3],tanya=tanya) if nx else dict(latar=latar or (S[-1]['n'],1.5),ep=26,malam=0,nama='',judul='Pertarungan di Candi Purnama',potret='kakek_panca',warna='#8a5cc0',tanya=tanya))
