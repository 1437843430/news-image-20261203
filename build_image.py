#!/usr/bin/env python3
"""Draw the 3 December 2026 world news as one dense newspaper front page.

Reads news_data.json (44 stories, 10 regions) and writes a deterministic
1024x1024 PNG to entry.png. No network, no clock, no unseeded randomness:
the same input always produces the same bytes.
"""

import json
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "news_data.json").read_text(encoding="utf-8"))

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GOLD = (150, 105, 20)
RULE = (120, 110, 88)
OCEAN = (223, 233, 242)
LAND = (216, 201, 163)
LAND_LINE = (138, 122, 82)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill=INK, x0=0, x1=W):
    w = fnt.getlength(text)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


def speckle(draw, rng):
    for _ in range(2600):
        x = rng.randrange(W)
        y = rng.randrange(H)
        v = rng.randrange(225, 246)
        draw.point((x, y), fill=(v, v - 4, v - 14))


# ---------------------------------------------------------------- scenes

def scene_kyiv(draw, x, y, w, h):
    """Night skyline, fires and smoke over Kyiv."""
    draw.rectangle([x, y, x + w, y + h], fill=(34, 34, 46))
    for i in range(18):
        sx = x + 6 + i * 31
        sy = y + 8 + (i * 37) % 22
        draw.point((sx, sy), fill=(220, 220, 200))
    base = y + h
    heights = [0.55, 0.75, 0.47, 0.83, 0.64, 0.93, 0.51, 0.70, 0.62, 0.79,
               0.45, 0.68]
    bx = x + 4
    for frac in heights:
        bh = int(frac * h)
        bw = (w - 8) // len(heights)
        draw.rectangle([bx, base - bh, bx + bw - 2, base], fill=(16, 16, 22))
        for wy in range(base - bh + 8, base - 6, 12):
            draw.rectangle([bx + 3, wy, bx + 7, wy + 5], fill=(255, 190, 90))
        bx += bw
    for fx, fy, fr in [(0.30, 0.68, 0.26), (0.62, 0.55, 0.32),
                       (0.85, 0.74, 0.21)]:
        cx, cy, r = x + int(fx * w), base - int(fy * h), int(fr * h)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(235, 110, 30))
        draw.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
                     fill=(255, 190, 80))
    for fx, fy, fr in [(0.30, 0.28, 0.22), (0.62, 0.20, 0.28),
                       (0.85, 0.34, 0.19)]:
        cx, cy, r = x + int(fx * w), base - int(fy * h), int(fr * h)
        draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
                     fill=(120, 120, 130))


def scene_train(draw, x, y, w, h):
    """Kim's armoured train rolling home."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    draw.rectangle([x, y + int(h * 0.86), x + w, y + int(h * 0.92)],
                   fill=(90, 80, 70))
    draw.rectangle([x, y + int(h * 0.96), x + w, y + h], fill=(90, 80, 70))
    top = y + int(h * 0.28)
    bot = y + int(h * 0.82)
    cw = (w - 20) // 3
    for i in range(3):
        cx0 = x + 8 + i * cw
        draw.rectangle([cx0, top, cx0 + cw - 4, bot], fill=(150, 30, 30))
        for wx in range(cx0 + 4, cx0 + cw - 10, 11):
            draw.rectangle([wx, top + 4, wx + 7, top + 11],
                           fill=(255, 240, 180))
    r = max(3, int(h * 0.14))
    draw.ellipse([x + w - 16 - r, y + 3, x + w - 16 + r, y + 3 + 2 * r],
                 fill=(255, 210, 90))


def scene_boat(draw, x, y, w, h):
    """Capsized migrant boat on Atlantic waves."""
    draw.rectangle([x, y, x + w, y + h], fill=(38, 90, 130))
    for frac in (0.30, 0.55, 0.80):
        wy = y + int(h * frac)
        for wx in range(x, x + w, 26):
            draw.arc([wx, wy, wx + 22, wy + 10], 180, 360,
                     fill=(190, 220, 240))
    hw = int(w * 0.20)
    draw.pieslice([x + w // 2 - hw, y + h - int(h * 0.55),
                   x + w // 2 + hw, y + h + int(h * 0.30)],
                  180, 360, fill=(120, 72, 32))
    draw.ellipse([x + 10, y + h - 14, x + 22, y + h - 2],
                 outline=(255, 130, 40), width=3)
    draw.ellipse([x + w - 24, y + 4, x + w - 12, y + 16],
                 outline=(255, 130, 40), width=3)


def scene_buffett(draw, x, y, w, h):
    """Suit, tie and a rising chart."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    cx = x + 34
    draw.ellipse([cx - 13, y + 8, cx + 13, y + 34], fill=(232, 205, 180))
    draw.arc([cx - 13, y + 12, cx + 13, y + 30], 200, 340, fill=(120, 120, 120))
    draw.polygon([(cx - 22, y + h), (cx - 20, y + 40), (cx + 20, y + 40),
                  (cx + 22, y + h)], fill=(28, 42, 68))
    draw.polygon([(cx - 6, y + 40), (cx + 6, y + 40), (cx + 2, y + h - 4),
                  (cx - 2, y + h - 4)], fill=(163, 22, 33))
    bx = x + 74
    bars = [14, 22, 18, 30, 38]
    for i, bh in enumerate(bars):
        draw.rectangle([bx + i * 13, y + h - 6 - bh, bx + i * 13 + 9, y + h - 6],
                       fill=(34, 120, 70))
    draw.line([(bx - 4, y + h - 8 - 40), (bx + 62, y + h - 8 - 44)],
              fill=(163, 22, 33), width=2)


