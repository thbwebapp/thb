#!/bin/bash
# simpan.sh "pesan" : salin sumber seri ke repo lalu commit dan push cabang
cd /home/claude/thb && K=3Dmodel/kode-sumber/seri_sebelum_purnama && cp /root/video/seri/bersama/*.{js,py} $K/bersama/ 2>/dev/null; cp /root/video/seri/simpan.sh $K/bersama/ 2>/dev/null
for e in /root/video/seri/ep*; do n=$(basename $e); [ "$n" = ep01 ] && continue; [ -f $e/dunia.js ] && mkdir -p $K/$n && cp $e/cerita.py $e/dunia.js $K/$n/; done
git add -A 3Dmodel && git commit -qm "$1" && git push -q -u origin seri-episode-2-25 2>&1 | grep -v remote: ; git log --oneline -1
