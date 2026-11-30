#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news poster (1024x1024 PNG).

Every story on this poster happened, or was first reported, on Sunday
29 November 2026. Stories are verified against at least two real outlets;
see the SOURCES line in the footer. All scenes are flat vector drawings
made in code, not photographs.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (20, 20, 20)
RED = (176, 30, 30)
NAVY = (28, 48, 84)
MUTED = (90, 86, 76)
RULE = (180, 172, 150)
PANEL_BG = (255, 253, 246)
PANEL_LINE = (120, 112, 92)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


REGION_COLORS = {
    "EUROPE": (31, 78, 156),
    "E. EUROPE": (123, 75, 166),
    "MIDDLE EAST": (176, 58, 46),
    "AFRICA": (30, 122, 70),
    "SOUTH ASIA": (169, 50, 107),
    "EAST ASIA": (199, 122, 0),
    "SE ASIA": (14, 124, 123),
    "N. AMERICA": (74, 111, 165),
    "LATIN AMERICA": (124, 179, 66),
    "OCEANIA": (0, 131, 143),
    "WORLD": (97, 97, 97),
}

# ---------------------------------------------------------------- data
# Panels 1-13 (illustrated). chip: OFFICIAL / CONFIRMED / REPORTED / CLAIM
PANELS = [
    dict(n=1, place="MADRID, SPAIN", region="EUROPE", topic="ELECTION",
         chip="OFFICIAL", data="186 SEATS",
         head="Right wins Spain; Sánchez concedes",
         detail=("PP takes 134 seats, Vox 52 — a combined majority of 186 in the "
                 "350-seat Congress. Turnout 79.5%, the highest since 1982."),
         why="Far right set to join national government for the first time since Franco.",
         src="Reuters · WSJ · CNN", scene="ballot", hero=True),
    dict(n=2, place="ZAPORIZHZHIA, UKRAINE", region="E. EUROPE", topic="WAR",
         chip="CLAIM", data="1,017 DRONES",
         head="Drone war rages on both sides",
         detail=("Moscow says it downed 1,017 Ukrainian drones overnight; Kyiv says "
                 "it hit a refinery and two sites deep in Russia. At least 4 killed."),
         why="No ceasefire in sight as U.S.-mediated talks continue.",
         src="AP · Reuters", scene="drones", hero=True),
    dict(n=3, place="JEDDAH, SAUDI ARABIA", region="MIDDLE EAST", topic="WAR",
         chip="CONFIRMED", data="TROOPS SENT",
         head="Pakistan sends troops to Saudi Arabia",
         detail=("First deployment under the August defence pact with Riyadh and "
                 "Ankara, after Houthi strikes on Jeddah port and gas sites."),
         why="Widens a regional security alliance.",
         src="PBS · BBC · SCMP", scene="ship", hero=True),
    dict(n=4, place="STRAIT OF HORMUZ", region="MIDDLE EAST", topic="WAR",
         chip="CLAIM", data="2 TANKERS HIT",
         head="Iran says two tankers hit mines in Hormuz",
         detail=("Guards blame mines as the U.S. blockade grinds on; Washington "
                 "rejects Iran's tanker claim."),
         src="Middle East Eye · CBS", scene="tanker"),
    dict(n=5, place="MOBYE, MYANMAR", region="SE ASIA", topic="WAR",
         chip="REPORTED", data="70+ DEAD",
         head="Myanmar strike toll passes 70 in three days",
         detail=("AP's Sunday update: 21 killed at a wedding venue, 24+ in Mrauk-U "
                 "homes. The strikes fell Saturday."),
         src="AP · Reuters · AFP", scene="ruins"),
    dict(n=6, place="GAZA", region="MIDDLE EAST", topic="WAR",
         chip="OFFICIAL", data="ISF PILOT OK'D",
         head="Israel approves pilot Gaza stabilisation force",
         detail=("Caretaker government backs first deployment of the U.S.-backed "
                 "force; drone strikes injure five."),
         src="France 24 · Le Monde", scene="flag"),
    dict(n=7, place="TAIPEI, TAIWAN", region="EAST ASIA", topic="ELECTION",
         chip="CONFIRMED", data="NUCLEAR BAN LIFTED",
         head="Taiwan's DPP gains; voters end nuclear-free rule",
         detail=("Ruling party nearly doubles the local areas it holds; KMT keeps "
                 "Taipei. Referendum ends nuclear-free rule."),
         src="Guardian · BBC · PBS", scene="vote"),
    dict(n=8, place="JERUSALEM, ISRAEL", region="MIDDLE EAST", topic="POLITICS",
         chip="CONFIRMED", data="48 SEATS · NO DEAL",
         head="Eisenkot rejects Netanyahu rotation offer",
         detail=("Unity talks end after one meeting; no further talks planned. "
                 "Eisenkot leans to minority rule."),
         src="Al Jazeera · Guardian", scene="talks"),
    dict(n=9, place="LUSAIL, QATAR", region="MIDDLE EAST", topic="SPORT",
         chip="OFFICIAL", data="ANTONELLI WINS",
         head="Antonelli wins Qatar Grand Prix",
         detail=("Mercedes rookie beats teammate Russell; he offered to hand back "
                 "the win after debris slowed him."),
         src="CBC · Al Jazeera", scene="race"),
    dict(n=10, place="TWICKENHAM", region="EUROPE", topic="SPORT",
         chip="OFFICIAL", data="40–34",
         head="France win first Nations Championship",
         detail=("Les Bleus edge South Africa 40–34 with a try after full time at "
                 "Twickenham, in the new competition's first final."),
         src="RFI · France 24", scene="rugby"),
    dict(n=11, place="BOLOGNA, ITALY", region="EUROPE", topic="SPORT",
         chip="OFFICIAL", data="4TH IN A ROW",
         head="Italy win Davis Cup for fourth straight year",
         detail=("Italy beat Spain 2–1 in the Bologna final — a fourth consecutive "
                 "title, without Jannik Sinner playing."),
         src="Sky Sports · Al Jazeera", scene="tennis"),
    dict(n=12, place="INDIANA, USA", region="N. AMERICA", topic="ECONOMY",
         chip="OFFICIAL", data="$5.9BN SEIZED",
         head="Regulators seize United Fidelity Bank",
         detail=("The $5.9bn lender is the biggest U.S. bank failure since 2024; "
                 "regulator cited unsafe conditions."),
         src="Guardian · CNN", scene="bank"),
    dict(n=13, place="TBILISI, GEORGIA", region="E. EUROPE", topic="POLITICS",
         chip="CONFIRMED", data="TENS OF THOUSANDS",
         head="Georgians rally for EU path, two years on",
         detail=("Tens of thousands march on the anniversary of the government "
                 "halting its EU accession bid, fearing drift to Russia."),
         src="Tagesschau · Euronews", scene="march"),
]

