#!/bin/bash
# guru.sh - bangun ulang halaman guru dari guru/spesifikasi.json (generator: skill keamanan-login), lalu kartu akun murid diarahkan ke alamat game
S=$(dirname "$(find /root/.claude/skills /mnt/skills /mnt /home -path '*/keamanan-login/SKILL.md' 2>/dev/null | head -1)"); cd "$(dirname "$0")/.." || exit 1
python3 "$S/scripts/aplikasi.py" buat guru/spesifikasi.json guru && sed -i "s#h('small', {}, location.origin + location.pathname)#h('small', {}, new URL('../', location.href).href)#; s#h('strong', {}, APP.nama), h('p', {}, b.nama#h('strong', {}, APP.nama.replace(' - Guru', '')), h('p', {}, b.nama#" guru/js/aplikasi.js && grep -c "new URL('../'" guru/js/aplikasi.js
[ "$1" = uji ] && python3 "$S/scripts/aplikasi.py" uji guru
