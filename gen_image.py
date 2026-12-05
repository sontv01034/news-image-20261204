#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news broadsheet, 1024x1024 PNG.

Deterministic: no randomness, no time, no network. Run twice -> identical bytes.
Stories verified from 4 Dec 2026 reporting (Just Security Early Edition,
AP via TFI/WDBO wires, Open Chronicle brief).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (158, 28, 28)
RULE = (120, 110, 95)
MUTED = (90, 84, 72)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("RUSSIA", "Blast kills five at Sarov nuclear centre",
     "An explosion and fire at the Russian Federal Nuclear Centre in Sarov killed five staff. Officials said radiation levels were normal and there was no threat to the public.",
     "blast"),
    ("MIDDLE EAST", "Houthi strike kills Syria's navy chief",
     "Yemen's Houthis struck a military base in Saudi Arabia, killing Syria's navy commander and three other Syrian officers, officials told AP.",
     "strike"),
    ("EUROPE", "Kremlin's fake call transcript denounced",
     "Moscow read out a bogus transcript of a purported call between Britain's PM Burnham and France's President Macron. London and Paris denounced it as fake.",
     "document"),
    ("ENERGY", "Trump-Putin diesel deal collapses",
     "A tanker carrying 40,000 tons of Russian diesel turned back to Europe after three weeks off the US coast, making clear the pre-midterms fuel deal was dead.",
     "tanker"),
    ("AMERICAS", "Storm kills three in California and Mexico",
     "A massive storm drenched Southern California and battered Tijuana, killing at least three, flooding a major US-Mexico crossing near San Diego and stranding cars.",
     "storm"),
    ("MIDDLE EAST", "Gaza force could deploy within a month",
     "An international stabilisation force could enter Gaza in about a month, the head of the Board of Peace told AP, as planning for the post-war force advances.",
     "dove"),
]


def icon(draw, kind, x, y, s=58):
    """Small geometric pictogram, drawn with PIL primitives only."""
    if kind == "blast":
        cx, cy = x + s // 2, y + s // 2
        for r, col in ((26, RED), (18, (210, 90, 30)), (10, (240, 180, 60))):
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        for dx, dy in ((-24, -18), (24, -20), (-26, 14), (26, 12), (0, -28), (0, 26)):
            draw.line([cx, cy, cx + dx, cy + dy], fill=RED, width=3)
    elif kind == "strike":
        draw.polygon([(x + 8, y + s - 8), (x + s - 6, y + 8), (x + s - 16, y + s - 6)], fill=INK)
        draw.line([x + 6, y + s - 6, x + s - 8, y + 6], fill=RED, width=4)
        for i in range(3):
            draw.line([x + 4 + i * 8, y + 4, x + 10 + i * 8, y + 12], fill=RED, width=2)
    elif kind == "document":
        draw.rectangle([x + 10, y + 4, x + s - 10, y + s - 4], outline=INK, width=3, fill=(255, 255, 255))
        for i in range(3):
            yy = y + 14 + i * 10
            draw.line([x + 16, yy, x + s - 16, yy], fill=INK, width=2)
        draw.line([x + 12, y + 12, x + s - 12, y + s - 12], fill=RED, width=4)
        draw.line([x + s - 12, y + 12, x + 12, y + s - 12], fill=RED, width=4)
    elif kind == "tanker":
        draw.polygon([(x + 4, y + 30), (x + s - 4, y + 30), (x + s - 12, y + 46), (x + 12, y + 46)], fill=INK)
        draw.rectangle([x + s // 2 - 4, y + 14, x + s // 2 + 10, y + 30], fill=INK)
        draw.line([x + s // 2 + 2, y + 6, x + s // 2 + 2, y + 14], fill=INK, width=3)
        for wy in (50, 54):
            for wx in range(0, s, 12):
                draw.arc([x + wx, y + wy - 4, x + wx + 12, y + wy + 4], 0, 180, fill=(40, 90, 140), width=2)
    elif kind == "storm":
        draw.ellipse([x + 6, y + 8, x + 30, y + 30], fill=(70, 90, 120))
        draw.ellipse([x + 22, y + 4, x + 48, y + 30], fill=(70, 90, 120))
        draw.ellipse([x + 12, y + 16, x + 44, y + 34], fill=(70, 90, 120))
        for dx in (14, 26, 38):
            draw.line([x + dx, y + 40, x + dx - 5, y + 52], fill=(40, 90, 140), width=3)
    elif kind == "dove":
        draw.ellipse([x + 10, y + 26, x + 44, y + 42], fill=(255, 255, 255), outline=INK, width=2)
        draw.polygon([(x + 40, y + 28), (x + 56, y + 22), (x + 44, y + 36)], fill=(255, 255, 255), outline=INK)
        draw.polygon([(x + 14, y + 26), (x + 4, y + 10), (x + 26, y + 22)], fill=(255, 255, 255), outline=INK)
        draw.ellipse([x + 42, y + 28, x + 46, y + 32], fill=INK)
        draw.arc([x + 8, y + 44, x + 52, y + 56], 0, 180, fill=(60, 120, 60), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36
    # Masthead
    f_title = font(SERIF_B, 58)
    f_date = font(SANS_B, 20)
    f_sub = font(SANS, 16)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 26), title, font=f_title, fill=INK)
    d.line([m, 104, W - m, 104], fill=INK, width=3)
    d.line([m, 110, W - m, 110], fill=INK, width=1)
    date = "FRIDAY  4  DECEMBER  2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 122), date, font=f_date, fill=RED)
    sub = "Six stories that defined the day  \u2014  from Sarov to Gaza, via Riyadh, London and California"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 152), sub, font=f_sub, fill=MUTED)
    d.line([m, 182, W - m, 182], fill=INK, width=3)

    # Story grid: 2 cols x 3 rows
    gx, gy = m, 200
    cw, ch = (W - 2 * m - 24) // 2, 252
    f_kick = font(SANS_B, 14)
    f_head = font(SERIF_B, 21)
    f_body = font(SANS, 14)
    for i, (kicker, head, body, kind) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = gx + col * (cw + 24)
        y0 = gy + row * (ch + 8)
        if col == 0:
            d.line([x0 + cw + 12, y0 + 4, x0 + cw + 12, y0 + ch - 8], fill=RULE, width=1)
        if row > 0:
            d.line([x0, y0 - 6, x0 + cw, y0 - 6], fill=RULE, width=1)
        # kicker + icon
        d.text((x0, y0), kicker, font=f_kick, fill=RED)
        icon(d, kind, x0 + cw - 58, y0 - 4)
        # headline (max 2 lines)
        hl = wrap(d, head, f_head, cw - 70)
        yy = y0 + 26
        for line in hl[:2]:
            d.text((x0, yy), line, font=f_head, fill=INK)
            yy += 26
        # body (max 4 lines)
        bl = wrap(d, body, f_body, cw - 8)
        yy += 6
        for line in bl[:4]:
            d.text((x0, yy), line, font=f_body, fill=(40, 38, 34))
            yy += 19
    # Footer
    fy = gy + 3 * ch + 24
    d.line([m, fy, W - m, fy], fill=INK, width=2)
    f_foot = font(SANS, 13)
    foot = "Drawn from the day's reporting  \u00b7  4 December 2026  \u00b7  All six stories happened or were first reported that day"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, fy + 10), foot, font=f_foot, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