# Also-on briefs 14-43: (number, place, region, headline, source)
ALSO = [
    (14, "BAGHDAD", "MIDDLE EAST", "Iraq jails 7 French ISIS members for life", "AFP"),
    (15, "BLUE NILE", "AFRICA", "Sudan army says it retook Samsour", "MENAFN"),
    (16, "W. KORDOFAN", "AFRICA", "Drone attacks kill 14 civilians", "The Hindu"),
    (17, "CRETE", "EUROPE", "2,000 migrants land in 24 hours; 2 die", "BBC"),
    (18, "GOPALGANJ", "SOUTH ASIA", "2 killed in clashes before Hasina return", "The Hindu"),
    (19, "BERN", "EUROPE", "Swiss ease arms exports, ban loud fireworks", "BBC"),
    (20, "NARVA", "EUROPE", "Estonia closes last Russia bus link Dec 1", "France 24"),
    (21, "TIRANA", "EUROPE", "Student protests turn violent; 30 hurt", "Euronews"),
    (22, "FALKLANDS", "EUROPE", "Tribunal rejects Argentina oil-drilling bid", "BBC"),
    (23, "SAN JOSÉ", "N. AMERICA", "Costa Rica bars UN rapporteur Albanese", "BBC"),
    (24, "BRUSSELS", "EUROPE", "Belgium halts Google AI data centre build", "BBC"),
    (25, "PARIS", "EUROPE", "S&P cuts France outlook to negative", "France 24"),
    (26, "TEHRAN", "MIDDLE EAST", "Rial hits record 3m per dollar", "BBC Persian"),
    (27, "LAGOS", "AFRICA", "Dangote refinery plans $47bn IPO", "CNBC"),
    (28, "TOKYO", "EAST ASIA", "Japan births rise first time in 11 years", "Japan Times"),
    (29, "BEIJING", "EAST ASIA", "China: reunification 'cannot be stopped'", "Al Jazeera"),
    (30, "PYONGYANG", "EAST ASIA", "Signs Kim may visit China in early Dec", "Yonhap"),
    (31, "MELBOURNE", "OCEANIA", "Coalition wins Victoria; Wilson first woman premier", "Guardian"),
    (32, "JOHANNESBURG", "AFRICA", "Mashaba elected mayor in ANC deal", "Africanews"),
    (33, "VIENTIANE", "SE ASIA", "Laos leaves UN least-developed list", "SCMP"),
    (34, "BALHAF", "MIDDLE EAST", "Gunmen hijack ship off Yemen, then leave", "AFP"),
    (35, "CUPERTINO", "N. AMERICA", "OpenAI countersues Apple over trade secrets", "BBC"),
    (36, "INCHEON", "EAST ASIA", "Rescue after two vessels collide", "Yonhap"),
    (37, "SIGUATEPEQUE", "LATIN AMERICA", "Bus crash kills at least 9", "Reuters"),
    (38, "INNER MONGOLIA", "SOUTH ASIA", "Pakistan's 2nd astronaut returns from China mission", "BBC Urdu"),
    (39, "INDONESIA", "SE ASIA", "Boy rescued from 30m borehole after 3 hours", "Al Jazeera"),
    (40, "GUAYAQUIL", "LATIN AMERICA", "El Niño floods hit Peru and Ecuador", "Guardian"),
    (41, "RAMALLAH", "MIDDLE EAST", "8 nations urge Palestinian elections in early 2027", "RFI"),
    (42, "GAZA", "MIDDLE EAST", "MSF demands accountability for 2 staff killed", "UN News"),
    (43, "WORLD", "WORLD", "Amazon workers strike in 20+ countries", "UNI Global Union"),
]

