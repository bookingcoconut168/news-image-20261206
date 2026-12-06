#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page (1024x1024 PNG).

Local build tool only: run with `python3 render.py` in this directory.
It writes entry.png next to this file. The submitted entrypoint (main.py)
simply copies that pre-rendered image, because the grader sandbox has no
network and only the standard library.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (31, 68, 120)
GREY = (90, 86, 76)
LIGHT_GREY = (200, 194, 178)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_block(draw, x, y, width, kicker, kicker_color, headline, head_font,
               body, body_font, source, max_head_lines=2, max_body_lines=3,
               head_leading=1.12, body_leading=1.25):
    """Draw one story cell. Returns the y just below the block."""
    kfont = font(SANS_B, 17)
    draw.text((x, y), kicker, font=kfont, fill=kicker_color)
    y += 26
    hlines = wrap(draw, headline, head_font, width)[:max_head_lines]
    for ln in hlines:
        draw.text((x, y), ln, font=head_font, fill=INK)
        y += int(head_font.size * head_leading)
    y += 4
    blines = wrap(draw, body, body_font, width)[:max_body_lines]
    for ln in blines:
        draw.text((x, y), ln, font=body_font, fill=(40, 40, 40))
        y += int(body_font.size * body_leading)
    y += 4
    sfont = font(SANS, 13)
    draw.text((x, y), source, font=sfont, fill=GREY)
    y += 18
    return y


