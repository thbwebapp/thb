"""lihat.py id... : lembar cek (Diam depan + dekat + Jalan/lain)."""
import json,subprocess,sys
S=[]; ids=[a for a in sys.argv[1:] if ':' not in a and '=' not in a]; opt=dict(a.split('=') for a in sys.argv[1:] if '=' in a); mode=opt.get('m','std'); kol=int(opt.get('k',4)); uk=int(opt.get('s',475))
for n in ids:
    f='/kerja/nyata/keluar/%s.glb'%n; h=float(opt.get('h',1.7)); 
    if n in ('anak_laki_laki','anak_perempuan'): h=1.27
    if n in ('bayi',): h=.75
    if n in ('perempuan_dewasa','nenek') : h=1.6
    if mode in('std','full'): S.append(dict(file=f,clip='Diam' if n!='bayi' else 'Duduk',t=.5,cam=[h*.75,h*.72,h*1.9],tgt=[0,h*.50,0],fov=33,title=n,size=uk))
    if mode in('std','dekat'): S.append(dict(file=f,clip='Diam' if n!='bayi' else 'Duduk',t=.5,cam=[h*.28,h*.90,h*.80],tgt=[0,h*.79,0],fov=30,title=n,size=uk))
for a in sys.argv[1:]:
    if ':' in a:   # id:Klip:t[:cam x,y,z:tgt:fov]
        p=a.split(':'); h=1.7; d=dict(file='/kerja/nyata/keluar/%s.glb'%p[0],clip=p[1],t=float(p[2]),title=p[1]+' '+p[2],size=uk,cam=[h*.75,h*.72,h*1.9],tgt=[0,h*.5,0],fov=33)
        if len(p)>3 and p[3]: d['cam']=[float(x) for x in p[3].split(',')]
        if len(p)>4 and p[4]: d['tgt']=[float(x) for x in p[4].split(',')]
        if len(p)>5: d['fov']=float(p[5])
        S.append(d)
subprocess.run(['./f.sh',opt.get('o','t0.jpg'),json.dumps(S),str(kol)])
