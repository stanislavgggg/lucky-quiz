#!/usr/bin/env python3
"""Turn the mascot images into the optimized WebP *cutouts* (with alpha) the page expects.

  python3 tools/make-assets.py --devil devil.png --cat cat.png --fox fox.png        # any subset

Outputs into ./assets (paths match CONFIG.mascots in index.html):
  host-avatar.webp  ~128px   head/bust crop of the devil girl (chat avatars; pops out of the circle)
  host-card.webp    <=720px  full devil girl cutout (hero + "Tai match!")
  cat-card.webp     <=720px  black cat cutout   (cashback / live result)
  fox-card.webp     <=720px  fox cutout         (slots / free spins result)

What it does per image:
  1. Reports the alpha channel (real transparency? how much?).
  2. If the image has NO real transparency (fully opaque) or an opaque white / grey-checkerboard / flat background is baked in,
     removes it (flood-fill from the edges on near-white / light-grey / the corner colour). --bg off disables, --bg force runs it anyway.
  3. Trims transparent margins, adds a small pad, resizes so the longest side is 720px (aspect ratio kept), WebP q78 with alpha.
--face "l,t,r,b" = avatar crop as fractions of the TRIMMED devil cutout (default 0.12,0.0,0.88,0.62 - CHECK on the real art).
"""
import argparse, os
from collections import deque
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("--devil"); ap.add_argument("--cat"); ap.add_argument("--fox")
ap.add_argument("--face", default="0.12,0.0,0.88,0.62")
ap.add_argument("--quality", type=int, default=78)
ap.add_argument("--size", type=int, default=720)
ap.add_argument("--bg", choices=["auto", "off", "force"], default="auto")
ap.add_argument("--tol", type=int, default=28, help="colour tolerance for background removal")
a = ap.parse_args()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(out, exist_ok=True)

def alpha_report(im, label):
    al = im.getchannel("A"); hist = al.histogram()
    total = im.width * im.height
    transparent = sum(hist[:8]) / total; opaque = sum(hist[248:]) / total
    print(f"[{label}] {im.width}x{im.height}  alpha: transparent {transparent*100:.1f}%  opaque {opaque*100:.1f}%  semi {100-(transparent+opaque)*100:.1f}%")
    return transparent

def near_bg(px, ref, tol):
    r, g, b = px[0], px[1], px[2]
    if abs(r - ref[0]) <= tol and abs(g - ref[1]) <= tol and abs(b - ref[2]) <= tol: return True
    # white / light-grey checkerboard tones
    return min(r, g, b) >= 255 - tol * 2 and max(r, g, b) - min(r, g, b) <= tol

def remove_bg(im, tol):
    """flood-fill from every border pixel through background-coloured pixels, make them transparent, soften the edge"""
    w, h = im.size; px = im.load()
    ref = px[0, 0]
    seen = bytearray(w * h); dq = deque()
    def push(x, y):
        i = y * w + x
        if not seen[i] and near_bg(px[x, y], ref, tol): seen[i] = 1; dq.append((x, y))
    for x in range(w): push(x, 0); push(x, h - 1)
    for y in range(h): push(0, y); push(w - 1, y)
    while dq:
        x, y = dq.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h: push(nx, ny)
    for y in range(h):
        for x in range(w):
            if seen[y * w + x]: px[x, y] = (0, 0, 0, 0)
    # 1px feather on the cut edge
    al = im.getchannel("A")
    from PIL import ImageFilter
    im.putalpha(al.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6)))
    return im

def prep(path, label):
    im = Image.open(path).convert("RGBA")
    t = alpha_report(im, label)
    if a.bg == "force" or (a.bg == "auto" and t < 0.02):
        print(f"[{label}] no real transparency -> removing baked-in background")
        im = remove_bg(im, a.tol); alpha_report(im, label + " after")
    bbox = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if bbox: im = im.crop(bbox)
    pad = max(2, int(max(im.size) * 0.02))
    canvas = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); canvas.paste(im, (pad, pad))
    return canvas

def save(im, name, longest):
    s = longest / max(im.size)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    p = os.path.join(out, name)
    im.save(p, "WEBP", quality=a.quality, method=6, alpha_quality=90)
    print(f"  -> {name}: {im.width}x{im.height}, {os.path.getsize(p)/1024:.1f} KB (alpha kept)")

if a.devil:
    im = prep(a.devil, "devil"); w, h = im.size
    l, t, r, b = [float(x) for x in a.face.split(",")]
    face = im.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
    side = max(face.size); sq = Image.new("RGBA", (side, side), (0, 0, 0, 0)); sq.paste(face, ((side - face.width) // 2, side - face.height))
    save(sq, "host-avatar.webp", 128); save(im, "host-card.webp", a.size)
if a.cat: save(prep(a.cat, "cat"), "cat-card.webp", a.size)
if a.fox: save(prep(a.fox, "fox"), "fox-card.webp", a.size)
