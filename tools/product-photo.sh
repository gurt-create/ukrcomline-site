#!/usr/bin/env bash
# Prepares a real product photo for the product carousel (field "photos"):
# cuts the near-white background to pure white, centres the item on a 960×960 square
# and writes a label at the bottom in the same style and size as the illustrations
# (Arial/Liberation Sans Bold, #2c3136, 3.25% of the width).
#
#   tools/product-photo.sh <source image> <output.jpg> "<label>"
#   tools/product-photo.sh raw/lc.jpg public/media/products/adaptery/lc-lc-duplex-sm-upc.jpg "LC–LC дуплекс · SM UPC"
#
# Needs ImageMagick 6 (convert). The source must have a light, plain background.
set -euo pipefail
src=$1 out=$2 label=${3:-}
font=${FONT:-$(fc-match -f '%{file}' 'Liberation Sans:bold' 2>/dev/null || echo Arial-Bold)}
convert "$src" -background white -alpha remove -alpha off -bordercolor white -border 4 -fuzz 7% -fill white -draw "color 0,0 floodfill" \
  -shave 4x4 -fuzz 6% -trim +repage -resize 740x680 -level 0%,98% miff:- |
convert -size 960x960 xc:white - -gravity center -geometry +0-40 -composite \
  ${label:+-gravity south -font "$font" -pointsize 31.2 -fill '#2c3136' -annotate +0+44 "$label"} \
  -strip -quality 86 "$out"
