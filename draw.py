#!/usr/bin/env python3
"""Draw the front page for Saturday 28 November 2026.

Original artwork: every pictogram is drawn here from basic shapes
(rectangles, ellipses, polygons, arcs) with Pillow. No photos, no
clipart, no copied art. The finished image is a newspaper front page
summarising the verified world news of 28 November 2026.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (178, 34, 34)
DARKRED = (122, 20, 20)
NAVY = (18, 38, 68)
GOLD = (212, 160, 32)
TEAL = (14, 110, 110)
GREY = (90, 88, 80)
LIGHT = (232, 226, 210)
CARD = (255, 252, 244)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines that fit max_w."""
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


def text_block(draw, xy, lines, fnt, fill, leading=None, align="left"):
    x, y = xy
    leading = leading if leading is not None else int(fnt.size * 1.18)
    for line in lines:
        if align == "center":
            w = draw.textlength(line, font=fnt)
            draw.text((x - w / 2, y), line, font=fnt, fill=fill)
        else:
            draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


# ---------------------------------------------------------------- layout

def card(draw, x, y, w, h, pic_fn, kicker, headline, deck, kcolor):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    pic = 104
    pic_fn(draw, x + 10, y + 10, pic)
    tx = x + 10 + pic + 12
    tw = w - (10 + pic + 12) - 12
    draw.text((tx, y + 12), kicker, font=SANS_B(16), fill=kcolor)
    lines = wrap(draw, headline, SANS_B(26), tw)
    yy = text_block(draw, (tx, y + 36), lines[:2], SANS_B(26), INK, leading=30)
    dlines = wrap(draw, deck, SANS(18), tw)
    text_block(draw, (tx, yy + 5), dlines[:3], SANS(18), (60, 58, 50),
               leading=22)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # top rule + dateline strip
    d.rectangle([0, 0, W, 10], fill=INK)
    d.text((512, 26), "WORLD NEWS  •  ONE DAY IN PICTURES  •  SIX STORIES",
           font=SANS_B(20), fill=GREY, anchor="ma")

    # masthead (auto-fit so it never overflows)
    mast_size = 96
    while d.textlength("THE WORLD TODAY", font=SERIF_B(mast_size)) > 968:
        mast_size -= 2
    d.text((512, 56), "THE WORLD TODAY", font=SERIF_B(mast_size), fill=INK,
           anchor="ma")
    d.rectangle([28, 168, W - 28, 222], fill=RED)
    d.text((512, 176), "SATURDAY, 28 NOVEMBER 2026", font=SANS_B(38),
           fill=(255, 255, 255), anchor="ma")
    d.text((512, 228), "The day's news in one page — as reported on Saturday",
           font=SANS(20), fill=GREY, anchor="ma")

    # ---- lead story: Afghanistan school blast
    lx, ly, lw, lh = 28, 250, W - 56, 202
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=INK, width=3)
    pic_school_blast(d, lx + 14, ly + 14, 174)
    tx = lx + 14 + 174 + 20
    tw = lw - (14 + 174 + 20) - 18
    d.text((tx, ly + 16), "AFGHANISTAN  —  LEAD STORY", font=SANS_B(19),
           fill=RED)
    hl = wrap(d, "BLAST BESIDE SCHOOL KILLS 10 PUPILS", SANS_B(40), tw)
    yy = text_block(d, (tx, ly + 44), hl[:2], SANS_B(40), INK, leading=44)
    deck = ("110 hurt in Kunar — most of them children. Officials blame "
            "negligence at a mining explosives depot in Asadabad.")
    dl = wrap(d, deck, SANS(22), tw)
    text_block(d, (tx, yy + 8), dl[:3], SANS(22), (60, 58, 50), leading=27)

    # ---- two rows of two cards
    cw, ch, gap = (W - 56 - 16) // 2, 185, 16
    y1 = 468
    card(d, 28, y1, cw, ch, pic_drones, "RUSSIA — UKRAINE",
         "RUSSIA CLAIMS RECORD DRONE NIGHT",
         "Moscow says it downed 1,246 Ukrainian drones; 400+ flew at "
         "the capital. Claim unverified.",
         NAVY)
    card(d, 28 + cw + gap, y1, cw, ch, pic_ballot, "TAIWAN",
         "TAIWAN VOTES, BACKS NUCLEAR",
         "KMT holds Taipei; voters scrap the nuclear-free policy as "
         "33 Chinese jets circle.",
         TEAL)
    y2 = y1 + ch + gap
    card(d, 28, y2, cw, ch, pic_parliament, "AUSTRALIA",
         "VICTORIA SWEEPS LABOR OUT",
         "Coalition landslide ends 12 years of Labor. Jess Wilson, "
         "first elected woman premier.",
         (140, 90, 0))
    card(d, 28 + cw + gap, y2, cw, ch, pic_medical, "GAZA",
         "TWO MSF STAFF KILLED AT CLINIC",
         "Israeli drone strike hits watchmen outside a Gaza City clinic. "
         "MSF's Gaza toll now 17.",
         DARKRED)

    # ---- bottom ticker: three more stories + markets
    ty = y2 + ch + 16
    d.rectangle([28, ty, W - 28, ty + 100], fill=NAVY)
    d.text((48, ty + 8), "ALSO TODAY", font=SANS_B(19), fill=GOLD)
    ticker = ("Houthi missile shot down over Riyadh  •  Myanmar wedding "
              "strike kills about 20  •  Macy's 100th parade marches at last")
    tl = wrap(d, ticker, SANS(20), W - 56 - 40)
    text_block(d, (48, ty + 34), tl[:2], SANS(20), (255, 255, 255),
               leading=23)
    d.text((48, ty + 79), "MARKETS:  S&P 500 +1.6%   •   Shanghai +3.73%   •   Brent ~$91",
           font=SANS_B(18), fill=(255, 214, 90))

    # footer source line
    d.text((512, 992), "Drawn from AP, Reuters, AFP and MSF reports of 28 November 2026",
           font=SANS(14), fill=GREY, anchor="ma")
    return img


