#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL only, offline).
Draws a faithful mock of the dark trilingual page: same palette, hero
(network) and big-number cards. Deterministic."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BG = "#061a1e"; ACCENT = "#2dd4bf"; ACCENT2 = "#38bdf8"
TEXT = "#e6fffb"; MUTED = "#93c5c0"
TITLE = "Mental Health Support"; SUB = 'Support network · EN / PT / ES'
STATS = [('61.5', 'Load today'), ('86', 'Slow breathing'), ('6', 'Strategy cards'), ('20m', 'Time available')]
BARS = []
KIND = "network"

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, size)
    except Exception:
        return ImageFont.load_default()

def lerp(a, b, t):
    ca = tuple(int(a[i:i+2], 16) for i in (1, 3, 5))
    cb = tuple(int(b[i:i+2], 16) for i in (1, 3, 5))
    return tuple(int(ca[i] + (cb[i] - ca[i]) * t) for i in range(3))

def hero(d, x, y, w, h, phase):
    if KIND == "scale":
        n = len(BARS); bw = w / n
        for i, v in enumerate(BARS):
            bh = h * (0.15 + 0.85 * v / 10) * min(1.0, phase * 1.4)
            c = lerp(ACCENT, ACCENT2, i / max(1, n - 1))
            d.rounded_rectangle([x + i * bw + 4, y + h - bh, x + (i + 1) * bw - 4, y + h], 8, fill=c)
    elif KIND == "network":
        cx, cy = x + w / 2, y + h / 2
        pts = []
        for i in range(8):
            a = 2 * math.pi * i / 8 + phase * 0.6
            pts.append((cx + math.cos(a) * w * 0.38, cy + math.sin(a) * h * 0.38))
        for px, py in pts:
            d.line([cx, cy, px, py], fill=lerp(ACCENT, ACCENT2, 0.5), width=3)
        for i, (px, py) in enumerate(pts):
            r = 26 + 8 * math.sin(phase * 6 + i)
            d.ellipse([px - r, py - r, px + r, py + r], fill=lerp(ACCENT, ACCENT2, i / 7))
        d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=lerp(ACCENT2, ACCENT, 0.4))
    elif KIND == "stones":
        n = len(BARS)
        for i, v in enumerate(BARS):
            sx = x + (w - 90) * i / max(1, n - 1)
            sy = y + h - 40 - (h - 90) * i / max(1, n - 1)
            lit = phase * n > i
            c = lerp(ACCENT, ACCENT2, i / max(1, n - 1)) if lit else (70, 80, 60)
            d.rounded_rectangle([sx, sy, sx + 92, sy + 40], 20, fill=c)
            d.text((sx + 46, sy + 20), str(int(v)), font=font(20, True), fill=(10, 14, 8), anchor="mm")
    else:  # wave + breathing circle
        for k in range(3):
            pts = [(x + w * i / 60, y + h * 0.72 + math.sin(i / 6 + phase * 6 + k) * (16 + 10 * k)) for i in range(61)]
            d.line(pts, fill=lerp(ACCENT, ACCENT2, k / 2), width=4)
        r = 46 + 34 * (0.5 + 0.5 * math.sin(phase * 2 * math.pi))
        cx, cy = x + w / 2, y + h * 0.38
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=lerp(ACCENT, ACCENT2, 0.5), width=6)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=lerp(ACCENT, ACCENT2, 0.5))

def frame(w, h, phase):
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img, "RGBA")
    s = w / 1200
    d.rounded_rectangle([40*s, 36*s, 1160*s, 120*s], 24*s, fill=(255, 255, 255, 14))
    d.rounded_rectangle([60*s, 52*s, 124*s, 116*s], 18*s, fill=lerp(ACCENT, ACCENT2, 0.4))
    d.text((92*s, 84*s), "1118", font=font(int(26*s), True), fill=(10, 14, 16), anchor="mm")
    d.text((146*s, 58*s), TITLE, font=font(int(38*s), True), fill=TEXT)
    d.text((148*s, 102*s), SUB, font=font(int(21*s)), fill=MUTED)
    for i, lab in enumerate(("EN", "PT", "ES")):
        bx = (960 + i * 64) * s
        d.rounded_rectangle([bx, 58*s, bx + 56*s, 96*s], 19*s, fill=lerp(ACCENT, ACCENT2, 0.3) if i == 0 else (255, 255, 255, 20))
        d.text((bx + 28*s, 77*s), lab, font=font(int(19*s), True), fill=(10, 14, 16) if i == 0 else MUTED, anchor="mm")
    d.rounded_rectangle([40*s, 140*s, 1160*s, 430*s], 26*s, fill=(255, 255, 255, 12))
    hero(d, 80*s, 165*s, 1040*s, 235*s, phase)
    for i, (val, lab) in enumerate(STATS):
        bx = (40 + i * 285) * s
        d.rounded_rectangle([bx, 455*s, bx + 265*s, 575*s], 22*s, fill=(255, 255, 255, 12))
        d.text((bx + 24*s, 478*s), val, font=font(int(52*s), True), fill=lerp(ACCENT, ACCENT2, i / 3))
        d.text((bx + 24*s, 545*s), lab, font=font(int(20*s)), fill=MUTED)
    d.text((40*s, 612*s), "ARA 1118 · 127.0.0.1:11180 · EN / PT / ES · local only", font=font(int(20*s)), fill=MUTED)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1200, 675, 1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(800, 450, i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("wrote assets/print.png and assets/demo.gif")

if __name__ == "__main__":
    main()
