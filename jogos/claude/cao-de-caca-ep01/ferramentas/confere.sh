#!/usr/bin/env bash
# Junta os scripts na ordem do index.html e confere: erro de escrita e nome repetido (todos os arquivos dividem o mesmo espaço de nomes).
set -euo pipefail; cd "$(dirname "$0")/.."; t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
grep -o 'src="[^"]*\.js"' index.html | cut -d'"' -f2 | while read -r f; do cat "$f"; echo; done > "$t/tudo.js"
node --check "$t/tudo.js" && echo OK
python3 ferramentas/recorta.py confere