def pic_school_blast(draw, x, y, s):
    """Schoolhouse with an explosion burst above its roof."""
    draw.rectangle([x, y, x + s, y + s], fill=(58, 44, 34))
    # sky glow
    starburst(draw, x + s * 0.62, y + s * 0.30, s * 0.30, s * 0.16, 10,
              (255, 176, 32))
    starburst(draw, x + s * 0.62, y + s * 0.30, s * 0.20, s * 0.10, 10,
              (255, 232, 120))
    # school building
    bx, by = x + s * 0.10, y + s * 0.58
    bw, bh = s * 0.52, s * 0.34
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(232, 222, 196))
    draw.polygon([(bx - s * 0.03, by), (bx + bw / 2, by - s * 0.12),
                  (bx + bw + s * 0.03, by)], fill=(178, 34, 34))
    draw.rectangle([bx + bw * 0.42, by + bh * 0.55, bx + bw * 0.58,
                    by + bh], fill=(90, 60, 30))
    for i in range(3):
        wx = bx + bw * (0.12 + i * 0.30)
        draw.rectangle([wx, by + bh * 0.18, wx + bw * 0.16, by + bh * 0.42],
                       fill=(120, 180, 210))
    # smoke puffs
    for cx, cy, r in [(0.30, 0.28, 0.09), (0.42, 0.20, 0.07),
                      (0.78, 0.22, 0.08)]:
        draw.ellipse([x + s * cx - s * r, y + s * cy - s * r,
                      x + s * cx + s * r, y + s * cy + s * r],
                     fill=(120, 116, 108))


def pic_drones(draw, x, y, s):
    """Night sky, city silhouette and a swarm of quadcopter drones."""
    draw.rectangle([x, y, x + s, y + s], fill=(16, 24, 48))
    for sx, sy in [(0.15, 0.15), (0.45, 0.10), (0.75, 0.18), (0.90, 0.08),
                   (0.30, 0.25), (0.60, 0.28)]:
        draw.ellipse([x + s * sx - 2, y + s * sy - 2, x + s * sx + 2,
                      y + s * sy + 2], fill=(255, 255, 255))
    # city
    base = y + s
    for bx, bw, bh in [(0.05, 0.16, 0.30), (0.24, 0.12, 0.42),
                       (0.39, 0.18, 0.26), (0.60, 0.13, 0.38),
                       (0.76, 0.18, 0.30)]:
        draw.rectangle([x + s * bx, base - s * bh, x + s * (bx + bw), base],
                       fill=(40, 52, 84))
        for wy in range(3):
            draw.rectangle([x + s * (bx + 0.03), base - s * bh + s * 0.06 + wy * s * 0.09,
                            x + s * (bx + 0.08), base - s * bh + s * 0.10 + wy * s * 0.09],
                           fill=(255, 214, 90))
    # three drones
    for cx, cy, r in [(0.30, 0.38, 0.075), (0.58, 0.28, 0.09),
                      (0.82, 0.42, 0.065)]:
        dx, dy = x + s * cx, y + s * cy
        draw.ellipse([dx - s * r, dy - s * r * 0.5, dx + s * r,
                      dy + s * r * 0.5], fill=(200, 210, 225))
        draw.ellipse([dx - s * r * 0.35, dy - s * r * 0.35,
                      dx + s * r * 0.35, dy + s * r * 0.35], fill=(120, 130, 150))
        for ox in (-1, 1):
            draw.ellipse([dx + ox * s * r * 1.15 - s * r * 0.45,
                          dy - s * r * 0.18,
                          dx + ox * s * r * 1.15 + s * r * 0.45,
                          dy + s * r * 0.18], fill=(220, 225, 235))


