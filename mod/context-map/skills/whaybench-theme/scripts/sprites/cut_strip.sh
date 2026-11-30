#!/bin/sh
# Cut a magenta-keyed strip of N square slots into transparent frames, each slot kept where it is (no per-frame
# re-anchoring), so the motion drawn in the strip (rise, sink) survives. Usage: cut_strip.sh strip.png N out-dir
set -e
strip=$1; n=$2; out=$3; mkdir -p "$out"
w=$(magick identify -format %w "$strip"); h=$(magick identify -format %h "$strip")
[ "$w" -eq $((n * h)) ] || { echo "cut_strip: $strip is ${w}x$h, not $n square slots of $h" >&2; exit 1; }
i=0
while [ $i -lt "$n" ]; do
  f="$out/frame-$(printf %02d $((i + 1))).png"
  # Key #ff00ff (fuzz for antialiased edges).
  magick "$strip" -crop "${h}x${h}+$((i * h))+0" +repage -alpha set -fuzz 28% -transparent '#ff00ff' "$f"
  # Despill only the rim (pixels within 2 px of transparency) and only magenta-tinted ones, so purple or orange art
  # inside the sprite keeps its colour.
  magick "$f" \( "$f" -alpha extract -morphology Erode Diamond:2 \) \
    -channel RB -fx 'v.r < 0.5 && u.r - u.g > 0.15 && u.b - u.g > 0.15 ? min(u, u.g + 0.08) : u' +channel "$f"
  i=$((i + 1))
done
