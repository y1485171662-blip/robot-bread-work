#!/usr/bin/env python3
"""A friendly robot trying to bake bread: one original picture.

Procedural Pillow illustration, no assets, no text in the image.
Writes entry.png (1024x1024) into $MAKEFUN_OUTPUT_DIR (default /output).
"""
import math
import os
import random

from PIL import Image, ImageDraw

S = 2
W = H = 1024
INK = (58, 38, 34)
CREAM = (255, 243, 214)
WALL = (250, 224, 178)
WALL_D = (238, 196, 142)
FLOOR = (176, 116, 72)
FLOOR_D = (140, 88, 52)
TEAL = (52, 152, 154)
TEAL_D = (34, 110, 116)
MINT = (196, 238, 226)
STEEL = (216, 224, 228)
STEEL_D = (148, 162, 170)
RED = (216, 84, 66)
YELLOW = (255, 196, 72)
BREAD = (222, 150, 72)
BREAD_D = (178, 104, 44)
CRUST = (150, 82, 34)
WHITE = (255, 252, 246)
FLOUR = (255, 250, 238)

random.seed(7)
img = Image.new("RGB", (W * S, H * S), WALL)
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return [x * S for x in v]


def rect(b, fill, outline=None, width=1, radius=0):
    if radius:
        d.rounded_rectangle(sc(b), radius=radius * S, fill=fill,
                            outline=outline, width=width * S)
    else:
        d.rectangle(sc(b), fill=fill, outline=outline, width=width * S)


def ell(b, fill, outline=None, width=1):
    d.ellipse(sc(b), fill=fill, outline=outline, width=width * S)


def line(pts, fill, width=4):
    d.line([(x * S, y * S) for x, y in pts], fill=fill,
           width=width * S, joint="curve")


def poly(pts, fill, outline=None, width=1):
    p = [(x * S, y * S) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=width * S, joint="curve")


def curve(pts, fill, width):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(len(P) - 3):
        for t in [j / 16 for j in range(16)]:
            x = 0.5 * ((2 * P[i + 1][0]) + (-P[i][0] + P[i + 2][0]) * t +
                       (2 * P[i][0] - 5 * P[i + 1][0] + 4 * P[i + 2][0] - P[i + 3][0]) * t * t +
                       (-P[i][0] + 3 * P[i + 1][0] - 3 * P[i + 2][0] + P[i + 3][0]) * t ** 3)
            y = 0.5 * ((2 * P[i + 1][1]) + (-P[i][1] + P[i + 2][1]) * t +
                       (2 * P[i][1] - 5 * P[i + 1][1] + 4 * P[i + 2][1] - P[i + 3][1]) * t * t +
                       (-P[i][1] + 3 * P[i + 1][1] - 3 * P[i + 2][1] + P[i + 3][1]) * t ** 3)
            out.append((x, y))
    out.append(pts[-1])
    line(out, fill, width)


def puff(cx, cy, r, alpha=200):
    for dx, dy, rr in [(-0.6, 0.1, 0.55), (0, -0.25, 0.75), (0.6, 0.1, 0.55), (0, 0.25, 0.6)]:
        ell([cx + dx * r - rr * r, cy + dy * r - rr * r * 0.7,
             cx + dx * r + rr * r, cy + dy * r + rr * r * 0.7],
            FLOUR + (alpha,))


