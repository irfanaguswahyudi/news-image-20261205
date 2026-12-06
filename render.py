#!/usr/bin/env python3
"""Render the news-image-20261205 entry: 'The Daily Globe', Saturday 5 Dec 2026.

Fresh renderer written for this bounty (late edition, coverage through
~22:40 UTC 5 Dec 2026). Deterministic: fixed seed, no network, no clock
reads at render time. Output: entry.png, 1024x1024, <= 1 MiB.

Layout (winner system, postmortems ni18/ni19/ni28/ni03):
  masthead + region counts | 6-number stat strip | 3 big numbered panels
  with drawn scenes + WHY IT MATTERS | 11 small numbered panels with
  drawn scenes + tag legend | big world map with numbered pins + numbered
  location list | UTC timeline | date-check box | 28-item numbered index.
"""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 14
CW = W - 2 * MARGIN  # 996

PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
GREY = (96, 92, 86)
LIGHTGREY = (150, 146, 138)
PANEL_BG = (255, 253, 247)
RULE = (120, 40, 40)
SEA = (198, 216, 222)
LAND = (216, 196, 150)
LAND_EDGE = (170, 148, 104)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = f"{FONT_DIR}/liberation/LiberationSerif-Bold.ttf"
SERIF = f"{FONT_DIR}/liberation/LiberationSerif-Regular.ttf"
SANS_B = f"{FONT_DIR}/liberation/LiberationSans-Bold.ttf"
SANS = f"{FONT_DIR}/liberation/LiberationSans-Regular.ttf"
SANS_I = f"{FONT_DIR}/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(f, s):
    return f.getlength(s)


def wrap(d, s, f, max_w):
    """Greedy wrap; returns list of lines, each <= max_w."""
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if text_w(f, trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, s, f, max_w, fill=INK, leading=None, max_lines=None):
    lines = wrap(d, s, f, max_w)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(f.size * 1.18)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- data
EDITION = "LATE EDITION"
COVERAGE = "COVERAGE THROUGH ~22:40 UTC"
REGIONS = ("E ASIA 2 · EUROPE 10 · W ASIA 8 · N AMER 12 · S ASIA 3 · "
           "AFRICA 3 · SE ASIA 1 · S AMER 2 · GLOBAL 1")

STATS = [
    ("12", "KILLED ACROSS UKRAINE"),
    ("1,000+", "EVACUATED AT REKO DIQ"),
    ("26", "DEAD IN FUJIAN TUNNEL"),
    ("$42K", "BITCOIN LOW SINCE 2024"),
    ("12,515", "EBOLA CASES"),
    ("-6,000", "US JOBS IN NOV"),
]

# Big panels: (num, kicker, headline, deck, why, tag, source, scene)
BIG = [
    (1, "EUROPE · UKRAINE", "KYIV HIT FOR FIFTH DAY",
     "12 killed across Ukraine; 17 hurt in Kyiv.",
     "WHY IT MATTERS: Fifth straight day of strikes as peace talks run "
     "in Abu Dhabi — bombs fall while envoys talk.",
     "CONFIRMED", "Reuters · Kyiv Post", "kyiv"),
    (2, "S ASIA · PAKISTAN", "REKO DIQ: ALL FREED",
     "1,000+ evacuated; 8 killed, 7 militants dead.",
     "WHY IT MATTERS: Barrick slows the project to mid-2027 — a blow to "
     "Pakistan's mining investment drive.",
     "OFFICIAL", "ISPR · Aaj TV", "mine"),
    (3, "E ASIA · CHINA", "TUNNEL FIRE KILLS 26",
     "Truck tyre blaze traps bus; 26 dead, 10 in hospital.",
     "WHY IT MATTERS: Most victims were passengers on a bus trapped "
     "behind the truck in a smoke-filled tunnel.",
     "CONFIRMED", "Reuters · Al Jazeera", "tunnel"),
]

# Small panels: (num, headline, deck, tag, source, scene)
SMALL = [
    (4, "F-16 DOWN OFF HORMUZ; PILOT SAVED",
     "Iran claims friendly fire; boat seized.",
     "CONFIRMED", "WSJ · AA", "jet"),
    (5, "WALL ST SINKS; BITCOIN AT $42K",
     "Nasdaq -2.4%; BTC -67% from $126K.",
     "CONFIRMED", "ET · Bloomberg", "market"),
    (6, "2 TANKERS HIT OFF UAE COAST",
     "MT Desh Viraat hit; 33 crew safe.",
     "CONFIRMED", "UKMTO · ToI", "tanker"),
    (7, "5 DIE IN BLAST AT SAROV NUCLEAR SITE",
     "Powder charge detonated; no leak.",
     "CONFIRMED", "WSJ · Dawn", "sarov"),
    (8, "EISENKOT VOWS EMERGENCY GOVT",
     "Sunday deadline; unity offer.",
     "CONFIRMED", "ToI · Haaretz", "knesset"),
    (9, "US SHEDS 6,000 JOBS IN NOV",
     "Fed hike Dec 9; Trump wants cuts.",
     "CONFIRMED", "BLS · ET", "jobs"),
    (10, "TRUMP WARNS IRAN: 'FINISH THEM OFF'",
     "Blockade cost Tehran $30bn, he says.",
     "CONFIRMED", "JPost · ANI", "podium"),
    (11, "WALTZ NAMED PRESS SECRETARY",
     "UN envoy starts Jan 1; 3rd of term.",
     "CONFIRMED", "Reuters · AP", "press"),
    (12, "NVIDIA ADMITS CONTROL FAILURES",
     "Huang: 'don't know' 260 times.",
     "CONFIRMED", "CNA · Al Jazeera", "chip"),
    (13, "EBOLA PASSES 12,500 CASES",
     "12,515 cases; 6,166 dead in DRC.",
     "OFFICIAL", "Africa CDC", "clinic"),
    (14, "HASAN EXECUTED BY FIRING SQUAD",
     "First US military execution since 1961.",
     "CONFIRMED", "US Army · CNN", "squad"),
]

