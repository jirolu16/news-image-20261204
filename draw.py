#!/usr/bin/env python3
"""Front page of Friday 4 December 2026 as one PNG.

Renders entry.png (1024x1024) next to this script: a broadsheet-style
summary of the day's world news, 13 numbered story panels, a world map
with the story pins, 27 short briefs and a date-check footer. Pure
Pillow, no network, no clock, no randomness: the same bytes every run.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
REG = "DejaVuSans.ttf"
BOLD = "DejaVuSans-Bold.ttf"
SERIF = "DejaVuSerif-Bold.ttf"

W = H = 1024
M = 12                      # outer margin
CW = W - 2 * M              # content width: 1000

PAPER = (251, 247, 238)
CARD = (255, 253, 248)
INK = (26, 26, 26)
NAVY = (16, 30, 62)
RED = (176, 32, 32)
DARKRED = (148, 20, 20)
GOLD = (238, 198, 78)
GREY = (112, 107, 97)
WHITE = (255, 255, 255)
SKY = (231, 238, 246)

CERT_COLOUR = {
    "OFFICIAL": (30, 76, 154),
    "CONFIRMED": (44, 122, 48),
    "REPORTED": (172, 120, 0),
    "CLAIM": (172, 46, 46),
}

REGION_COLOUR = {
    "West Europe": (28, 98, 172),
    "East Europe": (122, 58, 148),
    "Middle East": (188, 30, 30),
    "South Asia": (212, 100, 0),
    "East Asia": (44, 122, 48),
    "Southeast Asia": (126, 126, 16),
    "Africa": (168, 58, 120),
    "North America": (46, 60, 156),
    "South America": (82, 104, 44),
    "Global": (68, 68, 68),
}
REGION_COUNT = [
    ("West Europe", 6), ("East Europe", 3), ("Middle East", 5),
    ("South Asia", 3), ("East Asia", 4), ("Southeast Asia", 1),
    ("Africa", 5), ("North America", 9), ("South America", 2),
    ("Global", 2),
]

DAY_NUMBERS = [
    ("62", "killed in Papua riots"),
    ("3", "tankers hit mines in Hormuz"),
    ("6,000", "US jobs lost in November"),
    ("$4bn", "crypto losses realised in a day"),
    ("5", "killed at Sarov nuclear centre"),
    ("15,754", "migrants reached the Canaries in November, a record"),
]

DAY_TIMELINE = [
    ("05:01", "Houthi missile intercepted over Riyadh"),
    ("13:30", "US jobs report: -6,000"),
    ("14:47", 'Trump defends Huang: "nothing criminal"'),
]

# n, place, region, field, certainty, stat, ribbon, headline, summary,
# why-it-matters (leads only), sources, lon, lat, scene key
PANELS = [
    (1, "Strait of Hormuz", "Middle East", "Conflict", "REPORTED",
     "3 MORE TANKERS HIT MINES", "BLOCKADE HOLDS",
     "Iran says three more tankers hit mines in Hormuz",
     "Guards say three tankers hit mines overnight and caught fire; "
     "two more turned back.",
     "A fifth of the world's oil passes the strait; each claim lifts "
     "shipping risk.",
     "OilPrice · Reuters via gCaptain · Xinhua", 56.3, 26.5, "hormuz"),
    (2, "Washington, DC", "North America", "Tech", "CONFIRMED",
     "NVDA -8% · S&P 500 -1%", "CHIP SMUGGLING HEARING",
     "Nvidia slides after Huang grilling; Trump defends him",
     "Nvidia fell about 8% Friday after the Senate grilling; Trump "
     "saw 'nothing criminal'.",
     "The hearing could tighten US export controls on advanced AI "
     "chips.",
     "BBC News · CNBC · The Guardian", -77.0, 38.9, "nvidia"),
    (3, "Jayapura, Papua", "Southeast Asia", "Conflict", "CONFIRMED",
     "AT LEAST 62 KILLED · 11,000 FLED", "DEADLIEST UNREST IN YEARS",
     "Papua riots kill at least 62, thousands displaced",
     "Police said Friday at least 62 died, 54 of them civilians; "
     "over 11,000 fled.",
     "The deadliest unrest in the territory in years, after a "
     "dormitory attack in Kendari.",
     "BBC News · The Guardian · AP", 140.7, -2.5, "papua"),
    (4, "Kyiv", "East Europe", "Conflict", "CONFIRMED",
     "13 KILLED IN TWO DAYS", "MALL HIT THURSDAY",
     "Kyiv mourns after mall strike kills four",
     "Kyiv mourned for 13 killed in two days; Thursday's mall strike "
     "killed four.",
     None, "BBC News · Euronews · CBS News", 30.5, 50.45, "kyiv"),
    (5, "Moscow", "East Europe", "Politics", "CONFIRMED",
     "LONDON AND PARIS CALL IT FAKE", "DISINFORMATION ROW",
     "Russia summons UK, French envoys over 'fake' transcript",
     "Russia summoned the UK and French envoys Friday; both capitals "
     "call it fake.",
     None, "France 24 · Reuters · ANSA", 37.6, 55.75, "transcript"),
    (6, "Jerusalem", "Middle East", "Politics", "REPORTED",
     "NETANYAHU OUT?", "COALITION DEADLINE 6 DEC",
     "Eisenkot: new government next week, no Netanyahu",
     "Eisenkot will unveil a new government next week, no "
     "Netanyahu.",
     None, "Euronews · Al Jazeera · The Guardian", 35.2, 31.8,
     "eisenkot"),
    (7, "Washington", "North America", "Economy", "CONFIRMED",
     "-6,000 JOBS · FORECAST +90,000", "FED DECISION LOOMS",
     "US economy lost 6,000 jobs in November",
     "US lost 6,000 jobs in November vs +90,000 forecast; "
     "unemployment 4.0%.",
     None, "BBC News · Al Jazeera · UPI", -77.0, 38.9, "jobs"),
    (8, "Gaza City", "Middle East", "Disaster", "CONFIRMED",
     "2,800 SHELTERS DAMAGED", "WINTER CLOSES IN",
     "Floods hit Gaza tents; 2,800 shelters damaged",
     "Rain flooded tent camps; 2,800 shelters damaged, meningitis "
     "up.",
     None, "Euronews · Fox News · UN News", 34.45, 31.5, "gaza"),
    (9, "Geneva", "Global", "Climate", "OFFICIAL",
     "STRONGEST SINCE 1950", "PEAK DUE DEC-JAN",
     "UN: El Nino strongest ever; worst may be yet to come",
     "WMO: strongest El Nino since 1950; peak due December or "
     "January.",
     None, "Euronews · UN News · Phys.org", 6.14, 46.2, "elnino"),
    (10, "Sarov", "East Europe", "Disaster", "CONFIRMED",
     "5 KILLED · RADIATION NORMAL", "CLOSED CITY",
     "Five killed in fire at Russia's Sarov nuclear arms centre",
     "Five died in a fire at Sarov, officials said Friday; "
     "radiation is normal.",
     None, "BBC News · The Guardian · CBS News", 43.3, 54.9, "sarov"),
    (11, "Caracas", "South America", "Politics", "CONFIRMED",
     "27 MONTHS IN EXILE END", "'ELECTIONS NOW'",
     "Edmundo Gonzalez returns to Venezuela after exile",
     "Gonzalez landed Thursday after 27 months in exile; Machado "
     "greeted him.",
     None, "BBC News · NPR · MercoPress", -66.9, 10.5, "gonzalez"),
    (12, "New York", "North America", "Economy", "CONFIRMED",
     "$4BN LOSSES IN A DAY", "TWO-YEAR LOW",
     "Bitcoin slides toward $50,000 after record losses",
     "Bitcoin fell near $50,000 Friday after record $4bn losses on "
     "Thursday.",
     None, "CNBC · BBC Business · Al Jazeera", -74.0, 40.7, "bitcoin"),
    (13, "Riyadh", "Middle East", "Conflict", "REPORTED",
     "SYRIAN NAVAL CHIEF KILLED", "WAR WIDENS",
     "Houthi strikes hit Riyadh; Syrian naval chief killed",
     "Houthi missile downed over Riyadh; Syria's naval chief killed "
     "in a strike.",
     None, "BBC News · Asharq Al-Awsat · PBS NewsHour", 46.7, 24.7,
     "riyadh"),
]

# number, text, source
BRIEFS = [
    (14, "Pakistan invites US and Iran to talks in Islamabad",
     "Yonhap · BBC Urdu · BBC Persian"),
    (15, "Paris conference targets Russia's shadow fleet; first EU "
         "boarding in Arabian Sea", "Tagesschau · OilPrice · RFI"),
    (16, "Trial Ebola vaccine offers new hope in DR Congo", "DW"),
    (17, "India's central bank raises rates 0.5 points; inflation "
         "6.09%", "CNBC"),
    (18, "Tesla and SpaceX in merger talks, deal aimed by Christmas",
     "CNBC"),
    (19, "Mercosur summit opens with Brazil-Argentina tension",
     "MercoPress · Buenos Aires Times"),
    (20, "Fighting persists in DR Congo a year after peace deal",
     "Africanews · AllAfrica"),
    (21, "Sudan accuses Ethiopia of backing rebels in Blue Nile",
     "Le Figaro · UN News"),
    (22, "Senegal boat tragedy kills over 100 migrants; record "
         "15,754 reached Canaries in Nov", "BBC · Africanews"),
    (23, "Carney drops Canada's 2030 emissions target",
     "BBC · Guardian"),
    (24, "Europe drains gas reserves fastest in a decade", "OilPrice"),
    (25, "India passes bills expanding parliament 550 to 850 seats",
     "NPR · AP"),
    (26, "Ethiopia approves shift to presidential system; Abiy to "
         "become president Apr 2027", "Reuters"),
    (27, "Salvadoran and Haitian forces retake gang sites in Haiti",
     "La Nacion · Folha de S.Paulo"),
    (28, "France returns remains of six people held in 'human zoo'",
     "Guardian · France 24 · Al Jazeera"),
    (29, "Yoon's sentence cut to 23 years in drone case; Kim Keon "
         "Hee 5-year term upheld", "Al Jazeera · Yonhap · AP"),
    (30, "Democrats reach 260 House seats, most since 1990",
     "Guardian · Yonhap"),
    (31, "Nepal declares 3,915 flood-missing people dead; toll tops "
         "5,000", "CBC · Guardian · BBC"),
    (32, "Chiefs beat Rams 17-10; Justin Tucker makes debut",
     "BBC Sport · Japan Times"),
    (33, "Denmark joins French nuclear deterrence", "Reuters"),
    (34, "Ex-Assad adviser held in France over 2013 chemical attacks",
     "France 24 · Le Monde"),
    (35, "DeepSeek may close models; MiniMax shares jump up to 42%",
     "SCMP · Yonhap"),
    (36, "Kim Jong Un ends China state visit; Xi and Kim deepen "
         "cooperation", "Euronews · PBS · Yonhap"),
    (37, "Gaia telescope delivers the most detailed Milky Way map",
     "Al Jazeera"),
    (38, "Yen passes 160 per dollar; US-Japan finance chiefs talk",
     "Japan Times"),
    (39, "Billionaire wealth hits record near $20 trillion; 3,000+ "
         "billionaires", "BBC · Sky · PBS"),
    (40, "Iguana protein may help fight dengue and Zika", "Phys.org"),
]

DATE_CHECK = (
    "Counted only events that happened or were first reported on "
    "Fri 4 Dec 2026, in any time zone. Anchoring: the Kyiv mall strike "
    "was Thu 3 Dec; counted is Fri 4 Dec's day of mourning. The WMO "
    "El Nino update was issued Thu 3 Dec; counted is Fri 4 Dec's "
    "reporting and warning. The Sarov fire broke out Thu 3 Dec "
    "evening; counted is Fri 4 Dec's announcement of five deaths. "
    "Gonzalez landed Thu 3 Dec in Caracas; counted is Fri 4 Dec's "
    "reporting. Bitcoin's $4bn losses were Thu 3 Dec; counted is Fri "
    "4 Dec's slide to $50,001. The Syrian officers died Thu 3 Dec; "
    "counted is Fri 4 Dec's announcement."
)
LEFT_OUT = (
    "Left out: Gambia votes Sat 5 Dec; Fort Hood execution Sat; "
    "Duterte trial opens Mon 7 Dec. Huang's hearing was Thu 3 Dec; "
    "P2 counts Fri 4 Dec's fallout. Nepal's flood is from August; "
    "the declaration was reported 4 Dec."
)
LEGEND = ("CONFIRMED = 2+ outlets · OFFICIAL = on the record · "
          "REPORTED = wires · CLAIM = one side's account.")


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def text_w(d, s, f):
    box = d.textbbox((0, 0), s, font=f)
    return box[2] - box[0]


def shrink(d, s, name, size, maxw, floor=6):
    """Font shrunk from size until s fits maxw."""
    while size > floor and text_w(d, s, font(name, size)) > maxw:
        size -= 1
    return font(name, size)


def centred(d, cx, y, s, f, fill):
    d.text((cx - text_w(d, s, f) / 2, y), s, font=f, fill=fill)


def wrap_text(d, text, f, maxw, limit=None):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(d, trial, f) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if limit and len(lines) > limit:
        lines = lines[:limit]
        tail = lines[-1]
        while tail and text_w(d, tail + "…", f) > maxw:
            tail = tail[:-1].rstrip()
        lines[-1] = tail + "…"
    return lines


def wrap_rich(d, segs, maxw, limit):
    """Wrap styled segments [(text, font, fill), ...] into lines of
    (word, font, fill) tokens, at most limit lines."""
    toks = []
    for text, f, fill in segs:
        for word in text.split():
            toks.append((word, f, fill))
    gap = text_w(d, " ", segs[0][1])
    lines, cur, curw = [], [], 0
    for word, f, fill in toks:
        ww = text_w(d, word, f)
        add = ww if not cur else ww + gap
        if curw + add <= maxw or not cur:
            cur.append((word, f, fill))
            curw += add
        else:
            lines.append(cur)
            cur = [(word, f, fill)]
            curw = ww
    if cur:
        lines.append(cur)
    if len(lines) > limit:
        lines = lines[:limit]
        lines[-1] = lines[-1] + [("…", segs[0][1], segs[0][2])]
    return lines


def paint_rich(d, x, y, lines, step):
    widths = {}
    for i, line in enumerate(lines):
        cx = x
        for word, f, fill in line:
            d.text((cx, y + i * step), word, font=f, fill=fill)
            key = id(f)
            if key not in widths:
                widths[key] = text_w(d, " ", f)
            cx += text_w(d, word, f) + widths[key]


# ---------------------------------------------------------------- scenes
# Each scene draws inside (x, y, w, h); the caller fills the backdrop.

def scene_hormuz(d, x, y, w, h):
    # tanker side-on with smoke, mines bobbing, cliffs at the edges
    d.polygon([(x, y), (x + 20, y), (x + 12, y + h), (x, y + h)],
              fill=(178, 150, 104))
    d.polygon([(x + w, y), (x + w - 20, y), (x + w - 12, y + h),
               (x + w, y + h)], fill=(178, 150, 104))
    wy = y + h - 12
    d.rectangle([x, wy, x + w, y + h], fill=(66, 124, 184))
    hx = x + w // 2 - 30
    d.rectangle([hx, wy - 8, hx + 60, wy + 2], fill=(52, 52, 58))
    d.rectangle([hx + 8, wy - 15, hx + 38, wy - 8], fill=(146, 58, 48))
    d.rectangle([hx + 44, wy - 19, hx + 52, wy - 8], fill=(226, 224, 216))
    for i in range(3):
        r = 2 + i * 2
        d.ellipse([hx + 52 - r, wy - 6 - i * 4 - r, hx + 52 + r,
                   wy - 6 - i * 4 + r], fill=(150, 150, 154))
    for mx in (x + w // 2 - 40, x + w // 2 + 42):
        d.ellipse([mx - 4, wy + 2, mx + 4, wy + 10], fill=(28, 28, 32))
        d.line([(mx - 7, wy + 6), (mx + 7, wy + 6)], fill=(28, 28, 32),
               width=1)
        d.line([(mx, wy + 1), (mx, wy - 3)], fill=(28, 28, 32), width=1)


def scene_nvidia(d, x, y, w, h):
    # chip in the middle, red arrow falling across it
    cx, cy = x + w // 2 - 12, y + h // 2
    d.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], fill=(24, 60, 40),
                outline=GOLD, width=2)
    d.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=GOLD)
    for px in (cx - 13, cx, cx + 13):
        d.line([(px, cy - 15), (px, cy - 13)], fill=GOLD, width=2)
        d.line([(px, cy + 13), (px, cy + 15)], fill=GOLD, width=2)
    for py in (cy - 13, cy, cy + 13):
        d.line([(cx - 18, py), (cx - 13, py)], fill=GOLD, width=2)
        d.line([(cx + 13, py), (cx + 18, py)], fill=GOLD, width=2)
    d.line([(x + w - 8, y + 4), (x + w - 30, y + 12),
            (x + w - 44, y + 8), (x + w - 62, y + h - 8)],
           fill=RED, width=3)
    d.polygon([(x + w - 62, y + h - 8), (x + w - 56, y + h - 14),
               (x + w - 52, y + h - 4)], fill=RED)


def scene_papua(d, x, y, w, h):
    # hills, houses, smoke columns rising
    d.polygon([(x, y + h), (x, y + h - 14), (x + w * 0.35, y + h - 24),
               (x + w * 0.65, y + h - 16), (x + w, y + h - 22),
               (x + w, y + h)], fill=(92, 136, 70))
    for hx, hs in ((x + 14, 22), (x + w - 40, 26)):
        hy = y + h - 12 - hs + 8
        d.rectangle([hx, hy, hx + hs, y + h - 12], fill=(238, 232, 212))
        d.polygon([(hx - 3, hy), (hx + hs // 2, hy - 9),
                   (hx + hs + 3, hy)], fill=(150, 60, 40))
    for sx in (x + w * 0.3, x + w * 0.55, x + w * 0.8):
        for i in range(3):
            r = 3 + i * 2
            cy = y + 18 - i * 5
            d.ellipse([sx - r, cy - r, sx + r, cy + r],
                      fill=(120, 120, 124))
    d.polygon([(x + w * 0.42, y + h - 12), (x + w * 0.48, y + h - 26),
               (x + w * 0.54, y + h - 12)], fill=(220, 90, 30))


def scene_kyiv(d, x, y, w, h):
    # mall facade with broken windows, smoke, a candle of mourning
    bx, by = x + 10, y + 10
    d.rectangle([bx, by, bx + w - 46, y + h - 4], fill=(116, 120, 134))
    for r in range(2):
        for c in range(4):
            wx = bx + 6 + c * 16
            wy = by + 5 + r * 12
            d.rectangle([wx, wy, wx + 11, wy + 8], fill=GOLD)
    d.line([(bx + 22, by + 2), (bx + 40, by + 16)], fill=INK, width=2)
    d.line([(bx + 40, by + 2), (bx + 22, by + 16)], fill=INK, width=2)
    for i in range(3):
        r = 3 + i * 2
        d.ellipse([bx + w - 58 - r, y + 16 - i * 4 - r,
                   bx + w - 58 + r, y + 16 - i * 4 + r],
                  fill=(120, 120, 124))
    cx = x + w - 16
    d.rectangle([cx - 2, y + h - 14, cx + 2, y + h - 2], fill=WHITE,
                outline=INK)
    d.ellipse([cx - 2, y + h - 19, cx + 2, y + h - 15], fill=GOLD)


def scene_transcript(d, x, y, w, h):
    # a document stamped with a big X, two small flags behind it
    d.rectangle([x + 8, y + 3, x + 30, y + 12], fill=(200, 40, 40))
    d.rectangle([x + 8, y + 12, x + 30, y + 21], fill=WHITE)
    d.rectangle([x + 8, y + 21, x + 30, y + 30], fill=(200, 40, 40))
    d.polygon([(x + w - 30, y + 4), (x + w - 8, y + 4),
               (x + w - 8, y + 30), (x + w - 30, y + 30)],
              fill=(30, 60, 140))
    d.line([(x + w - 30, y + 17), (x + w - 8, y + 17)], fill=WHITE,
           width=2)
    d.line([(x + w - 19, y + 4), (x + w - 19, y + 30)], fill=WHITE,
           width=2)
    dx, dy = x + w // 2 - 2, y + h // 2 + 2
    d.rectangle([dx - 24, dy - 14, dx + 24, dy + 14], fill=WHITE,
                outline=INK)
    for ly in (dy - 8, dy - 2, dy + 4):
        d.line([(dx - 18, ly), (dx + 18, ly)], fill=GREY, width=1)
    d.line([(dx - 22, dy - 16), (dx + 22, dy + 16)], fill=RED, width=4)
    d.line([(dx + 22, dy - 16), (dx - 22, dy + 16)], fill=RED, width=4)


def scene_eisenkot(d, x, y, w, h):
    # ballot box and a blue-white flag, a new government forming
    d.rectangle([x + w - 58, y + h - 22, x + w - 12, y + h - 3],
                fill=(66, 70, 80))
    d.rectangle([x + w - 50, y + h - 18, x + w - 20, y + h - 15],
                fill=INK)
    d.polygon([(x + w - 42, y + h - 30), (x + w - 28, y + h - 30),
               (x + w - 31, y + h - 19), (x + w - 39, y + h - 19)],
              fill=WHITE, outline=INK)
    d.line([(x + 12, y + 4), (x + 12, y + h - 4)], fill=INK, width=2)
    fx = x + 14
    d.rectangle([fx, y + 5, fx + 34, y + 11], fill=WHITE, outline=INK)
    d.rectangle([fx, y + 11, fx + 34, y + 17], fill=(30, 80, 180))
    d.rectangle([fx, y + 17, fx + 34, y + 23], fill=WHITE, outline=INK)
    cx, cy = x + w // 2, y + h // 2 - 2
    d.line([(cx - 12, cy + 2), (cx - 4, cy + 10), (cx + 14, cy - 8)],
           fill=(44, 122, 48), width=4)


def scene_jobs(d, x, y, w, h):
    # bar chart sliding down, a red arrow over it
    base = y + h - 6
    heights = (22, 19, 15, 11, 7)
    bx = x + 12
    for bh in heights:
        d.rectangle([bx, base - bh, bx + 12, base], fill=(46, 60, 156))
        bx += 17
    d.line([(x + 8, y + 6), (x + 34, y + 12), (x + 58, y + 10),
            (x + 84, y + 20), (x + w - 8, y + h - 10)], fill=RED, width=3)
    d.polygon([(x + w - 8, y + h - 10), (x + w - 16, y + h - 14),
               (x + w - 14, y + h - 4)], fill=RED)


def scene_gaza(d, x, y, w, h):
    # rain over tents standing in flood water
    for rx in range(int(x + 10), int(x + w - 6), 16):
        d.line([(rx, y + 4), (rx - 4, y + 12)], fill=(66, 120, 190),
               width=2)
    wy = y + h - 12
    for hx, hs in ((x + 14, 24), (x + w - 46, 28)):
        d.rectangle([hx, wy - 12, hx + hs, wy + 4], fill=(238, 232, 212))
        d.polygon([(hx - 3, wy - 12), (hx + hs // 2, wy - 20),
                   (hx + hs + 3, wy - 12)], fill=(150, 60, 40))
    d.rectangle([x, wy, x + w, y + h], fill=(66, 124, 184))
    for wx in range(int(x + 4), int(x + w - 12), 24):
        d.arc([wx, wy - 2, wx + 14, wy + 4], 180, 360, fill=WHITE, width=1)


def scene_elnino(d, x, y, w, h):
    # hot sun over warming ocean waves, a rising thermometer
    cx, cy = x + 26, y + 16
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(240, 160, 40))
    for a in range(0, 360, 45):
        import math
        x1 = cx + 12 * math.cos(math.radians(a))
        y1 = cy + 12 * math.sin(math.radians(a))
        x2 = cx + 14 * math.cos(math.radians(a))
        y2 = cy + 14 * math.sin(math.radians(a))
        d.line([(x1, y1), (x2, y2)], fill=(240, 160, 40), width=2)
    wy = y + h - 14
    d.rectangle([x, wy, x + w, y + h], fill=(66, 124, 184))
    for wx in range(int(x + 4), int(x + w - 12), 22):
        d.arc([wx, wy - 3, wx + 14, wy + 3], 180, 360, fill=WHITE, width=1)
    tx = x + w - 18
    d.rectangle([tx - 3, y + 6, tx + 3, y + h - 8], fill=WHITE, outline=INK)
    d.ellipse([tx - 5, y + h - 12, tx + 5, y + h - 2], fill=RED,
              outline=INK)
    d.rectangle([tx - 1, y + 12, tx + 1, y + h - 8], fill=RED)


def scene_sarov(d, x, y, w, h):
    # factory with a flame, a green check for "radiation normal"
    bx, by = x + 10, y + 12
    d.rectangle([bx, by, bx + 56, y + h - 4], fill=(110, 114, 126))
    d.rectangle([bx + 60, by + 8, bx + 74, y + h - 4], fill=(90, 94, 106))
    for wyy in range(int(by + 4), int(y + h - 6), 8):
        d.rectangle([bx + 5, wyy, bx + 11, wyy + 4], fill=GOLD)
        d.rectangle([bx + 20, wyy, bx + 26, wyy + 4], fill=GOLD)
    d.polygon([(bx + 78, by + 2), (bx + 84, by - 8), (bx + 90, by + 2)],
              fill=(220, 90, 30))
    d.ellipse([bx + 80, by - 12, bx + 88, by - 4], fill=(240, 160, 40))
    cx, cy = x + w - 20, y + 12
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(44, 122, 48))
    d.line([(cx - 5, cy), (cx - 1, cy + 4), (cx + 6, cy - 4)],
           fill=WHITE, width=2)


def scene_gonzalez(d, x, y, w, h):
    # plane coming in to land over a tricolour flag
    d.rectangle([x + 8, y + h - 12, x + w - 8, y + h - 8],
                fill=(240, 200, 60))
    d.rectangle([x + 8, y + h - 8, x + w - 8, y + h - 4],
                fill=(30, 80, 180))
    d.rectangle([x + 8, y + h - 4, x + w - 8, y + h],
                fill=(200, 40, 40))
    px, py = x + w // 2, y + 10
    d.ellipse([px - 26, py - 3, px + 26, py + 3], fill=WHITE, outline=INK)
    d.polygon([(px + 22, py - 2), (px + 36, py - 8), (px + 36, py + 2)],
              fill=WHITE, outline=INK)
    d.polygon([(px - 6, py + 2), (px + 2, py + 12), (px + 8, py + 2)],
              fill=WHITE, outline=INK)
    d.line([(px - 30, py), (px - 38, py - 4)], fill=INK, width=2)
    d.line([(px - 10, py + 3), (px - 10, py + 8)], fill=INK, width=1)
    d.line([(px + 8, py + 3), (px + 8, py + 8)], fill=INK, width=1)


def scene_bitcoin(d, x, y, w, h):
    # big coin with a B, red arrow falling beside it
    cx, cy = x + w // 2 - 14, y + h // 2
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(240, 160, 40),
              outline=(170, 100, 20), width=2)
    d.text((cx - 6, cy - 10), "B", font=font(BOLD, 20), fill=WHITE)
    d.line([(x + w - 10, y + 4), (x + w - 26, y + 12),
            (x + w - 38, y + 8), (x + w - 52, y + h - 8)],
           fill=RED, width=3)
    d.polygon([(x + w - 52, y + h - 8), (x + w - 46, y + h - 14),
               (x + w - 42, y + h - 4)], fill=RED)


def scene_riyadh(d, x, y, w, h):
    # skyline towers, a missile burst intercepted above them
    base = y + h - 4
    for bx, bh, bw in ((x + 8, 18, 20), (x + 34, 26, 16),
                       (x + 56, 14, 22), (x + w - 34, 22, 20)):
        d.rectangle([bx, base - bh, bx + bw, base], fill=(70, 74, 88))
        for wyy in range(int(base - bh + 3), int(base - 3), 6):
            d.rectangle([bx + 4, wyy, bx + 7, wyy + 3], fill=GOLD)
    cx, cy = x + w // 2 + 8, y + 12
    for a in range(0, 360, 30):
        import math
        x1 = cx + 5 * math.cos(math.radians(a))
        y1 = cy + 5 * math.sin(math.radians(a))
        x2 = cx + 9 * math.cos(math.radians(a))
        y2 = cy + 9 * math.sin(math.radians(a))
        d.line([(x1, y1), (x2, y2)], fill=(240, 160, 40), width=2)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(220, 90, 30))


SCENES = {
    "hormuz": scene_hormuz, "nvidia": scene_nvidia,
    "papua": scene_papua, "kyiv": scene_kyiv,
    "transcript": scene_transcript, "eisenkot": scene_eisenkot,
    "jobs": scene_jobs, "gaza": scene_gaza, "elnino": scene_elnino,
    "sarov": scene_sarov, "gonzalez": scene_gonzalez,
    "bitcoin": scene_bitcoin, "riyadh": scene_riyadh,
}


# ---------------------------------------------------------------- header

def draw_header(d):
    # navy strip with the counts
    d.rectangle([M, 10, M + CW, 34], fill=NAVY)
    centred(d, W // 2, 16,
            "40 DATED STORIES · 11 REGIONS · 14 FIELDS · "
            "ALL FROM FRI 4 DEC 2026", font(BOLD, 14), WHITE)
    # masthead
    centred(d, W // 2, 38, "Friday 4 December 2026", font(SERIF, 55), NAVY)
    # red sub-headline
    sub = ("Papua toll hits 62 · Three more tankers hit mines · "
           "Nvidia slides 8% · US jobs fall · Bitcoin nears $50,000")
    centred(d, W // 2, 104, sub, shrink(d, sub, BOLD, 16, CW), RED)
    # region tally bar
    ty, th = 122, 26
    seg = CW / len(REGION_COUNT)
    for i, (name, count) in enumerate(REGION_COUNT):
        sx = M + i * seg
        col = REGION_COLOUR[name]
        d.rectangle([sx, ty, sx + seg - 1, ty + th], fill=col)
        f1 = shrink(d, name.upper(), BOLD, 9, seg - 4, floor=6)
        centred(d, sx + seg / 2, ty + 2, name.upper(), f1, WHITE)
        centred(d, sx + seg / 2, ty + 13, str(count), font(BOLD, 11),
                WHITE)
    # UTC timeline strip
    ly = 152
    d.rectangle([M, ly, M + CW, ly + 15], fill=INK)
    d.rectangle([M, ly, M + 62, ly + 15], fill=RED)
    centred(d, M + 31, ly + 2, "FRI UTC", font(BOLD, 10), WHITE)
    size = 11
    while size > 8:
        fb = font(BOLD, size)
        total = 0
        for tme, lab in DAY_TIMELINE:
            total += text_w(d, tme + " ", fb) + text_w(d, lab, fb)
        total += text_w(d, "  ·  ", fb) * (len(DAY_TIMELINE) - 1)
        if total <= CW - 74:
            break
        size -= 1
    fb = font(BOLD, size)
    tx = M + 70
    for i, (tme, lab) in enumerate(DAY_TIMELINE):
        if i:
            d.text((tx, ly + 2), "·", font=fb, fill=GOLD)
            tx += text_w(d, "· ", fb) + 2
        d.text((tx, ly + 2), tme, font=fb, fill=GOLD)
        tx += text_w(d, tme + " ", fb)
        d.text((tx, ly + 2), lab, font=fb, fill=WHITE)
        tx += text_w(d, lab, fb) + 4


# ---------------------------------------------------------------- panels

def draw_panel(d, px, py, pw, ph, p, lead=False):
    (n, place, region, field, cert, stat, ribbon, headline, summary,
     why, sources, lon, lat, scene) = p
    accent = REGION_COLOUR[region]
    d.rectangle([px, py, px + pw, py + ph], fill=CARD, outline=accent,
                width=2)
    d.rectangle([px, py, px + pw, py + 3], fill=accent)
    # number badge
    bcx, bcy = px + 13, py + 14
    d.ellipse([bcx - 9, bcy - 9, bcx + 9, bcy + 9], fill=accent)
    centred(d, bcx, bcy - 6, str(n), font(BOLD, 11), WHITE)
    # certainty badge at the right of the header row
    cf = font(BOLD, 8)
    cbw = text_w(d, cert, cf) + 10
    d.rounded_rectangle([px + pw - cbw - 5, py + 7, px + pw - 5, py + 20],
                        3, fill=CERT_COLOUR[cert])
    centred(d, px + pw - 5 - cbw / 2, py + 9, cert, cf, WHITE)
    # tag line (shrink, then truncate with an ellipsis if still wide)
    tag = (place + " · " + field).upper()
    avail = pw - 32 - cbw - 4
    tf = shrink(d, tag, BOLD, 10, avail, floor=6)
    if text_w(d, tag, tf) > avail:
        while tag and text_w(d, tag + "…", tf) > avail:
            tag = tag[:-1].rstrip()
        tag += "…"
    d.text((px + 26, py + 8), tag, font=tf, fill=accent)
    # scene
    sx, sy, sw = px + 6, py + 24, pw - 12
    sh = 34
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=SKY)
    SCENES[scene](d, sx, sy, sw, sh)
    if ribbon:
        rf = font(BOLD, 8)
        rw = text_w(d, ribbon, rf) + 8
        d.rectangle([sx + sw - rw, sy, sx + sw, sy + 12], fill=DARKRED)
        d.text((sx + sw - rw + 4, sy + 2), ribbon, font=rf, fill=WHITE)
    # stat strip
    sty = sy + sh + 2
    d.rectangle([px + 6, sty, px + pw - 6, sty + 14], fill=INK)
    centred(d, px + pw / 2, sty + 2, stat,
            shrink(d, stat, BOLD, 11, pw - 18, floor=7), WHITE)
    # headline
    hy = sty + 18
    hf = font(BOLD, 12 if lead else 10)
    for ln in wrap_text(d, headline, hf, pw - 12, 2):
        d.text((px + 6, hy), ln, font=hf, fill=INK)
        hy += 13
    # summary
    sf = font(REG, 9)
    for ln in wrap_text(d, summary, sf, pw - 12, 2):
        d.text((px + 6, hy + 1), ln, font=sf, fill=INK)
        hy += 11
    # why-it-matters on leads
    if why:
        wf = font(REG, 8)
        segs = [("WHY IT MATTERS ", font(BOLD, 8), RED), (why, wf, INK)]
        lines = wrap_rich(d, segs, pw - 12, 2)
        paint_rich(d, px + 6, hy + 2, lines, 10)
    # source credit
    srcf = shrink(d, sources, REG, 8, pw - 12, floor=6)
    d.text((px + 6, py + ph - 11), sources, font=srcf, fill=GREY)


def draw_numbers_rail(d, rx, ry, rw, rh):
    d.rectangle([rx, ry, rx + rw, ry + rh], fill=NAVY)
    centred(d, rx + rw / 2, ry + 7, "THE DAY IN NUMBERS", font(BOLD, 14),
            GOLD)
    y = ry + 32
    for fig, cap in DAY_NUMBERS:
        ff = shrink(d, fig, BOLD, 21, 74, floor=12)
        d.text((rx + 12, y), fig, font=ff, fill=WHITE)
        cf = font(REG, 9)
        lines = wrap_text(d, cap, cf, rw - 100, 2)
        for i, ln in enumerate(lines):
            d.text((rx + 92, y + 1 + i * 11), ln, font=cf,
                   fill=(198, 206, 224))
        y += 21


# ---------------------------------------------------------------- bottom

# Rough continent outlines, hand-drawn for this front page.
CONTINENTS = [
    # North America
    [(-166, 66), (-140, 70), (-124, 71), (-108, 72), (-94, 78),
     (-84, 70), (-78, 71), (-72, 62), (-64, 60), (-56, 52), (-64, 45),
     (-70, 41), (-74, 38), (-76, 34), (-80, 31), (-81, 26), (-84, 30),
     (-90, 21), (-96, 16), (-104, 20), (-110, 23), (-114, 29),
     (-120, 34), (-124, 41), (-126, 48), (-132, 56), (-152, 60),
     (-164, 60)],
    # Greenland
    [(-44, 60), (-30, 68), (-22, 70), (-20, 76), (-32, 82), (-56, 76),
     (-58, 68)],
    # South America
    [(-79, 9), (-71, 12), (-61, 10), (-52, 5), (-50, 0), (-43, -3),
     (-35, -8), (-39, -14), (-41, -21), (-48, -26), (-52, -33),
     (-58, -39), (-62, -41), (-66, -46), (-68, -50), (-69, -54),
     (-72, -54), (-73, -45), (-73, -36), (-71, -29), (-70, -19),
     (-76, -15), (-79, -8), (-81, -4), (-80, 1)],
    # Africa
    [(-17, 15), (-10, 29), (-6, 35), (3, 37), (10, 37), (11, 34),
     (20, 32), (30, 31), (35, 28), (38, 22), (43, 12), (48, 11),
     (51, 12), (46, 5), (41, -2), (40, -10), (37, -18), (35, -24),
     (32, -29), (26, -34), (19, -35), (17, -32), (14, -22), (12, -15),
     (13, -5), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 52), (5, 53),
     (8, 55), (8, 57), (18, 56), (21, 60), (18, 65), (25, 66),
     (30, 70), (50, 68), (70, 72), (90, 75), (110, 74), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (158, 52),
     (142, 50), (140, 40), (135, 35), (129, 33), (122, 31), (120, 25),
     (110, 20), (108, 12), (105, 8), (103, 1), (100, 7), (98, 15),
     (94, 17), (91, 22), (88, 22), (86, 20), (80, 13), (77, 8),
     (73, 20), (68, 23), (61, 25), (57, 26), (52, 26), (50, 29),
     (48, 30), (44, 29), (42, 31), (39, 36), (36, 36), (33, 36),
     (30, 36), (27, 37), (23, 36), (19, 40), (15, 38), (12, 44),
     (10, 44), (7, 44), (3, 42), (0, 38), (-2, 37)],
    # Indonesia and New Guinea
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -9),
     (125, -10), (131, -3), (136, -2), (141, -3), (147, -6), (147, -9),
     (141, -8), (136, -4), (131, -1), (126, -1), (120, -1), (115, -3),
     (110, -3), (105, -6), (100, -2), (97, 3)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (140, 42), (139, 38), (136, 34), (132, 33)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-5, 58), (-7, 55),
     (-8, 52), (-6, 50)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (147, -38), (150, -37), (153, -30), (153, -25),
     (151, -24), (146, -19), (142, -15), (142, -11), (137, -12),
     (136, -15), (135, -12), (132, -11), (130, -12), (126, -14),
     (122, -17), (118, -20)],
    # New Zealand
    [(167, -45), (170, -43), (172, -41), (174, -39), (176, -38),
     (174, -37), (172, -40), (169, -46)],
    # Madagascar
    [(43, -16), (47, -15), (50, -16), (48, -20), (47, -24), (45, -25),
     (44, -20), (43, -18)],
]


def draw_map(d, bx, by, bw, bh):
    d.rectangle([bx, by, bx + bw, by + bh], fill=CARD, outline=INK,
                width=1)
    d.text((bx + 8, by + 6), "WHERE IT HAPPENED · PINS 1-13",
           font=font(BOLD, 11), fill=INK)
    mx, my, mw, mh = bx + 8, by + 24, bw - 16, 138

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw,
                my + (85 - lat) / 145 * mh)

    d.rectangle([mx, my, mx + mw, my + mh], fill=(196, 218, 236))
    for glon in range(-150, 180, 30):
        gx, _ = proj(glon, 85)
        d.line([(gx, my), (gx, my + mh)], fill=(168, 198, 224), width=1)
    for glat in range(-60, 90, 30):
        _, gy = proj(0, glat)
        d.line([(mx, gy), (mx + mw, gy)], fill=(168, 198, 224), width=1)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(236, 228, 196), outline=(148, 138, 106))
    # pins (tuple fields 11 and 12 are lon and lat)
    pf = font(BOLD, 8)
    for p in PANELS:
        cx, cy = proj(p[11], p[12])
        col = REGION_COLOUR[p[2]]
        d.ellipse([cx - 6.5, cy - 6.5, cx + 6.5, cy + 6.5], fill=col,
                  outline=WHITE, width=1)
        centred(d, cx, cy - 5, str(p[0]), pf, WHITE)
    # legend, two columns of five
    ly = my + mh + 8
    names = [name for name, _ in REGION_COUNT]
    counts = dict(REGION_COUNT)
    lf = font(REG, 9)
    for i, name in enumerate(names):
        colx = bx + 8 + (i // 5) * (bw // 2)
        rowy = ly + (i % 5) * 15
        d.rectangle([colx, rowy + 2, colx + 9, rowy + 11],
                    fill=REGION_COLOUR[name])
        d.text((colx + 13, rowy + 1), name + " " + str(counts[name]),
               font=lf, fill=INK)
    d.text((bx + 8, by + bh - 13),
           "Pins 1-13 locate the numbered panels above.",
           font=font(REG, 8), fill=GREY)


def draw_briefs(d, bx, by, bw, bh):
    d.text((bx, by), "ALSO ON FRIDAY", font=font(BOLD, 14), fill=RED)
    sub = " · 27 more dated briefs"
    d.text((bx + text_w(d, "ALSO ON FRIDAY", font(BOLD, 14)), by + 2),
           sub, font=font(REG, 10), fill=GREY)
    cols = [BRIEFS[:14], BRIEFS[14:]]
    colw = (bw - 14) // 2
    nf, tf, sf = font(BOLD, 8), font(REG, 8), font(REG, 8)
    for ci, col in enumerate(cols):
        cx = bx + ci * (colw + 14)
        cy = by + 20
        for n, text, source in col:
            segs = [(str(n) + ". ", nf, NAVY), (text + " ", tf, INK),
                    ("(" + source + ")", sf, GREY)]
            lines = wrap_rich(d, segs, colw, 2)
            paint_rich(d, cx, cy, lines, 10)
            cy += 20


def draw_date_check(d, by):
    d.rectangle([M, by, M + CW, H - M], fill=(243, 237, 225),
                outline=INK, width=1)
    d.rectangle([M, by, M + 62, H - M], fill=RED)
    centred(d, M + 31, by + 24, "DATE", font(BOLD, 13), WHITE)
    centred(d, M + 31, by + 40, "CHECK", font(BOLD, 13), WHITE)
    tx = M + 72
    tf = font(REG, 9)
    y = by + 6
    for ln in wrap_text(d, DATE_CHECK, tf, M + CW - tx - 6, 4):
        d.text((tx, y), ln, font=tf, fill=INK)
        y += 11
    d.text((tx, y + 2), LEFT_OUT, font=font(REG, 8), fill=GREY)
    d.text((tx, y + 14), LEGEND, font=font(BOLD, 9), fill=NAVY)
    d.text((tx, y + 27), "Pictures are drawn illustrations, "
           "not photographs.", font=font(REG, 9), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    # row 1: three leads + numbers rail
    for i in range(3):
        draw_panel(d, M + i * 248, 172, 240, 162, PANELS[i], lead=True)
    draw_numbers_rail(d, 756, 172, 256, 162)
    # rows 2 and 3: five panels each
    for r, y in enumerate((338, 482)):
        for c in range(5):
            draw_panel(d, M + c * 201, y, 196, 140,
                       PANELS[3 + r * 5 + c])
    # bottom section
    draw_map(d, M, 626, 300, 300)
    draw_briefs(d, 320, 626, 692, 300)
    draw_date_check(d, 930)
    out = os.path.join(HERE, "entry.png")
    img.save(out)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
