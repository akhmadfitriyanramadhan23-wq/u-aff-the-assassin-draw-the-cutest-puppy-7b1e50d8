#!/usr/bin/env python3
"""Draw the Cutest Puppy — fully procedural illustration, fixed seed.

Renders one 1024x1024 PNG of a golden puppy with big glossy eyes,
floppy ears, a red polka-dot bandana and a tiny butterfly, on a warm
peachy background. Deterministic: no randomness, no network, no files.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample factor
W = H = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")

# ---------- palette ----------
CREAM_BG = (255, 243, 224)
PEACH_EDGE = (244, 205, 168)
GOLD = (232, 168, 92)          # main fur
GOLD_DARK = (203, 138, 62)
GOLD_LIGHT = (245, 201, 138)
EAR_BROWN = (176, 122, 62)
EAR_INNER = (146, 96, 48)
MUZZLE = (250, 228, 192)
NOSE = (74, 44, 30)
EYE_DARK = (46, 31, 22)
PINK = (244, 150, 158)
BLUSH = (248, 170, 165)
TONGUE = (240, 130, 140)
BANDANA = (224, 84, 74)
BANDANA_DARK = (198, 62, 54)
WHITE = (255, 255, 255)

img = Image.new("RGB", (W, H), CREAM_BG)
d = ImageDraw.Draw(img, "RGBA")


def xy(x, y):
    return (x * S, y * S)


def ellipse(cx, cy, rx, ry, fill=None, outline=None, width=1):
    d.ellipse([xy(cx - rx, cy - ry), xy(cx + rx, cy + ry)],
              fill=fill, outline=outline, width=width * S)


def circle(cx, cy, r, fill=None, outline=None, width=1):
    ellipse(cx, cy, r, r, fill, outline, width)


def poly(points, fill=None, outline=None, width=1):
    d.polygon([xy(x, y) for x, y in points], fill=fill,
              outline=outline, width=width * S)


def line(points, fill, width):
    d.line([xy(x, y) for x, y in points], fill=fill, width=width * S,
           joint="curve")


def arc(bbox, start, end, fill, width):
    d.arc([xy(bbox[0], bbox[1]), xy(bbox[2], bbox[3])], start, end,
          fill=fill, width=width * S)


def heart(cx, cy, s, fill):
    """Small heart centred at (cx, cy), size s (half-width)."""
    pts = []
    for t in range(0, 361, 4):
        a = math.radians(t)
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((cx + x * s / 16.0, cy - y * s / 16.0))
    poly(pts, fill=fill)


# ---------- background: radial warm gradient + soft dots ----------
grad = Image.new("L", (1, H))
# vertical soft gradient is cheap; radial glow added via overlay
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(900, 0, -6):
    a = int(10 * (1 - r / 900.0) ** 2)
    gd.ellipse([(512 - r) * S, (470 - r) * S, (512 + r) * S, (470 + r) * S],
               fill=(255, 250, 235, a))
img = Image.alpha_composite(img.convert("RGBA"), glow)
d = ImageDraw.Draw(img, "RGBA")

# soft polka dots in the background
for (x, y, r, a) in [(150, 180, 26, 26), (880, 150, 20, 22), (120, 620, 18, 20),
                     (910, 560, 24, 24), (210, 900, 22, 18), (830, 890, 18, 18),
                     (90, 350, 14, 16), (940, 330, 15, 16), (512, 90, 16, 14)]:
    circle(x, y, r, fill=(255, 255, 255, a))

# floating hearts, soft pink
for (x, y, s, a) in [(170, 300, 26, 70), (860, 300, 22, 60), (120, 760, 20, 55),
                     (905, 760, 24, 65), (300, 120, 18, 50), (730, 105, 16, 45)]:
    heart(x, y, s, fill=BLUSH + (a,))

# ---------- soft ground shadow ----------
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.ellipse([(512 - 330) * S, (920) * S, (512 + 330) * S, (1000) * S],
           fill=(190, 130, 70, 60))
shadow = shadow.filter(ImageFilter.GaussianBlur(18 * S))
img = Image.alpha_composite(img, shadow)
d = ImageDraw.Draw(img, "RGBA")

# ---------- body / chest ----------
ellipse(512, 880, 320, 210, fill=GOLD)
ellipse(512, 880, 320, 210, fill=None, outline=GOLD_DARK + (90,), width=3)
# chest patch (lighter belly fur)
ellipse(512, 900, 210, 150, fill=GOLD_LIGHT)

# ---------- ears (floppy, drawn on rotated layers) ----------
def make_ear(side):
    """side: -1 left, +1 right. Returns RGBA layer already rotated."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    # long floppy ear shape, hanging down beside the head
    cx = 512 + side * 235
    ld.ellipse([(cx - 78) * S, (300) * S, (cx + 78) * S, (660) * S],
               fill=EAR_BROWN)
    ld.ellipse([(cx - 52) * S, (330) * S, (cx + 52) * S, (620) * S],
               fill=EAR_INNER)
    # ear tip tuft
    ld.ellipse([(cx - 62) * S, (560) * S, (cx + 62) * S, (680) * S],
               fill=EAR_BROWN)
    return layer.rotate(side * -14, center=((512 + side * 235) * S, 470 * S),
                        resample=Image.BICUBIC)


img = Image.alpha_composite(img, make_ear(-1))
img = Image.alpha_composite(img, make_ear(1))
d = ImageDraw.Draw(img, "RGBA")

# ---------- head ----------
ellipse(512, 440, 240, 225, fill=GOLD)
ellipse(512, 440, 240, 225, fill=None, outline=GOLD_DARK + (70,), width=3)
# (no forehead patch — the clean golden head reads best)
# single soft curl on top of the head
arc((486, 196, 540, 248), 180, 360, fill=GOLD_DARK, width=7)

