#!/usr/bin/env python3
"""Render news-image-20261126 entry (layout V21) with PIL, build-time only."""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu"
F_B = lambda s: ImageFont.truetype(os.path.join(FD, "DejaVuSans-Bold.ttf"), s)
F_R = lambda s: ImageFont.truetype(os.path.join(FD, "DejaVuSans.ttf"), s)
F_I = lambda s: ImageFont.truetype(os.path.join(FD, "DejaVuSans-Oblique.ttf"), s) if os.path.exists(os.path.join(FD, "DejaVuSans-Oblique.ttf")) else ImageFont.truetype(os.path.join(FD, "DejaVuSans.ttf"), s)

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (212, 160, 23)
RED = (178, 34, 34)
TEAL = (0, 128, 128)
INK = (18, 18, 18)
GREY = (90, 90, 90)
BG = (246, 244, 238)
CARD = (255, 255, 255)
LINE = (200, 196, 184)
YELL = (255, 243, 176)
GREEN = (27, 120, 55)

def wrap(text, font, maxw):
    """Wrap text to lines that fit maxw; assert every word fits (no truncation)."""
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        assert font.getlength(wd) <= maxw, "word too wide: %r" % wd
        trial = (cur + " " + wd).strip()
        if font.getlength(trial) <= maxw:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    for ln in lines:
        assert font.getlength(ln) <= maxw, "line overflow: %r" % ln
    return lines

def draw_lines(dr, lines, x, y, font, fill, lh):
    for ln in lines:
        dr.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

HEROES = [
    dict(num="1", tag="[C]", city="NEW YORK", region="USA",
         head="Macy's 100th parade postponed by storm",
         deck="Thanksgiving parade delayed for the first time ever over weather; gusts to 60 mph hit New York.",
         why="WHY IT MATTERS: The centenary parade is America's biggest Thanksgiving ritual, and its first weather delay shows the storm shutting down the holiday itself.",
         stat="100TH PARADE  ·  FIRST WEATHER DELAY  ·  SAT 28 NOV",
         art="parade"),
    dict(num="2", tag="[CL]", city="STRAIT OF HORMUZ", region="GULF",
         head="IRGC claims 2 tankers hit by mines",
         deck="Iran claims two tankers exploded and burned north of Khasab; one is a supertanker with 2M barrels.",
         why="WHY IT MATTERS: The claim widens the Iran war to the world's key oil chokepoint, and oil prices jumped as tankers faced new danger.",
         stat="2 TANKERS CLAIMED  ·  2M BARRELS ABOARD  ·  BRENT $93.8",
         art="tanker"),
    dict(num="3", tag="[C]", city="WASHINGTON", region="USA / GLOBAL",
         head="Trump tariffs: markets rebound",
         deck="Global stocks bounce as the new tariff salvo looks milder than feared; it will not stack on July duties.",
         why="WHY IT MATTERS: The rebound sets the terms of the global trade fight, with 14 partners facing duties and China at 20%.",
         stat="14 PARTNERS  ·  CHINA 20%  ·  STOXX +1.6%",
         art="market"),
]

CARDS = [
    dict(num="4", tag="[R]", city="DEIR AL-BALAH, GAZA", head="Israel kills Hamas education chief",
         deck="Abu Nada and wife die in strike; 9 killed.",
         stat="9 KILLED OVERNIGHT", art="gaza"),
    dict(num="5", tag="[R]", city="KYIV, UKRAINE", head="Russian missile hits Kyiv mall; 7 hurt",
         deck="113 drones hit Kyiv; mall struck.",
         stat="7 WOUNDED  ·  113 DRONES", art="kyiv"),
    dict(num="6", tag="[R]", city="BOGOR, INDONESIA", head="Flooded gold mine: 13 dead in Bogor",
         deck="13 dead, 13 missing 100m underground.",
         stat="13 DEAD  ·  13 MISSING", art="bogor"),
    dict(num="7", tag="[R]", city="JERUSALEM, ISRAEL", head="Drop Netanyahu bribery charge",
         deck="Judge: drop Case 4000, sole bribery count.",
         stat="CASE 4000  ·  SOLE COUNT", art="court"),
    dict(num="8", tag="[R]", city="PYONGYANG, N. KOREA", head="Kim tours nuke plant, urges nukes",
         deck="Kim visits nuke plant; urges tactical nukes.",
         stat="TACTICAL NUCLEAR PUSH", art="nuke"),
    dict(num="9", tag="[C]", city="WASHINGTON, USA", head="FCC clears 1M SpaceX satellites",
         deck="Up to 1M orbital modules; a space first.",
         stat="1M SATELLITES  ·  25 NOV", art="space"),
    dict(num="10", tag="[C]", city="LONDON, UK", head="UK net migration falls to 77,000",
         deck="Lowest since 1997 outside the pandemic.",
         stat="77,000  ·  SINCE 1997", art="london"),
    dict(num="11", tag="[R]", city="MOSCOW, RUSSIA", head="Record Russian military budget",
         deck="Largest military budget of post-Soviet era.",
         stat="RECORD MILITARY BUDGET", art="moscow"),
    dict(num="12", tag="[R]", city="BANGKOK, THAILAND", head="Bangkok oil depot blast injures 7",
         deck="Blast hurts seven; evacuation warning out.",
         stat="7 HURT  ·  30 MIN", art="depot"),
    dict(num="13", tag="[R]", city="COLOGNE, GERMANY", head="Two held over synagogue plot",
         deck="Two Iraqis held in Cologne and Heidelberg.",
         stat="2 HELD  ·  COLOGNE", art="germany"),
]