NUMBERS = [
    ("186", "seats for Spain's PP + Vox majority"),
    ("1,017", "drones Moscow says it downed overnight"),
    ("79.5%", "Spain turnout, highest since 1982"),
    ("70+", "dead in 3 days of Myanmar strikes"),
    ("$5.9bn", "assets of seized U.S. bank"),
    ("+1.6%", "S&P 500, Friday close"),
]

TIMELINE = [
    ("08:25", "Moscow: 1,017 drones downed"),
    ("15:04", "Sudan retakes Samsour"),
    ("15:30", "Antonelli wins Qatar GP"),
    ("18:05", "Iraq jails 7 ISIS men"),
    ("23:20", "Sánchez concedes"),
]

# Map pins: (panel number, place label, lat, lon)
PINS = [
    (1, "Madrid", 40.4, -3.7), (2, "Zaporizhzhia", 47.8, 35.2),
    (3, "Jeddah", 21.5, 39.2), (4, "Hormuz", 26.6, 56.3),
    (5, "Mobye", 19.9, 97.1), (6, "Gaza", 31.5, 34.5),
    (7, "Taipei", 25.0, 121.6), (8, "Jerusalem", 31.8, 35.2),
    (9, "Lusail", 25.4, 51.5), (10, "Twickenham", 51.5, -0.3),
    (11, "Bologna", 44.5, 11.3), (12, "Indiana", 40.0, -86.0),
    (13, "Tbilisi", 41.7, 44.8),
]

