"""Measure landmark features across animation frames and flag the frames that drift.

A landmark is a patch of one distinctive colour that should keep its size from frame to frame (a lit visor, a badge, a
lamp, an eye). For each colour given, every frame's largest patches of it are found, and the frame whose biggest
patch (or the --rank'th, when two landmarks share a colour) differs from the median by more than --tol pixels in width or height is flagged.

    python3 -I feature_check.py --colour 3cf0c8 --colour ff7a2a --fuzz 70 --tol 2 seq/frame-*.png

Prints one line per frame and colour: the patches as (pixels, x0, x1, y0, y1), then DRIFT lines. Exit 1 if any
frame drifts. Stdlib and Pillow only.
"""
import argparse
import statistics
import sys
from collections import deque
from PIL import Image


def patches(im, rgb, fuzz, keep=3):
    """The `keep` largest 4-connected patches whose colour lies within `fuzz` (0-441) of rgb, opaque pixels only."""
    w, h = im.size
    px = im.load()

    def hit(p):
        return p[3] > 200 and sum((a - b) ** 2 for a, b in zip(p[:3], rgb)) <= fuzz * fuzz

    seen = bytearray(w * h)
    out = []
    for y in range(h):
        for x in range(w):
            if seen[y * w + x] or not hit(px[x, y]):
                continue
            q = deque([(x, y)]); seen[y * w + x] = 1
            x0 = x1 = x; y0 = y1 = y; n = 0
            while q:
                cx, cy = q.popleft(); n += 1
                x0, x1, y0, y1 = min(x0, cx), max(x1, cx), min(y0, cy), max(y1, cy)
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx] and hit(px[nx, ny]):
                        seen[ny * w + nx] = 1; q.append((nx, ny))
            out.append((n, x0, x1, y0, y1))
    return sorted(out, reverse=True)[:keep]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--colour", action="append", required=True, help="hex colour of a landmark, e.g. 3cf0c8")
    ap.add_argument("--fuzz", type=float, default=70.0, help="RGB distance that still counts as the colour")
    ap.add_argument("--tol", type=int, default=2, help="pixels of size drift allowed")
    ap.add_argument("--rank", type=int, default=0, help="which patch of the colour is the landmark: 0 largest, 1 next")
    ap.add_argument("frames", nargs="+")
    a = ap.parse_args()
    drift = False
    for hexc in a.colour:
        rgb = tuple(int(hexc.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
        sizes = {}
        for f in a.frames:
            found = patches(Image.open(f).convert("RGBA"), rgb, a.fuzz, max(3, a.rank + 1))
            print(f, hexc, found)
            if len(found) > a.rank:
                _, x0, x1, y0, y1 = found[a.rank]
                sizes[f] = (x1 - x0 + 1, y1 - y0 + 1)
        if not sizes:
            continue
        mw = statistics.median(s[0] for s in sizes.values())
        mh = statistics.median(s[1] for s in sizes.values())
        for f, (w, h) in sizes.items():
            if abs(w - mw) > a.tol or abs(h - mh) > a.tol:
                drift = True
                print(f"DRIFT {f} {hexc}: {w}x{h} against median {mw:g}x{mh:g}")
    sys.exit(1 if drift else 0)


if __name__ == "__main__":
    main()