INDEX = [
    (15, "Israel strikes 6 armed suspects in southern Syria (Reuters)"),
    (16, "Britain, France deny purported call; Russia summoned envoys (Xinhua)"),
    (17, "US destroys 2nd Iranian sea drone in Hormuz (CENTCOM)"),
    (18, "Gukesh–Sindarov Game 9 drawn; Sindarov leads 5.5–3.5 (Chess.com)"),
    (19, "US measles cases hit 6,943 in 2026 (CDC)"),
    (20, "Lagarde elected WEF chair; starts Mar 2027 (Reuters)"),
    (21, "Putin to skip Trump-hosted G20 in Florida (Straits Times)"),
    (22, "EU, E5, NATO, Ukraine hold peace consultation (EC)"),
    (23, "Spain police identify 62 in Ceuta spy probe (Euronews)"),
    (24, "EU to curb scrap-metal, critical-mineral exports (Politico)"),
    (25, "ICE agent shoots man in San Antonio; critical, accounts differ (AP)"),
    (26, "France backs Tesla assisted-driving approval at EU (Reuters)"),
    (27, "Huang to face House Intel panel Dec 10 (Reuters)"),
    (28, "OECD: global growth 3.2% in 2026 (OECD)"),
    (29, "Argentina growth cut to 0.8% for 2026 (OECD)"),
    (30, "Houthis threaten Riyadh tower, Aramco HQ (AFP)"),
    (31, "Brazil court lets Discord livestreams resume (Manila Times)"),
    (32, "Iran claims 5 tankers hit by blasts in Hormuz (IRGC)"),
    (33, "Flu surging across US after holiday gatherings (Manila Times)"),
    (34, "4 Texas deputies wounded, suspect dead in standoff (Manila Times)"),
    (35, "HK activist Wong appeals 10-year sentence (Manila Times)"),
    (36, "Gambia polls close; count under way, results Sun (Al Jazeera)"),
    (37, "Nepal makes first DNA matches of Aug flood victims (Collector)"),
    (38, "Russia expands military sites near Finland (Japan Times)"),
    (39, "India Army chief meets Bhutan counterpart (Inshorts)"),
    (40, "Indonesia school-bullying death in Malang (Horizon)"),
    (41, "Tunisia boat sinks; 23 migrants dead, 15 rescued (Reuters)"),
    (42, "Bank of Canada to hike Dec 9 to 2.75% (Reuters)"),
]

TIMELINE = [
    ("01:44 UTC", "Fujian toll reaches 26 (China Daily)"),
    ("04:56 UTC", "Tanker hit off Fujairah (UKMTO)"),
    ("15:02 UTC", "Toll rises to 12 across Ukraine (Reuters)"),
    ("19:17 UTC", "Hasan executed at Fort Hood (US Army)"),
]

DATECHECK = ("Kim returns to N. Korea (Fri) · Bolton jailed 6 months (Fri) · "
             "Kyiv mall strike (Thu) · Papua toll 62–64 (Fri) · TSMC $100bn "
             "pledge (Fri) · Gukesh Game 8 drawn (Thu) · Buffett dies at 96 "
             "(Tue) · Nepal flood toll 3,915 (Thu) · Estonia shuts Russia "
             "border (Tue)")

# Map pins: (story number, place label, lat, lon, label side)
# Deliberately NOT pinned (would collide with a neighbour pin at this scale):
#  5 NEW YORK (on Washington), 6 FUJAIRAH (tanker, on Hormuz pin 4),
#  18 GENEVA (on Mahdia), 20 DAVOS (on Geneva), 21 MIAMI (on Washington).
#  Their stories stay as numbered panels / index items, resolved in the list.
PINS = [
    (1, "KYIV", 50.5, 30.5, "above"),
    (2, "REKO DIQ", 29.0, 62.0, "below"),
    (3, "NINGDE", 26.7, 119.6, "below"),
    (4, "HORMUZ", 26.6, 56.3, "above"),
    (7, "SAROV", 54.9, 43.3, "above"),
    (8, "JERUSALEM", 31.8, 35.2, "below"),
    (9, "WASHINGTON", 38.9, -77.0, "below"),
    (10, "SIMI VALLEY", 34.3, -118.8, "above"),
    (13, "KINSHASA", -4.3, 15.3, "below"),
    (14, "FORT HOOD", 31.13, -97.78, "below"),
    (22, "BRUSSELS", 50.85, 4.35, "above"),
    (23, "CEUTA", 35.9, -35.3, "below"),
    (36, "BANJUL", 13.45, -16.58, "below"),
]

FOOTER = ("Selected sources: Reuters · Kyiv Post · Al Jazeera · WSJ · AP · "
          "AFP · CNA · ToI · SCMP · Africa CDC · BLS · Chess.com · Xinhua · JPost")

# ---------------------------------------------------------------- scenes
# Every pictured panel gets a drawn scene (no photos). Each scene draws
# inside (x, y, w, h) with simple shapes; small thumbnails reuse the same
# functions at smaller scale.

def _sky(d, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(1, h - 1)
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))


def scene_kyiv(d, x, y, w, h):
    _sky(d, x, y, w, h, (16, 22, 48), (52, 58, 96))
    rnd = random.Random(11)
    for _ in range(26):
        sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, h // 2)
        d.ellipse([sx, sy, sx + 1, sy + 1], fill=(230, 230, 200))
    d.ellipse([x + w - 26, y + 8, x + w - 10, y + 24], fill=(235, 228, 190))
    # skyline
    base = y + h
    for bx, bw, bh in [(0, 16, 34), (18, 12, 52), (32, 20, 40), (54, 14, 62),
                       (70, 18, 44), (90, 14, 56), (106, 20, 38)]:
        px = x + int(bx / 130 * w)
        pw = max(6, int(bw / 130 * w))
        ph = int(bh / 80 * h)
        d.rectangle([px, base - ph, px + pw, base], fill=(10, 12, 30))
        for wy in range(base - ph + 4, base - 4, 7):
            for wx in range(px + 2, px + pw - 2, 5):
                if (wx + wy) % 11 == 0:
                    d.rectangle([wx, wy, wx + 2, wy + 3], fill=(255, 214, 110))
    # green dome, seated on the tallest building (x ~54/130 of the width)
    dome_cx = x + int(61 / 130 * w)
    dome_top = base - int(62 / 80 * h)
    d.ellipse([dome_cx - 9, dome_top - 12, dome_cx + 9, dome_top + 2],
              fill=(46, 139, 87))
    d.polygon([(x + w - 34, y + 18), (x + w - 22, y + 30), (x + w - 40, y + 32),
               (x + w - 26, y + 42)], fill=(255, 176, 66))
    d.polygon([(x + w - 30, y + 22), (x + w - 24, y + 30), (x + w - 34, y + 30)],
              fill=(255, 230, 140))


