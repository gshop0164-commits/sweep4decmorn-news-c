#!/usr/bin/env python3
"""Draw the 4 December 2026 tech & science news infographic (1024x1024 PNG).

Deterministic: fixed layout, fixed text, fixed palette, no network, no clock.
Run: python3 draw.py  -> writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

BG = (10, 17, 34)
CARD = (22, 35, 61)
CARD_EDGE = (48, 74, 120)
INK = (240, 244, 250)
MUTED = (176, 190, 212)
GOLD = (255, 196, 66)
TEAL = (45, 212, 191)
SKY = (96, 165, 250)
VIOLET = (167, 139, 250)
ROSE = (251, 113, 133)
GREEN = (74, 222, 128)

F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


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


def draw_icon(d, kind, cx, cy, r, color):
    """Simple geometric pictogram inside a circle of radius r centred at (cx, cy)."""
    if kind == "satellite":
        d.rectangle([cx - 16, cy - 8, cx + 16, cy + 8], fill=color)
        d.rectangle([cx - 44, cy - 12, cx - 20, cy + 12], outline=color, width=3)
        d.rectangle([cx + 20, cy - 12, cx + 44, cy + 12], outline=color, width=3)
        d.line([cx - 16, cy - 8, cx - 44, cy - 12], fill=color, width=2)
        d.line([cx + 16, cy - 8, cx + 44, cy - 12], fill=color, width=2)
        d.line([cx, cy + 8, cx + 14, cy + 26], fill=color, width=3)
    elif kind == "shield":
        d.polygon([(cx, cy - 30), (cx + 24, cy - 20), (cx + 24, cy + 6),
                   (cx, cy + 32), (cx - 24, cy + 6), (cx - 24, cy - 20)],
                  outline=color, width=4)
        d.line([cx - 11, cy - 1, cx - 2, cy + 9, cx + 13, cy - 11], fill=color, width=4)
    elif kind == "lock":
        d.arc([cx - 14, cy - 26, cx + 14, cy + 2], start=180, end=0, fill=color, width=4)
        d.rounded_rectangle([cx - 20, cy - 4, cx + 20, cy + 28], radius=5, fill=color)
        d.ellipse([cx - 4, cy + 6, cx + 4, cy + 14], fill=BG)
    elif kind == "atom":
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=color)
        for ang in (0, 60, 120):
            d.arc([cx - 30, cy - 14, cx + 30, cy + 14], start=ang, end=ang + 150,
                  fill=color, width=3)
    elif kind == "chip":
        d.rounded_rectangle([cx - 18, cy - 18, cx + 18, cy + 18], radius=5, fill=color)
        d.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=BG)
        for i in (-12, 0, 12):
            d.line([cx + i, cy - 28, cx + i, cy - 18], fill=color, width=3)
            d.line([cx + i, cy + 18, cx + i, cy + 28], fill=color, width=3)
            d.line([cx - 28, cy + i, cx - 18, cy + i], fill=color, width=3)
            d.line([cx + 18, cy + i, cx + 28, cy + i], fill=color, width=3)
    elif kind == "star":
        pts = []
        import math
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rr = 30 if i % 2 == 0 else 13
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=color)


STORIES = [
    dict(icon="satellite", accent=SKY, kicker="ORBITAL AI",
         head="SpaceX x Nvidia put a supercomputer in orbit",
         body="Kyber Galaxy packs 72 Rubin chips and 36 Vera processors into a box a third the size of its Earth rack, for SpaceX's Starmind satellite network.",
         stat="First Starmind launch: late 2027"),
    dict(icon="shield", accent=TEAL, kicker="POST-QUANTUM CRYPTO",
         head="Eight tech giants pledge post-quantum encryption",
         body="Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle back a rapid move to NIST post-quantum standards.",
         stat="Cloudflare: fully post-quantum by 2027"),
    dict(icon="lock", accent=ROSE, kicker="AI vs ENCRYPTION",
         head="Claude cracks future-proof codes",
         body="Anthropic says unreleased Claude models found an attack on lattice codes ML-KEM and ML-DSA - but it needs a quantum computer that does not exist.",
         stat="Needs 2^1000 operations: no threat today"),
    dict(icon="atom", accent=VIOLET, kicker="QUANTUM MEMORY",
         head="First physical QRAM built in China",
         body="Zhejiang University built the first physical quantum RAM on superconducting chip Tianmu-2, letting quantum computers read classical data.",
         stat="80.9% accuracy on 4-bit access"),
    dict(icon="chip", accent=GREEN, kicker="OPEN MODELS",
         head="Europe's open model, China's giant MoE",
         body="OpenEuroLLM released Prelude 9B, trained on 10 trillion tokens with logs public. MiniMax posted M4, a 2.74T-parameter model.",
         stat="Prelude 9B: Apache 2.0, fully open"),
    dict(icon="star", accent=GOLD, kicker="COSMOS",
         head="Gaia maps 2.8 billion stars",
         body="ESA's Gaia Data Release 4 opens 400 TB of sky survey data; GWTC-5.0 now holds 390 gravitational-wave events.",
         stat="Europa Clipper flew past Earth 3 Dec"),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # subtle starfield dots in the header area
    import random
    rng = random.Random(20261204)
    for _ in range(90):
        x, y = rng.randint(0, W - 1), rng.randint(0, 150)
        r = rng.choice([1, 1, 2])
        d.ellipse([x, y, x + r, y + r], fill=(70, 90, 130))

    # ---- header ----
    f_kick = font(F_BOLD, 26)
    f_title = font(F_SERIF, 72)
    f_sub = font(F_SANS, 25)
    d.text((28, 34), "WORLD NEWS  •  FRIDAY", font=f_kick, fill=GOLD)
    d.text((28, 66), "Tech & Science", font=f_title, fill=INK)
    d.text((28, 146), "Six stories shaping technology and science — 4 December 2026",
           font=f_sub, fill=MUTED)
    # date badge
    badge = (798, 36, 996, 128)
    d.rounded_rectangle(badge, radius=14, outline=GOLD, width=3)
    d.text((897, 48), "4 DEC", font=font(F_BOLD, 40), fill=GOLD, anchor="mt")
    d.text((897, 92), "2026", font=font(F_BOLD, 26), fill=INK, anchor="mt")

    # ---- cards: 2 columns x 3 rows ----
    x0, y0, gap = 28, 196, 16
    cw = (W - 2 * x0 - gap) // 2
    ch = 236
    f_ck = font(F_BOLD, 19)
    f_head = font(F_BOLD, 25)
    f_body = font(F_SANS, 18)
    f_stat = font(F_BOLD, 17)

    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=16, fill=CARD,
                            outline=CARD_EDGE, width=2)
        d.rounded_rectangle([x, y, x + cw, y + 8], radius=4, fill=s["accent"])
        # icon disc
        ix, iy = x + 48, y + 58
        d.ellipse([ix - 36, iy - 36, ix + 36, iy + 36], outline=s["accent"], width=3)
        draw_icon(d, s["icon"], ix, iy, 30, s["accent"])
        # kicker + headline
        tx = x + 100
        d.text((tx, y + 26), s["kicker"], font=f_ck, fill=s["accent"])
        hl = wrap(d, s["head"], f_head, cw - 116)
        hy = y + 54
        for line in hl[:2]:
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 30
        # body
        by = y + 122
        for line in wrap(d, s["body"], f_body, cw - 32)[:3]:
            d.text((x + 16, by), line, font=f_body, fill=MUTED)
            by += 24
        # stat line (truncate to fit the card)
        stat = "▸ " + s["stat"]
        while d.textlength(stat, font=f_stat) > cw - 32 and len(stat) > 4:
            stat = stat[:-2] + "…"
        d.text((x + 16, y + ch - 30), stat, font=f_stat, fill=s["accent"])

    # ---- footer ----
    d.line([28, 962, W - 28, 962], fill=CARD_EDGE, width=2)
    d.text((28, 972), "Sources: Reuters, The Context, Smithsonian, Phys.org, ESA",
           font=font(F_SANS, 16), fill=MUTED)
    d.text((W - 28, 972), "4 Dec 2026  •  news-image-20261204",
           font=font(F_SANS, 16), fill=MUTED, anchor="rt")

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT}: {img.size}")


if __name__ == "__main__":
    main()
