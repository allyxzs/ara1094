#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark teal dashboard whose hero is three big sliders
(investment, coverage target, losses target) beside indicator cards.
"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#2dd4bf"; ACCENT2 = "#38bdf8"
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (3, 18, 24)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(3 + int(6*y/H), 18 + int(22*y/H), 24 + int(24*y/H)))
    d.ellipse([760, -240, 1340, 300], fill=hx(ACCENT) + (48,))
    d.ellipse([-220, 460, 380, 940], fill=hx(ACCENT2) + (40,))
    d.rounded_rectangle([48, 36, 580, 92], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1094 · Sanitation Lab", font=font(26, True), fill=(235, 255, 250))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(3, 26, 30) if i == 0 else (215, 245, 240))
    d.text((52, 118), "Scenario sliders · estimated indicators", font=font(30, True), fill=(240, 253, 250))
    # hero panel: three sliders, knobs sweep with t
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255, 255, 255, 16), outline=(255, 255, 255, 50), width=2)
    sliders = [("INVESTMENT / YEAR", f"{8 + 24*t:.0f}M", 0.20 + 0.60*t),
               ("COVERAGE TARGET", f"{94 + 6*t:.0f}%", 0.55 + 0.40*t),
               ("LOSSES TARGET", f"{32 - 14*t:.0f}%", 0.72 - 0.50*t)]
    for i, (lab, val, frac) in enumerate(sliders):
        y = 258 + i * 148
        d.text((92, y - 44), lab, font=font(20, True), fill=(180, 240, 230))
        d.text((560, y - 58), val, font=font(40, True), fill=hx(ACCENT))
        d.rounded_rectangle([92, y, 656, y + 22], 11, fill=(255, 255, 255, 32))
        kx = 92 + frac * 564
        d.rounded_rectangle([92, y, kx, y + 22], 11, fill=hx(ACCENT) + (235,))
        d.ellipse([kx - 26, y - 15, kx + 26, y + 37], fill=(240, 253, 250), outline=hx(ACCENT), width=6)
    # side indicator cards (Balanced demo values)
    cards = [("WATER COVERAGE", "98.0%"), ("SEWAGE COVERAGE", "98.0%"), ("SCORE / 100", "93.4")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
        d.text((762, y + 18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    # projection bars under the cards
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=(255, 255, 255, 14), outline=(255, 255, 255, 40))
    for i in range(11):
        h = 18 + i * 6.4 * (0.7 + 0.3*t)
        x = 762 + i * 34
        d.rounded_rectangle([x, 668 - h, x + 22, 668], 6, fill=hx(ACCENT2) + (225,))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.42).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__":
    main()