def scene_lebanon(draw, x, y, w, h):
    """Lebanon outline with incident markers and a UN document."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    poly = [(x + 18, y + 10), (x + 52, y + 6), (x + 78, y + 16), (x + 88, y + 34),
            (x + 70, y + h - 8), (x + 40, y + h - 12), (x + 22, y + 34)]
    draw.polygon(poly, fill=(216, 201, 163), outline=(138, 122, 82))
    for px, py in [(x + 44, y + 22), (x + 62, y + 40), (x + 50, y + h - 22)]:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(163, 22, 33))
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 255, 255))
    dx = x + w - 46
    draw.rectangle([dx, y + 8, dx + 38, y + h - 8], fill=(255, 255, 255),
                   outline=(90, 90, 90))
    for i in range(4):
        draw.line([(dx + 5, y + 16 + i * 8), (dx + 33, y + 16 + i * 8)],
                  fill=(120, 120, 120))
    draw.ellipse([dx + 22, y + h - 22, dx + 34, y + h - 10], outline=RED, width=2)


def scene_clipper(draw, x, y, w, h):
    """Europa Clipper slingshotting past Earth."""
    draw.rectangle([x, y, x + w, y + h], fill=(10, 12, 26))
    rng = random.Random(7)
    for _ in range(26):
        sx = x + rng.randrange(w)
        sy = y + rng.randrange(h - 14)
        draw.point((sx, sy), fill=(230, 230, 255))
    draw.ellipse([x - w // 3, y + h - 26, x + w // 3, y + h + 60], fill=(46, 110, 180))
    draw.ellipse([x - w // 3 + 8, y + h - 18, x + w // 3 - 8, y + h + 52],
                 fill=(90, 160, 220))
    cx, cy = x + w * 0.62, y + h * 0.42
    draw.rectangle([cx - 26, cy - 3, cx - 8, cy + 3], fill=(200, 170, 60))
    draw.rectangle([cx + 8, cy - 3, cx + 26, cy + 3], fill=(200, 170, 60))
    draw.rectangle([cx - 8, cy - 6, cx + 8, cy + 6], fill=(220, 220, 220))
    draw.arc([x + 10, y + 4, x + w - 6, y + h - 4], 300, 60, fill=(255, 210, 90))


SCENES = {"kyiv": scene_kyiv, "train": scene_train, "boat": scene_boat,
          "buffett": scene_buffett, "lebanon": scene_lebanon,
          "clipper": scene_clipper}


def place_scene(img, name, x, y, w, h):
    """Draw a scene clipped exactly to its panel rectangle."""
    tile = Image.new("RGB", (w, h), PAPER)
    SCENES[name](ImageDraw.Draw(tile), 0, 0, w, h)
    img.paste(tile, (x, y))


# ------------------------------------------------------------- world map

CONTINENTS = [
    [(28, 28), (60, 12), (110, 10), (150, 18), (140, 40), (120, 52),
     (100, 68), (70, 62), (45, 55), (28, 45)],
    [(165, 8), (185, 10), (182, 20), (166, 18)],
    [(150, 62), (180, 58), (200, 70), (195, 95), (170, 100), (155, 80)],
    [(300, 15), (330, 8), (350, 18), (340, 32), (315, 30), (300, 22)],
    [(300, 42), (335, 38), (355, 50), (350, 75), (325, 92), (305, 75),
     (295, 55)],
    [(350, 10), (430, 5), (500, 12), (540, 25), (520, 45), (470, 48),
     (420, 42), (380, 38), (355, 25)],
    [(470, 72), (520, 68), (535, 80), (500, 92), (475, 85)],
]


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=OCEAN)
    sx, sy = w / 576.0, h / 106.0
    for poly in CONTINENTS:
        pts = [(x + px * sx, y + py * sy) for px, py in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    num_font = font("DejaVuSans-Bold.ttf", 8)
    for label, name, fx, fy in DATA["map_places"]:
        cx, cy = x + fx * w, y + fy * h
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                     outline=(255, 255, 255))
        tw = num_font.getlength(label)
        draw.text((cx - tw / 2, cy - 5), label, font=num_font, fill=(255, 255, 255))


# ------------------------------------------------------------- layout

def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    speckle(draw, random.Random(20261203))

    mast = font("DejaVuSerif-Bold.ttf", 56)
    date_f = font("DejaVuSans-Bold.ttf", 13)
    tag_f = font("DejaVuSans-Bold.ttf", 13)
    kick_f = font("DejaVuSans-Bold.ttf", 11)
    lead_h = font("DejaVuSerif-Bold.ttf", 29)
    lead_d = font("DejaVuSerif.ttf", 14)
    small_h = font("DejaVuSerif-Bold.ttf", 17)
    small_d = font("DejaVuSans.ttf", 11)

    # masthead
    draw_center(draw, 10, DATA["masthead"], mast)
    draw_center(draw, 72, DATA["dateline"], date_f)
    draw.rectangle([24, 94, W - 24, 96], fill=INK)
    draw.rectangle([24, 98, W - 24, 99], fill=INK)
    draw.rectangle([24, 106, W - 24, 126], fill=INK)
    draw_center(draw, 109, DATA["tagline"], tag_f, fill=(255, 255, 255))

    # ---- lead row: Kyiv left, Kim + Mauritania stacked right
    ly, lh = 134, 200
    kx, kw = 24, 612
    rx, rw = 650, 350
    lead = DATA["leads"][0]
    draw.text((kx, ly), lead["kicker"], font=kick_f, fill=RED)
    lines = wrap(lead["headline"], lead_h, kw)
    ty = ly + 16
    for ln in lines:
        draw.text((kx, ty), ln, font=lead_h, fill=INK)
        ty += 33
    dlines = wrap(lead["dek"], lead_d, kw)
    for ln in dlines:
        draw.text((kx, ty), ln, font=lead_d, fill=INK)
        ty += 18
    place_scene(img, lead["scene"], kx, ly + lh - 62, kw, 62)
    draw.rectangle([kx, ly + lh - 62, kx + kw, ly + lh - 62], fill=RULE)
    draw.line([(rx - 10, ly), (rx - 10, ly + lh)], fill=RULE)

    py = ly
    ph = (lh - 8) // 2
    for lead in DATA["leads"][1:3]:
        draw.text((rx, py), lead["kicker"], font=kick_f, fill=RED)
        lines = wrap(lead["headline"], small_h, rw)
        ty = py + 15
        for ln in lines[:2]:
            draw.text((rx, ty), ln, font=small_h, fill=INK)
            ty += 20
        dlines = wrap(lead["dek"], small_d, rw)
        for ln in dlines[:2]:
            draw.text((rx, ty), ln, font=small_d, fill=INK)
            ty += 14
        place_scene(img, lead["scene"], rx, py + ph - 34, rw, 34)
        py += ph + 8
    draw.line([(24, ly + lh + 6), (W - 24, ly + lh + 6)], fill=INK)

    # ---- second row: Buffett / Lebanon / Clipper
    ry, rh = 342, 152
    pw = (W - 48 - 2 * 12) // 3
    for i, lead in enumerate(DATA["leads"][3:6]):
        px = 24 + i * (pw + 12)
        draw.text((px, ry), lead["kicker"], font=kick_f, fill=RED)
        lines = wrap(lead["headline"], small_h, pw)
        ty = ry + 15
        for ln in lines[:2]:
            draw.text((px, ty), ln, font=small_h, fill=INK)
            ty += 20
        dlines = wrap(lead["dek"], small_d, pw)
        for ln in dlines[:3]:
            draw.text((px, ty), ln, font=small_d, fill=INK)
            ty += 14
        place_scene(img, lead["scene"], px, ry + rh - 52, pw, 52)
        if i:
            draw.line([(px - 6, ry), (px - 6, ry + rh)], fill=RULE)
    draw.line([(24, ry + rh + 6), (W - 24, ry + rh + 6)], fill=INK)

    # ---- map strip
    my, mh = 508, 100
    draw_map(draw, 24, my, 576, mh)
    leg_f = font("DejaVuSans-Bold.ttf", 10)
    places = [(n, name) for n, name, _, _ in DATA["map_places"]]
    for j, (num, name) in enumerate(places):
        col, row = divmod(j, 5)
        lx = 616 + col * 192
        ly2 = my + 6 + row * 19
        draw.ellipse([lx, ly2 + 1, lx + 12, ly2 + 13], fill=RED)
        tw = leg_f.getlength(num)
        draw.text((lx + (12 - tw) / 2, ly2 + 2), num, font=leg_f,
                  fill=(255, 255, 255))
        draw.text((lx + 17, ly2 + 1), name, font=leg_f, fill=INK)
    draw.line([(24, my + mh + 6), (W - 24, my + mh + 6)], fill=INK)

    # ---- regional columns (adaptive type sizes until everything fits)
    col_y, col_h = 624, 360
    col_w = (W - 48 - 3 * 14) // 4
    head_f = font("DejaVuSans-Bold.ttf", 11)
    for h_size, d_size in [(12, 10), (11, 9)]:
        h_f = font("DejaVuSans-Bold.ttf", h_size)
        d_f = font("DejaVuSans.ttf", d_size)
        heights = []
        ok = True
        for col in DATA["columns"]:
            total = 20
            for item in col["items"]:
                hl = wrap(item["headline"], h_f, col_w)
                dl = wrap(item["dek"], d_f, col_w)
                total += len(hl) * (h_size + 3) + len(dl) * (d_size + 3) + 6
            heights.append(total)
            if total > col_h:
                ok = False
        if ok:
            break
    print("column heights:", heights, "sizes:", h_size, d_size)
    for i, col in enumerate(DATA["columns"]):
        cx = 24 + i * (col_w + 14)
        draw.text((cx, col_y), col["region"], font=head_f, fill=RED)
        draw.rectangle([cx, col_y + 15, cx + col_w, col_y + 17], fill=INK)
        iy = col_y + 24
        for item in col["items"]:
            for ln in wrap(item["headline"], h_f, col_w):
                draw.text((cx, iy), ln, font=h_f, fill=INK)
                iy += h_size + 3
            for ln in wrap(item["dek"], d_f, col_w):
                draw.text((cx, iy), ln, font=d_f, fill=(70, 70, 70))
                iy += d_size + 3
            iy += 6
        if i:
            draw.line([(cx - 7, col_y), (cx - 7, col_y + col_h)], fill=RULE)

    # ---- footer
    draw.line([(24, 990), (W - 24, 990)], fill=INK)
    foot_f = font("DejaVuSans.ttf", 10)
    draw_center(draw, 996, DATA["footer"], foot_f, fill=(70, 70, 70))

    return img


if __name__ == "__main__":
    image = build()
    image.save(HERE / "entry.png", "PNG")
    print("saved entry.png", (HERE / "entry.png").stat().st_size, "bytes")
