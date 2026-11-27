#!/usr/bin/env python3
"""Render the Doppio poster (1200x1500) with PIL.

Written fresh in this session for the make.fun Doppio bounty.
Logo follows the brief's SVG exactly (viewBox 330x100): cream circle
r26 at (42,46), coral circle r22 at (62,58), peach circle clipped by
the cream circle, 'Doppio' in Outfit 700 with the second 'p' coral.
On the dark background #3B2C56 becomes #F3EEE9, per the brief.
All copy uses only facts from the brief.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "assets", "fonts")

W, H = 1200, 1500
CREAM = (243, 238, 233)
CORAL = (240, 102, 74)
PEACH = (244, 164, 126)
PLUM = (59, 44, 86)
TOP = (36, 26, 56)
LAV = (217, 207, 240)
CARD = (74, 58, 110)
EDGE = (107, 90, 148)


def outfit(weight, size):
    return ImageFont.truetype(os.path.join(FONTS, f"Outfit-{weight}.ttf"), size)


def bengali(bold, size):
    name = "NotoSansBengali-Bold.ttf" if bold else "NotoSansBengali-Regular.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/noto/{name}", size)


def draw_logo(canvas, cx, top, scale):
    """Official Doppio logo, drawn from the brief's SVG geometry."""
    lw, lh = int(330 * scale), int(100 * scale)
    x0, y0 = cx - lw // 2, top
    logo = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ld = ImageDraw.Draw(logo)
    c1 = (42 * scale, 46 * scale, 26 * scale)  # cream circle
    c2 = (62 * scale, 58 * scale, 22 * scale)  # coral circle
    # cream circle first (bottom of the stack)
    ld.ellipse([c1[0] - c1[2], c1[1] - c1[2], c1[0] + c1[2], c1[1] + c1[2]],
               fill=CREAM + (255,))
    # coral circle on top
    ld.ellipse([c2[0] - c2[2], c2[1] - c2[2], c2[0] + c2[2], c2[1] + c2[2]],
               fill=CORAL + (255,))
    # peach circle, clipped to the cream circle
    peach = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    pd = ImageDraw.Draw(peach)
    pd.ellipse([c2[0] - c2[2], c2[1] - c2[2], c2[0] + c2[2], c2[1] + c2[2]],
               fill=PEACH + (255,))
    mask = Image.new("L", (lw, lh), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([c1[0] - c1[2], c1[1] - c1[2], c1[0] + c1[2], c1[1] + c1[2]], fill=255)
    peach.putalpha(Image.composite(peach.split()[3], Image.new("L", (lw, lh), 0), mask))
    logo.alpha_composite(peach)
    # wordmark: 'Dop' cream, second 'p' coral, 'io' cream; Outfit 700
    tf = outfit(700, int(50 * scale))
    tx = int(100 * scale)
    ty = int(68 * scale)
    for piece, color in (("Dop", CREAM), ("p", CORAL), ("io", CREAM)):
        ld.text((tx, ty), piece, font=tf, fill=color + (255,), anchor="ls")
        tx += int(ld.textlength(piece, font=tf))
    canvas.paste(logo, (x0, y0), logo)


def main():
    img = Image.new("RGB", (W, H), TOP)
    d = ImageDraw.Draw(img)
    # vertical gradient TOP -> PLUM
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(
            int(TOP[i] + (PLUM[i] - TOP[i]) * t) for i in range(3)))
    # soft glows
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([820, -200, 1360, 300], fill=(96, 44, 62))
    gd.ellipse([-240, 1180, 320, 1700], fill=(52, 34, 96))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = Image.blend(img, Image.blend(img, glow, 0.55), 0.5)
    d = ImageDraw.Draw(img, "RGBA")

    draw_logo(img, W // 2, 84, 2.0)

    # headline
    y = 372
    for line, color in (("The call ends.", CREAM),
                        ("The notes are", CREAM),
                        ("already done.", CORAL)):
        d.text((W // 2, y), line, font=outfit(800, 96), fill=color, anchor="ma")
        y += 112

    # subhead
    y += 22
    for line in ("Bangla to English, mid-sentence —",
                 "Doppio never misses a word."):
        d.text((W // 2, y), line, font=outfit(600, 46), fill=LAV, anchor="ma")
        y += 60

    # live transcript card
    cx, cy, cw, ch = 90, 880, 1020, 372
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=36,
                        fill=CARD + (255,), outline=EDGE + (255,), width=3)
    d.ellipse([cx + 36, cy + 34, cx + 58, cy + 56], fill=CORAL)
    d.text((cx + 72, cy + 45), "LIVE TRANSCRIPT", font=outfit(700, 34),
           fill=CREAM, anchor="lm")
    d.text((cx + cw - 36, cy + 45), "60+ languages", font=outfit(600, 32),
           fill=PEACH, anchor="rm")
    d.line([(cx + 36, cy + 84), (cx + cw - 36, cy + 84)], fill=EDGE + (255,), width=2)

    def speaker_line(y0, name, segments):
        x = cx + 36
        if name:
            f = outfit(700, 38)
            d.text((x, y0), name, font=f, fill=CORAL, anchor="lm")
            x += int(d.textlength(name, font=f)) + 14
        for text, fnt, col in segments:
            d.text((x, y0), text, font=fnt, fill=col, anchor="lm")
            x += int(d.textlength(text, font=fnt))

    speaker_line(cy + 128, "Ayesha:", [
        ("আগামীকালের মিটিংটা তিনটায় নেওয়া যাবে?", bengali(False, 34), CREAM),
    ])
    speaker_line(cy + 182, "", [
        ("— can we move it to 3 pm?", outfit(400, 38), CREAM),
    ])
    speaker_line(cy + 242, "Rahim:", [
        ("Yes — 3 pm works for me.", outfit(400, 38), CREAM),
    ])
    speaker_line(cy + 294, "", [
        ("I'll send the notes right after.", outfit(400, 38), CREAM),
    ])
    d.line([(cx + 36, cy + 326), (cx + cw - 36, cy + 326)], fill=EDGE + (255,), width=2)
    d.text((cx + 36, cy + 354),
           "✓  Summary ready    ✓  Action items    ✓  Ask Doppio",
           font=outfit(600, 32), fill=LAV, anchor="lm")

    # facts strip
    y = 1304
    d.text((W // 2, y), "No bot joins  •  Audio never kept",
           font=outfit(700, 42), fill=CREAM, anchor="ma")
    y += 62
    d.text((W // 2, y), "Free 2 hours a month — no card",
           font=outfit(600, 40), fill=LAV, anchor="ma")
    y += 80
    d.text((W // 2, y), "heydoppio.com/?ref=makefun",
           font=outfit(700, 46), fill=CORAL, anchor="ma")

    out = os.path.join(HERE, "poster.png")
    img.save(out)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()
