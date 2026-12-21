"""Render entry.png: the exact second rain starts on fresh laundry.

Scene: sun still shining on the left half of the yard, one dark cloud
parked precisely over the clothesline on the right. The first fat drops
have just spotted the white shirt. The owner, empty basket in hand,
stares up at the sky in betrayal.
"""
from PIL import Image, ImageDraw, ImageFont
import math, random

W = H = 1024
img = Image.new("RGB", (W, H), (135, 206, 250))
d = ImageDraw.Draw(img, "RGBA")
random.seed(21)

# --- sky: sunny left, storm right, hard diagonal boundary over the line
for x in range(W):
    t = x / W
    # blend from bright blue to grey-blue
    r = int(120 + (95 - 120) * t)
    g = int(200 + (115 - 200) * t)
    b = int(250 + (140 - 250) * t)
    d.line([(x, 0), (x, 760)], fill=(r, g, b))

# sun, top-left, smug
sx, sy, sr = 150, 140, 78
for a in range(0, 360, 30):
    x1 = sx + (sr + 18) * math.cos(math.radians(a))
    y1 = sy + (sr + 18) * math.sin(math.radians(a))
    x2 = sx + (sr + 52) * math.cos(math.radians(a))
    y2 = sy + (sr + 52) * math.sin(math.radians(a))
    d.line([(x1, y1), (x2, y2)], fill=(255, 190, 40), width=14)
d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 215, 60), outline=(240, 170, 30), width=6)
# sun face: sunglasses, unbothered
d.rounded_rectangle([sx - 52, sy - 26, sx - 6, sy + 8], 10, fill=(40, 40, 50))
d.rounded_rectangle([sx + 6, sy - 26, sx + 52, sy + 8], 10, fill=(40, 40, 50))
d.line([(sx - 6, sy - 14), (sx + 6, sy - 14)], fill=(40, 40, 50), width=7)
d.arc([sx - 30, sy + 6, sx + 34, sy + 52], 15, 150, fill=(160, 100, 20), width=7)

# the one dark cloud, parked exactly over the laundry
cloud = (74, 84, 105)
for cx, cy, cr in [(560, 150, 95), (660, 115, 120), (770, 140, 105), (865, 165, 80), (650, 185, 95), (770, 195, 85)]:
    d.ellipse([cx - cr, cy - cr * 0.72, cx + cr, cy + cr * 0.72], fill=cloud)
d.rounded_rectangle([500, 150, 930, 235], 40, fill=cloud)
# cloud's guilty side-eye, looking down at the shirt
d.ellipse([672, 148, 720, 196], fill=(255, 255, 255))
d.ellipse([726, 148, 774, 196], fill=(255, 255, 255))
d.ellipse([688, 168, 710, 190], fill=(30, 30, 40))
d.ellipse([742, 168, 764, 190], fill=(30, 30, 40))
d.arc([688, 196, 752, 232], 200, 330, fill=(40, 48, 64), width=6)

# --- ground
d.rectangle([0, 760, W, H], fill=(96, 176, 92))
d.rectangle([0, 760, W, 786], fill=(78, 156, 76))
for _ in range(240):
    gx, gy = random.randint(0, W), random.randint(790, H - 6)
    d.line([(gx, gy), (gx + random.randint(-4, 4), gy - random.randint(8, 18))],
           fill=(70, 150, 70), width=3)
# dry grass left, first dark wet spots right
for _ in range(26):
    gx, gy = random.randint(560, 1000), random.randint(800, 990)
    d.ellipse([gx - 16, gy - 5, gx + 16, gy + 5], fill=(60, 120, 70, 160))

# --- clothesline between two posts
post = (120, 82, 50)
d.rectangle([86, 380, 112, 800], fill=post)
d.rectangle([916, 380, 942, 800], fill=post)
d.rectangle([60, 368, 138, 392], fill=post)
d.rectangle([890, 368, 968, 392], fill=post)
# sagging line
pts = []
for x in range(99, 930, 10):
    sag = 26 * math.sin(math.pi * (x - 99) / 831)
    pts.append((x, 392 + sag))
d.line(pts, fill=(60, 60, 70), width=5)

