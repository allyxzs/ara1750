#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#4ade80"; ACCENT2 = "#22d3ee"; BG = "#03130c"; TITLE = 'ARA 1750 · Surf Session Log'; SUB = 'Wave face diagram'; CARDS = [('BEST SCORE', '96/100'), ('SESSIONS', '6'), ('WAVES CAUGHT', '79')]; HERO = "wave"
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), hx(BG)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        f = y / H; d.line([(0, y), (W, y)], fill=tuple(int(hx(BG)[i] + 26 * f) for i in range(3)))
    d.ellipse([-200, -240, 440, 300], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 430, 1380, 920], fill=hx(ACCENT2) + (42,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 50), TITLE, font=font(25, True), fill=(240, 248, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(8, 12, 16) if i == 0 else (225, 240, 250))
    d.text((52, 118), SUB, font=font(30, True), fill=(242, 250, 255))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255, 255, 255, 15), outline=hx(ACCENT) + (140,), width=2)
    hero(d, t)
    for i, (lab, val) in enumerate(CARDS):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28, fill=(255, 255, 255, 17), outline=(255, 255, 255, 45))
        d.text((762, y + 18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=hx(ACCENT) + (36,), outline=hx(ACCENT) + (150,))
    d.text((762, 600), "127.0.0.1 · EN / PT / ES", font=font(23, True), fill=(240, 250, 255))
    d.text((762, 640), "local · private · offline", font=font(20), fill=(205, 225, 240))
    return img
def hero(d, t):
    # curling wave face with surfer line
    pts = []
    for i in range(61):
        x = 90 + i * 9.2
        y = 620 - 330 * math.exp(-((i - 38) ** 2) / 260.0) - 40 * math.sin(i / 6.0 + t * 3)
        pts.append((x, y))
    d.polygon(pts + [(640, 660), (90, 660)], fill=(14, 116, 144, 215))
    d.line(pts, fill=hx(ACCENT), width=14, joint="curve")
    crest = pts[30:48]
    d.line(crest, fill=(236, 253, 245), width=8, joint="curve")
    for i in range(7):
        x = 470 + i * 26; y = 300 - i * 6 + int(10 * math.sin(t * 6 + i))
        d.ellipse([x, y, x + 13, y + 13], fill=(236, 253, 245, 220))
    sx, sy = 360, 452 - int(14 * t)
    d.line([(sx - 52, sy + 26), (sx + 58, sy - 8)], fill=(250, 204, 21), width=10)
    d.ellipse([sx - 12, sy - 58, sx + 12, sy - 34], fill=(236, 253, 245))
    d.line([(sx, sy - 34), (sx - 14, sy + 8)], fill=(236, 253, 245), width=8)
    d.line([(sx, sy - 34), (sx + 22, sy + 2)], fill=(236, 253, 245), width=8)
    d.text((96, 248), "1.9 m · 13 s", font=font(42, True), fill=hx(ACCENT))
    d.text((98, 302), "offshore · mid tide", font=font(22), fill=(159, 216, 187))

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__": main()