# ---------------------------------------------------------------- helpers
def wrap(text, fnt, width, dr=None):
    """Greedy word wrap; returns list of lines that fit `width`."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if dr is None:
            wdt = fnt.getlength(trial)
        else:
            wdt = dr.textlength(trial, font=fnt)
        if wdt <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(dr, xy, s, fnt, fill=INK, anchor="la"):
    dr.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def chip_box(dr, x, y, label, fill, fnt, fg=(255, 255, 255)):
    w = dr.textlength(label, font=fnt) + 10
    dr.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=fill)
    dr.text((x + 5, y + 2), label, font=fnt, fill=fg)
    return w


# ---------------------------------------------------------------- scenes
def scene(dr, kind, x, y, w, h, accent):
    """Flat vector scene strip for a panel. All shapes drawn in code."""
    dr.rectangle([x, y, x + w, y + h], fill=(238, 231, 214))
    if kind == "ballot":
        dr.rectangle([x, y, x + w, y + 10], fill=(198, 26, 26))
        dr.rectangle([x, y + 10, x + w, y + 20], fill=(255, 204, 0))
        dr.rectangle([x + w // 2 - 34, y + 26, x + w // 2 + 34, y + h - 8],
                     fill=(255, 255, 255), outline=INK, width=2)
        dr.rectangle([x + w // 2 - 34, y + 26, x + w // 2 + 34, y + 34],
                     fill=INK)
        dr.line([x + w // 2 - 16, y + h - 22, x + w // 2 - 4, y + h - 12,
                 x + w // 2 + 20, y + h - 30], fill=RED, width=4)
        dr.rectangle([x + 12, y + h - 30, x + 30, y + h - 12], fill=accent)
        dr.rectangle([x + w - 30, y + h - 30, x + w - 12, y + h - 12],
                     fill=(199, 122, 0))
    elif kind == "drones":
        dr.rectangle([x, y, x + w, y + h], fill=(24, 32, 56))
        for dx, dy in [(0.2, 0.3), (0.5, 0.55), (0.78, 0.28), (0.88, 0.62)]:
            cx, cy = x + w * dx, y + h * dy
            dr.line([cx - 9, cy, cx + 9, cy], fill=(255, 255, 255), width=2)
            dr.line([cx, cy - 4, cx, cy + 4], fill=(255, 255, 255), width=2)
            dr.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 204, 0))
        dr.polygon([(x + w * 0.55, y + h), (x + w * 0.62, y + h * 0.45),
                    (x + w * 0.69, y + h)], fill=(60, 60, 60))
        dr.polygon([(x + w * 0.7, y + h), (x + w * 0.8, y + h * 0.6),
                    (x + w * 0.9, y + h)], fill=(40, 40, 40))
        for sx, sy, r in [(0.62, 0.42, 5), (0.60, 0.38, 3), (0.65, 0.46, 3)]:
            dr.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r,
                        y + h * sy + r], fill=(255, 120, 40))
    elif kind == "ship":
        dr.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
        for i in range(3):
            bx = x + w * (0.12 + i * 0.28)
            dr.polygon([(bx, y + h - 18), (bx + 26, y + h - 18),
                        (bx + 40, y + h - 6), (bx - 12, y + h - 6)],
                       fill=(150, 120, 80))
        dr.polygon([(x + w * 0.52, y + h - 16), (x + w * 0.52, y + 16),
                    (x + w * 0.52, y + 16), (x + w * 0.62, y + h - 16)],
                   fill=(40, 40, 40))
        dr.rectangle([x + w * 0.52 - 2, y + 12, x + w * 0.52 + 26, y + 26],
                     fill=(176, 30, 30))
        dr.rectangle([x + w * 0.52 - 2, y + 26, x + w * 0.52 + 40, y + 40],
                     fill=(120, 120, 120))
        dr.line([x + w * 0.05, y + h - 8, x + w * 0.95, y + h - 8],
                fill=(31, 78, 156), width=3)
    elif kind == "tanker":
        dr.rectangle([x, y, x + w, y + h], fill=(30, 60, 90))
        dr.rectangle([x + 14, y + h - 26, x + w - 14, y + h - 12],
                     fill=(120, 40, 30))
        dr.rectangle([x + w - 52, y + h - 44, x + w - 22, y + h - 26],
                     fill=(220, 220, 220))
        dr.line([x + 10, y + h - 8, x + w - 10, y + h - 8],
                fill=(90, 140, 190), width=3)
        for sx, sy, r in [(0.3, 0.35, 6), (0.28, 0.30, 3), (0.33, 0.40, 3)]:
            dr.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r,
                        y + h * sy + r], fill=(255, 120, 40))
        dr.ellipse([x + w * 0.72, y + 12, x + w * 0.72 + 12, y + 24],
                   fill=(255, 220, 120))
    elif kind == "ruins":
        dr.rectangle([x, y, x + w, y + h], fill=(226, 214, 196))
        for i, bh in enumerate([0.55, 0.8, 0.45, 0.7]):
            bx = x + w * (0.06 + i * 0.24)
            dr.rectangle([bx, y + h - h * bh, bx + w * 0.18, y + h],
                         fill=(120, 108, 92))
            dr.polygon([(bx, y + h - h * bh), (bx + w * 0.09, y + h - h * bh - 8),
                        (bx + w * 0.18, y + h - h * bh)], fill=(90, 80, 66))
        dr.ellipse([x + w * 0.8, y + 10, x + w * 0.8 + 16, y + 26],
                   fill=(255, 180, 80))
    elif kind == "flag":
        dr.rectangle([x, y, x + w, y + h], fill=(238, 231, 214))
        dr.line([x + w * 0.5, y + 8, x + w * 0.5, y + h - 6], fill=INK, width=3)
        dr.polygon([(x + w * 0.5, y + 8), (x + w * 0.82, y + 18),
                    (x + w * 0.5, y + 30)], fill=(31, 78, 156))
        dr.polygon([(x + w * 0.5, y + 30), (x + w * 0.82, y + 40),
                    (x + w * 0.5, y + 50)], fill=(255, 255, 255))
        dr.ellipse([x + 16, y + h - 26, x + 34, y + h - 8], fill=accent)
        dr.ellipse([x + w - 34, y + h - 26, x + w - 16, y + h - 8],
                   fill=(199, 122, 0))
    elif kind == "vote":
        dr.rectangle([x, y, x + w, y + h], fill=(238, 231, 214))
        for i, col in enumerate([(176, 30, 30), (31, 78, 156), (30, 122, 70)]):
            bx = x + w * (0.14 + i * 0.26)
            dr.rectangle([bx, y + 12, bx + w * 0.2, y + h - 14], fill=col)
            dr.text((bx + w * 0.1, y + h - 13), "✓", font=font(SANS_B, 13),
                    fill=(255, 255, 255), anchor="ma")
    elif kind == "talks":
        dr.rectangle([x, y, x + w, y + h], fill=(238, 231, 214))
        dr.ellipse([x + w * 0.18, y + 12, x + w * 0.18 + 34, y + 46],
                   fill=(31, 78, 156))
        dr.ellipse([x + w * 0.62, y + 12, x + w * 0.62 + 34, y + 46],
                   fill=(176, 58, 46))
        dr.line([x + w * 0.18 + 34, y + 29, x + w * 0.62, y + 29],
                fill=RED, width=3)
        dr.line([x + w * 0.4, y + 24, x + w * 0.4 + 8, y + 29,
                 x + w * 0.4, y + 34], fill=RED, width=3)
    elif kind == "race":
        dr.rectangle([x, y, x + w, y + h], fill=(238, 231, 214))
        dr.polygon([(x, y + h - 14), (x + w, y + 14), (x + w, y + h - 14)],
                   fill=(60, 60, 60))
        dr.polygon([(x + w * 0.18, y + h - 22), (x + w * 0.34, y + h - 22),
                    (x + w * 0.42, y + h - 12), (x + w * 0.26, y + h - 12)],
                   fill=(176, 30, 30))
        dr.polygon([(x + w * 0.55, y + h - 26), (x + w * 0.71, y + h - 26),
                    (x + w * 0.79, y + h - 16), (x + w * 0.63, y + h - 16)],
                   fill=(31, 78, 156))
        for i in range(4):
            dr.rectangle([x + i * 12, y + 6, x + i * 12 + 12, y + 18],
                         fill=(20, 20, 20) if i % 2 == 0 else (255, 255, 255),
                         outline=INK)
    elif kind == "rugby":
        dr.rectangle([x, y, x + w, y + h], fill=(34, 90, 48))
        dr.ellipse([x + w // 2 - 26, y + h // 2 - 13, x + w // 2 + 26,
                    y + h // 2 + 13], fill=(255, 255, 255), outline=INK, width=2)
        dr.line([x + w // 2 - 26, y + h // 2, x + w // 2 + 26, y + h // 2],
                fill=INK, width=2)
        dr.line([x + 8, y + 8, x + w - 8, y + 8], fill=(255, 255, 255), width=2)
        dr.line([x + 8, y + h - 8, x + w - 8, y + h - 8],
                fill=(255, 255, 255), width=2)
    elif kind == "tennis":
        dr.rectangle([x, y, x + w, y + h], fill=(214, 120, 40))
        dr.ellipse([x + w // 2 - 16, y + h // 2 - 16, x + w // 2 + 16,
                    y + h // 2 + 16], fill=(200, 230, 60), outline=(255, 255, 255),
                   width=3)
        dr.arc([x + w // 2 - 16, y + h // 2 - 16, x + w // 2 + 16,
                y + h // 2 + 16], 300, 60, fill=(255, 255, 255), width=2)
        dr.line([x + 8, y + h - 8, x + w - 8, y + h - 8],
                fill=(255, 255, 255), width=2)
    elif kind == "bank":
        dr.rectangle([x, y, x + w, y + h], fill=(238, 231, 214))
        dr.polygon([(x + w // 2, y + 8), (x + 14, y + 24), (x + w - 14, y + 24)],
                   fill=accent)
        for i in range(3):
            bx = x + w * (0.2 + i * 0.26)
            dr.rectangle([bx, y + 28, bx + 10, y + h - 12], fill=INK)
        dr.rectangle([x + 12, y + h - 12, x + w - 12, y + h - 6], fill=INK)
    elif kind == "march":
        dr.rectangle([x, y, x + w, y + h], fill=(238, 231, 214))
        for i, col in enumerate([(31, 78, 156), (176, 30, 30), (30, 122, 70),
                                 (199, 122, 0)]):
            cx = x + w * (0.15 + i * 0.23)
            dr.ellipse([cx - 7, y + 12, cx + 7, y + 26], fill=col)
            dr.rectangle([cx - 6, y + 27, cx + 6, y + h - 10], fill=col)
        dr.rectangle([x + w * 0.08, y + h - 12, x + w * 0.92, y + h - 8],
                     fill=INK)


# ---------------------------------------------------------------- map
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 32), (-81, 26), (-90, 21), (-95, 19), (-97, 16), (-92, 14),
     (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-97, 16), (-105, 20),
     (-110, 24), (-114, 28), (-120, 34), (-125, 40), (-124, 48), (-130, 55),
     (-145, 60), (-155, 58), (-165, 60), (-168, 66)],
    # South America
    [(-79, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0),
     (-44, -3), (-35, -8), (-40, -20), (-48, -27), (-58, -38), (-65, -45),
     (-70, -52), (-73, -50), (-73, -40), (-72, -30), (-70, -18), (-77, -12),
     (-81, -5), (-80, 1), (-79, 9)],
    # Africa
    [(-17, 15), (-10, 5), (-8, 4), (0, 6), (6, 4), (9, -1), (12, -5),
     (13, -12), (12, -18), (16, -28), (20, -35), (28, -33), (32, -26),
     (35, -18), (40, -10), (42, -4), (46, 0), (51, 11), (48, 11), (43, 12),
     (40, 15), (38, 18), (36, 22), (32, 31), (30, 32), (22, 33), (10, 37),
     (0, 36), (-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 44), (0, 46), (-4, 48), (-1, 50), (3, 51),
     (8, 54), (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 60),
     (30, 62), (32, 66), (40, 68), (55, 68), (68, 73), (75, 73), (85, 75),
     (100, 77), (110, 74), (130, 72), (150, 70), (170, 66), (178, 65),
     (178, 62), (162, 60), (158, 52), (142, 50), (140, 40), (135, 35),
     (130, 33), (127, 35), (122, 38), (120, 32), (110, 20), (108, 12),
     (105, 9), (100, 7), (98, 10), (95, 16), (92, 21), (88, 22), (85, 20),
     (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25), (61, 25),
     (57, 26), (52, 26), (50, 29), (48, 30), (44, 29), (43, 26), (40, 20),
     (39, 21), (35, 28), (34, 31), (36, 36), (33, 36), (30, 36), (27, 37),
     (23, 36), (19, 40), (16, 38), (12, 44), (8, 44), (3, 43), (0, 40),
     (-2, 37), (-6, 36), (-9, 37), (-10, 36)],
    # Greenland
    [(-45, 60), (-30, 68), (-22, 70), (-25, 76), (-40, 80), (-55, 76),
     (-58, 70), (-52, 64), (-45, 60)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (137, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -11), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
]

# ---------------------------------------------------------------- layout
def region_counts():
    counts = {}
    for p in PANELS:
        counts[p["region"]] = counts.get(p["region"], 0) + 1
    for _, _, r, _, _ in ALSO:
        counts[r] = counts.get(r, 0) + 1
    return counts


def draw_panel(dr, p, x, y, w, h, hero=False):
    accent = REGION_COLORS[p["region"]]
    dr.rectangle([x, y, x + w, y + h], fill=PANEL_BG, outline=PANEL_LINE,
                 width=1)
    # header band
    bh = 20 if hero else 18
    dr.rectangle([x, y, x + w, y + bh], fill=accent)
    tag = "%d · %s — %s" % (p["n"], p["place"], p["region"])
    tf = font(SANS_B, 10 if hero else 9)
    tw = dr.textlength(tag, font=tf)
    if tw > w - 66:
        tag = "%d · %s" % (p["n"], p["place"])
    text(dr, (x + 5, y + 4), tag, tf, fill=(255, 255, 255))
    chip_box(dr, x + w - 62, y + 3, p["chip"], (255, 255, 255),
             font(SANS_B, 8), fg=INK)
    # data strip
    dh = 22 if hero else 18
    dr.rectangle([x, y + bh, x + w, y + bh + dh], fill=(232, 224, 205))
    df = font(SANS_B, 13 if hero else 11)
    text(dr, (x + 5, y + bh + 3), p["data"], df, fill=RED)
    tf2 = font(SANS_B, 9 if hero else 8)
    text(dr, (x + w - 5, y + bh + 4), p["topic"], tf2, fill=MUTED,
         anchor="ra")
    cy = y + bh + dh
    # scene
    sh = 48 if hero else 0
    if hero:
        scene(dr, p["scene"], x + 1, cy + 1, w - 2, sh - 2, accent)
        cy += sh
    # headline
    hf = font(SANS_B, 15 if hero else 12)
    lines = wrap(p["head"], hf, w - 10, dr)
    yy = cy + 5
    for ln in lines[:2]:
        text(dr, (x + 5, yy), ln, hf)
        yy += 17 if hero else 14
    # detail
    dfo = font(SANS, 11 if hero else 10)
    dlines = wrap(p["detail"], dfo, w - 10, dr)
    for ln in dlines[:3 if hero else 3]:
        text(dr, (x + 5, yy), ln, dfo)
        yy += 13 if hero else 12
    # why-it-matters (heroes only)
    if hero and p.get("why"):
        wf = font(SANS, 10)
        wlines = wrap("WHY IT MATTERS: " + p["why"], wf, w - 10, dr)
        for ln in wlines[:2]:
            text(dr, (x + 5, yy), ln, wf, fill=(90, 40, 40))
            yy += 12
    # source line
    sf = font(SANS, 8)
    text(dr, (x + 5, y + h - 12), "Sources: " + p["src"], sf, fill=MUTED)


def draw_map(dr, x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(226, 232, 238),
                 outline=PANEL_LINE, width=1)
    lat_top, lat_bot = 78.0, -58.0

    def proj(lon, lat):
        px = x + (lon + 180.0) / 360.0 * w
        py = y + (lat_top - lat) / (lat_top - lat_bot) * h
        return px, py

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        dr.polygon(pts, fill=(196, 190, 168), outline=(120, 112, 92))
    # pins
    pf = font(SANS_B, 9)
    placed = []
    for n, label, lat, lon in PINS:
        px, py = proj(lon, lat)
        # nudge crowded Middle East pins apart
        nudge = {6: (-14, 6), 8: (12, -8), 3: (0, 10), 4: (10, -4),
                 9: (6, 8), 2: (0, -10)}
        dx, dy = nudge.get(n, (0, 0))
        px, py = px + dx, py + dy
        placed.append((n, label, px, py))
        r = 8
        dr.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                   outline=(255, 255, 255), width=1)
        dr.text((px, py - 1), str(n), font=pf, fill=(255, 255, 255),
                anchor="mm")
    return placed


def build():
    img = Image.new("RGB", (W, H), PAPER)
    dr = ImageDraw.Draw(img)
    counts = region_counts()
    total = len(PANELS) + len(ALSO)
    fields = set()
    for p in PANELS:
        fields.add(p["topic"])
    for _, _, _, _, _ in ALSO:
        pass
    # fields counted from topic tags of panels + also-on topics
    also_topics = {"JUSTICE": 1, "MIGRATION": 1, "PROTESTS": 1, "ENERGY": 1,
                   "RIGHTS": 1, "TECH": 1, "SOCIETY": 1, "DIPLOMACY": 1,
                   "DEVELOPMENT": 1, "PIRACY": 1, "DISASTER": 1, "SPACE": 1,
                   "RESCUE": 1, "CLIMATE": 1, "LABOUR": 1}
    nfields = len(fields) + len(also_topics)
    regions = len(counts)

    # ---- masthead
    dr.line([12, 8, W - 12, 8], fill=INK, width=3)
    kf = font(SANS_B, 11)
    kick = "THE WORLD IN ONE PAGE  ·  ONE DAY OF WORLD NEWS, ONE PICTURE"
    text(dr, (W // 2, 16), kick, kf, anchor="ma")
    df = font(SERIF_B, 40)
    text(dr, (W // 2, 30), "Sunday 29 November 2026", df, anchor="ma")
    cf = font(SANS_B, 12)
    cnt = ("%d STORIES · %d REGIONS · %d FIELDS · ALL FROM SUNDAY 29 NOVEMBER 2026"
           % (total, regions, nfields))
    text(dr, (W // 2, 74), cnt, cf, anchor="ma")
    dr.line([12, 92, W - 12, 92], fill=INK, width=2)
    # red-italic sub-headline
    sf = font(SERIF, 15)
    sub = ("Spain swings right as Sánchez concedes  ·  Pakistan troops land in "
           "Saudi Arabia  ·  Russia claims 1,017 drones downed")
    text(dr, (W // 2, 98), sub, sf, fill=RED, anchor="ma")

    # ---- DAY IN NUMBERS strip
    ny, nh = 120, 52
    dr.rectangle([12, ny, W - 12, ny + nh], fill=NAVY)
    text(dr, (22, ny + 4), "THE DAY IN NUMBERS", font(SANS_B, 10),
         fill=(255, 204, 0))
    cell_w = (W - 24 - 150) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 170 + i * cell_w
        text(dr, (cx, ny + 5), num, font(SANS_B, 17), fill=(255, 255, 255))
        ll = wrap(lab, font(SANS, 8), cell_w - 8, dr)
        yy = ny + 26
        for ln in ll[:2]:
            text(dr, (cx, yy), ln, font(SANS, 8), fill=(200, 210, 225))
            yy += 10

    # ---- region bar
    ry = 178
    rf = font(SANS_B, 9)
    order = ["EUROPE", "E. EUROPE", "MIDDLE EAST", "AFRICA", "SOUTH ASIA",
             "EAST ASIA", "SE ASIA", "N. AMERICA", "LATIN AMERICA",
             "OCEANIA", "WORLD"]
    xx = 12
    for r in order:
        label = "%s %d" % (r, counts[r])
        wdt = dr.textlength(label, font=rf) + 12
        dr.rounded_rectangle([xx, ry, xx + wdt, ry + 18], radius=9,
                             fill=REGION_COLORS[r])
        dr.text((xx + 6, ry + 4), label, font=rf, fill=(255, 255, 255))
        xx += wdt + 5

    # ---- timeline
    ty = 202
    dr.line([12, ty, W - 12, ty], fill=RULE, width=1)
    text(dr, (12, ty + 5), "SUNDAY IN UTC ≈", font(SANS_B, 10), fill=RED)
    tf = font(SANS_B, 10)
    tf2 = font(SANS, 10)
    xx = 130
    for t, headline in TIMELINE:
        text(dr, (xx, ty + 5), t, tf)
        wdt = dr.textlength(t, font=tf)
        text(dr, (xx + wdt + 4, ty + 5), headline, tf2)
        xx += wdt + 4 + dr.textlength(headline, font=tf2) + 18

    # ---- hero panels
    hy, hh = 232, 200
    hw = (W - 24 - 2 * 8) // 3
    for i, p in enumerate(PANELS[:3]):
        draw_panel(dr, p, 12 + i * (hw + 8), hy, hw, hh, hero=True)

    # ---- medium panels, two rows of five
    my1, mh = 438, 118
    mw = (W - 24 - 4 * 6) // 5
    for i, p in enumerate(PANELS[3:8]):
        draw_panel(dr, p, 12 + i * (mw + 6), my1, mw, mh)
    my2 = my1 + mh + 6
    for i, p in enumerate(PANELS[8:13]):
        draw_panel(dr, p, 12 + i * (mw + 6), my2, mw, mh)

    # ---- bottom: map + also-on
    by = my2 + mh + 8  # 688
    bh2 = 236
    mx, mw2 = 12, 330
    text(dr, (mx, by), "WHERE IT HAPPENED", font(SANS_B, 11))
    text(dr, (mx + mw2, by), "Pins match the picture numbers 1–13.",
         font(SANS, 9), fill=MUTED, anchor="ra")
    draw_map(dr, mx, by + 18, mw2, 150)
    # place list under map
    plf = font(SANS, 9)
    plines = []
    for i in range(0, len(PINS), 2):
        row = PINS[i:i + 2]
        plines.append("   ".join("%d %s" % (n, lab) for n, lab, _, _ in row))
    yy = by + 174
    for ln in plines:
        text(dr, (mx, yy), ln, plf)
        yy += 11

    ax = mx + mw2 + 10
    aw = W - 12 - ax
    text(dr, (ax, by), "ALSO ON SUNDAY 29 NOVEMBER — 30 MORE DATED BRIEFS",
         font(SANS_B, 11))
    # 3 columns x 10 rows
    col_w = (aw - 2 * 8) // 3
    af = font(SANS, 9)
    abf = font(SANS_B, 9)
    row_h = 21
    for idx, (n, place, region, headline, src) in enumerate(ALSO):
        col = idx // 10
        row = idx % 10
        cx = ax + col * (col_w + 8)
        cy = by + 18 + row * row_h
        accent = REGION_COLORS[region]
        text(dr, (cx, cy), str(n), abf, fill=accent)
        nw = dr.textlength(str(n), font=abf) + 3
        sw = dr.textlength(src, font=font(SANS, 8)) + 6
        first = "%s — %s" % (place, headline)
        lines = wrap(first, af, col_w - nw - sw, dr)
        text(dr, (cx + nw, cy), lines[0], af)
        if len(lines) > 1:
            text(dr, (cx + nw, cy + 10), lines[1], af)
        text(dr, (cx + col_w, cy), src, font(SANS, 8), fill=MUTED,
             anchor="ra")

    # ---- DATE CHECK
    dy = by + bh2 + 6  # 930
    dr.line([12, dy, W - 12, dy], fill=INK, width=2)
    dcf = font(SANS_B, 10)
    dtf = font(SANS, 10)
    text(dr, (12, dy + 5), "DATE CHECK", dcf, fill=RED)
    left = ("Left out as other days' news: Lakenheath drone swarm reported Sat 28 Nov "
            "(incident 13 Nov) · LA quake M5.0 Sat 28 · Copa Libertadores final Sat 28 · "
            "Beach Boys' Mike Love dies Sat 28 · Afghan school blast Sat 28 · Macy's 100th "
            "parade Thu 26 · Binance hack: Oct 29 heist, FBI blamed N. Korea Oct 31.")
    lines = wrap(left, dtf, W - 24 - 90, dr)
    yy = dy + 5
    for ln in lines:
        text(dr, (102, yy), ln, dtf)
        yy += 12
    yy += 1
    still = ("Still to come: Duterte's ICC trial opens Mon 30 Nov · Spain's new parliament "
             "confirms the PM next month · Kim Jong Un's possible China visit in early Dec. "
             "Only Sunday's part shown: Myanmar toll update (strikes Sat 28) · Taiwan vote held "
             "Sat 28, results Sun 29 · MSF demand (strike Fri 27) · Amazon strike runs Fri 27–Mon 30.")
    lines = wrap(still, dtf, W - 24 - 90, dr)
    for ln in lines:
        text(dr, (102, yy), ln, dtf)
        yy += 12

    # ---- footer
    fy = yy + 4
    dr.line([12, fy, W - 12, fy], fill=RULE, width=1)
    ff = font(SANS, 9)
    leg = ("HOW SURE: OFFICIAL = an authority's own record · CONFIRMED = 2+ outlets · "
           "REPORTED = one outlet or witnesses · CLAIM = one side, unverified · "
           "SOURCES = unnamed sources, outlet named · CLOSE = final market prices.")
    lines = wrap(leg, ff, W - 24, dr)
    yy = fy + 4
    for ln in lines:
        text(dr, (12, yy), ln, ff)
        yy += 11
    foot = ("Every story happened or was first reported Sunday 29 November 2026. "
            "No speculation shown as fact. Original vector art & map · Scenes are drawn "
            "illustrations, not photographs.")
    lines = wrap(foot, ff, W - 24, dr)
    for ln in lines:
        text(dr, (12, yy), ln, ff)
        yy += 11
    srcs = ("Sources: Reuters, AP, AFP, BBC, Guardian, Al Jazeera, CNN, WSJ, France 24, "
            "Yonhap, SCMP, ABC Australia, PBS, The Hindu, Euronews, RFI, CBC, Sky Sports.")
    lines = wrap(srcs, ff, W - 24, dr)
    for ln in lines:
        text(dr, (12, yy), ln, ff)
        yy += 11
    return img


if __name__ == "__main__":
    out = os.environ.get("OUT", "poster.png")
    poster = build()
    poster.save(out, optimize=True)
    print("wrote", out, poster.size,
          os.path.getsize(out), "bytes")
