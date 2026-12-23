set -e
cd /home/claude/r2
npx esbuild src/ui.js --bundle --minify --format=iife --target=es2020 --outfile=dist/game.js --log-level=warning
cp src/index.html dist/index.html
cat src/*.js src/index.html ks.txt > /tmp/all.txt
B=$(ls node_modules/@fontsource/black-han-sans/files/*korean*400*.woff2 | head -1); D=$(ls node_modules/@fontsource/do-hyeon/files/*korean*400*.woff2 | head -1)
BL=$(ls node_modules/@fontsource/black-han-sans/files/*latin-400*.woff2 | head -1)
if ! [ -f dist/a/bhs.woff2 ] || [ src/ui.js -nt dist/a/bhs.woff2 ] || [ src/data.js -nt dist/a/bhs.woff2 ]|| [ src/index.html -nt dist/a/bhs.woff2 ]; then
python3 -m fontTools.subset "$B" --text-file=/tmp/all.txt --flavor=woff2 --output-file=dist/a/bhs.woff2
python3 -m fontTools.subset "$D" --text-file=/tmp/all.txt --flavor=woff2 --output-file=dist/a/dohyeon.woff2; fi
ls -la dist dist/a/*.woff2 | awk '{print $5,$9}'
