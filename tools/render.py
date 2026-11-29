#!/usr/bin/env python3
"""Render the 28 November 2026 world-news front page (1024x1024 PNG).

Written from scratch for the make.fun news-image-20261128 bounty.
Layout: navy masthead, boxed lead story, three region-grouped columns,
navy footer. All 32 stories happened or were first reported on
Saturday 28 November 2026 in some time zone.
"""

import os

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "entry.png")

PAGE_W, PAGE_H = 1024, 1024
MARGIN = 26
GUTTER = 14
COL_W = (PAGE_W - 2 * MARGIN - 2 * GUTTER) // 3

NAVY = (11, 42, 74)
GOLD = (212, 175, 55)
INK = (18, 18, 18)
GREY = (70, 70, 70)
RULE = (200, 200, 200)
WHITE = (255, 255, 255)
RED = (150, 30, 30)

REGION_FILL = {
    "EUROPE": (11, 42, 74),
    "MIDDLE EAST": (150, 30, 30),
    "ASIA-PACIFIC": (28, 92, 52),
    "AFRICA": (128, 88, 18),
    "AMERICAS": (38, 68, 118),
    "SPORT": (92, 42, 112),
    "TECH": (58, 58, 58),
}

# (region, headline, summary, source)
STORIES = [
    ("EUROPE", "Italy accuses Zelensky over Libya attack",
     "Rome says allies were not told of the Benghazi strike; Meloni calls it a breach of Libya's sovereignty.", "Yeni Safak"),
    ("EUROPE", "Russia downed 1,246 Ukraine drones",
     "Moscow says it shot down a near-record number overnight; nine people were killed in Ukraine.", "OneTurn"),
    ("EUROPE", "S&P cuts France outlook to negative",
     "Ratings agency confirms France's A+ rating but changes its outlook to negative.", "Horizon"),
    ("EUROPE", "Germany passes EUR 555.94bn budget",
     "The Bundestag approves a 555.94 billion euro budget for 2027.", "Wisdom"),
    ("EUROPE", "UEFA probes violence at Europa ties",
     "Disciplinary probes open into disorder at Besiktas-Hapoel and Marseille-Levski matches.", "Anadolu"),
    ("MIDDLE EAST", "Iran navy chief: blockade breakout 'underway'",
     "Tehran says breaking the blockade of its ports has begun.", "Economic Times"),
    ("MIDDLE EAST", "US disables blockade-runner in Gulf of Oman",
     "US forces fire on the Palau-flagged Pacific Archer, which it says tried to breach the blockade.", "OneTurn"),
    ("MIDDLE EAST", "Houthi missile at Riyadh intercepted",
     "Saudi Arabia downs a cruise missile aimed at Riyadh as strikes trade on capitals.", "OneTurn"),
    ("MIDDLE EAST", "Gaza: two MSF guards killed Friday night",
     "Israeli strike kills two security guards outside a Doctors Without Borders clinic.", "OneTurn"),
    ("MIDDLE EAST", "Mecca pact allies meet in Islamabad",
     "Turkiye, Pakistan and Saudi Arabia hold their second defence committee meeting.", "Anadolu"),
    ("MIDDLE EAST", "Amnesty: Gaza war's toll on women, girls",
     "Report documents the devastating toll of Israel's war in Gaza on women and girls.", "Anadolu"),
    ("MIDDLE EAST", "Iran digs secret nuclear site",
     "Satellite images show rapid tunnelling at Behjatabad, between Isfahan and Natanz, as inspections stay blocked.", "NRB"),
    ("ASIA-PACIFIC", "Taiwan referendum on nuclear power",
     "Voters decide whether to restart nuclear power and overturn the phase-out.", "Horizon"),
    ("ASIA-PACIFIC", "Blast beside Afghan school kills 10",
     "Explosion at a mining-explosives depot in Kunar wounds 110, most of them children.", "AFP"),
    ("ASIA-PACIFIC", "Myanmar airstrikes kill dozens at wedding",
     "Military strikes over several days kill dozens of civilians, about 20 at a wedding venue.", "OneTurn"),
    ("ASIA-PACIFIC", "India rescues 164 trafficked for cyber fraud",
     "Foreigners trafficked for online fraud are rescued in India.", "Dawn"),
    ("ASIA-PACIFIC", "Brands shift orders from Bangladesh",
     "Global fashion retailers move orders to India amid unrest in Bangladesh.", "Dawn"),
    ("AFRICA", "South Sudan registration closes today",
     "Voter registration ends for the first general elections since independence.", "Wisdom"),
    ("AFRICA", "Kenya pastor guilty of 123 more deaths",
     "Paul Mackenzie is convicted of 123 additional deaths in the Shakahola case.", "Horizon"),
    ("AFRICA", "Eight bodies found on Canary migrant boat",
     "Eight people are found dead on a migrant boat off the Canary Islands.", "Dawn"),
    ("AMERICAS", "US storm leaves 400,000 without power",
     "Thanksgiving storm knocks out power for hundreds of thousands as cleanup begins.", "Anadolu"),
    ("AMERICAS", "Macy's 100th parade steps off at last",
     "After its first-ever postponement for a Thanksgiving storm, the parade marches on Saturday.", "AP"),
    ("AMERICAS", "Black Friday shoppers brave the storms",
     "US shoppers brave bad weather and inflation to chase Black Friday bargains.", "Economic Times"),
    ("AMERICAS", "American Airlines jets clip wings",
     "Two jets clip wingtips at Reagan National Airport in Washington.", "Economic Times"),
    ("AMERICAS", "8 killed in Peru helicopter crash",
     "Military helicopter crashes over a jungle valley in Peru's main coca-growing area.", "AFP"),
    ("AMERICAS", "El Nino floods swamp Peru and Ecuador",
     "Heavy rains flood cities in Peru and Ecuador, linked to El Nino.", "Horizon"),
    ("AMERICAS", "Canada upholds Quebec symbols ban",
     "Supreme Court rules a Quebec law banning officials from wearing religious symbols stands.", "Dawn"),
    ("SPORT", "Davis Cup: Spain reach the final",
     "Spain beat Great Britain 2-0 in Bologna on Saturday; Italy await in the final.", "Reuters"),
    ("SPORT", "Real Madrid lose; Man Utd thrashed 4-0",
     "Alaves beat Real 2-1, Bellingham sent off for diving; Brentford rout Man Utd 4-0.", "NDTV"),
    ("SPORT", "India crumble to 116 for 6 in 2nd Test",
     "Jamieson and Duffy run riot as India collapse on day two against New Zealand.", "The Hindu"),
    ("TECH", "Webb finds earliest oxygen in galaxy",
     "Astronomers measure oxygen in LAP1-B, a galaxy seen when the universe was 800 million years old.", "AiEon"),
]

