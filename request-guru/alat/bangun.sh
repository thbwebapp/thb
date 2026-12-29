#!/bin/sh
# Membangun ulang aplikasi dari spesifikasi.json (skill aplikasi-sekolah), lalu menambah css khusus dan izin memuat file hasil.
# Pakai: sh alat/bangun.sh /jalur/ke/skill/aplikasi-sekolah
set -e; F=$(cd "$(dirname "$0")/.." && pwd)
python3 "$1/scripts/aplikasi.py" buat "$F/spesifikasi.json" "$F"
V=$(python3 -I -c "import json,sys; print(json.load(open(sys.argv[1]))['versi'])" "$F/spesifikasi.json")
sed -i "s#connect-src https#connect-src 'self' https#; s#^\(<link rel=\"stylesheet\" href=\"css/\)gaya\(.css?v=$V\">\)#&\n\1khusus\2#" "$F/index.html"
rm -f "$F/PANDUAN.md"   # diganti README.md
# pesan "diatur di Data Sekolah" ditampilkan apa adanya
sed -i "s#^    throw new Error(r.status >= 500#    if (/^DATA_SEKOLAH: /.test(p)) throw new Error(p.slice(14));\n&#" "$F/js/sesi.js"