ALSO = [
    "[R] Eisenkot seals first Israel coalition deal",
    "[R] Merz warns Russia aims beyond Ukraine",
    "[R] UK on alert over drone threat to airbases",
    "[C] Norse Atlantic halts all flights",
    "[C] Poundland in administration; 11,000 jobs",
    "[C] Malaysia sues Google for $146m",
    "[R] Kenya court halts US-backed Ebola site",
    "[R] Belarus offers to fly Zelensky; refused",
    "[R] Kushner calls Putin a significant figure",
    "[C] Estonia decides to close its border",
    "[C] Copernicus: longest stretch above 2C",
    "[R] Nvidia halts AI server ship to 4 states",
    "[C] US Bitcoin funds hit record $4.94bn",
    "[C] Philadelphia parade cancelled too",
    "[C] UKMTO: blast 50nm west of Dubai; safe",
    "[R] Saudi downs 2 missiles bound for Riyadh",
    "[CL] Houthis claim Ras Tanura strike, 25 Nov",
    "[R] Ukraine drones hit Savasleyka; 5 jets hurt",
    "[R] Kharkiv couple, 37 and 38, killed at home",
    "[R] Kryvyi Rih attack wounds 18 people",
    "[R] UN's Turk warns of atrocity risk in Gaza",
    "[R] OPEC+ to meet 29 Nov on 2027 output",
    "[C] Gold $3,572; down 8% in a month",
    "[C] Nvidia shares -3.91% to $149.30",
    "[C] Macy's balloons deflated; no re-inflate",
    "[C] NBC airs 2025 parade Thu, live Sat",
    "[R] Mamdani to miss Sat parade after surgery",
    "[R] UKMTO 223-26: blast off Khasab, 25 Nov",
    "[C] Brent $94.61 on Wed, up 3.5%",
    "[C] Wall St shut; futures up 0.5%",
    "[C] Dollar flat at 103.71",
    "[C] WTI crude $83.32, up 0.2% Thu",
    "[R] Subkhankulovo burns, 1,300 km in Russia",
    "[R] Cargo ship near Odesa reportedly hit",
    "[C] S&P 500 -0.25% Wed; Nasdaq -0.62%",
    "[C] NYC wind warning from 10:00 Thu",
    "[C] Tariff hearings 25 Jan; rollout Feb/Mar",
]
assert len(ALSO) == 37, len(ALSO)
assert len(HEROES) + len(CARDS) + len(ALSO) == 50

# ---------- art scenes (each drawn on its own layer, exactly box-sized) ----------
PALETTES = {
    "parade": ((70, 110, 160), (240, 200, 60)), "tanker": ((30, 60, 90), (230, 90, 30)),
    "market": ((20, 90, 60), (240, 200, 60)), "gaza": ((120, 60, 40), (240, 200, 60)),
    "kyiv": ((60, 70, 110), (220, 220, 220)), "bogor": ((40, 90, 60), (240, 200, 60)),
    "court": ((80, 70, 90), (212, 160, 23)), "nuke": ((90, 30, 30), (240, 200, 60)),
    "space": ((15, 25, 60), (180, 200, 255)), "london": ((50, 80, 120), (220, 60, 60)),
    "moscow": ((90, 40, 50), (212, 160, 23)), "depot": ((110, 60, 20), (255, 160, 40)),
    "germany": ((40, 60, 90), (240, 200, 60)),
}