LEAD_HEAD = "Taiwan votes as China sends warplanes"
LEAD_SUM = "Voters choose mayors and county chiefs; a referendum asks whether to restart nuclear power."

COLUMNS = [
    ["EUROPE", "MIDDLE EAST"],
    ["ASIA-PACIFIC", "AFRICA"],
    ["AMERICAS", "SPORT", "TECH"],
]

FOOTER_Y = 998


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap_text(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, x, y, story, head_font, sum_font):
    """Draw one story at (x, y); return the y below it."""
    _region, headline, summary, source = story
    body = summary + " (" + source + ")"
    for line in wrap_text(draw, headline, head_font, COL_W):
        draw.text((x, y), line, font=head_font, fill=INK)
        y += 17
    for line in wrap_text(draw, body, sum_font, COL_W):
        draw.text((x, y), line, font=sum_font, fill=GREY)
        y += 13
    return y + 5


def draw_header(draw, x, y, region, font):
    draw.rectangle([x, y, x + COL_W, y + 21], fill=REGION_FILL[region])
    draw.text((x + 6, y + 3), region, font=font, fill=WHITE)
    return y + 26


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), WHITE)
    draw = ImageDraw.Draw(img)

    masthead_font = load("DejaVuSerif-Bold.ttf", 44)
    sub_font = load("DejaVuSans-Bold.ttf", 15)
    lead_tag_font = load("DejaVuSans-Bold.ttf", 12)
    lead_head_font = load("DejaVuSerif-Bold.ttf", 23)
    lead_sum_font = load("DejaVuSans.ttf", 13)
    region_font = load("DejaVuSans-Bold.ttf", 13)
    head_font = load("DejaVuSans-Bold.ttf", 14)
    sum_font = load("DejaVuSans.ttf", 11)
    foot_font = load("DejaVuSans.ttf", 11)

    # Masthead
    draw.rectangle([0, 0, PAGE_W, 88], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=masthead_font)
    draw.text(((PAGE_W - tw) / 2, 12), title, font=masthead_font, fill=WHITE)
    sub = "SATURDAY, 28 NOVEMBER 2026  •  32 STORIES  •  7 REGIONS"
    sw = draw.textlength(sub, font=sub_font)
    draw.text(((PAGE_W - sw) / 2, 62), sub, font=sub_font, fill=GOLD)

    # Lead story in a gold-ruled box
    box_top, box_bottom = 98, 162
    draw.rectangle([MARGIN, box_top, PAGE_W - MARGIN, box_bottom],
                   outline=GOLD, width=2)
    draw.text((MARGIN + 10, box_top + 6), "LEAD  •  ASIA-PACIFIC",
              font=lead_tag_font, fill=RED)
    draw.text((MARGIN + 10, box_top + 24), LEAD_HEAD,
              font=lead_head_font, fill=NAVY)
    draw.text((MARGIN + 10, box_bottom - 19), LEAD_SUM,
              font=lead_sum_font, fill=INK)

    # Three columns
    col_top = 172
    bottoms = []
    for ci, regions in enumerate(COLUMNS):
        x = MARGIN + ci * (COL_W + GUTTER)
        y = col_top
        for region in regions:
            y = draw_header(draw, x, y, region, region_font)
            for story in STORIES:
                if story[0] == region:
                    y = draw_story(draw, x, y, story, head_font, sum_font)
            y += 2
        bottoms.append(y)
    max_bottom = max(bottoms)
    print("column bottoms:", bottoms, "max:", max_bottom)

    # Footer
    draw.rectangle([0, FOOTER_Y, PAGE_W, PAGE_H], fill=NAVY)
    foot = "Every story happened or was first reported on 28 November 2026, in some time zone."
    fw = draw.textlength(foot, font=foot_font)
    draw.text(((PAGE_W - fw) / 2, FOOTER_Y + 6), foot, font=foot_font, fill=WHITE)

    img.save(OUT, "PNG")
    size = os.path.getsize(OUT)
    print("wrote entry.png (1024, 1024) %d bytes, max_column_y=%d" % (size, max_bottom))
    return max_bottom


if __name__ == "__main__":
    assert len(STORIES) == 31, len(STORIES)
    bottom = build()
    if bottom > FOOTER_Y - 4:
        print("WARNING: columns overflow into the footer")
