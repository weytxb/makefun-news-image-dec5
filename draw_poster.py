#!/usr/bin/env python3
"""Draw a 1024x1024 news-digest poster for Saturday, December 5, 2026.

Six stories, six cards, one dark page. Run it and it writes entry.png
next to this script. Pillow is the only dependency.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
OUT = "entry.png"

# Palette: deep navy page, slate cards, one gold accent, muted text.
BG = (13, 21, 38)
CARD = (24, 34, 56)
CARD_EDGE = (42, 58, 85)
INK = (240, 244, 250)
MUTED = (176, 188, 208)
FAINT = (126, 140, 163)
GOLD = (232, 184, 75)
RULE = (58, 74, 104)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"


def load(size, bold=False):
    return ImageFont.truetype(SANS_BOLD if bold else SANS, size)


def wrap(draw, text, font, max_width):
    """Greedy word wrap measured in pixels; returns a list of lines."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit(draw, text, font, max_width, max_lines, what):
    """Wrap text and insist it fits in the allowed number of lines."""
    lines = wrap(draw, text, font, max_width)
    assert len(lines) <= max_lines, (
        "%s needs %d lines, allowed %d: %r" % (what, len(lines), max_lines, text)
    )
    return lines


def rounded(draw, box, radius, fill, outline, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def main():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(img)

    # Thin gold rule across the very top of the page.
    draw.rectangle([0, 0, SIZE, 6], fill=GOLD)

    # ---- Header -------------------------------------------------------
    kicker_font = load(24, bold=True)
    date_font = load(46, bold=True)
    sub_font = load(22)

    draw.text((48, 34), "THE WORLD IN ONE IMAGE", font=kicker_font, fill=GOLD)
    draw.text((48, 66), "SATURDAY · DECEMBER 5, 2026", font=date_font, fill=INK)
    draw.text((48, 128), "Six stories that defined the day — in a single frame.",
              font=sub_font, fill=MUTED)
    draw.line([(48, 168), (SIZE - 48, 168)], fill=RULE, width=2)

    # ---- Story cards --------------------------------------------------
    stories = [
        {
            "tag": "CONFLICT",
            "color": (228, 87, 46),
            "headline": "F-16 Down Near Hormuz, Pilot Rescued",
            "body": "US jet down near Hormuz; pilot rescued.",
            "source": "WION",
        },
        {
            "tag": "SECURITY",
            "color": (232, 184, 75),
            "headline": "Militants Seize Hostages at Pakistan Mine",
            "body": "Gunmen storm Reko Diq, seize workers.",
            "source": "WION",
        },
        {
            "tag": "DISASTER",
            "color": (214, 69, 91),
            "headline": "Tunnel Truck Fire Kills 26 in Fujian",
            "body": "Lorry fire in a Fujian tunnel kills 26.",
            "source": "CCTV",
        },
        {
            "tag": "DISASTER",
            "color": (214, 69, 91),
            "headline": "Blast Kills Five at Russian Nuclear Centre",
            "body": "Blast at Sarov nuclear site kills five.",
            "source": "Xinhua",
        },
        {
            "tag": "POLITICS",
            "color": (78, 155, 230),
            "headline": "Trump Names Waltz as Press Secretary",
            "body": "UN envoy takes podium from January 1.",
            "source": "The Japan Times",
        },
        {
            "tag": "CLIMATE",
            "color": (63, 182, 139),
            "headline": "UN: This El Niño Is the Strongest on Record",
            "body": "Strongest El Niño since records began.",
            "source": "WMO via One Turn",
        },
    ]

    tag_font = load(19, bold=True)
    head_font = load(28, bold=True)
    body_font = load(19)
    src_font = load(15)

    margin = 48
    gap = 20
    top = 188
    bottom = 950
    cols, rows = 2, 3
    card_w = (SIZE - 2 * margin - (cols - 1) * gap) // cols
    card_h = (bottom - top - (rows - 1) * gap) // rows

    for i, story in enumerate(stories):
        col = i % cols
        row = i // cols
        x0 = margin + col * (card_w + gap)
        y0 = top + row * (card_h + gap)
        x1 = x0 + card_w
        y1 = y0 + card_h

        rounded(draw, [x0, y0, x1, y1], 16, CARD, CARD_EDGE)
        # Category colour bar on the left edge.
        draw.rounded_rectangle([x0, y0, x0 + 7, y1], radius=3, fill=story["color"])

        pad = 26
        text_x = x0 + pad + 8
        text_w = x1 - pad - text_x

        # Tag pill.
        tag = story["tag"]
        tag_w = draw.textlength(tag, font=tag_font) + 22
        tag_y = y0 + 20
        draw.rounded_rectangle(
            [text_x, tag_y, text_x + tag_w, tag_y + 30],
            radius=15, fill=story["color"],
        )
        draw.text((text_x + 11, tag_y + 4), tag, font=tag_font, fill=(13, 21, 38))

        # Headline, at most two lines.
        head_lines = fit(draw, story["headline"], head_font, text_w, 2,
                         "headline %d" % (i + 1))
        hy = tag_y + 46
        for line in head_lines:
            draw.text((text_x, hy), line, font=head_font, fill=INK)
            hy += 36

        # One-line summary.
        body_lines = fit(draw, story["body"], body_font, text_w, 1,
                         "body %d" % (i + 1))
        draw.text((text_x, y1 - 62), body_lines[0], font=body_font, fill=MUTED)

        # Source credit, bottom right of the card.
        src = "Source: " + story["source"]
        src_w = draw.textlength(src, font=src_font)
        draw.text((x1 - pad - src_w, y1 - 32), src, font=src_font, fill=FAINT)

    # ---- Footer -------------------------------------------------------
    draw.line([(48, 968), (SIZE - 48, 968)], fill=RULE, width=1)
    foot_font = load(16)
    foot = "Sources: WION · CCTV · Xinhua · The Japan Times · WMO — December 5, 2026"
    foot_w = draw.textlength(foot, font=foot_font)
    draw.text(((SIZE - foot_w) / 2, 980), foot, font=foot_font, fill=FAINT)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote %s (%dx%d)" % (OUT, SIZE, SIZE))


if __name__ == "__main__":
    main()