def pic_ballot(draw, x, y, s):
    """Ballot box with a voting slip and a check mark."""
    draw.rectangle([x, y, x + s, y + s], fill=(14, 110, 110))
    # ballot box
    bx, by = x + s * 0.22, y + s * 0.48
    bw, bh = s * 0.56, s * 0.36
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(255, 252, 244))
    draw.rectangle([bx, by, bx + bw, by + s * 0.07], fill=(178, 34, 34))
    draw.rectangle([bx + bw * 0.38, by + s * 0.015, bx + bw * 0.62,
                    by + s * 0.055], fill=(17, 17, 17))
    # slip going in
    draw.polygon([(bx + bw * 0.42, by - s * 0.22), (bx + bw * 0.66, by - s * 0.26),
                  (bx + bw * 0.62, by - s * 0.02), (bx + bw * 0.40, by - s * 0.02)],
                 fill=(255, 255, 255), outline=(17, 17, 17))
    # big check
    draw.line([(x + s * 0.28, y + s * 0.66), (x + s * 0.44, y + s * 0.78),
               (x + s * 0.74, y + s * 0.55)], fill=(212, 160, 32), width=max(4, s // 18))
    # atom / nuclear hint: small circle + orbits
    draw.ellipse([x + s * 0.74, y + s * 0.14, x + s * 0.86, y + s * 0.26],
                 fill=(255, 214, 90))
    draw.ellipse([x + s * 0.72, y + s * 0.12, x + s * 0.88, y + s * 0.28],
                 outline=(255, 214, 90), width=3)


def pic_parliament(draw, x, y, s):
    """Parliament house with columns and a rising sun behind it."""
    draw.rectangle([x, y, x + s, y + s], fill=(212, 160, 32))
    draw.ellipse([x + s * 0.62, y + s * 0.10, x + s * 0.92, y + s * 0.40],
                 fill=(255, 232, 120))
    # building
    bx, by = x + s * 0.12, y + s * 0.52
    bw, bh = s * 0.76, s * 0.36
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(255, 252, 244))
    draw.polygon([(bx - s * 0.04, by), (bx + bw / 2, by - s * 0.14),
                  (bx + bw + s * 0.04, by)], fill=(178, 34, 34))
    for i in range(5):
        cx = bx + bw * (0.10 + i * 0.20)
        draw.rectangle([cx - s * 0.025, by + s * 0.06, cx + s * 0.025,
                        by + bh - s * 0.06], fill=(18, 38, 68))
    draw.rectangle([bx, by + bh, bx + bw, by + bh + s * 0.05],
                   fill=(18, 38, 68))


def pic_medical(draw, x, y, s):
    """Clinic cross on a calm teal field with a dove-ish white band."""
    draw.rectangle([x, y, x + s, y + s], fill=(14, 110, 110))
    cx, cy = x + s * 0.5, y + s * 0.46
    r = s * 0.30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 252, 244))
    t = s * 0.075
    draw.rectangle([cx - t, cy - s * 0.20, cx + t, cy + s * 0.20],
                   fill=(178, 34, 34))
    draw.rectangle([cx - s * 0.20, cy - t, cx + s * 0.20, cy + t],
                   fill=(178, 34, 34))
    draw.rectangle([x + s * 0.10, y + s * 0.82, x + s * 0.90, y + s * 0.88],
                   fill=(255, 255, 255))


def pic_missile_shield(draw, x, y, s):
    """Shield over a city skyline with an intercepted missile streak."""
    draw.rectangle([x, y, x + s, y + s], fill=(18, 38, 68))
    # skyline
    base = y + s
    for bx, bw, bh in [(0.06, 0.14, 0.28), (0.23, 0.11, 0.40),
                       (0.37, 0.16, 0.24), (0.56, 0.12, 0.34),
                       (0.71, 0.16, 0.26)]:
        draw.rectangle([x + s * bx, base - s * bh, x + s * (bx + bw), base],
                       fill=(52, 68, 104))
    # missile streak, broken by the shield
    draw.line([(x + s * 0.10, y + s * 0.18), (x + s * 0.44, y + s * 0.42)],
              fill=(255, 176, 32), width=max(4, s // 20))
    starburst(draw, x + s * 0.46, y + s * 0.44, s * 0.10, s * 0.05, 8,
              (255, 232, 120))
    # shield
    shx, shy = x + s * 0.58, y + s * 0.18
    sw, sh = s * 0.34, s * 0.52
    draw.polygon([(shx, shy), (shx + sw, shy), (shx + sw, shy + sh * 0.55),
                  (shx + sw / 2, shy + sh), (shx, shy + sh * 0.55)],
                 fill=(255, 252, 244), outline=(212, 160, 32))
    draw.line([(shx + sw * 0.28, shy + sh * 0.45),
               (shx + sw * 0.45, shy + sh * 0.62),
               (shx + sw * 0.76, shy + sh * 0.28)],
              fill=(14, 110, 110), width=max(5, s // 16))


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render().save(out, "PNG")
    print("wrote", out)
