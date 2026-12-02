#!/bin/sh
# Saca los PNG de los diagramas con Chrome sin ventana (no hace falta Inkscape).
cd "$(dirname "$0")/../docs/diagramas" || exit 1
for f in *.svg; do
  wh=$(grep -o "width='[0-9]*' height='[0-9]*'" "$f" | head -1 | tr -dc '0-9 ' | awk '{print $1","$2}')
  google-chrome --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --screenshot="$PWD/${f%.svg}.png" --window-size="$wh" "file://$PWD/$f" 2>/dev/null
done