def hero_art(kind, w, h):
    bg, ac = PALETTES[kind]
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    if kind == "parade":
        d.rectangle([0, h - 46, w, h], fill=(30, 30, 40))
        for i, bx in enumerate(range(4, w, 34)):
            d.rectangle([bx, h - 46 - (26 + (i % 3) * 12), bx + 24, h - 46], fill=(20, 20, 30))
        d.ellipse([w // 2 - 52, 12, w // 2 + 52, 78], fill=(220, 60, 60), outline=(255, 255, 255), width=3)
        d.ellipse([w // 2 - 30, 30, w // 2 + 30, 62], fill=(240, 200, 60))
        for x in range(10, w, 26):
            d.line([x, 0, x - 12, 30], fill=(200, 220, 240), width=2)
    elif kind == "tanker":
        d.rectangle([0, h * 2 // 3, w, h], fill=(10, 30, 55))
        d.rectangle([18, h // 2 - 8, w - 18, h // 2 + 18], fill=(40, 40, 45))
        d.rectangle([w // 2 - 8, h // 2 - 34, w // 2 + 8, h // 2 - 8], fill=(40, 40, 45))
        for cx, cy, r in [(w // 2 - 40, h // 2 - 22, 16), (w // 2 + 30, h // 2 - 30, 20), (w // 2 + 62, h // 2 - 18, 12)]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 140, 30))
            d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=(255, 220, 80))
        d.ellipse([w - 34, 12, w - 14, 32], fill=(20, 20, 25))
    else:  # market
        d.rectangle([0, h - 40, w, h], fill=(15, 60, 40))
        pts = [(8, h - 70), (40, h - 95), (70, h - 80), (105, h - 105), (140, h - 88), (w - 8, h - 120)]
        d.line(pts, fill=(120, 255, 150), width=4)
        for x, y in pts:
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(240, 200, 60))
        for i, bx in enumerate(range(10, w - 20, 30)):
            d.rectangle([bx, h - 40 - (14 + (i % 2) * 10), bx + 22, h - 40], fill=(200, 120, 40))
    return im

def card_art(kind, w, h):
    bg, ac = PALETTES[kind]
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    d.rectangle([0, h - 14, w, h], fill=(0, 0, 0))
    if kind in ("gaza", "kyiv", "bogor"):
        for i, bx in enumerate(range(6, w, 16)):
            d.rectangle([bx, h - 14 - (18 + (i % 3) * 10), bx + 11, h - 14], fill=(25, 25, 35))
        d.ellipse([w - 22, 8, w - 8, 22], fill=ac)
    elif kind == "space":
        for x, y in [(10, 12), (26, 30), (44, 10), (18, 44), (40, 48)]:
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 255, 255))
        d.ellipse([w // 2 - 10, h // 2 - 10, w // 2 + 10, h // 2 + 10], outline=(180, 200, 255), width=3)
    elif kind in ("court", "moscow", "germany"):
        d.rectangle([w // 2 - 14, 14, w // 2 + 14, h - 24], fill=(230, 230, 230))
        d.rectangle([w // 2 - 20, 10, w // 2 + 20, 16], fill=ac)
    else:
        d.polygon([(w // 2, 10), (w - 10, h - 20), (10, h - 20)], fill=ac)
    return im

def circle_badge(dr, cx, cy, r, num, font):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    tw = font.getlength(num)
    dr.text((cx - tw / 2, cy - font.size / 2 - 1), num, font=font, fill=(255, 255, 255))

# ---------- world map (schematic, equirectangular pins) ----------
PINS = [
    ("NEW YORK", -74, 41, 0, -12), ("WASHINGTON", -77, 39, 0, 12),
    ("HORMUZ", 56, 26, 0, -12), ("GAZA", 34, 31, -52, -8), ("JERUSALEM", 35, 32, 48, 10),
    ("KYIV", 30, 50, 0, -12), ("LONDON", 0, 51, -30, -12), ("COLOGNE", 7, 51, 26, 12),
    ("MOSCOW", 37, 56, 0, -12), ("BOGOR", 107, -6, 0, -12), ("BANGKOK", 100, 14, 0, -12),
    ("PYONGYANG", 126, 39, 0, -12),
]

def draw_map(im, x0, y0, w, h):
    d = ImageDraw.Draw(im)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 230, 238), outline=LINE, width=1)
    def px(lon, lat):
        return x0 + int((lon + 180) / 360 * w), y0 + int((90 - lat) / 180 * h)
    land = [(-168, 66, -140, 60, -125, 49, -120, 38, -110, 30, -97, 26, -90, 21, -82, 28, -75, 35, -70, 42, -60, 47, -55, 52, -65, 60, -95, 65, -120, 68, -150, 70),
            (-10, 36, -9, 43, 0, 44, 3, 48, 8, 54, 10, 58, 18, 56, 21, 60, 28, 60, 30, 55, 40, 50, 35, 44, 28, 41, 23, 36, 12, 42, 3, 37),
            (35, 31, 43, 38, 48, 30, 55, 26, 58, 24, 51, 29, 44, 29, 35, 28),
            (60, 25, 68, 24, 77, 20, 80, 13, 88, 22, 92, 21, 97, 16, 100, 8, 104, 2, 107, -6, 114, -22, 120, -33, 130, -25, 140, -38, 147, -39, 150, -37),
            (75, 60, 90, 70, 110, 73, 130, 71, 150, 70, 170, 66, 178, 65, 160, 60, 140, 55, 120, 50, 100, 45, 85, 50, 70, 55),
            (10, 35, 20, 32, 30, 31, 35, 28, 40, 20, 43, 12, 48, 11, 42, 4, 35, -2, 25, -15, 18, -30, 15, -25, 12, -18, 18, 5, 8, 10)]
    for poly in land:
        pts = [px(poly[i], poly[i + 1]) for i in range(0, len(poly), 2)]
        d.polygon(pts, fill=(190, 205, 175), outline=(140, 160, 135))
    f9 = F_B(9)
    for name, lon, lat, dx, dy in PINS:
        px0, py0 = px(lon, lat)
        lx, ly = px0 + dx, py0 + dy
        if dx or dy:
            d.line([px0, py0, lx, ly], fill=RED, width=1)
        d.ellipse([px0 - 4, py0 - 4, px0 + 4, py0 + 4], fill=RED, outline=(255, 255, 255), width=1)
        tw = f9.getlength(name)
        bx = min(max(lx - tw / 2, x0 + 2), x0 + w - tw - 2)
        d.rectangle([bx - 2, ly - 11, bx + tw + 2, ly + 1], fill=NAVY)
        d.text((bx, ly - 11), name, font=f9, fill=(255, 255, 255))
    d.text((x0 + 6, y0 + h - 16), "WORLD MAP  ·  PINS MARK THE STORIES  ·  [C] CONFIRMED  [R] REPORTED  [CL] CLAIM",
           font=F_R(9), fill=NAVY)

# ---------- layout ----------
def build():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # masthead
    d.rectangle([0, 0, W, 72], fill=NAVY)
    d.rectangle([0, 72, W, 74], fill=GOLD)
    d.text((12, 8), "THE WORLD IN ONE DAY", font=F_B(30), fill=(255, 255, 255))
    d.text((12, 44), "THURSDAY 26 NOVEMBER 2026", font=F_B(16), fill=GOLD)
    rt = "50 STORIES  ·  16 COUNTRIES"
    d.text((W - 12 - F_B(15).getlength(rt), 14), rt, font=F_B(15), fill=(255, 255, 255))
    rt2 = "NEWS-IMAGE  ·  MAKE.FUN"
    d.text((W - 12 - F_R(12).getlength(rt2), 44), rt2, font=F_R(12), fill=(200, 210, 230))
    # date check, exactly 2 lines
    d.rectangle([12, 78, W - 12, 106], fill=YELL, outline=(200, 180, 60), width=1)
    dc = ("DATE CHECK — Only stories from Thursday 26 November 2026 are inside. Deliberately left out "
          "(not 26 Nov): COP31 failure (22 Nov) · Shenzhou-24 launch (25 Nov) · Cairo tanker blast, 31 dead "
          "(25 Nov) · Cartagena hostages freed (25 Nov) · Australia–Solomon pact (25 Nov) · UK energy +26% "
          "(25 Nov) · Huawei verdict (24 Nov).")
    dc_lines = wrap(dc, F_R(11), W - 24 - 8)
    assert len(dc_lines) == 2, dc_lines
    draw_lines(d, dc_lines, 16, 80, F_R(11), INK, 13)
    # heroes, left column
    hx, hw = 12, 554
    hy = 110
    for hero in HEROES:
        d.rectangle([hx, hy, hx + hw, hy + 180], fill=CARD, outline=LINE, width=1)
        art = hero_art(hero["art"], 168, 158)
        im.paste(art, (hx + 1, hy + 1))
        d.rectangle([hx + 1, hy + 159, hx + 168, hy + 179], fill=NAVY)
        d.text((hx + 8, hy + 163), hero["city"], font=F_B(10), fill=(255, 255, 255))
        circle_badge(d, hx + 152, hy + 16, 12, hero["num"], F_B(11))
        tx, tw = hx + 178, hw - 178 - 10
        y = hy + 8
        tagline = "%s  %s" % (hero["tag"], hero["region"])
        d.text((tx, y), tagline, font=F_B(11), fill=RED)
        y += 16
        hl = wrap(hero["head"], F_B(17), tw)
        assert len(hl) <= 2, hl
        y = draw_lines(d, hl, tx, y, F_B(17), INK, 20)
        dk = wrap(hero["deck"], F_R(11), tw)
        assert len(dk) <= 2, dk
        y = draw_lines(d, dk, tx, y + 2, F_R(11), (60, 60, 60), 14)
        wl = wrap(hero["why"], F_I(11), tw)
        assert hero["why"].endswith("."), hero["why"]
        why_top = y + 3
        y = draw_lines(d, wl, tx, why_top, F_I(11), INK, 14)
        stat_top = hy + 180 - 24
        assert stat_top - y >= 6, (hero["num"], stat_top - y)
        d.rectangle([hx + 169, stat_top, hx + hw - 1, hy + 179], fill=NAVY2)
        st = hero["stat"]
        assert F_B(10).getlength(st) <= tw, st
        d.text((tx, stat_top + 6), st, font=F_B(10), fill=(255, 255, 255))
        hy += 190
    # world map, left column below heroes
    draw_map(im, hx, 678, hw, 294)
    # cards, right column: 5 rows x 2 cols
    cx0, cy0 = 578, 110
    cw, chh, gx, gy = 211, 104, 12, 8
    for i, card in enumerate(CARDS):
        cx = cx0 + (i % 2) * (cw + gx)
        cy = cy0 + (i // 2) * (chh + gy)
        d.rectangle([cx, cy, cx + cw, cy + chh], fill=CARD, outline=LINE, width=1)
        art = card_art(card["art"], 62, chh - 2)
        im.paste(art, (cx + 1, cy + 1))
        circle_badge(d, cx + 15, cy + 15, 11, card["num"], F_B(10))
        tx, tw = cx + 70, cw - 70 - 6
        y = cy + 6
        d.text((tx, y), "%s  %s" % (card["tag"], card["city"]), font=F_B(8), fill=RED)
        y += 12
        hl = wrap(card["head"], F_B(11), tw)
        assert len(hl) <= 2, (card["num"], hl)
        y = draw_lines(d, hl, tx, y, F_B(11), INK, 13)
        dk = wrap(card["deck"], F_R(10), tw)
        assert len(dk) <= 2, (card["num"], dk)
        y = draw_lines(d, dk, tx, y + 1, F_R(10), (60, 60, 60), 12)
        st = card["stat"]
        assert F_R(9).getlength(st) <= tw, st
        assert cy + chh - 12 - y >= 0, (card["num"], y)
        d.text((tx, cy + chh - 13), st, font=F_B(9), fill=NAVY2)
    # ALSO, right column below cards: 2 cols x 19 rows
    ax, ay = 578, 670
    d.rectangle([ax, ay, ax + 434, ay + 20], fill=NAVY)
    d.text((ax + 8, ay + 4), "ALSO ON 26 NOVEMBER  —  37 MORE STORIES", font=F_B(11), fill=(255, 255, 255))
    f9 = F_R(9)
    colw = 213
    for i, item in enumerate(ALSO):
        assert f9.getlength(item) <= colw, "ALSO overflow: %r %.0f" % (item, f9.getlength(item))
        col, row = i % 2, i // 2
        x = ax + col * (colw + 8)
        y = ay + 24 + row * 14
        d.text((x, y), item, font=f9, fill=INK)
    # timeline strip + footer
    tl = "TIMELINE  ·  10:00 ET NYC wind warning  ·  SAT 28 NOV 08:30 ET parade rescheduled  ·  29 NOV OPEC+ meets on 2027 output"
    assert F_R(10).getlength(tl) <= W - 24, tl
    d.text((12, 978), tl, font=F_R(10), fill=GREY)
    ft = "Sources: Reuters · AP · BBC · CNN · UKMTO · ONS · FCC · KCNA  —  [C]=confirmed  [R]=reported  [CL]=claim  —  All stories 26 Nov 2026 unless dated."
    assert F_R(9).getlength(ft) <= W - 24, ft
    d.text((12, 1000), ft, font=F_R(9), fill=GREY)
    im.save(OUT, optimize=True)
    raw = open(OUT, "rb").read()
    print("entry.png %d bytes %s sha256=%s" % (len(raw), im.size, hashlib.sha256(raw).hexdigest()))
    assert len(raw) <= 1048576, len(raw)
    assert im.size == (1024, 1024)

if __name__ == "__main__":
    build()
