#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261128.

32 stories, all happened or first reported on Saturday 28 November 2026
in some timezone. Sources are in SOURCES.md next to this file.
Output is a deterministic 1024x1024 PNG, flat colours, no randomness.
Run from the repo root: python3 tools/render.py  -> writes entry.png
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"  # run from the repo root; build copy lives in repo/tools/

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# (region, headline, summary, source)
STORIES = [
    ("ASIA-PACIFIC", "Taiwan votes as China sends warplanes",
     "Voters choose mayors and county chiefs; a referendum asks whether to restart nuclear power.", "The Hindu"),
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

assert len(STORIES) == 32, len(STORIES)

REGION_COLOR = {
    "EUROPE": (11, 42, 74),
    "MIDDLE EAST": (146, 28, 28),
    "ASIA-PACIFIC": (20, 90, 70),
    "AFRICA": (150, 100, 10),
    "AMERICAS": (40, 70, 140),
    "SPORT": (90, 40, 110),
    "TECH": (70, 70, 70),
}

def wrap(draw, text, fnt, width):
    """Wrap text to fit width, using PIL textlength."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    mx = 28
    # Masthead
    d.rectangle([0, 0, W, 100], fill=(11, 42, 74))
    d.text((mx, 12), "THE WORLD IN ONE DAY", font=font(SERIF_B, 42), fill="white")
    d.text((mx, 62), "SATURDAY, 28 NOVEMBER 2026  •  32 STORIES  •  7 REGIONS",
           font=font(SANS_B, 15), fill=(255, 210, 90))
    # Lead story: Spain
    y = 110
    d.rectangle([mx, y, W - mx, y + 70], fill=(255, 248, 220), outline=(180, 140, 40), width=2)
    d.text((mx + 12, y + 6), "LEAD  •  ASIA-PACIFIC", font=font(SANS_B, 11), fill=(146, 28, 28))
    d.text((mx + 12, y + 22), "Taiwan votes as China sends warplanes",
           font=font(SANS_B, 20), fill=(11, 42, 74))
    d.text((mx + 12, y + 48), "Voters choose mayors and county chiefs; a referendum asks whether to restart nuclear power.",
           font=font(SANS, 11), fill=(40, 40, 40))
    y += 82
    # Columns: whole regions per column, balanced by count.
    # Col 1: Europe (rest) + Middle East (11 stories)
    # Col 2: Asia-Pacific + Africa (9 stories)
    # Col 3: Americas + Sport + Tech (11 stories)
    rest = STORIES[1:]
    by_region = {}
    for s in rest:
        by_region.setdefault(s[0], []).append(s)
    cols = [
        by_region["EUROPE"] + by_region["MIDDLE EAST"],
        by_region["ASIA-PACIFIC"] + by_region["AFRICA"],
        by_region["AMERICAS"] + by_region["SPORT"] + by_region["TECH"],
    ]
    col_w = (W - 2 * mx - 2 * 18) // 3
    col_x = [mx, mx + col_w + 18, mx + 2 * (col_w + 18)]
    f_head = font(SANS_B, 14)
    f_sum = font(SANS, 11)
    f_tag = font(SANS_B, 11)
    max_cy = y
    for ci, stories in enumerate(cols):
        x = col_x[ci]
        cy = y
        last_region = None
        for region, headline, summary, source in stories:
            if region != last_region:
                d.rectangle([x, cy, x + col_w, cy + 22], fill=REGION_COLOR[region])
                d.text((x + 6, cy + 5), region, font=f_tag, fill="white")
                cy += 26
                last_region = region
            head_lines = wrap(d, headline, f_head, col_w - 4)[:2]
            for ln in head_lines:
                d.text((x, cy), ln, font=f_head, fill=(20, 20, 20))
                cy += 18
            sum_lines = wrap(d, summary + "  (" + source + ")", f_sum, col_w - 4)[:2]
            for ln in sum_lines:
                d.text((x, cy), ln, font=f_sum, fill=(70, 70, 70))
                cy += 13
            cy += 6
            d.line([x, cy - 4, x + col_w, cy - 4], fill=(220, 220, 220), width=1)
        max_cy = max(max_cy, cy)
        # end column
    # Footer
    fy = H - 26
    d.rectangle([0, fy, W, H], fill=(11, 42, 74))
    d.text((mx, fy + 6), "Every story happened or was first reported on 28 November 2026, in some time zone.",
           font=font(SANS, 11), fill="white")
    if os.path.dirname(OUT):
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size} max_column_y={max_cy}")

if __name__ == "__main__":
    main()