def scene_mine(d, x, y, w, h):
    _sky(d, x, y, w, h, (214, 190, 150), (238, 222, 186))
    d.polygon([(x, y + h), (x + w // 3, y + int(h * 0.35)),
               (x + 2 * w // 3, y + h)], fill=(178, 150, 110))
    d.polygon([(x + w // 2, y + h), (x + 5 * w // 6, y + int(h * 0.45)),
               (x + w, y + h)], fill=(160, 132, 94))
    base = y + h
    d.rectangle([x + 8, base - 26, x + w - 8, base - 4], fill=(120, 96, 66))
    d.rectangle([x + 14, base - 40, x + 40, base - 26], fill=(96, 76, 52))
    d.rectangle([x + w - 46, base - 36, x + w - 18, base - 26],
                fill=(96, 76, 52))
    for fx in range(x + 10, x + w - 10, 12):
        d.line([(fx, base - 26), (fx, base - 4)], fill=(70, 56, 40))
    d.line([(x + 6, base - 26), (x + w - 6, base - 26)], fill=(70, 56, 40))
    # truck
    d.rectangle([x + w // 2 - 16, base - 14, x + w // 2 + 16, base - 4],
                fill=(150, 60, 40))
    d.ellipse([x + w // 2 - 12, base - 5, x + w // 2 - 5, base],
              fill=(30, 30, 30))
    d.ellipse([x + w // 2 + 5, base - 5, x + w // 2 + 12, base],
              fill=(30, 30, 30))
    # warning flag
    d.line([(x + w - 12, base - 52), (x + w - 12, base - 26)],
           fill=(60, 50, 40), width=2)
    d.polygon([(x + w - 12, base - 52), (x + w - 2, base - 48),
               (x + w - 12, base - 44)], fill=(178, 34, 34))


def scene_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 22, 20))
    # tunnel mouth: thin dark arch band, not a full rainbow
    d.arc([x + 10, y + 10, x + w - 10, y + h + 34], 180, 360,
          fill=(90, 86, 80), width=4)
    d.arc([x + 20, y + 22, x + w - 20, y + h + 26], 180, 360,
          fill=(60, 57, 52), width=3)
    base = y + h
    # flames
    for fx, fh, fw in [(0.18, 0.55, 0.16), (0.34, 0.75, 0.2), (0.55, 0.6, 0.16),
                       (0.72, 0.45, 0.14)]:
        cx = x + int(fx * w)
        d.polygon([(cx - int(fw * w / 2), base - 6),
                   (cx, base - int(fh * h)),
                   (cx + int(fw * w / 2), base - 6)], fill=(255, 140, 30))
        d.polygon([(cx - int(fw * w / 4), base - 6),
                   (cx, base - int(fh * h * 0.6)),
                   (cx + int(fw * w / 4), base - 6)], fill=(255, 220, 90))
    # bus silhouette behind the fire
    d.rectangle([x + int(w * 0.6), base - 26, x + w - 8, base - 6],
                fill=(40, 40, 46))
    for wx in range(x + int(w * 0.62), x + w - 12, 9):
        d.rectangle([wx, base - 23, wx + 5, base - 15], fill=(180, 200, 220))
    # smoke
    for i, (sx, sy, sr) in enumerate([(0.25, 0.22, 12), (0.45, 0.14, 15),
                                      (0.65, 0.2, 11), (0.8, 0.12, 13)]):
        d.ellipse([x + int(sx * w) - sr, y + int(sy * h) - sr // 2,
                   x + int(sx * w) + sr, y + int(sy * h) + sr // 2],
                  fill=(120, 118, 112))


def scene_jet(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 178, 205), (214, 228, 235))
    # sea
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(46, 96, 128))
    for wy in range(y + int(h * 0.66), y + h, 8):
        d.line([(x + 4, wy), (x + w - 4, wy)], fill=(140, 190, 210))
    # jet
    jx, jy = x + w // 2, y + int(h * 0.3)
    d.polygon([(jx - 26, jy), (jx + 10, jy - 6), (jx + 30, jy),
               (jx + 10, jy + 6)], fill=(90, 96, 104))
    d.polygon([(jx - 6, jy - 4), (jx + 2, jy - 16), (jx + 8, jy - 4)],
              fill=(70, 76, 84))
    d.polygon([(jx - 6, jy + 4), (jx + 2, jy + 15), (jx + 8, jy + 4)],
              fill=(70, 76, 84))
    # parachute + drone boat
    px = x + int(w * 0.2)
    d.arc([px - 12, y + 8, px + 12, y + 30], 180, 360, fill=(200, 60, 50),
          width=2)
    d.line([(px - 12, y + 19), (px, y + 34)], fill=(60, 60, 60))
    d.line([(px + 12, y + 19), (px, y + 34)], fill=(60, 60, 60))
    d.ellipse([px - 3, y + 34, px + 3, y + 40], fill=(40, 40, 40))
    bx = x + int(w * 0.72)
    d.rectangle([bx - 16, y + int(h * 0.72), bx + 16, y + int(h * 0.8)],
                fill=(70, 76, 84))
    d.rectangle([bx - 6, y + int(h * 0.64), bx + 6, y + int(h * 0.72)],
                fill=(120, 126, 132))


def scene_market(d, x, y, w, h):
    _sky(d, x, y, w, h, (232, 228, 214), (244, 240, 228))
    base = y + h
    # exchange building
    d.rectangle([x + 6, base - int(h * 0.62), x + int(w * 0.42), base - 4],
                fill=(190, 184, 168))
    d.polygon([(x + 2, base - int(h * 0.62)), (x + int(w * 0.21), base - h),
               (x + int(w * 0.46), base - int(h * 0.62))], fill=(120, 116, 104))
    for cx in range(x + 12, x + int(w * 0.42) - 4, 10):
        d.rectangle([cx, base - int(h * 0.55), cx + 5, base - 6],
                    fill=(240, 238, 230))
    # falling chart
    pts = [(x + int(w * 0.5), y + int(h * 0.25)),
           (x + int(w * 0.62), y + int(h * 0.4)),
           (x + int(w * 0.7), y + int(h * 0.32)),
           (x + int(w * 0.82), y + int(h * 0.58)),
           (x + int(w * 0.95), y + int(h * 0.78))]
    d.line(pts, fill=(178, 34, 34), width=3)
    d.polygon([(pts[-1][0] - 2, pts[-1][1]), (pts[-1][0] + 10, pts[-1][1] + 2),
               (pts[-1][0] - 2, pts[-1][1] + 6)], fill=(178, 34, 34))
    # candles
    for i, (cx, top, bot) in enumerate([(0.56, 0.42, 0.55), (0.66, 0.5, 0.66),
                                        (0.76, 0.62, 0.8)]):
        px = x + int(cx * w)
        d.rectangle([px - 3, y + int(top * h), px + 3, y + int(bot * h)],
                    fill=(178, 34, 34) if i != 1 else (46, 139, 87))
        d.line([(px, y + int(top * h) - 5), (px, y + int(bot * h) + 5)],
               fill=(120, 120, 120))


def scene_boat(d, x, y, w, h):
    _sky(d, x, y, w, h, (170, 198, 216), (220, 232, 238))
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(38, 84, 112))
    for wy in range(y + int(h * 0.6), y + h, 9):
        d.arc([x + 4, wy, x + w - 4, wy + 7], 0, 180, fill=(150, 200, 220))
    # crowded small boat
    bx, by = x + w // 2, y + int(h * 0.55)
    d.polygon([(bx - 24, by), (bx + 24, by), (bx + 18, by + 12),
               (bx - 18, by + 12)], fill=(120, 72, 40))
    for i, px in enumerate(range(bx - 18, bx + 18, 7)):
        d.ellipse([px, by - 9, px + 5, by - 2], fill=(30, 30, 30))
    # life ring
    d.ellipse([x + int(w * 0.78), y + int(h * 0.72), x + int(w * 0.78) + 14,
               y + int(h * 0.72) + 14], outline=(220, 80, 50), width=4)
    d.ellipse([x + int(w * 0.12), y + int(h * 0.78), x + int(w * 0.12) + 10,
               y + int(h * 0.78) + 10], outline=(220, 80, 50), width=3)


def scene_tanker(d, x, y, w, h):
    _sky(d, x, y, w, h, (168, 196, 214), (218, 230, 236))
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(38, 84, 112))
    for wy in range(y + int(h * 0.6), y + h, 9):
        d.arc([x + 4, wy, x + w - 4, wy + 7], 0, 180, fill=(150, 200, 220))
    base = y + int(h * 0.72)
    # tanker hull + red deck line
    d.polygon([(x + 2, base - 14), (x + w - 2, base - 14),
               (x + w - 8, base), (x + 8, base)], fill=(60, 60, 66))
    d.rectangle([x + 4, base - 20, x + w - 4, base - 14], fill=(140, 40, 36))
    # containers
    for i, col in enumerate([(200, 120, 40), (60, 110, 160),
                             (180, 180, 170)]):
        cx = x + 6 + i * 12
        d.rectangle([cx, base - 30, cx + 10, base - 20], fill=col)
    # bridge tower
    d.rectangle([x + w - 16, base - 34, x + w - 6, base - 20],
                fill=(220, 220, 214))
    # fire plume mid-ship
    fx = x + int(w * 0.45)
    d.polygon([(fx - 8, base - 20), (fx, base - 44), (fx + 8, base - 20)],
              fill=(255, 140, 30))
    d.polygon([(fx - 4, base - 20), (fx, base - 34), (fx + 4, base - 20)],
              fill=(255, 220, 90))
    # smoke above the flame
    d.ellipse([fx - 8, y + 6, fx + 8, y + 18], fill=(110, 108, 102))
    d.ellipse([fx - 3, y + 2, fx + 11, y + 12], fill=(130, 128, 122))


def scene_sarov(d, x, y, w, h):
    _sky(d, x, y, w, h, (200, 196, 182), (232, 228, 214))
    base = y + h
    # industrial blocks
    d.rectangle([x + 6, base - 34, x + int(w * 0.4), base - 4],
                fill=(150, 146, 134))
    d.rectangle([x + int(w * 0.45), base - 48, x + w - 8, base - 4],
                fill=(128, 124, 112))
    d.rectangle([x + int(w * 0.62), base - 66, x + int(w * 0.62) + 8,
                 base - 48], fill=(110, 106, 96))
    for wx in range(x + 12, x + int(w * 0.4) - 4, 12):
        d.rectangle([wx, base - 28, wx + 6, base - 18], fill=(60, 58, 52))
    # blast burst
    cx, cy = x + int(w * 0.72), base - 58
    for ang in range(0, 360, 30):
        import math
        r1 = 10 if ang % 60 == 0 else 6
        ex = cx + int(r1 * 2.2 * math.cos(math.radians(ang)))
        ey = cy + int(r1 * 1.6 * math.sin(math.radians(ang)))
        d.line([(cx, cy), (ex, ey)], fill=(255, 150, 40), width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 220, 90))
    # fence + pine trees
    d.line([(x + 4, base - 4), (x + w - 4, base - 4)], fill=(70, 66, 58))
    for tx in (0.12, 0.88):
        px = x + int(tx * w)
        d.polygon([(px, base - 44), (px - 8, base - 18), (px + 8, base - 18)],
                  fill=(52, 96, 58))
        d.polygon([(px, base - 58), (px - 6, base - 38), (px + 6, base - 38)],
                  fill=(52, 96, 58))


def scene_knesset(d, x, y, w, h):
    _sky(d, x, y, w, h, (190, 208, 226), (232, 236, 240))
    base = y + h
    d.rectangle([x + 8, base - 44, x + w - 8, base - 4], fill=(206, 198, 180))
    d.polygon([(x + 4, base - 44), (x + w // 2, base - 64),
               (x + w - 4, base - 44)], fill=(150, 144, 128))
    for cx in range(x + 14, x + w - 14, 12):
        d.rectangle([cx, base - 40, cx + 6, base - 6], fill=(244, 242, 234))
    # dome
    d.ellipse([x + w // 2 - 10, base - 62, x + w // 2 + 10, base - 46],
              fill=(90, 110, 130))
    # flags
    for fx in (0.16, 0.84):
        px = x + int(fx * w)
        d.line([(px, base - 66), (px, base - 44)], fill=(60, 60, 60), width=2)
        d.polygon([(px, base - 66), (px + 12, base - 62), (px, base - 58)],
                  fill=(40, 80, 160))


def scene_jobs(d, x, y, w, h):
    _sky(d, x, y, w, h, (226, 224, 212), (244, 242, 234))
    base = y + h
    d.line([(x + 8, base - 8), (x + w - 6, base - 8)], fill=(60, 60, 60),
           width=2)
    d.line([(x + 8, base - 8), (x + 8, y + 8)], fill=(60, 60, 60), width=2)
    bars = [(0.2, 0.35, (46, 139, 87)), (0.38, 0.5, (46, 139, 87)),
            (0.56, 0.42, (46, 139, 87)), (0.74, -0.3, (178, 34, 34))]
    for fx, fh, col in bars:
        px = x + int(fx * w)
        if fh > 0:
            d.rectangle([px - 7, base - 8 - int(fh * h), px + 7, base - 8],
                        fill=col)
        else:
            d.rectangle([px - 7, base - 8, px + 7, base - 8 - int(fh * h)],
                        fill=col)
    # factory silhouette
    d.rectangle([x + w - 26, base - 22, x + w - 6, base - 8],
                fill=(140, 136, 126))
    d.rectangle([x + w - 24, base - 34, x + w - 20, base - 22],
                fill=(120, 116, 106))


def scene_podium(d, x, y, w, h):
    _sky(d, x, y, w, h, (176, 190, 210), (222, 228, 236))
    base = y + h
    # flags behind
    for fx, col in [(0.18, (178, 34, 34)), (0.82, (40, 80, 160))]:
        px = x + int(fx * w)
        d.line([(px, y + 8), (px, base - 20)], fill=(70, 70, 70), width=2)
        d.polygon([(px, y + 8), (px + 14, y + 13), (px, y + 18)], fill=col)
    # speaker + lectern
    cx = x + w // 2
    d.ellipse([cx - 8, base - 58, cx + 8, base - 42], fill=(210, 180, 150))
    d.polygon([(cx - 14, base - 42), (cx + 14, base - 42),
               (cx + 10, base - 26), (cx - 10, base - 26)],
              fill=(52, 56, 66))
    d.polygon([(cx - 18, base - 26), (cx + 18, base - 26),
               (cx + 13, base - 4), (cx - 13, base - 4)], fill=(96, 60, 44))
    d.line([(cx - 10, base - 30), (cx - 16, base - 40)], fill=(40, 40, 40),
           width=2)
    d.line([(cx + 10, base - 30), (cx + 16, base - 40)], fill=(40, 40, 40),
           width=2)


def scene_press(d, x, y, w, h):
    _sky(d, x, y, w, h, (200, 204, 212), (236, 236, 238))
    base = y + h
    # backdrop + podium
    d.rectangle([x + 8, y + 8, x + w - 8, base - 30], fill=(70, 90, 120))
    d.ellipse([x + w // 2 - 12, y + 16, x + w // 2 + 12, y + 34],
              fill=(240, 240, 240))
    d.text((x + w // 2 - 9, y + 19), "★", font=font(SANS_B, 12),
           fill=(40, 60, 90))
    cx = x + w // 2
    d.polygon([(cx - 16, base - 30), (cx + 16, base - 30),
               (cx + 12, base - 4), (cx - 12, base - 4)], fill=(60, 64, 72))
    # cameras
    for kx in (0.2, 0.8):
        px = x + int(kx * w)
        d.rectangle([px - 8, base - 52, px + 8, base - 40], fill=(40, 40, 44))
        d.ellipse([px - 3, base - 49, px + 3, base - 43], fill=(180, 200, 220))
        d.line([(px, base - 40), (px, base - 28)], fill=(40, 40, 44), width=3)
    # flash
    d.polygon([(x + int(w * 0.62), y + 12), (x + int(w * 0.68), y + 20),
               (x + int(w * 0.6), y + 22)], fill=(255, 240, 150))


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 38, 48))
    for i in range(4):
        d.line([(x + 6, y + 10 + i * 12), (x + w - 6, y + 10 + i * 12)],
               fill=(60, 90, 110))
    # chip
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=(20, 24, 30),
                outline=(140, 170, 200), width=2)
    d.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=(46, 139, 87))
    for px in range(cx - 16, cx + 17, 8):
        d.line([(px, cy - 22), (px, cy - 16)], fill=(140, 170, 200), width=2)
        d.line([(px, cy + 16), (px, cy + 22)], fill=(140, 170, 200), width=2)
    for py in range(cy - 16, cy + 17, 8):
        d.line([(cx - 22, py), (cx - 16, py)], fill=(140, 170, 200), width=2)
        d.line([(cx + 16, py), (cx + 22, py)], fill=(140, 170, 200), width=2)
    # warning triangle
    d.polygon([(x + w - 18, y + 6), (x + w - 8, y + 6), (x + w - 13, y + 16)],
              fill=(255, 200, 40))


def scene_clinic(d, x, y, w, h):
    _sky(d, x, y, w, h, (206, 222, 210), (238, 240, 232))
    base = y + h
    d.rectangle([x, base - 18, x + w, base], fill=(120, 150, 100))
    # tents
    for tx, tw in [(0.18, 0.3), (0.6, 0.34)]:
        px = x + int(tx * w)
        pw = int(tw * w)
        d.polygon([(px, base - 18), (px + pw // 2, base - 52),
                   (px + pw, base - 18)], fill=(240, 240, 232))
        d.polygon([(px + pw // 2 - 4, base - 18), (px + pw // 2, base - 32),
                   (px + pw // 2 + 4, base - 18)], fill=(60, 60, 60))
    # medical cross sign
    cx, cy = x + int(w * 0.42), y + int(h * 0.3)
    d.rectangle([cx - 9, cy - 9, cx + 9, cy + 9], fill=(240, 240, 240),
                outline=(178, 34, 34), width=2)
    d.rectangle([cx - 2, cy - 6, cx + 2, cy + 6], fill=(178, 34, 34))
    d.rectangle([cx - 6, cy - 2, cx + 6, cy + 2], fill=(178, 34, 34))
    # health worker
    hx = x + int(w * 0.82)
    d.ellipse([hx - 5, base - 44, hx + 5, base - 34], fill=(200, 170, 140))
    d.polygon([(hx - 8, base - 34), (hx + 8, base - 34),
               (hx + 6, base - 18), (hx - 6, base - 18)], fill=(240, 240, 240))


def scene_street(d, x, y, w, h):
    _sky(d, x, y, w, h, (190, 190, 196), (228, 226, 220))
    base = y + h
    d.rectangle([x, base - 22, x + w, base], fill=(90, 88, 84))
    d.line([(x, base - 11), (x + w, base - 11)], fill=(230, 220, 120),
           width=2)
    # buildings
    d.rectangle([x + 4, base - 52, x + int(w * 0.34), base - 22],
                fill=(150, 140, 128))
    d.rectangle([x + int(w * 0.62), base - 46, x + w - 4, base - 22],
                fill=(130, 124, 116))
    for wx in range(x + 8, x + int(w * 0.34) - 4, 10):
        d.rectangle([wx, base - 48, wx + 5, base - 40], fill=(255, 220, 130))
    # police car
    cx = x + w // 2
    d.rectangle([cx - 22, base - 34, cx + 22, base - 24], fill=(30, 40, 60))
    d.rectangle([cx - 14, base - 42, cx + 10, base - 34], fill=(30, 40, 60))
    d.rectangle([cx - 4, base - 46, cx + 4, base - 42], fill=(200, 40, 40))
    d.rectangle([cx + 6, base - 46, cx + 12, base - 42], fill=(40, 80, 200))
    d.ellipse([cx - 16, base - 24, cx - 8, base - 18], fill=(20, 20, 20))
    d.ellipse([cx + 8, base - 24, cx + 16, base - 18], fill=(20, 20, 20))


def scene_squad(d, x, y, w, h):
    # firing squad at dusk: flag at half-staff left, row of riflemen right,
    # empty chair centre. Silhouettes only — no depiction of the act.
    _sky(d, x, y, w, h, (44, 52, 78), (120, 110, 96))
    base = y + h
    d.ellipse([x + w - 18, y + 6, x + w - 6, y + 18], fill=(235, 228, 190))
    # flag pole + flag at half-staff
    fx = x + int(w * 0.14)
    d.line([(fx, y + 8), (fx, base - 6)], fill=(200, 200, 200), width=2)
    d.polygon([(fx, y + 22), (fx + 18, y + 26), (fx, y + 30)],
              fill=(178, 34, 34))
    d.rectangle([fx, y + 22, fx + 7, y + 30], fill=(40, 60, 120))
    # empty chair, centre
    cx = x + w // 2
    d.rectangle([cx - 8, base - 22, cx + 8, base - 6], fill=(30, 28, 26))
    d.rectangle([cx - 8, base - 34, cx - 5, base - 22], fill=(30, 28, 26))
    d.rectangle([cx + 5, base - 34, cx + 8, base - 22], fill=(30, 28, 26))
    # riflemen silhouettes, right
    for i, rx in enumerate((0.68, 0.8, 0.92)):
        px = x + int(rx * w)
        d.ellipse([px - 4, base - 40, px + 4, base - 32], fill=(24, 24, 28))
        d.polygon([(px - 6, base - 32), (px + 6, base - 32),
                   (px + 5, base - 8), (px - 5, base - 8)], fill=(24, 24, 28))
        d.line([(px - 4, base - 30), (px - 16, base - 24)],
               fill=(24, 24, 28), width=3)


SCENES = {
    "kyiv": scene_kyiv, "mine": scene_mine, "tunnel": scene_tunnel,
    "jet": scene_jet, "market": scene_market, "boat": scene_boat,
    "tanker": scene_tanker,
    "sarov": scene_sarov, "knesset": scene_knesset, "jobs": scene_jobs,
    "podium": scene_podium, "press": scene_press, "chip": scene_chip,
    "clinic": scene_clinic, "street": scene_street, "squad": scene_squad,
}

# ---------------------------------------------------------------- world map
# Simplified continent polygons (lon, lat), equirectangular projection.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-65, 62),
     (-55, 52), (-60, 46), (-70, 42), (-76, 35), (-81, 26), (-90, 21),
     (-97, 16), (-105, 20), (-117, 33), (-125, 40), (-125, 49),
     (-140, 60), (-158, 58), (-168, 66)],
    # Greenland
    [(-58, 64), (-45, 60), (-32, 68), (-22, 70), (-30, 76), (-55, 76),
     (-68, 74), (-58, 64)],
    # South America
    [(-79, 9), (-72, 12), (-62, 10), (-52, 5), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -52),
     (-73, -44), (-73, -30), (-70, -18), (-77, -12), (-81, -4), (-79, 9)],
    # Africa
    [(-17, 15), (-16, 21), (-10, 31), (0, 36), (10, 37), (20, 32),
     (32, 31), (43, 12), (51, 11), (48, 2), (40, -10), (36, -18),
     (32, -26), (26, -34), (18, -34), (14, -22), (12, -6), (9, 4),
     (-8, 5), (-17, 15)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (40, 68),
     (48, 68), (50, 60), (44, 48), (40, 44), (30, 46), (28, 44),
     (23, 40), (19, 42), (12, 44), (8, 44), (3, 42), (-2, 37), (-10, 36)],
    # Asia
    [(50, 60), (55, 68), (68, 73), (90, 75), (110, 77), (130, 72),
     (158, 70), (170, 66), (162, 60), (156, 51), (142, 46), (140, 40),
     (135, 35), (127, 35), (122, 31), (120, 23), (110, 20), (105, 9),
     (100, 7), (97, 16), (92, 22), (88, 22), (80, 13), (77, 8),
     (73, 16), (66, 25), (58, 25), (52, 26), (48, 30), (44, 29),
     (36, 36), (30, 36), (27, 40), (33, 42), (40, 42), (44, 46),
     (50, 52), (50, 60)],
    # SE Asia islands
    [(95, 5), (100, 7), (104, 2), (103, -3), (108, -8), (114, -9),
     (119, -10), (120, -2), (119, 1), (113, 4), (108, 6), (102, 8),
     (95, 5)],
    # Australia
    [(114, -22), (114, -30), (116, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (146, -39), (150, -37), (153, -27),
     (153, -20), (146, -19), (142, -11), (136, -12), (132, -12),
     (126, -14), (122, -17), (114, -22)],
]

MAP_LAT_TOP, MAP_LAT_BOT = 78.0, -52.0


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    for lon in range(-150, 181, 30):
        px = x + int((lon + 180) / 360 * w)
        d.line([(px, y), (px, y + h)], fill=(186, 206, 214))
    for lat in (-30, 0, 30, 60):
        py = y + int((MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * h)
        d.line([(x, py), (x + w, py)], fill=(186, 206, 214))

    def proj(lon, lat):
        px = x + int((lon + 180) / 360 * w)
        py = y + int((MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * h)
        return (px, py)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)

    f_pin = font(SANS_B, 10)
    f_lab = font(SANS_B, 9)
    # pin positions first (for collision-free label placement)
    pin_xy = {}
    for num, place, lat, lon, side in PINS:
        px, py = proj(lon, lat)
        pin_xy[num] = (px, py, place, side)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        tw = text_w(f_pin, str(num))
        d.text((px - tw / 2, py - 5), str(num), font=f_pin,
               fill=(255, 255, 255))
    # labels: hand-placed x positions (ni-20261203 lesson: auto-spread bands
    # collide in the Eurasia cluster). Leader lines connect label to pin.
    TOP_X = {10: 130, 22: 380, 1: 470, 7: 590, 4: 770}
    BOT_X = {14: 16, 9: 150, 23: 330, 36: 400, 13: 520, 8: 620,
             2: 760, 3: 880}
    for num, place, lat, lon, side in PINS:
        px, py, _, _ = pin_xy[num]
        if side == "above":
            lx = TOP_X[num]
            ly = y - 1
            d.line([(px, py - 8), (lx + text_w(f_lab, place) / 2, ly + 9)],
                   fill=(90, 80, 70), width=1)
            d.text((lx, ly), place, font=f_lab, fill=(60, 50, 40))
        else:
            lx = BOT_X[num]
            ly = y + h - 10
            d.line([(px, py + 8), (lx + text_w(f_lab, place) / 2, ly)],
                   fill=(90, 80, 70), width=1)
            d.text((lx, ly), place, font=f_lab, fill=(60, 50, 40))


# ---------------------------------------------------------------- layout
def badge(d, x, y, num, size=20):
    d.ellipse([x, y, x + size, y + size], fill=RED)
    f = font(SANS_B, size - 7)
    t = str(num)
    d.text((x + (size - text_w(f, t)) / 2, y + (size - f.size) / 2 - 1), t,
           font=f, fill=(255, 255, 255))


def tag_source(d, x, y, tag, source, max_w):
    f_tag = font(SANS_B, 9)
    f_src = font(SANS, 9)
    d.text((x, y), tag, font=f_tag, fill=RED)
    sx = x + text_w(f_tag, tag) + 6
    src = source
    while text_w(f_src, src) > max_w - (sx - x) and len(src) > 4:
        src = src[:-1]
    d.text((sx, y), src, font=f_src, fill=GREY)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261205)
    # light newsprint grain (kept minimal: ~6k dots, not the 40% byte hog)
    for _ in range(6000):
        gx, gy = rnd.randint(0, W - 1), rnd.randint(0, H - 1)
        v = rnd.randint(200, 235)
        d.point((gx, gy), fill=(v, v - 4, v - 10))

    # ---- masthead
    f_title = font(SERIF_B, 46)
    d.text((MARGIN, 8), "THE DAILY GLOBE", font=f_title, fill=INK)
    f_meta = font(SANS_B, 11)
    f_meta_r = font(SANS, 11)
    right = [
        ("42 STORIES · 8 REGIONS + GLOBAL", INK, f_meta),
        (EDITION, GREY, f_meta_r),
        (COVERAGE, RED, f_meta),
    ]
    ry = 12
    for txt, col, f in right:
        d.text((W - MARGIN - text_w(f, txt), ry), txt, font=f, fill=col)
        ry += 15
    f_date = font(SERIF_B, 20)
    d.text((MARGIN, 58), "SATURDAY, 5 DECEMBER 2026", font=f_date, fill=INK)
    f_reg = font(SANS, 10)
    d.text((MARGIN, 82), REGIONS, font=f_reg, fill=GREY)
    d.line([(MARGIN, 96), (W - MARGIN, 96)], fill=RULE, width=2)

    # ---- stat strip (6 numbers, each matches its panel)
    f_num = font(SANS_B, 30)
    f_lab = font(SANS_B, 9)
    col_w = CW // 6
    for i, (num, lab) in enumerate(STATS):
        cx = MARGIN + i * col_w
        d.text((cx + 2, 102), num, font=f_num, fill=RED)
        d.text((cx + 2, 136), lab, font=f_lab, fill=INK)
        if i:
            d.line([(cx, 104), (cx, 150)], fill=(200, 190, 175))
    d.line([(MARGIN, 156), (W - MARGIN, 156)], fill=RULE, width=2)

    # ---- big panels
    big_y, big_h = 164, 220
    big_w = (CW - 2 * 8) // 3
    f_kick = font(SANS_B, 10)
    f_head = font(SERIF_B, 21)
    f_deck = font(SANS, 11)
    f_why = font(SANS_I, 10)
    for i, (num, kicker, head, deck, why, tag, src, scene) in enumerate(BIG):
        x = MARGIN + i * (big_w + 8)
        d.rectangle([x, big_y, x + big_w, big_y + big_h], fill=PANEL_BG,
                    outline=(200, 192, 178))
        SCENES[scene](d, x + 1, big_y + 1, big_w - 2, 100)
        badge(d, x + 6, big_y + 104, num, 20)
        tx = x + 32
        d.text((tx, big_y + 108), kicker, font=f_kick, fill=RED)
        hy = draw_wrapped(d, x + 8, big_y + 128, head, f_head, big_w - 16,
                          leading=21, max_lines=2)
        dy = draw_wrapped(d, x + 8, hy + 2, deck, f_deck, big_w - 16,
                          leading=12, max_lines=1)
        wy = draw_wrapped(d, x + 8, dy + 3, why, f_why, big_w - 16,
                          leading=11, max_lines=2)
        tag_source(d, x + 8, big_y + big_h - 14, tag, src, big_w - 16)

    # ---- small panels (4 cols x 3 rows; 12th cell = tag legend)
    sm_y, sm_h = 390, 72
    sm_w = (CW - 3 * 8) // 4
    f_sh = font(SANS_B, 12)
    f_sd = font(SANS, 10)
    for row in range(3):
        for col in range(4):
            idx = row * 4 + col
            x = MARGIN + col * (sm_w + 8)
            y = sm_y + row * (sm_h + 6)
            if idx == 11:
                d.rectangle([x, y, x + sm_w, y + sm_h], fill=(238, 232, 218),
                            outline=(200, 192, 178))
                f_lh = font(SANS_B, 10)
                d.text((x + 6, y + 4), "HOW TO READ THE TAGS", font=f_lh,
                       fill=RED)
                f_lt = font(SANS, 8)
                lines = ["OFFICIAL = govt / authority statement",
                         "CONFIRMED = 2+ independent outlets",
                         "REPORTED = one outlet so far",
                         "CLAIM = attributed, not confirmed"]
                ly = y + 19
                for ln in lines:
                    d.text((x + 6, ly), ln, font=f_lt, fill=INK)
                    ly += 12
                continue
            num, head, deck, tag, src, scene = SMALL[idx]
            d.rectangle([x, y, x + sm_w, y + sm_h], fill=PANEL_BG,
                        outline=(200, 192, 178))
            SCENES[scene](d, x + 1, y + 1, 52, sm_h - 2)
            badge(d, x + 4, y + 4, num, 16)
            tx = x + 58
            tw = sm_w - 64
            hy = draw_wrapped(d, tx, y + 3, head, f_sh, tw, leading=13,
                              max_lines=2)
            dy = draw_wrapped(d, tx, hy + 1, deck, f_sd, tw, leading=11,
                              max_lines=1)
            tag_source(d, tx, y + sm_h - 13, tag, src, tw)

    # ---- map
    map_title_y = 622
    f_mt = font(SANS_B, 11)
    d.text((MARGIN, map_title_y),
           "WHERE IT HAPPENED · NUMBERS MATCH THE STORIES", font=f_mt,
           fill=INK)
    map_y, map_h = 638, 78
    draw_map(d, MARGIN, map_y, CW, map_h)
    d.rectangle([MARGIN, map_y, MARGIN + CW, map_y + map_h],
                outline=(160, 150, 130))
    f_loc = font(SANS, 10)
    loc1 = ("1 KYIV · 2 REKO DIQ · 3 NINGDE · 4 HORMUZ · 7 SAROV · "
            "8 JERUSALEM · 9 WASHINGTON")
    loc2 = ("10 SIMI VALLEY · 13 KINSHASA · 14 FORT HOOD · "
            "22 BRUSSELS · 23 CEUTA · 36 BANJUL")
    d.text((MARGIN, map_y + map_h + 4), loc1, font=f_loc, fill=INK)
    d.text((MARGIN, map_y + map_h + 17), loc2, font=f_loc, fill=INK)

    # ---- timeline
    tl_y = 744
    d.text((MARGIN, tl_y), "UTC · REPORTS PUBLISHED", font=f_mt, fill=INK)
    f_tl = font(SANS, 10)
    f_tlb = font(SANS_B, 10)
    for i, (t, txt) in enumerate(TIMELINE):
        tx = MARGIN + (i % 2) * (CW // 2)
        ty = tl_y + 15 + (i // 2) * 13
        d.text((tx, ty), t, font=f_tlb, fill=RED)
        d.text((tx + 62, ty), txt, font=f_tl, fill=INK)

    # ---- date check
    dc_y = 788
    d.text((MARGIN, dc_y), "DATE CHECK · EARLIER CONTEXT, NOT 5 DEC",
           font=f_mt, fill=RED)
    f_dc = font(SANS, 9)
    draw_wrapped(d, MARGIN, dc_y + 14, DATECHECK, f_dc, CW, leading=11,
                 max_lines=2)

    # ---- index
    ix_y = 828
    d.line([(MARGIN, ix_y - 4), (W - MARGIN, ix_y - 4)], fill=RULE, width=1)
    d.text((MARGIN, ix_y), "ALSO REPORTED ON 5 DECEMBER", font=f_mt,
           fill=INK)
    f_ix = font(SANS, 9)
    col2_x = MARGIN + CW // 2 + 6
    for i, (num, txt) in enumerate(INDEX):
        col = i // 14
        row = i % 14
        ix = MARGIN if col == 0 else col2_x
        iy = ix_y + 15 + row * 11
        d.text((ix, iy), f"{num}  {txt}", font=f_ix, fill=INK)

    # ---- footer
    f_ft = font(SANS, 9)
    d.text((MARGIN, H - 18), FOOTER, font=f_ft, fill=GREY)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    render()
    print("rendered entry.png")
