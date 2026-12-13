#!/usr/bin/env python3
"""Makes the 2x menu art of the Wii U port: gx/images/*.png (and the images of
wiiu/images) enlarged into wiiu/images, tagged 144 dpi so that wiiu_video.c
draws them at their original size in menu pixels (see png_hd_scale).
Replace any of them by hand-drawn 2x art (same name, 144 dpi) to improve it.
Run from the repository root:  python3 tools/make_hd_images.py"""
import os, sys
from PIL import Image, ImageFilter

SCALE = 2
SKIP = {"Bezel_default.png"}   # read by the bezel code, not a menu image

def upscale(im):
    im = im.convert("RGBA")
    r, g, b, a = im.split()
    # premultiplied: the colour of transparent pixels does not bleed in
    pm = Image.merge("RGBA", (
        Image.composite(r, Image.new("L", im.size, 0), a),
        Image.composite(g, Image.new("L", im.size, 0), a),
        Image.composite(b, Image.new("L", im.size, 0), a), a))
    big = pm.resize((im.width * SCALE, im.height * SCALE), Image.LANCZOS)
    br, bg, bb, ba = big.split()
    out = []
    for c in (br, bg, bb):
        # back to straight alpha
        px = c.load(); pa = ba.load()
        w, h = big.size
        res = Image.new("L", big.size)
        pr = res.load()
        for y in range(h):
            for x in range(w):
                al = pa[x, y]
                pr[x, y] = 0 if al == 0 else min(255, px[x, y] * 255 // al)
        out.append(res)
    big = Image.merge("RGBA", (*out, ba))
    # a little sharpness back, colour only (alpha edges stay as they are)
    rgb = big.convert("RGB").filter(ImageFilter.UnsharpMask(radius=1.0, percent=40, threshold=2))
    big = Image.merge("RGBA", (*rgb.split(), ba))
    return big

def main():
    root = os.getcwd()
    dst = os.path.join(root, "wiiu", "images")
    srcs = {}
    for d in ("gx/images", "wiiu/images"):   # wiiu/images wins, as in the Makefile
        for f in os.listdir(os.path.join(root, d)):
            if f.lower().endswith(".png") and f not in SKIP:
                srcs[f] = os.path.join(root, d, f)
    for f, p in sorted(srcs.items()):
        im = Image.open(p)
        if im.info.get("dpi", (72, 72))[0] > 100:
            continue   # already HD
        upscale(im).save(os.path.join(dst, f), dpi=(144, 144), optimize=True)
        print(f, im.size, "->", (im.width * SCALE, im.height * SCALE))

main()
