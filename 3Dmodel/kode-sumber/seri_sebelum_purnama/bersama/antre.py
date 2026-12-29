# antre.py - penjaga antrean: merender episode di antre.txt berurutan (baris "ep06" atau "ep06 s01,s05"), lalu musik-gabung-periksa sendiri di belakang. Jalankan sekali: nohup python3 bersama/antre.py &
import subprocess,time,os
R='/root/video/seri'; A=R+'/antre.txt'; sibuk=lambda: subprocess.run(['pgrep','-f','olah.py pekerja'],capture_output=True,text=True).stdout.strip()!=''
while True:
    if sibuk(): time.sleep(2); continue
    L=[l for l in open(A).read().split('\n') if l.strip()]
    if not L: time.sleep(4); continue
    e,*s=L[0].split(); open(A,'w').write('\n'.join(L[1:])+'\n'); open(R+'/antre.log','a').write(time.strftime('%H:%M:%S ')+L[0]+'\n')
    subprocess.run(['python3','../bersama/olah.py','render',*s],cwd=f'{R}/{e}'); time.sleep(8)
    while sibuk(): time.sleep(2)
    open(R+'/antre.log','a').write(time.strftime('%H:%M:%S ')+e+' render selesai\n')
    subprocess.Popen(f'python3 ../bersama/olah.py jadi > kerja/jadi.txt 2>&1; echo {e} jadi >> {R}/antre.log',shell=True,cwd=f'{R}/{e}',start_new_session=True)
