"""A friendly little robot trying hard to bake bread.

Wordless 1024x1024 image drawn entirely with Pillow primitives.
Writes /output/entry.png
"""
import math
import os
import random

from PIL import Image, ImageDraw

W = H = 1024
OUT = "/output/entry.png"

# palette
INK = (62, 44, 36)
WALL_TOP = (255, 238, 205)
WALL_BOT = (255, 214, 165)
FLOOR = (196, 132, 84)
FLOOR_D = (168, 104, 64)
CREAM = (255, 250, 238)
TEAL = (64, 178, 176)
TEAL_D = (38, 128, 130)
TEAL_L = (150, 226, 220)
CORAL = (244, 114, 92)
YELLOW = (255, 196, 64)
BREAD = (232, 164, 82)
BREAD_D = (184, 108, 48)
BREAD_L = (250, 205, 130)
STEEL = (112, 124, 140)
STEEL_D = (72, 82, 98)
FIRE = (255, 138, 42)
FIRE_Y = (255, 205, 72)


def rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


def ellipse(d, box, **kw):
    d.ellipse(box, **kw)


def main():
    random.seed(7)
    img = Image.new("RGB", (W, H), WALL_TOP)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- wall gradient ----
    for y in range(760):
        t = y / 760
        c = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)

    # wall tiles (subtle grid)
    for x in range(0, W + 1, 128):
        d.line([(x, 0), (x, 760)], fill=(255, 255, 255, 55), width=3)
    for y in range(0, 761, 128):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 55), width=3)

    # ---- floor ----
    d.rectangle([0, 760, W, H], fill=FLOOR)
    for i, y in enumerate(range(792, H, 58)):
        d.line([(0, y), (W, y)], fill=FLOOR_D, width=4)
    for x in range(-200, W + 200, 180):
        d.line([(x, 760), (x - 90, H)], fill=(180, 116, 70), width=4)
    # rug
    ellipse(d, [150, 862, 700, 992], fill=(214, 92, 78))
    ellipse(d, [185, 880, 665, 974], fill=(240, 140, 108))
    ellipse(d, [230, 896, 620, 958], fill=(250, 190, 130))

    # ---- window with sun (top left) ----
    rr(d, [64, 64, 330, 330], 28, fill=(168, 224, 240), outline=INK, width=8)
    d.line([(197, 64), (197, 330)], fill=INK, width=7)
    d.line([(64, 197), (330, 197)], fill=INK, width=7)
    ellipse(d, [92, 92, 168, 168], fill=YELLOW, outline=(232, 160, 32), width=5)
    for cx, cy, s in [(250, 120, 1.0), (130, 262, 0.8)]:
        for dx, dy, r in [(-38, 8, 30), (0, -12, 40), (40, 8, 30)]:
            ellipse(d, [cx + dx * s - r * s, cy + dy * s - r * s,
                        cx + dx * s + r * s, cy + dy * s + r * s], fill=(255, 255, 255, 235))
    # little plant on sill
    d.polygon([(268, 330), (322, 330), (310, 374), (280, 374)], fill=CORAL, outline=INK)
    for ang in (-50, -20, 15, 45):
        ex = 295 + 44 * math.sin(math.radians(ang))
        ey = 330 - 52 * math.cos(math.radians(ang))
        d.line([(295, 332), (ex, ey)], fill=(62, 150, 82), width=7)
        ellipse(d, [ex - 16, ey - 16, ex + 16, ey + 16], fill=(86, 186, 104), outline=(52, 128, 70), width=3)

    # ---- shelf with jars (top right) ----
    rr(d, [640, 196, 968, 222], 8, fill=(150, 96, 58), outline=INK, width=5)
    jar_cols = [(250, 205, 130), (244, 160, 150), (170, 216, 170)]
    for i, col in enumerate(jar_cols):
        x = 672 + i * 104
        rr(d, [x, 96, x + 76, 196], 16, fill=col, outline=INK, width=5)
        rr(d, [x + 8, 78, x + 68, 100], 8, fill=STEEL_D, outline=INK, width=4)
        ellipse(d, [x + 22, 126, x + 54, 164], fill=(255, 255, 255, 120))

    # hanging utensils
    for x in (700, 790, 880):
        d.line([(x, 250), (x, 300)], fill=STEEL_D, width=6)
    ellipse(d, [672, 300, 728, 372], fill=STEEL, outline=INK, width=5)          # ladle
    rr(d, [772, 300, 808, 386], 14, fill=(214, 164, 102), outline=INK, width=5)  # spatula
    ellipse(d, [852, 300, 908, 386], outline=STEEL_D, width=7)                  # whisk-ish ring
    d.line([(880, 306), (880, 380)], fill=STEEL_D, width=4)
    d.line([(862, 322), (898, 364)], fill=STEEL_D, width=4)
    d.line([(898, 322), (862, 364)], fill=STEEL_D, width=4)

    # ---- oven (right) ----
    ox0, oy0, ox1, oy1 = 636, 470, 972, 900
    ellipse(d, [ox0 + 10, oy1 - 18, ox1 - 10, oy1 + 34], fill=(0, 0, 0, 45))
    rr(d, [ox0, oy0, ox1, oy1], 34, fill=STEEL, outline=INK, width=8)
    rr(d, [ox0 + 18, oy0 + 18, ox1 - 18, oy0 + 92], 20, fill=STEEL_D)
    for i in range(4):
        cx = ox0 + 62 + i * 74
        ellipse(d, [cx - 22, oy0 + 32, cx + 22, oy0 + 76], fill=CREAM, outline=INK, width=5)
        d.line([(cx, oy0 + 54), (cx + 13, oy0 + 40)], fill=CORAL, width=6)
    # oven window with fire + bread inside
    rr(d, [ox0 + 42, oy0 + 128, ox1 - 42, oy0 + 330], 26, fill=(58, 34, 28), outline=INK, width=8)
    rr(d, [ox0 + 58, oy0 + 144, ox1 - 58, oy0 + 314], 20, fill=(96, 44, 26))
    for fx in range(ox0 + 86, ox1 - 70, 44):
        fh = random.randint(46, 84)
        d.polygon([(fx - 20, oy0 + 314), (fx, oy0 + 314 - fh), (fx + 20, oy0 + 314)], fill=FIRE)
        d.polygon([(fx - 10, oy0 + 314), (fx, oy0 + 314 - fh * 0.55), (fx + 10, oy0 + 314)], fill=FIRE_Y)
    # loaf silhouette inside oven
    ellipse(d, [ox0 + 108, oy0 + 196, ox1 - 108, oy0 + 282], fill=BREAD, outline=BREAD_D, width=6)
    for sx in (ox0 + 150, ox0 + 196, ox0 + 242):
        d.arc([sx - 18, oy0 + 204, sx + 18, oy0 + 244], 200, 340, fill=BREAD_D, width=6)
    # handle + lower drawer
    rr(d, [ox0 + 52, oy0 + 348, ox1 - 52, oy0 + 374], 13, fill=STEEL_D, outline=INK, width=4)
    rr(d, [ox0 + 36, oy1 - 64, ox1 - 36, oy1 - 22], 12, fill=(92, 104, 120), outline=INK, width=4)
    # heat waves above oven
    for wx in (712, 804, 896):
        pts = [(wx + 16 * math.sin((y - 380) / 22.0), y) for y in range(452, 372, -8)]
        d.line(pts, fill=(244, 140, 90, 200), width=8)

    # ---- counter (left) ----
    ellipse(d, [40, 838, 430, 890], fill=(0, 0, 0, 40))
    rr(d, [56, 640, 420, 858], 18, fill=(170, 112, 70), outline=INK, width=7)
    rr(d, [40, 612, 436, 652], 14, fill=(214, 164, 102), outline=INK, width=7)
    for cx in (140, 322):
        rr(d, [cx - 66, 684, cx + 66, 820], 12, outline=(128, 80, 48), width=6)
        ellipse(d, [cx - 10, 742, cx + 10, 762], fill=YELLOW, outline=INK, width=4)
    # rolling pin on counter
    rr(d, [96, 574, 300, 612], 19, fill=(232, 190, 132), outline=INK, width=6)
    rr(d, [66, 584, 100, 602], 9, fill=CORAL, outline=INK, width=4)
    rr(d, [296, 584, 330, 602], 9, fill=CORAL, outline=INK, width=4)
    # bowl of dough
    d.pieslice([316, 520, 436, 640], 0, 180, fill=TEAL, outline=INK, width=6)
    ellipse(d, [330, 532, 422, 580], fill=(252, 230, 190), outline=BREAD_D, width=4)
    ellipse(d, [356, 512, 404, 556], fill=(252, 238, 205), outline=BREAD_D, width=4)
    # eggs
    for ex, ey in [(118, 596), (152, 604)]:
        ellipse(d, [ex - 17, ey - 22, ex + 17, ey + 22], fill=CREAM, outline=INK, width=4)

    # ---- flour sack (spilled, bottom left) ----
    ellipse(d, [52, 884, 300, 962], fill=(0, 0, 0, 40))
    d.polygon([(92, 792), (208, 792), (232, 932), (70, 932)], fill=(238, 222, 190), outline=INK)
    d.line([(92, 792), (208, 792), (232, 932), (70, 932), (92, 792)], fill=INK, width=7, joint="curve")
    rr(d, [86, 764, 214, 800], 14, fill=(214, 192, 150), outline=INK, width=6)
    ellipse(d, [108, 742, 196, 782], fill=(255, 252, 244), outline=(210, 196, 170), width=4)
    # wheat stalk motif on sack (no words)
    d.line([(150, 906), (150, 830)], fill=(196, 148, 64), width=6)
    for i in range(4):
        yy = 842 + i * 16
        d.line([(150, yy), (126, yy - 18)], fill=(196, 148, 64), width=6)
        d.line([(150, yy), (174, yy - 18)], fill=(196, 148, 64), width=6)
        ellipse(d, [114, yy - 30, 134, yy - 8], fill=YELLOW, outline=(196, 148, 64), width=3)
        ellipse(d, [166, yy - 30, 186, yy - 8], fill=YELLOW, outline=(196, 148, 64), width=3)
    # spilled flour pile + footprints of flour
    ellipse(d, [196, 908, 356, 962], fill=(255, 252, 244))
    ellipse(d, [240, 890, 330, 934], fill=(255, 255, 250))
    for fx, fy in [(392, 936), (452, 958), (512, 940)]:
        ellipse(d, [fx - 22, fy - 10, fx + 22, fy + 10], fill=(255, 252, 244, 210))

    # ============================================================
    # ROBOT (center, holding a tray of crooked bread)
    # ============================================================
    cx = 478
    # shadow
    ellipse(d, [cx - 150, 884, cx + 160, 946], fill=(0, 0, 0, 50))

    # legs / feet (one stepping toward oven)
    rr(d, [cx - 92, 796, cx - 34, 884], 20, fill=TEAL_D, outline=INK, width=6)
    rr(d, [cx + 40, 796, cx + 98, 868], 20, fill=TEAL_D, outline=INK, width=6)
    ellipse(d, [cx - 122, 868, cx - 8, 912], fill=CORAL, outline=INK, width=6)
    ellipse(d, [cx + 34, 850, cx + 152, 894], fill=CORAL, outline=INK, width=6)
    # flour dust on feet
    ellipse(d, [cx - 104, 872, cx - 52, 892], fill=(255, 255, 255, 200))
    ellipse(d, [cx + 78, 854, cx + 128, 872], fill=(255, 255, 255, 200))

    # body
    rr(d, [cx - 128, 560, cx + 128, 812], 56, fill=TEAL, outline=INK, width=8)
    rr(d, [cx - 128, 560, cx + 128, 640], 56, fill=TEAL_L)
    d.rectangle([cx - 128, 600, cx + 128, 640], fill=TEAL_L)
    d.line([(cx - 128, 640), (cx + 128, 640)], fill=INK, width=5)
    # apron
    d.polygon([(cx - 86, 648), (cx + 86, 648), (cx + 102, 800), (cx - 102, 800)],
              fill=CREAM, outline=INK)
    d.line([(cx - 86, 648), (cx + 86, 648), (cx + 102, 800), (cx - 102, 800), (cx - 86, 648)],
           fill=INK, width=6, joint="curve")
    rr(d, [cx - 46, 726, cx + 46, 786], 14, outline=(214, 170, 120), width=6)  # pocket
    # heart on apron
    hx, hy, s = cx, 690, 26
    d.polygon([(hx, hy + s), (hx - s, hy - s * 0.2), (hx + s, hy - s * 0.2)], fill=CORAL)
    ellipse(d, [hx - s, hy - s * 0.85, hx, hy + s * 0.15], fill=CORAL)
    ellipse(d, [hx, hy - s * 0.85, hx + s, hy + s * 0.15], fill=CORAL)
    # flour smudges on apron
    for fx, fy, fr in [(cx - 70, 770, 20), (cx + 66, 700, 15), (cx - 30, 800, 13)]:
        ellipse(d, [fx - fr, fy - fr * 0.6, fx + fr, fy + fr * 0.6], fill=(255, 255, 255, 190))
    # chest light
    ellipse(d, [cx - 16, 588, cx + 16, 620], fill=YELLOW, outline=INK, width=5)

    # arms reaching forward to tray
    d.line([(cx - 118, 616), (cx - 196, 690), (cx - 150, 736)], fill=TEAL_D, width=44, joint="curve")
    d.line([(cx + 118, 616), (cx + 206, 682), (cx + 164, 728)], fill=TEAL_D, width=44, joint="curve")
    d.line([(cx - 118, 616), (cx - 196, 690), (cx - 150, 736)], fill=TEAL, width=30, joint="curve")
    d.line([(cx + 118, 616), (cx + 206, 682), (cx + 164, 728)], fill=TEAL, width=30, joint="curve")

    # oven mitts
    for mx, my in [(cx - 150, 742), (cx + 164, 734)]:
        ellipse(d, [mx - 40, my - 34, mx + 40, my + 40], fill=CORAL, outline=INK, width=6)
        ellipse(d, [mx - 14, my - 46, mx + 22, my - 10], fill=CORAL, outline=INK, width=5)

    # tray
    rr(d, [cx - 196, 712, cx + 210, 748], 16, fill=STEEL, outline=INK, width=7)
    rr(d, [cx - 196, 712, cx + 210, 728], 8, fill=(170, 182, 198))

    # crooked bread loaves on tray (lopsided, proud of it)
    # big lopsided loaf leaning left
    d.polygon([(cx - 168, 714), (cx - 158, 646), (cx - 96, 612), (cx - 30, 630),
               (cx - 14, 714)], fill=BREAD, outline=BREAD_D)
    d.line([(cx - 168, 714), (cx - 158, 646), (cx - 96, 612), (cx - 30, 630),
            (cx - 14, 714)], fill=BREAD_D, width=7, joint="curve")
    ellipse(d, [cx - 150, 624, cx - 56, 676], fill=BREAD_L)
    for sx, sy in [(cx - 128, 642), (cx - 88, 632)]:
        d.arc([sx - 20, sy - 14, sx + 20, sy + 22], 200, 345, fill=BREAD_D, width=7)
    # small round bun, a bit squashed
    ellipse(d, [cx + 6, 648, cx + 96, 718], fill=BREAD, outline=BREAD_D, width=7)
    ellipse(d, [cx + 22, 656, cx + 76, 688], fill=BREAD_L)
    d.arc([cx + 32, 664, cx + 72, 696], 205, 340, fill=BREAD_D, width=6)
    # croissant-ish twist, extra crooked
    for i, (dx, dy, r) in enumerate([(118, 692, 30), (150, 676, 36), (182, 694, 27)]):
        ellipse(d, [cx + dx - r, dy - r * 0.78, cx + dx + r, dy + r * 0.78],
                fill=BREAD if i != 1 else BREAD_L, outline=BREAD_D, width=6)
    # steam curls over bread
    for sx in (cx - 96, cx + 48, cx + 152):
        pts = [(sx + 14 * math.sin((y - 560) / 20.0), y) for y in range(606, 528, -8)]
        d.line(pts, fill=(255, 255, 255, 225), width=9)

    # neck
    rr(d, [cx - 34, 528, cx + 34, 572], 10, fill=STEEL_D, outline=INK, width=5)

    # head
    rr(d, [cx - 142, 300, cx + 142, 540], 64, fill=CREAM, outline=INK, width=8)
    # ear caps
    ellipse(d, [cx - 172, 398, cx - 118, 472], fill=CORAL, outline=INK, width=6)
    ellipse(d, [cx + 118, 398, cx + 172, 472], fill=CORAL, outline=INK, width=6)
    ellipse(d, [cx - 156, 418, cx - 134, 452], fill=YELLOW)
    ellipse(d, [cx + 134, 418, cx + 156, 452], fill=YELLOW)
    # face screen
    rr(d, [cx - 112, 348, cx + 112, 506], 48, fill=(44, 58, 72), outline=INK, width=6)
    # happy closed-arc eyes (proud + concentrating)
    d.arc([cx - 84, 396, cx - 28, 452], 180, 360, fill=(140, 240, 230), width=11)
    d.arc([cx + 28, 396, cx + 84, 452], 180, 360, fill=(140, 240, 230), width=11)
    # determined brows
    d.line([(cx - 84, 388), (cx - 34, 398)], fill=(140, 240, 230), width=9)
    d.line([(cx + 84, 388), (cx + 34, 398)], fill=(140, 240, 230), width=9)
    # open smile
    d.pieslice([cx - 34, 438, cx + 34, 500], 0, 180, fill=(255, 150, 130))
    d.arc([cx - 34, 438, cx + 34, 500], 0, 180, fill=(140, 240, 230), width=8)
    # cheeks
    ellipse(d, [cx - 104, 448, cx - 62, 478], fill=(244, 130, 130, 200))
    ellipse(d, [cx + 62, 448, cx + 104, 478], fill=(244, 130, 130, 200))
    # flour dust on head
    ellipse(d, [cx + 66, 314, cx + 128, 352], fill=(255, 255, 255, 215))
    ellipse(d, [cx - 132, 470, cx - 88, 502], fill=(255, 255, 255, 180))

    # chef hat (tilted, floury)
    hat = Image.new("RGBA", (360, 240), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hat)
    for hx2, hy2, r in [(110, 108, 72), (180, 78, 86), (252, 108, 72), (180, 128, 80)]:
        hd.ellipse([hx2 - r, hy2 - r, hx2 + r, hy2 + r], fill=CREAM, outline=INK, width=7)
    hd.rounded_rectangle([88, 140, 274, 206], radius=18, fill=CREAM, outline=INK, width=7)
    hd.ellipse([196, 52, 262, 96], fill=(255, 255, 255, 220))
    hat = hat.rotate(9, resample=Image.BICUBIC, expand=True)
    img.paste(hat, (cx - hat.width // 2 + 14, 118), hat)
    d = ImageDraw.Draw(img, "RGBA")

    # antenna peeking beside hat with a tiny wheat
    d.line([(cx + 128, 330), (cx + 168, 262)], fill=STEEL_D, width=8)
    ellipse(d, [cx + 150, 232, cx + 188, 270], fill=YELLOW, outline=INK, width=5)

    # sweat drop of effort flying off (trying hard!)
    sx, sy = cx - 178, 356
    d.polygon([(sx, sy - 34), (sx - 20, sy + 16), (sx + 20, sy + 16)],
               fill=(120, 205, 245), outline=(70, 150, 205))
    ellipse(d, [sx - 21, sy - 2, sx + 21, sy + 38],
            fill=(120, 205, 245), outline=(70, 150, 205), width=4)
    ellipse(d, [sx - 10, sy + 8, sx + 2, sy + 24], fill=(220, 245, 255))

    # floating flour puffs + sparkles of effort
    for fx, fy, fr in [(250, 470, 26), (716, 430, 20), (330, 392, 16), (668, 560, 15)]:
        for dx, dy, r in [(-fr, 6, fr * 0.7), (0, -8, fr), (fr, 6, fr * 0.7)]:
            ellipse(d, [fx + dx - r, fy + dy - r, fx + dx + r, fy + dy + r],
                    fill=(255, 255, 255, 190))
    for sx, sy, s in [(238, 300, 20), (742, 330, 16), (392, 180, 14)]:
        d.polygon([(sx, sy - s), (sx + s * 0.28, sy - s * 0.28), (sx + s, sy),
                   (sx + s * 0.28, sy + s * 0.28), (sx, sy + s),
                   (sx - s * 0.28, sy + s * 0.28), (sx - s, sy),
                   (sx - s * 0.28, sy - s * 0.28)], fill=YELLOW, outline=(232, 160, 32))

    # scattered flour dots on floor
    for _ in range(60):
        fx, fy = random.randint(30, 994), random.randint(780, 1000)
        r = random.randint(2, 6)
        ellipse(d, [fx - r, fy - r, fx + r, fy + r], fill=(255, 255, 255, 130))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.width}x{img.height} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
