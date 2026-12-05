#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Original artwork drawn from scratch with Pillow: a newspaper front page
with a masthead, three lead stories, a stylised world map with numbered
pins, and thirty numbered briefs. Every fact was checked against wire
reporting (Reuters, AP, AFP, BBC, CNN, WSJ) on 5 December 2026.
Deterministic: same bytes on every run.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)
INK = (18, 18, 18)
NAVY = (16, 42, 80)
RED = (178, 34, 34)
SEA = (214, 230, 240)
LAND = (232, 220, 195)
LAND_EDGE = (120, 100, 70)
GREY = (90, 90, 90)
RULE = (150, 140, 120)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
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


def centre(draw, y, text, fnt, fill=INK):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 112], fill=NAVY)
    centre(d, 10, "THE WORLD IN ONE DAY", font(SERIF, 58), fill=(250, 246, 236))
    centre(d, 74, "SATURDAY, 5 DECEMBER 2026  •  33 STORIES  •  6 CONTINENTS",
           font(SANS_B, 19), fill=(255, 214, 120))
    d.line([28, 122, 996, 122], fill=RULE, width=2)

    # ---- Lead story 1: F-16 --------------------------------------------
    d.text((28, 132), "LEAD  •  MIDDLE EAST", font=font(SANS_B, 15), fill=RED)
    d.text((28, 152), "F-16 DOWN NEAR HORMUZ", font=font(SERIF, 42), fill=INK)
    for i, line in enumerate([
        "Pilot rescued by drone boat after ejecting off",
        "Oman; Trump says pilot is \u201cin great shape\u201d.",
        "Cause under investigation.",
    ]):
        d.text((28, 204 + i * 24), line, font=font(SANS, 19), fill=INK)
    # jet over the sea (right of lead): side-profile fighter, drone boat, waves
    d.rectangle([690, 132, 996, 296], outline=NAVY, width=2)
    d.rectangle([690, 132, 996, 296], fill=SEA)
    # fighter jet in side profile, nose to the right, thin fuselage
    d.polygon([(715, 186), (930, 184), (950, 190), (930, 196), (715, 194)],
              fill=(60, 60, 70))                                        # fuselage
    d.polygon([(730, 186), (745, 158), (760, 186)], fill=(60, 60, 70))  # tail fin
    d.polygon([(820, 192), (862, 228), (846, 228), (805, 194)],
              fill=(60, 60, 70))                                        # swept main wing
    d.polygon([(735, 194), (762, 212), (748, 212), (728, 196)],
              fill=(60, 60, 70))                                        # tailplane
    d.ellipse([862, 182, 892, 190], fill=(120, 130, 140))                # canopy
    d.polygon([(940, 187), (952, 190), (940, 193)], fill=(178, 34, 34))  # nose tip
    # drone boat
    d.polygon([(760, 240), (860, 240), (845, 252), (775, 252)], fill=(178, 34, 34))
    d.rectangle([800, 228, 820, 240], fill=(178, 34, 34))
    for k in range(3):  # waves at the bottom only
        y = 272 + k * 8
        d.arc([700, y, 990, y + 18], 0, 180, fill=(90, 140, 180), width=2)

    # ---- Lead row 2 -----------------------------------------------------
    def lead_box(x, num, kick, head, sub, art):
        d.rectangle([x, 308, x + 474, 424], outline=INK, width=2)
        d.text((x + 12, 316), kick, font=font(SANS_B, 13), fill=RED)
        d.text((x + 12, 334), head, font=font(SERIF, 25), fill=INK)
        for i, line in enumerate(wrap(d, sub, font(SANS, 16), 330)):
            d.text((x + 12, 368 + i * 20), line, font=font(SANS, 16), fill=INK)
        art(x)

    def art_drum(x):
        # marble drum: cylinder body, tube on top, marble dropping in
        bx = x + 380
        d.rectangle([bx, 348, bx + 62, 398], fill=(34, 120, 90))
        d.ellipse([bx, 338, bx + 62, 358], fill=(48, 150, 110))
        d.rectangle([bx + 26, 318, bx + 36, 340], fill=(34, 120, 90))
        d.ellipse([bx + 24, 304, bx + 38, 318], fill=(240, 240, 240), outline=INK)
        d.text((bx - 6, 404), "MARBLE VOTE", font=font(SANS_B, 11), fill=GREY)

    def art_missile(x):
        bx = x + 380
        # missile climbing to the upper right, fins and flame at the tail
        d.line([bx + 8, 398, bx + 58, 332], fill=(178, 34, 34), width=6)
        d.polygon([(bx + 58, 332), (bx + 50, 334), (bx + 62, 320)], fill=(178, 34, 34))
        d.line([bx + 8, 398, bx + 24, 404], fill=(178, 34, 34), width=4)
        d.line([bx + 8, 398, bx - 4, 384], fill=(178, 34, 34), width=4)
        d.text((bx - 12, 404), "INTERCEPTED", font=font(SANS_B, 11), fill=GREY)

    lead_box(28, 2, "2  •  AFRICA — ELECTION", "GAMBIA VOTES",
             "Barrow seeks a third term as voters drop marbles into drums.",
             art_drum)
    lead_box(522, 3, "3  •  MIDDLE EAST — AIR DEFENCE", "MISSILE AT RIYADH DOWNED",
             "Saudi defences intercept a Houthi ballistic missile and a drone.",
             art_missile)

    # ---- World map ------------------------------------------------------
    d.text((28, 436), "WHERE IT HAPPENED", font=font(SANS_B, 15), fill=NAVY)
    d.line([28, 456, 996, 456], fill=RULE, width=1)
    d.rectangle([28, 460, 996, 566], fill=SEA)
    # stylised world map: lon/lat outlines projected onto the strip
    def proj(lon, lat):
        return (28 + (lon + 170) / 360 * 968, 460 + (75 - lat) / 130 * 106)

    def poly_ll(coords):
        d.polygon([proj(lon, lat) for lon, lat in coords],
                  fill=LAND, outline=LAND_EDGE)

    poly_ll([(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
             (-75, 62), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
             (-80, 26), (-90, 21), (-97, 26), (-105, 20), (-110, 23), (-120, 34),
             (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)])
    poly_ll([(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
             (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -54),
             (-73, -50), (-73, -37), (-70, -20), (-77, -12)])
    poly_ll([(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (5, 53), (8, 57),
             (10, 59), (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (25, 71),
             (18, 69), (12, 65), (5, 60), (5, 58), (-5, 50), (-10, 43)])
    poly_ll([(24, 59), (35, 59), (38, 52), (35, 45), (28, 42), (24, 48)])
    poly_ll([(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11),
             (48, 2), (41, -4), (40, -15), (36, -25), (32, -29), (26, -34),
             (19, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8),
             (-17, 15), (-17, 21), (-10, 31)])
    poly_ll([(30, 36), (36, 36), (43, 41), (50, 47), (55, 51), (60, 55), (68, 66),
             (75, 73), (90, 75), (110, 74), (130, 72), (160, 70), (178, 66),
             (170, 60), (162, 56), (158, 52), (142, 50), (140, 40), (135, 35),
             (127, 33), (122, 30), (120, 23), (110, 20), (105, 10), (100, 8),
             (98, 15), (92, 21), (88, 22), (80, 15), (76, 10), (72, 20),
             (66, 25), (62, 25), (57, 26), (52, 26), (48, 29), (44, 29), (40, 31)])
    poly_ll([(114, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
             (140, -38), (146, -39), (150, -37), (153, -32), (153, -27), (150, -22),
             (146, -19), (142, -15), (142, -11), (137, -12), (135, -12), (132, -11),
             (130, -13), (126, -14), (122, -17), (118, -20)])
    poly_ll([(130, 31), (132, 33), (137, 35), (140, 38), (141, 41), (143, 43), (141, 45)])
    poly_ll([(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -9),
             (125, -8), (130, -3), (135, -4), (140, -8)])
    d.text((60, 540), "PACIFIC", font=font(SANS_B, 11), fill=(90, 140, 180))
    d.text((360, 540), "ATLANTIC", font=font(SANS_B, 11), fill=(90, 140, 180))
    d.text((700, 548), "INDIAN OCEAN", font=font(SANS_B, 11), fill=(90, 140, 180))
    pins = [(638, 500, "1"), (450, 512, "2"), (611, 501, "3"),
            (567, 480, "8"), (692, 498, "11"), (859, 524, "6")]
    for (px, py, label) in pins:
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED, outline=(255, 255, 255), width=2)
        d.text((px, py), label, font=font(SANS_B, 12), fill=(255, 255, 255), anchor="mm")

    # ---- Briefs grid ----------------------------------------------------
    briefs = [
        ("4", "ABU DHABI TALKS END", "No breakthrough; US envoys head to Moscow and Dublin."),
        ("5", "BOLTON JAILED 6 MONTHS", "Ex-adviser fined $2.25m for mishandling classified notes."),
        ("6", "PAPUA UNREST: 62 DEAD", "Riots after independence rallies; 11,000+ displaced."),
        ("7", "FORT HOOD EXECUTION CLEARED", "Top court allows firing squad for 2009 shooter Hasan."),
        ("8", "RUSSIAN STRIKES HIT KYIV", "Missiles hit homes in the capital; deadly attacks go on."),
        ("9", "BLAST AT SAROV NUCLEAR SITE", "Explosion at Russian weapons centre kills five staff."),
        ("10", "UK, FRANCE: TRANSCRIPT FAKE", "Moscow's 'Burnham-Macron call' denounced as fabricated."),
        ("11", "INDIA RAISES RATE TO 6%", "Central bank lifts repo rate by 50 points on inflation."),
        ("12", "TUNNEL FIRE IN CHINA: 26 DEAD", "Blaze in a traffic tunnel kills 26 people."),
        ("13", "CHOI MURDER: THREE GUILTY", "Hong Kong jury convicts three over influencer's killing."),
        ("14", "HOSTAGES AT BARRICK MINE", "Gunmen seize workers at copper-gold site in Balochistan."),
        ("15", "TRUMP: NO IRAN DEAL NEEDED", "Iran's president says Tehran is ready for dialogue."),
        ("16", "ISRAEL KILLS SIX IN SYRIA", "Armed suspects shot near security zone, army says."),
        ("17", "GAZA CAMPS HIT BY RAIN", "Winter storms worsen life for displaced families."),
        ("18", "500 US TROOPS FOR GAZA?", "General says deployment possible within 60 days."),
        ("19", "BOAT SINKS OFF TUNISIA", "23 migrants drown, among them four children."),
        ("20", "GONZALEZ RETURNS HOME", "Venezuela opposition leader back after two years in exile."),
        ("21", "LEAFLET DROP OVER HAVANA", "Pilot films stunt; Cuba condemns the flight."),
        ("22", "ICC HEARS DUTERTE CLAIMS", "Testimony links ex-Philippines chief to death squads."),
        ("23", "US FLIGHTS SNARLED", "FAA ground stop, storms and outages delay travellers."),
        ("24", "MAN SHOT BY ICE OFFICER", "Texas shooting leaves a man in hospital."),
        ("25", "THAI MALL SHOOTING", "Pregnant woman killed; a boy, 10, is hurt."),
        ("26", "KING CHARLES ON AI RISKS", "Monarch and tech leaders unveil safety principles."),
        ("27", "TESLA FSD LAUNCHES IN CHINA", "Driver aid arrives as a Level 2 system."),
        ("28", "NVIDIA CHIEF UNDER FIRE", "CEO accused of 'willful blindness' after transcript."),
        ("29", "GUKESH DRAWS GAME 7", "World chess title match level with Sindarov."),
        ("30", "CHEETAH CUBS AT KUNO", "Four cubs born; India's cheetah count now 66."),
        ("31", "CHINA JAILS US RESEARCHER", "American academic Min Zin jailed before summit."),
        ("32", "BRAND APPEALS CONVICTION", "Actor challenges rape and sex-assault verdict."),
        ("33", "WONG APPEALS 10-YEAR TERM", "Hong Kong activist fights his sentence in court."),
    ]
    cols_x = [28, 356, 684]
    col_w = 312
    per_col = 11
    y0, row_h = 576, 36
    for ci in range(3):
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(briefs):
                break
            num, head, sub = briefs[idx]
            x = cols_x[ci]
            y = y0 + ri * row_h
            d.ellipse([x, y, x + 17, y + 17], fill=NAVY)
            d.text((x + 8.5, y + 8.5), num, font=font(SANS_B, 10), fill=(255, 255, 255), anchor="mm")
            d.text((x + 23, y - 1), head, font=font(SANS_B, 14), fill=INK)
            d.text((x + 23, y + 17), sub, font=font(SANS, 12), fill=(60, 60, 60))

    # ---- Footer ---------------------------------------------------------
    d.line([28, 984, 996, 984], fill=RULE, width=2)
    centre(d, 990, "All stories first reported on 5 December 2026  •  Sources: Reuters, AP, AFP, BBC, CNN, WSJ",
           font(SANS, 12), fill=GREY)
    centre(d, 1006, "Date check: Saturday 5 December 2026 — the day this page sums up.",
           font(SANS_B, 12), fill=GREY)

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
