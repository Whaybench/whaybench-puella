#!/bin/sh
# Puts a theme draft on the running Whaybench and photographs it.
#   try-theme.sh DRAFT_DIR      check, install (sub-folders too), switch to it, take shots; prints the shot paths
#   try-theme.sh --shot NAME    only take shots of what is on screen now (after the person chose a theme from the menu)
#   try-theme.sh --restore      switch back to the theme in use before the first try
# The draft is the folder you work in, anywhere but inside Whaybench's data folder. The installed copy mirrors it:
# files gone from the draft, or listed in its .wbignore (rsync patterns: working files, source sheets, scripts that only
# make pictures), go from it too; links in the draft are not followed. The person's settings.json for that theme
# stays. Shots and the theme to go back to are kept in a folder only the person can read: a shot holds the screen.
# Needs rsync and ImageMagick (magick).
set -eu
data=${WHAYBENCH_DATA_DIR:-${XDG_DATA_HOME:-$HOME/.local/share}/whaybench}
themes="$data/addons/themes"
out="${XDG_RUNTIME_DIR:-/tmp}/wb-theme-try-$(id -u)"
(umask 077; mkdir -p "$out")
[ -O "$out" ] || { echo "$out is not yours"; exit 2; }
# One record of the theme to go back to for each Whaybench (data folder).
back="$out/previous-$(printf %s "$data" | cksum | cut -d" " -f1)"
shoot() {
    stamp=$(date +%H%M%S)
    full="$out/$1-$stamp.png"
    whaybench ctl shot --out "$full" >/dev/null
    magick "$full" -resize 1400x "$out/$1-$stamp-small.png"
    # The top left corner twice as large: title bars, tabs, ornaments and text side by side.
    magick "$full" -crop 900x280+0+20 +repage -resize 200% "$out/$1-$stamp-corner.png"
    echo "whole:  $out/$1-$stamp-small.png"
    echo "corner: $out/$1-$stamp-corner.png"
    echo "full:   $full  (crop it yourself for the backdrop or the right side)"
}
case "${1:-}" in
--restore)
    prev=$(cat "$back" 2>/dev/null) && [ -n "$prev" ] || { echo "nothing to restore"; rm -f "$back"; exit 1; }
    whaybench ctl theme "$prev" >/dev/null || { echo "could not switch back to $prev"; exit 1; }
    rm -f "$back"; echo "back to $prev"
    exit 0;;
--shot)
    shoot "${2:-screen}"; exit 0;;
esac
dir=${1:?usage: try-theme.sh DRAFT_DIR | --shot NAME | --restore}
dir=$(cd "$dir" && pwd)
id=$(basename "$dir")
case "$id" in
default|*[!a-z0-9-]*|-*) echo "bad theme id '$id': lowercase letters, digits and -, not 'default'"; exit 2;;
esac
case "$dir/" in "$themes"/*) echo "work on a copy outside $themes: this script installs the draft there"; exit 2;; esac
# Never over a theme Whaybench brings (it lists its files in .bundled.json) or one of the person's own made elsewhere.
[ ! -e "$themes/$id/.bundled.json" ] || { echo "'$id' is a theme Whaybench brings: give the draft another id"; exit 2; }
if [ -e "$themes/$id" ] && [ ! -e "$themes/$id/.try-theme" ]; then
    echo "a theme '$id' is already installed and was not put there by this script: give the draft another id"; exit 2
fi
# A file changed in the installed copy since the last try would be lost: say so and stop.
if [ -e "$themes/$id/.try-theme" ]; then
    changed=$(find "$themes/$id" -type f -newer "$themes/$id/.try-theme" ! -name settings.json ! -name .try-theme | head -5)
    [ -z "$changed" ] || { echo "changed in the installed copy since the last try (copy them into the draft first):"; echo "$changed"; exit 2; }
fi
whaybench theme check "$dir"
# The theme in use before the first try, kept until --restore; written whole or not at all.
if [ ! -s "$back" ]; then
    python3 -c 'import json,sys;print(json.load(open(sys.argv[1])).get("active","default"))' "$data/theme.json" \
        > "$back.tmp" && mv "$back.tmp" "$back"
fi
mkdir -p "$themes/$id"
# By content, not time: an unchanged file stays untouched. Links are skipped, so nothing outside the draft comes in.
set -- --filter='P /settings.json' --exclude=/settings.json --filter='P /.try-theme' --exclude=__pycache__ --exclude=/.wbignore
[ -f "$dir/.wbignore" ] && set -- "$@" --exclude-from="$dir/.wbignore"
rsync -r --no-links --checksum --delete --delete-excluded "$@" "$dir/" "$themes/$id/"
touch "$themes/$id/.try-theme"
whaybench ctl theme "$id" >/dev/null
sleep 3
shoot "$id"
if grep -q '"network"[[:space:]]*:[[:space:]]*true' "$dir/theme.json"; then
    echo "note: this theme's backdrop app asks for the network. Not yet confirmed, it does not run: ask the"
    echo "      person to choose the theme from the menu and confirm, then shoot with: try-theme.sh --shot $id."
fi
if grep -q '"backdrop_app"' "$dir/theme.json"; then
    echo "note: a changed program file is read when the backdrop app next starts (another theme and back)."
fi
if [ -d "$dir/fonts" ]; then
    echo "note: the theme brings fonts: Whaybench puts them where programs find them at its next start (ask the"
    echo "      person to restart Whaybench before judging type)."
fi