def line_y(x):
    return 392 + 26 * math.sin(math.pi * (x - 99) / 831)

def pin(x, y):
    d.rounded_rectangle([x - 7, y - 16, x + 7, y + 22], 4, fill=(245, 180, 60), outline=(180, 120, 30), width=2)

def shirt(cx, top, w, h, color, stripe=None):
    # body
    d.rounded_rectangle([cx - w // 2, top + 34, cx + w // 2, top + h], 14, fill=color, outline=(0, 0, 0, 60), width=3)
    # sleeves
    d.polygon([(cx - w // 2, top + 40), (cx - w // 2 - 52, top + 92), (cx - w // 2 - 18, top + 128), (cx - w // 2 + 4, top + 96)], fill=color, outline=(0, 0, 0, 60))
    d.polygon([(cx + w // 2, top + 40), (cx + w // 2 + 52, top + 92), (cx + w // 2 + 18, top + 128), (cx + w // 2 - 4, top + 96)], fill=color, outline=(0, 0, 0, 60))
    # collar
    d.arc([cx - 34, top + 18, cx + 34, top + 66], 0, 180, fill=(0, 0, 0, 90), width=5)
    if stripe:
        for i, yy in enumerate(range(top + 92, top + h - 18, 44)):
            d.rectangle([cx - w // 2 + 4, yy, cx + w // 2 - 4, yy + 16], fill=stripe)
    pin(cx - w // 2 + 18, line_y(cx - w // 2 + 18))
    pin(cx + w // 2 - 18, line_y(cx + w // 2 - 18))

def pants(cx, top, w, h, color):
    d.rectangle([cx - w // 2, top, cx + w // 2, top + 34], fill=color, outline=(0, 0, 0, 60), width=3)
    d.polygon([(cx - w // 2, top + 34), (cx - 8, top + 34), (cx - 16, top + h), (cx - w // 2 + 6, top + h)], fill=color, outline=(0, 0, 0, 60))
    d.polygon([(cx + 8, top + 34), (cx + w // 2, top + 34), (cx + w // 2 - 6, top + h), (cx + 16, top + h)], fill=color, outline=(0, 0, 0, 60))
    pin(cx - w // 2 + 16, line_y(cx - w // 2 + 16))
    pin(cx + w // 2 - 16, line_y(cx + w // 2 - 16))

def towel(cx, top, w, h, color):
    d.rounded_rectangle([cx - w // 2, top, cx + w // 2, top + h], 8, fill=color, outline=(0, 0, 0, 60), width=3)
    d.rectangle([cx - w // 2 + 4, top + h - 42, cx + w // 2 - 4, top + h - 26], fill=(255, 255, 255, 140))
    pin(cx - w // 2 + 16, line_y(cx - w // 2 + 16))
    pin(cx + w // 2 - 16, line_y(cx + w // 2 - 16))

# laundry: bright and dry on the left, the white shirt under the cloud
shirt(255, int(line_y(255)) + 6, 150, 215, (255, 105, 120), stripe=(255, 255, 255))
pants(445, int(line_y(445)) + 8, 130, 250, (70, 110, 200))
shirt(650, int(line_y(650)) + 6, 165, 230, (252, 252, 250))
towel(835, int(line_y(835)) + 8, 125, 200, (255, 205, 70))

# first fat drops: only over the right half, biggest on the white shirt
drop = (70, 140, 230)
def raindrop(x, y, s):
    d.polygon([(x, y - s * 1.7), (x - s * 0.62, y + s * 0.4), (x + s * 0.62, y + s * 0.4)], fill=drop)
    d.ellipse([x - s * 0.62, y - s * 0.25, x + s * 0.62, y + s * 0.95], fill=drop)
    d.ellipse([x - s * 0.3, y + s * 0.05, x - s * 0.05, y + s * 0.4], fill=(190, 225, 255))

random.seed(7)
for _ in range(46):
    x = random.randint(520, 985)
    y = random.randint(255, 700)
    raindrop(x, y, random.randint(9, 17))
# three hero drops about to land on the white shirt
raindrop(612, 392, 26)
raindrop(676, 372, 30)
raindrop(716, 420, 22)
# wet spots already on the white shirt and towel
for (x, y, r) in [(618, 500, 26), (688, 548, 34), (646, 600, 20), (712, 478, 16), (828, 520, 22), (862, 580, 15)]:
    d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(175, 205, 235, 200))
# splash crowns on the ground under the cloud
for (x, y) in [(600, 812), (700, 848), (790, 820), (880, 856), (660, 900)]:
    for a in (-50, -25, 0, 25, 50):
        x2 = x + 20 * math.sin(math.radians(a)); y2 = y - 18 * math.cos(math.radians(a))
        d.line([(x, y), (x2, y2)], fill=drop, width=4)
    d.ellipse([x - 22, y - 4, x + 22, y + 6], outline=drop, width=3)

# --- owner: just hung the last shirt, empty basket, staring up
ox, oy = 330, 985  # feet
skin = (255, 205, 170); hair = (70, 45, 30)
# legs and shoes
d.rectangle([ox - 42, oy - 150, ox - 8, oy - 18], fill=(60, 70, 110))
d.rectangle([ox + 10, oy - 150, ox + 44, oy - 18], fill=(60, 70, 110))
d.rounded_rectangle([ox - 52, oy - 26, ox - 2, oy], 9, fill=(230, 80, 80))
d.rounded_rectangle([ox + 4, oy - 26, ox + 54, oy], 9, fill=(230, 80, 80))
# torso (teal tee)
d.rounded_rectangle([ox - 58, oy - 300, ox + 58, oy - 140], 26, fill=(40, 180, 170), outline=(0, 0, 0, 50), width=3)
# left arm still raised from pinning, right arm holding the empty basket
d.line([(ox - 50, oy - 272), (ox - 118, oy - 392)], fill=skin, width=30)
d.ellipse([ox - 136, oy - 412, ox - 100, oy - 376], fill=skin)
d.line([(ox + 50, oy - 272), (ox + 112, oy - 196)], fill=skin, width=30)
# empty laundry basket
bx, by = ox + 150, oy - 150
d.polygon([(bx - 86, by - 62), (bx + 86, by - 62), (bx + 66, by + 52), (bx - 66, by + 52)],
          fill=(250, 250, 250), outline=(150, 160, 175))
for i in range(-3, 4):
    d.line([(bx + i * 24, by - 60), (bx + i * 19, by + 50)], fill=(170, 180, 195), width=5)
for yy in (by - 28, by + 2, by + 30):
    d.line([(bx - 80, yy), (bx + 80, yy)], fill=(170, 180, 195), width=5)
d.rounded_rectangle([bx - 92, by - 76, bx + 92, by - 56], 9, fill=(90, 160, 230))
# head tilted up toward the cloud
hx, hy, hr = ox + 6, oy - 372, 62
d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=skin, outline=(0, 0, 0, 50), width=3)
d.pieslice([hx - hr - 2, hy - hr - 8, hx + hr + 2, hy + hr - 18], 180, 360, fill=hair)
# eyes rolled up-right at the cloud, mouth a flat line of betrayal
for ex in (hx - 26, hx + 26):
    d.ellipse([ex - 15, hy - 14, ex + 15, hy + 16], fill=(255, 255, 255), outline=(0, 0, 0, 70), width=2)
    d.ellipse([ex + 2, hy - 13, ex + 14, hy - 1], fill=(30, 30, 40))
d.line([(hx - 44, hy - 30), (hx - 12, hy - 20)], fill=hair, width=7)   # brow up
d.line([(hx + 12, hy - 22), (hx + 44, hy - 32)], fill=hair, width=7)
d.line([(hx - 20, hy + 38), (hx + 22, hy + 34)], fill=(140, 80, 70), width=7)  # flat mouth
# one drop lands on the owner's nose
raindrop(hx + 8, hy + 2, 13)
# sweat/betrayal marks, clear of the laundry behind
for (x, y) in [(hx - 96, hy + 6), (hx + 100, hy - 6)]:
    d.line([(x - 12, y - 12), (x + 12, y + 12)], fill=(240, 90, 90), width=8)
    d.line([(x + 12, y - 12), (x - 12, y + 12)], fill=(240, 90, 90), width=8)

img.save("entry.png")
print("entry.png", img.size)
