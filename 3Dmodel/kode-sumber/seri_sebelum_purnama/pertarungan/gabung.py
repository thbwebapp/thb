import json,subprocess,os
T=json.load(open('kerja/tl.json'))['shots']; N=[s['n'] for s in T if s['n']!='end']; P=lambda f: int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
tot=0
for s in T[:-1]: n=P(f"kerja/klip/{s['n']}.mp4"); e=round(s['dur']*30); tot+=n; assert n==e,(s['n'],n,e)
print('frame cocok',tot,tot/30)
subprocess.run('ffmpeg -v error -y -sseof -0.1 -i kerja/klip/s22.mp4 -frames:v 1 /tmp/akhir.png && python3 penutup.py /tmp/akhir.png',shell=True,check=True)
open('kerja/daftar.txt','w').write(''.join(f"file 'klip/{n}.mp4'\n" for n in N+['end'])); os.makedirs('hasil',exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','kerja/daftar.txt','-i','kerja/campur.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','21','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-profile:v','high','-c:a','aac','-b:a','192k','-movflags','+faststart','-metadata','title=Pertarungan di Candi Purnama','-shortest','hasil/Pertarungan di Candi Purnama.mp4'],check=True)
print(subprocess.run("ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,duration -of compact 'hasil/Pertarungan di Candi Purnama.mp4'",shell=True,capture_output=True,text=True).stdout)
