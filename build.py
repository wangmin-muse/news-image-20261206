#!/usr/bin/env python3
"""Build the 6 December 2026 front page: compose four illustrations,
masthead, headlines and briefs into one 1024x1024 entry.png."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 24, 20)
RED = (158, 32, 22)
GREY = (92, 86, 76)
RULE = (26, 24, 20)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def cover(im, tw, th):
    """Center-crop an image to the target aspect, then resize."""
    w, h = im.size
    scale = max(tw / w, th / h)
    nw, nh = int(w * scale + 0.5), int(h * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = (nw - tw) // 2
    y = (nh - th) // 2
    return im.crop((x, y, x + tw, y + th))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    mx = 36  # left margin
    cw = W - 2 * mx  # 952 content width

    # ---------- masthead ----------
    y = 30
    f_kicker = font(SANS_BOLD, 19)
    kicker = "THE WORLD IN ONE DAY  •  SUNDAY"
    d.text(((W - d.textlength(kicker, font=f_kicker)) / 2, y), kicker,
           font=f_kicker, fill=GREY)
    y += 28
    f_date = font(SERIF_BLACK, 88)
    date = "6 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, y), date,
           font=f_date, fill=INK)
    y += 100
    f_sub = font(SERIF, 22)
    sub = "Four stories from around the globe — and the day in brief"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, y), sub,
           font=f_sub, fill=GREY)
    y += 40
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    d.line([(mx, y + 6), (W - mx, y + 6)], fill=RULE, width=1)
    y += 18

    # ---------- story grid ----------
    stories = [
        {
            "file": "media-generation-bondi-memorial-0-53621083-48b9-4d8b-b2e8-fe733860cd3f.webp",
            "loc": "SYDNEY, AUSTRALIA",
            "head": "15,000 gather at Bondi to remember the 15 lost",
            "deck": "A year after the 14 Dec 2025 Hanukkah attack; PM Albanese calls "
                    "the weekend \u201cvery difficult\u201d for Jews.",
        },
        {
            "file": "media-generation-jerusalem-deadline-0-5450f299-2c1e-4187-8366-4a0c892d9dc6.webp",
            "loc": "JERUSALEM, ISRAEL",
            "head": "Eisenkot faces a midnight deadline to form a government",
            "deck": "Mandate ends at midnight; he plans to tell President Herzog he can "
                    "govern, but a vote is uncertain.",
        },
        {
            "file": "media-generation-gambia-vote-0-605be8fc-04c8-4c04-b464-0f0436753ff4.webp",
            "loc": "BANJUL, THE GAMBIA",
            "head": "Barrow leads the early count in Gambia\u2019s election",
            "deck": "With 7.54% reported, the incumbent leads on 38.2%, ahead of Darboe "
                    "(26.6%) and Bensouda (24.5%).",
        },
        {
            "file": "media-generation-wall-street-23h-0-df1eb5ff-c15a-421a-991d-9daca911c3e6.webp",
            "loc": "NEW YORK, USA",
            "head": "Wall Street switches to 23-hour trading",
            "deck": "From 9pm tonight, five US exchanges trade 9pm to 8pm, five days a "
                    "week, with a one-hour pause.",
        },
    ]

    col_w = (cw - 16) // 2  # 468
    img_h = 160
    f_loc = font(SANS_BOLD, 19)
    f_head = font(SERIF_BOLD, 29)
    f_deck = font(SANS, 18)

    def block_h(s):
        n_head = len(wrap(d, s["head"], f_head, col_w))
        n_deck = len(wrap(d, s["deck"], f_deck, col_w))
        return img_h + 10 + 28 + n_head * 35 + 4 + n_deck * 23

    row_tops = [y, y + max(block_h(stories[0]), block_h(stories[1])) + 12]

    for i, s in enumerate(stories):
        col = i % 2
        row = i // 2
        x0 = mx + col * (col_w + 16)
        y0 = row_tops[row]
        pic = Image.open(os.path.join(ASSETS, s["file"])).convert("RGB")
        img.paste(cover(pic, col_w, img_h), (x0, y0))
        d.rectangle([x0, y0, x0 + col_w - 1, y0 + img_h - 1], outline=INK, width=1)
        ty = y0 + img_h + 10
        d.text((x0, ty), s["loc"], font=f_loc, fill=RED)
        ty += 28
        for line in wrap(d, s["head"], f_head, col_w):
            d.text((x0, ty), line, font=f_head, fill=INK)
            ty += 35
        ty += 4
        for line in wrap(d, s["deck"], f_deck, col_w):
            d.text((x0, ty), line, font=f_deck, fill=(58, 54, 46))
            ty += 23

    y = row_tops[1] + max(block_h(stories[2]), block_h(stories[3])) + 10
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    y += 12

    # ---------- briefs ----------
    f_brief_head = font(SANS_BOLD, 20)
    brief_head = "ALSO TODAY"
    d.text((mx, y), brief_head, font=f_brief_head, fill=INK)
    y += 26
    briefs = [
        ("MANILA", "UAAP Final Four tips off: UP v La Salle at 2:30pm, FEU v NU at 6pm."),
        ("MANILA", "Alex Eala becomes the eighth-highest earning player on the WTA tour."),
        ("NEW DELHI", "India marks the anniversary of the 1992 Babri mosque demolition."),
    ]
    f_b_loc = font(SANS_BOLD, 18)
    f_b_txt = font(SANS, 18)
    for loc, txt in briefs:
        d.text((mx, y), loc + " — ", font=f_b_loc, fill=RED)
        lx = mx + d.textlength(loc + " — ", font=f_b_loc)
        lines = wrap(d, txt, f_b_txt, cw - (lx - mx))
        for j, line in enumerate(lines):
            d.text((lx if j == 0 else mx, y + j * 22), line, font=f_b_txt,
                   fill=(58, 54, 46))
        y += 22 * len(lines) + 3

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