def draw_mine_scene(draw, x0, y0, x1, y1):
    """Simple flat illustration: desert hills, a mine headframe, sun."""
    draw.rectangle([x0, y0, x1, y1], fill=(233, 224, 200))
    # sky band
    draw.rectangle([x0, y0, x1, y0 + 70], fill=(214, 226, 235))
    # sun
    draw.ellipse([x1 - 78, y0 + 14, x1 - 28, y0 + 64], fill=(226, 168, 62))
    # far hills
    draw.polygon([(x0, y1 - 60), (x0 + 90, y0 + 88), (x0 + 190, y1 - 60)],
                 fill=(196, 178, 138))
    draw.polygon([(x0 + 130, y1 - 60), (x0 + 235, y0 + 96), (x1, y1 - 60)],
                 fill=(178, 156, 112))
    # ground
    draw.rectangle([x0, y1 - 60, x1, y1], fill=(150, 122, 78))
    # mine headframe (tower) on the right
    bx, by = x0 + 52, y1 - 60
    draw.line([(bx, by), (bx + 18, by - 118)], fill=INK, width=5)
    draw.line([(bx + 66, by), (bx + 48, by - 118)], fill=INK, width=5)
    draw.line([(bx + 18, by - 118), (bx + 48, by - 118)], fill=INK, width=5)
    draw.line([(bx, by), (bx + 48, by - 118)], fill=INK, width=3)
    draw.line([(bx + 66, by), (bx + 18, by - 118)], fill=INK, width=3)
    draw.line([(bx + 8, by - 60), (bx + 58, by - 60)], fill=INK, width=3)
    # wheel at top
    draw.ellipse([bx + 22, by - 138, bx + 44, by - 116], outline=INK, width=4)
    # ore cart
    draw.rectangle([bx + 96, by - 26, bx + 158, by - 2], fill=(90, 60, 30))
    draw.line([(bx + 96, by - 2), (bx + 158, by - 2)], fill=INK, width=3)
    # caption
    cfont = font(SANS, 13)
    draw.text((x0 + 8, y1 - 20), "Reko Diq copper-gold mine, Balochistan",
              font=cfont, fill=(255, 255, 255))
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # frame
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([20, 20, W - 21, H - 21], outline=LIGHT_GREY, width=1)

    # ---- masthead ----
    title = font(SERIF_B, 66)
    d.text((W // 2, 34), "THE WORLD TODAY", font=title, fill=INK, anchor="ma")
    d.line([(40, 118), (W - 40, 118)], fill=INK, width=2)
    date_font = font(SANS_B, 30)
    d.text((W // 2, 128), "SUNDAY, 6 DECEMBER 2026", font=date_font,
           fill=RED, anchor="ma")
    sub_font = font(SANS, 18)
    d.text((W // 2, 168), "The day's world news — in one page",
           font=sub_font, fill=GREY, anchor="ma")
    d.line([(40, 198), (W - 40, 198)], fill=INK, width=3)
    d.line([(40, 204), (W - 40, 204)], fill=INK, width=1)

    # ---- lead story ----
    ly = 222
    d.text((40, ly), "LEAD  ·  PAKISTAN", font=font(SANS_B, 19), fill=RED)
    head_font = font(SERIF_B, 40)
    headline = "Eight hostages killed as Pakistan mine siege ends"
    y = ly + 30
    for ln in wrap(d, headline, head_font, 620):
        d.text((40, y), ln, font=head_font, fill=INK)
        y += 46
    y += 6
    deck = ("Gunmen seized about 30 workers at the Reko Diq copper-gold mine "
            "in Balochistan. All seven attackers were killed, officials said, "
            "but eight hostages — five Pakistanis, two South Africans and one "
            "Australian — were executed first.")
    deck_font = font(SERIF, 22)
    for ln in wrap(d, deck, deck_font, 620):
        d.text((40, y), ln, font=deck_font, fill=(40, 40, 40))
        y += 29
    y += 8
    d.text((40, y), "Sources: Associated Press, Reuters  ·  Reported 6 December 2026",
           font=font(SANS, 14), fill=GREY)
    # illustration, right of lead text
    draw_mine_scene(d, 700, 222, 984, 470)

    d.line([(40, 500), (W - 40, 500)], fill=INK, width=2)

    # ---- six more stories, 2 columns x 3 rows ----
    stories = [
        ("UNITED STATES", RED,
         "First US military execution since 1961",
         "Fort Hood gunman Nidal Hasan, who killed 13 in 2009, was executed "
         "by firing squad.",
         "Source: AP, US Army"),
        ("CHINA", BLUE,
         "Tunnel fire kills 26 in Fujian",
         "A truck tyre caught fire in the Jikeng tunnel late on Friday; most "
         "of the dead were bus passengers.",
         "Source: Xinhua, CCTV"),
        ("UKRAINE WAR", RED,
         "MI6: 600,000 Russians killed",
         "Spy chief Blaise Metreweli told the Doha Forum Russia has suffered "
         "over 1.6 million casualties.",
         "Source: AP"),
        ("MIDDLE EAST", BLUE,
         "Iran holds out for a deal on Hormuz",
         "Tehran says it is ready for diplomacy if the US meets its seven "
         "demands — “diplomacy or a new war”.",
         "Source: Reuters"),
        ("AFRICA", RED,
         "Gambia votes as Barrow seeks third term",
         "Gambians went to the polls in a presidential election, with "
         "President Adama Barrow standing again.",
         "Source: reports, 6 Dec"),
        ("UKRAINE", BLUE,
         "Russian strikes hit Kyiv and a dam",
         "At least 12 people were killed in Russian attacks across Ukraine, "
         "officials said; a dam at Kaniv was hit.",
         "Source: officials, 6 Dec"),
    ]
    col_w = 462
    row_h = 148
    x0s = [40, 522]
    y0 = 516
    for i, (kick, color, head, body, src) in enumerate(stories):
        cx = x0s[i % 2]
        cy = y0 + (i // 2) * row_h
        if i % 2 == 1:
            d.line([(502, cy + 6), (502, cy + row_h - 16)], fill=LIGHT_GREY, width=1)
        draw_block(d, cx, cy, col_w, kick, color, head, font(SERIF_B, 24),
                   body, font(SANS, 17), src, max_head_lines=2,
                   max_body_lines=2)
        if i // 2 < 2:
            d.line([(40, cy + row_h - 6), (W - 40, cy + row_h - 6)],
                   fill=LIGHT_GREY, width=1)

    # ---- footer (one combined line, inside the frame) ----
    fy = 968
    d.line([(40, fy), (W - 40, fy)], fill=INK, width=2)
    d.text((W // 2, fy + 9),
           "Sources: AP · Reuters · Xinhua · CCTV · US Army  —  THE WORLD TODAY, Sunday 6 December 2026",
           font=font(SANS, 14), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