# ---------- muzzle ----------
ellipse(512, 560, 155, 100, fill=MUZZLE)
ellipse(512, 560, 155, 100, fill=None, outline=GOLD_DARK + (50,), width=2)

# ---------- eyes: big, glossy, round ----------
def eye(cx, cy):
    # soft eye socket shading
    circle(cx, cy, 62, fill=GOLD_LIGHT + (140,))
    circle(cx, cy, 54, fill=EYE_DARK)
    # iris warmth: dark brown with amber ring
    circle(cx, cy, 46, fill=(84, 52, 28))
    circle(cx, cy, 38, fill=EYE_DARK)
    # big glossy highlight
    circle(cx - 16, cy - 18, 17, fill=WHITE)
    circle(cx + 14, cy + 16, 7, fill=(255, 255, 255, 220))
    # sparkle
    poly([(cx - 16, cy - 42), (cx - 10, cy - 30), (cx - 16, cy - 18),
          (cx - 22, cy - 30)], fill=(255, 255, 255, 200))

eye(398, 415)
eye(626, 415)

# eyelashes: three tiny strokes at the outer upper corner of each eye
for (cx, cy, sgn) in [(398, 415, -1), (626, 415, 1)]:
    ox = cx + sgn * 46
    for i, (dx, dy, ln) in enumerate([(0, -8, 12), (10, -14, 13), (20, -16, 11)]):
        x0 = ox + sgn * dx
        y0 = cy - 40 + dy
        line([(x0, y0), (x0 + sgn * 7, y0 - ln)], fill=NOSE, width=4)
# eyebrows: soft raised arcs
arc((356, 336, 440, 392), 205, 335, fill=GOLD_DARK, width=6)
arc((584, 336, 668, 392), 205, 335, fill=GOLD_DARK, width=6)

# ---------- blush cheeks ----------
ellipse(322, 545, 42, 26, fill=BLUSH + (150,))
ellipse(702, 545, 42, 26, fill=BLUSH + (150,))

# ---------- nose ----------
# rounded triangle nose with shine
poly([(512, 478), (462, 508), (472, 548), (552, 548), (562, 508)],
     fill=NOSE)
ellipse(512, 512, 52, 34, fill=NOSE)
circle(492, 500, 12, fill=(255, 255, 255, 110))

# ---------- mouth + tongue ----------
# philtrum line down from nose
line([(512, 548), (512, 578)], fill=NOSE, width=5)
# smile curves
arc((448, 556, 512, 622), 10, 170, fill=NOSE, width=5)
arc((512, 556, 576, 622), 10, 170, fill=NOSE, width=5)
# tiny pink tongue peeking out, centred
tongue = Image.new("RGBA", (W, H), (0, 0, 0, 0))
td = ImageDraw.Draw(tongue)
td.rounded_rectangle([(478) * S, (585) * S, (546) * S, (655) * S],
                     radius=34 * S, fill=TONGUE)
td.line([(512 * S, 600 * S), (512 * S, 640 * S)], fill=(214, 96, 108),
        width=4 * S)
img = Image.alpha_composite(img, tongue)
d = ImageDraw.Draw(img, "RGBA")

# ---------- bandana ----------
# neck band: red triangle with knot and polka dots
poly([(300, 690), (724, 690), (512, 830)], fill=BANDANA)
poly([(300, 690), (724, 690), (512, 830)], outline=BANDANA_DARK, width=3)
# bandana knot
circle(512, 700, 34, fill=BANDANA_DARK)
circle(512, 700, 24, fill=BANDANA)
# polka dots on the bandana
for (x, y) in [(400, 730), (470, 760), (560, 755), (625, 725),
               (512, 790), (440, 700), (585, 700)]:
    circle(x, y, 9, fill=WHITE)

# ---------- paws ----------
def paw(cx, cy):
    ellipse(cx, cy, 92, 58, fill=GOLD_LIGHT)
    ellipse(cx, cy, 92, 58, fill=None, outline=GOLD_DARK + (80,), width=3)
    # toe lines
    for dx in (-32, 0, 32):
        line([(cx + dx, cy - 8), (cx + dx, cy + 34)], fill=GOLD_DARK, width=4)

paw(360, 952)
paw(664, 952)

# ---------- butterfly on the nose-side (charm detail) ----------
def butterfly(cx, cy, s, flip=1):
    # wings
    for sgn in (-1, 1):
        wx = cx + sgn * 26 * flip
        ellipse(wx, cy - 12, 24, 30, fill=(168, 200, 245, 235))
        ellipse(wx + sgn * 8, cy + 22, 17, 20, fill=(245, 178, 205, 235))
    # body
    ellipse(cx, cy, 6, 20, fill=(70, 55, 80))
    # antennae
    arc((cx - 14, cy - 46, cx + 6, cy - 10), 300, 60, fill=(70, 55, 80), width=3)
    arc((cx - 6, cy - 46, cx + 14, cy - 10), 120, 240, fill=(70, 55, 80), width=3)

butterfly(800, 235, 1)

# ---------- vignette ----------
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
for r in range(720, 420, -4):
    a = int(26 * ((r - 420) / 300.0) ** 2)
    vd.ellipse([(512 - r) * S, (512 - r) * S, (512 + r) * S, (512 + r) * S],
               outline=a, width=6 * S)
vig = vig.filter(ImageFilter.GaussianBlur(30 * S))
dark = Image.new("RGBA", (W, H), (120, 70, 30, 255))
img = Image.composite(dark, img, vig)
img = img.convert("RGB")

# ---------- downscale + save ----------
img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
