#!/bin/bash
# merakit sumber/ menjadi permainan.js (perlu: npm install three@0.188 esbuild). Daftar berkas untuk patch dibuat lebih dulu.
cd "$(dirname "$0")/.." && node alat/daftar_berkas.mjs && npx esbuild sumber/main.js --bundle --minify --format=esm --target=es2022 --legal-comments=none --outfile=permainan.js
