#!/usr/bin/env python3
"""Matte the UR5 off its PyBullet checkerboard into assets/ur5.png.

The profile's design language says depth is photographic and illustration is
not part of the system, so the hero uses a real render from ManipulaPy's docs
rather than a drawing. The robot renders darker and more neutral than the
blue-and-white floor, which is what makes the matte possible:

    alpha = (floor is brighter than the robot) x (the robot is neutral grey)

then the robot's own luminance is stretched so its shading still reads once it
sits on a black canvas.

    pip install pillow numpy
    python3 assets/extract_robot.py
"""

import io
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

SRC = ("https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/"
       "docs/source/_static/gifs/ur5_pick_motion.gif")
FRAME = 62
OUT = Path(__file__).parent / "ur5.png"
TARGET_W = 720          # 2x the width the hero draws it at

# matte thresholds, in luminance (0-255) and saturation (0-1)
FLOOR_LUM, LUM_SOFT = 178.0, 26.0
NEUTRAL_SAT, SAT_SOFT = 0.16, 0.09
BLACK_POINT, WHITE_POINT, GAMMA = 45.0, 168.0, 0.85


def main():
    raw = urllib.request.urlopen(SRC).read()
    im = Image.open(io.BytesIO(raw))
    im.seek(FRAME)
    a = np.asarray(im.convert("RGB")).astype(np.float32)

    lum = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    mx, mn = a.max(-1), a.min(-1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)

    alpha = (np.clip((FLOOR_LUM - lum) / LUM_SOFT, 0, 1)
             * np.clip((NEUTRAL_SAT - sat) / SAT_SOFT, 0, 1))
    val = np.clip((lum - BLACK_POINT) / (WHITE_POINT - BLACK_POINT), 0, 1) ** GAMMA * 255

    rgba = Image.fromarray(
        np.dstack([val, val, val, alpha * 255]).astype(np.uint8), "RGBA")

    box = rgba.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    pad = 6
    box = (max(0, box[0] - pad), max(0, box[1] - pad),
           min(rgba.width, box[2] + pad), min(rgba.height, box[3] + pad))
    crop = rgba.crop(box)
    h = round(crop.height * TARGET_W / crop.width)
    crop.resize((TARGET_W, h), Image.LANCZOS).save(OUT, optimize=True)
    print(f"wrote {OUT.name}  {TARGET_W}x{h}  {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