def build():
    # ---- warm kitchen wall + floor ----
    for y in range(0, 720, 8):
        t = y / 720
        c = tuple(int(a + (b - a) * t) for a, b in zip(WALL, WALL_D))
        rect([0, y, 1024, y + 8], c)
    rect([0, 720, 1024, 1024], FLOOR)
    for i, y in enumerate(range(752, 1024, 46)):
        line([(0, y), (1024, y)], FLOOR_D, 4)
        for x in range((i % 3) * 160, 1024, 320):
            line([(x, y), (x, y + 46)], FLOOR_D, 3)
    # checkered rug under the baker
    for ix in range(6):
        for iy in range(2):
            x0, y0 = 212 + ix * 100, 884 + iy * 62
            poly([(x0, y0), (x0 + 100, y0), (x0 + 84, y0 + 62), (x0 - 16, y0 + 62)],
                 RED if (ix + iy) % 2 else CREAM)

    # window with morning light (left)
    rect([64, 72, 330, 392], (255, 236, 180), INK, 6, 12)
    ell([120, 116, 226, 222], YELLOW, INK, 4)
    for cx, cy in [(262, 140), (150, 300), (272, 318)]:
        puff(cx, cy, 34, 230)
    line([(197, 72), (197, 392)], INK, 6)
    line([(64, 232), (330, 232)], INK, 6)
    poly([(64, 72), (122, 72), (100, 392), (64, 392)], TEAL, INK, 4)
    poly([(330, 72), (272, 72), (294, 392), (330, 392)], TEAL, INK, 4)

    # shelf with jars (right, shapes only, no labels)
    rect([676, 208, 972, 228], FLOOR_D, INK, 4, 6)
    for x, h, col in [(700, 96, RED), (786, 124, TEAL), (876, 84, YELLOW)]:
        rect([x, 208 - h, x + 64, 208], col, INK, 5, 10)
        rect([x - 4, 208 - h - 18, x + 68, 208 - h + 4], STEEL_D, INK, 4, 6)
        ell([x + 12, 208 - h + 22, x + 34, 208 - h + 58], WHITE + (120,))
    # hanging utensils
    line([(700, 300), (972, 300)], INK, 5)
    for x in (736, 824, 912):
        line([(x, 300), (x, 344)], INK, 5)
    ell([712, 344, 760, 404], STEEL, INK, 5)          # ladle
    rect([812, 344, 836, 428], FLOOR_D, INK, 4, 8)   # rolling pin handle
    rect([788, 366, 860, 406], BREAD, INK, 4, 18)    # rolling pin
    poly([(884, 344), (940, 344), (928, 412), (896, 412)], STEEL, INK, 5)  # whisk-ish
    for dx in (-14, 0, 14):
        line([(912, 350), (912 + dx, 406)], STEEL_D, 4)

    # oven with a second, even sadder loaf inside (right)
    rect([724, 560, 976, 884], STEEL, INK, 7, 18)
    rect([724, 560, 976, 628], STEEL_D, INK, 5, 18)
    for x in (772, 850, 928):
        ell([x - 20, 574, x + 20, 614], INK)
        line([(x, 594), (x + 12, 582)], YELLOW, 6)
    rect([756, 652, 944, 812], (74, 44, 40), INK, 6, 14)
    ell([800, 724, 900, 780], (120, 70, 36))          # burnt loaf silhouette
    puff(850, 700, 40, 130)                            # smoke
    rect([756, 828, 944, 852], INK, None, 1, 10)       # handle

    # counter with flour sack + mixing bowl (left)
    rect([40, 640, 330, 672], FLOOR_D, INK, 5, 8)
    rect([64, 672, 306, 884], TEAL_D, INK, 6, 10)
    line([(64, 778), (306, 778)], INK, 5)
    ell([168, 706, 202, 740], YELLOW, INK, 4)
    ell([168, 812, 202, 846], YELLOW, INK, 4)
    # flour sack, tipped, spilling
    poly([(92, 640), (104, 528), (196, 512), (216, 640)], CREAM, INK, 6)
    poly([(104, 528), (196, 512), (188, 552), (112, 564)], WHITE, INK, 4)
    ell([128, 574, 182, 622], FLOUR, STEEL_D, 3)
    puff(238, 628, 52, 220)
    puff(300, 646, 36, 200)
    # mixing bowl with dough blob escaping
    poly([(228, 596), (336, 596), (318, 652), (246, 652)], RED, INK, 6)
    ell([240, 566, 324, 606], FLOUR, INK, 4)
    ell([292, 540, 340, 584], FLOUR, INK, 4)

    # ================= the tiny earnest robot =================
    cx = 512
    # soft shadow + flour footprints
    ell([cx - 190, 880, cx + 190, 946], (90, 50, 30, 110))
    for x, y in [(392, 952), (452, 978), (584, 966), (648, 940)]:
        ell([x - 22, y - 10, x + 22, y + 10], FLOUR + (170,))

    # legs: stubby, one foot up on tiptoe with effort
    rect([cx - 96, 792, cx - 40, 878], STEEL_D, INK, 6, 16)
    rect([cx + 44, 792, cx + 100, 862], STEEL_D, INK, 6, 16)
    ell([cx - 118, 862, cx - 16, 906], RED, INK, 6)    # shoe
    ell([cx + 30, 846, cx + 132, 890], RED, INK, 6)    # tiptoe shoe

    # round belly body with apron
    ell([cx - 168, 548, cx + 168, 828], TEAL, INK, 8)
    ell([cx - 168, 548, cx + 168, 828], None, TEAL_D, 3)
    poly([(cx - 104, 620), (cx + 104, 620), (cx + 128, 800), (cx - 128, 800)],
         WHITE, INK, 6)                                # apron
    rect([cx - 104, 596, cx + 104, 628], RED, INK, 5, 10)  # apron strap band
    # apron pocket with a spoon poking out
    rect([cx - 52, 716, cx + 52, 786], MINT, INK, 5, 12)
    line([(cx + 26, 720), (cx + 58, 664)], STEEL_D, 9)
    ell([cx + 44, 636, cx + 82, 680], STEEL, INK, 4)
    # chest gauge + heart light
    ell([cx - 34, 640, cx + 34, 708], CREAM, INK, 5)
    line([(cx, 674), (cx + 20, 654)], RED, 7)
    ell([cx - 8, 666, cx + 8, 682], INK)
    # flour dusting all over the apron
    for _ in range(46):
        x = cx + random.randint(-118, 118)
        y = random.randint(628, 796)
        r = random.randint(4, 13)
        ell([x - r, y - r // 2, x + r, y + r // 2], FLOUR + (190,))

    # arms raised high, holding the loaf overhead like a trophy
    curve([(cx - 148, 624), (cx - 238, 540), (cx - 196, 420)], TEAL_D, 44)
    curve([(cx + 148, 624), (cx + 238, 540), (cx + 196, 420)], TEAL_D, 44)
    curve([(cx - 148, 624), (cx - 238, 540), (cx - 196, 420)], TEAL, 30)
    curve([(cx + 148, 624), (cx + 238, 540), (cx + 196, 420)], TEAL, 30)
    # oven mitts
    ell([cx - 244, 372, cx - 148, 452], RED, INK, 6)
    ell([cx + 148, 372, cx + 244, 452], RED, INK, 6)
    for sgn in (-1, 1):
        for i in range(3):
            line([(cx + sgn * (168 + i * 26), 386), (cx + sgn * (168 + i * 26), 438)],
                 WHITE, 5)

    # ---- the hilariously lopsided sourdough loaf ----
    # big dome leaning left, small sad bump on the right, held overhead
    loaf = [(cx - 196, 404), (cx - 214, 322), (cx - 168, 252), (cx - 84, 214),
            (cx + 6, 222), (cx + 62, 262), (cx + 96, 300), (cx + 168, 318),
            (cx + 196, 362), (cx + 182, 404)]
    poly(loaf, BREAD, INK, 8)
    # darker crust cap on the big side
    poly([(cx - 196, 404), (cx - 214, 322), (cx - 168, 252), (cx - 84, 214),
          (cx + 6, 222), (cx + 30, 258), (cx - 60, 268), (cx - 140, 300),
          (cx - 158, 404)], BREAD_D)
    # scoring slashes, uneven like everything else
    for x0, y0, x1, y1 in [(-150, 292, -96, 262), (-104, 332, -44, 300),
                           (-52, 366, 6, 336), (66, 330, 116, 356)]:
        curve([(cx + x0, y0), (cx + (x0 + x1) // 2, (y0 + y1) // 2 - 10),
               (cx + x1, y1)], CREAM, 13)
        curve([(cx + x0, y0), (cx + (x0 + x1) // 2, (y0 + y1) // 2 - 10),
               (cx + x1, y1)], CRUST, 5)
    # toasted bottom edge so the loaf reads as held, not floating
    line([(cx - 188, 398), (cx + 174, 398)], CRUST, 10)
    # flour dusting + steam curls of triumph
    for _ in range(30):
        x = cx + random.randint(-180, 170)
        y = random.randint(240, 392)
        r = random.randint(3, 10)
        ell([x - r, y - r // 2, x + r, y + r // 2], FLOUR + (170,))
    for x in (cx - 120, cx - 10, cx + 104):
        curve([(x, 196), (x - 26, 156), (x + 22, 122), (x - 8, 84)], WHITE, 13)
    # sparkles around the loaf
    for x, y, r in [(cx - 262, 268, 20), (cx + 258, 240, 24), (cx + 236, 420, 16),
                    (cx - 250, 452, 15)]:
        poly([(x, y - r), (x + r // 3, y - r // 3), (x + r, y), (x + r // 3, y + r // 3),
              (x, y + r), (x - r // 3, y + r // 3), (x - r, y), (x - r // 3, y - r // 3)],
             YELLOW, INK, 3)

    # head: round, flour-dusted, beaming up at the loaf
    ell([cx - 128, 402, cx + 128, 606], STEEL, INK, 8)
    rect([cx - 128, 486, cx + 128, 606], STEEL)         # square off lower head
    ell([cx - 128, 402, cx + 128, 606], None, INK, 8)
    # face screen
    rect([cx - 96, 440, cx + 96, 566], (44, 52, 66), INK, 6, 34)
    # happy closed-arc eyes looking up
    curve([(cx - 66, 492), (cx - 44, 466), (cx - 22, 492)], MINT, 11)
    curve([(cx + 22, 492), (cx + 44, 466), (cx + 66, 492)], MINT, 11)
    # open proud grin
    poly([(cx - 38, 514), (cx + 38, 514), (cx + 24, 552), (cx - 24, 552)], WHITE, INK, 4)
    line([(cx - 38, 514), (cx + 38, 514)], INK, 5)
    # rosy cheeks
    ell([cx - 88, 508, cx - 52, 538], (255, 150, 140, 200))
    ell([cx + 52, 508, cx + 88, 538], (255, 150, 140, 200))
    # ear knobs + antenna with a cherry on top
    ell([cx - 152, 478, cx - 116, 530], RED, INK, 6)
    ell([cx + 116, 478, cx + 152, 530], RED, INK, 6)
    line([(cx, 404), (cx, 356)], STEEL_D, 10)
    ell([cx - 22, 322, cx + 22, 366], RED, INK, 5)
    curve([(cx + 4, 326), (cx + 30, 306), (cx + 52, 310)], TEAL_D, 7)
    # chef hat squashed sideways by the loaf's glory
    ell([cx - 104, 372, cx + 30, 436], WHITE, INK, 6)
    ell([cx - 128, 392, cx - 30, 448], WHITE, INK, 6)
    rect([cx - 118, 424, cx + 6, 452], WHITE, INK, 5, 8)
    # flour on the head
    for _ in range(22):
        x = cx + random.randint(-116, 116)
        y = random.randint(408, 596)
        r = random.randint(3, 10)
        ell([x - r, y - r // 2, x + r, y + r // 2], FLOUR + (150,))

    # flour puffs drifting in the air
    puff(180, 470, 44, 150)
    puff(852, 492, 50, 150)
    puff(300, 150, 36, 120)

    # vignette
    for i in range(26):
        a = int(80 * (1 - i / 26))
        d.rectangle([i * S, i * S, (1024 - i) * S, (1024 - i) * S],
                    outline=(70, 40, 20, a), width=S)


def main():
    build()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.resize((W, H), Image.LANCZOS).save(
        os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
