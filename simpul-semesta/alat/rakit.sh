#!/bin/bash
# merakit sumber/ menjadi permainan.js (perlu: npm install three@0.188 esbuild)
cd "$(dirname "$0")/.." && npx esbuild sumber/main.js --bundle --minify --format=esm --target=es2022 --legal-comments=none --outfile=permainan.js
