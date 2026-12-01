"""Shared drawing for the Flare Bites AR poster (made-up snack, placeholder brand).
Poster is 2:3 portrait (24x36 in OOH). All coordinates are in poster units 0..1 so
the teaser print and the AR video line up exactly."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONTS = "C:/Windows/Fonts/"
RED, DARK, LIME, CREAM, GOLD = (200, 30, 35), (25, 8, 10), (150, 220, 40), (255, 244, 225), (255, 190, 40)


def font(name, size):
    return ImageFont.truetype(FONTS + name, size)


def chili(d, x, y, s, rot, fill):
    # curved chili: polygon along an arc, plus a green stem
    pts_top, pts_bot = [], []
    for i in range(13):
        t = i / 12
        w = s * 0.18 * math.sin(math.pi * min(1, t * 1.15)) + 1
        px, py = (t - 0.5) * s, math.sin(t * math.pi) * s * 0.18
        pts_top.append((px, py - w)); pts_bot.append((px, py + w))
    pts = pts_top + pts_bot[::-1]
    c, sn = math.cos(rot), math.sin(rot)
    d.polygon([(x + px * c - py * sn, y + px * sn + py * c) for px, py in pts], fill=fill)
    sx, sy = x - 0.5 * s * c, y - 0.5 * s * sn
    d.line([(sx, sy), (sx - 0.12 * s * c, sy - 0.12 * s * sn - 0.06 * s)], fill=LIME, width=max(2, int(s * 0.06)))


def lime_slice(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(60, 140, 20))
    d.ellipse([x - r * .85, y - r * .85, x + r * .85, y + r * .85], fill=LIME)
    for k in range(8):
        a = k * math.pi / 4
        d.line([(x, y), (x + r * .8 * math.cos(a), y + r * .8 * math.sin(a))], fill=(230, 255, 170), width=max(1, int(r * .08)))


def chip(d, x, y, r, rot, fill=GOLD):
    pts = [(x + r * math.cos(rot + k * 2.1) * (1 + .15 * math.sin(k * 3)), y + r * math.sin(rot + k * 2.1)) for k in range(3)]
    d.polygon(pts, fill=fill, outline=(170, 100, 10))
    for _ in range(3):
        px, py = x + random.uniform(-r, r) * .4, y + random.uniform(-r, r) * .4
        d.ellipse([px - r * .07, py - r * .07, px + r * .07, py + r * .07], fill=RED)


def pattern(W, H, seed=7):
    """Dense, asymmetric, high-contrast texture: image trackers need corners and detail
    everywhere, so the 'blank' teaser is a busy pattern, not white space."""
    random.seed(seed)
    im = Image.new("RGB", (W, H), RED)
    d = ImageDraw.Draw(im)
    for _ in range(int(W * H / 2500)):  # crumbs
        x, y, r = random.uniform(0, W), random.uniform(0, H), random.uniform(1, W * .006)
        d.ellipse([x - r, y - r, x + r, y + r], fill=random.choice([DARK, (240, 120, 40), CREAM]))
    for _ in range(90):
        chili(d, random.uniform(0, W), random.uniform(0, H), random.uniform(.05, .16) * W,
              random.uniform(0, 6.3), random.choice([(150, 10, 20), DARK, (240, 70, 40)]))
    for _ in range(26):
        lime_slice(d, random.uniform(0, W), random.uniform(0, H), random.uniform(.02, .06) * W)
    return im


def teaser(W, H, url=None):
    im = pattern(W, H)
    d = ImageDraw.Draw(im)
    # off-centre black band: the attention hook
    band = [0, H * .36, W, H * .62]
    d.rectangle(band, fill=DARK)
    f1, f2 = font("impact.ttf", int(W * .16)), font("bahnschrift.ttf", int(W * .045))
    d.text((W * .06, H * .375), "DON'T", font=f1, fill=CREAM)
    d.text((W * .06, H * .465), "LOOK.", font=f1, fill=GOLD)
    d.text((W * .06, H * .575), "...not with your eyes, anyway.", font=f2, fill=CREAM)
    if url:
        import qrcode
        q = qrcode.make(url, border=2).convert("RGB").resize((int(W * .22),) * 2, Image.NEAREST)
        x, y = int(W * .72), int(H * .385)
        im.paste(q, (x, y))
        d.text((x, y + q.height + W * .01), "SCAN · POINT", font=font("bahnschrift.ttf", int(W * .028)), fill=CREAM)
    return im


def bag(W, label_scale=1.0):
    """Snack bag sprite (RGBA), width ~W*0.5."""
    bw, bh = int(W * .5), int(W * .68)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, bh * .04, bw, bh * .96], radius=bw * .08, fill=DARK, outline=GOLD, width=int(bw * .02))
    for i in range(14):  # crimped edges
        x = i * bw / 14
        d.polygon([(x, bh * .04), (x + bw / 28, 0), (x + bw / 14, bh * .04)], fill=DARK)
        d.polygon([(x, bh * .96), (x + bw / 28, bh), (x + bw / 14, bh * .96)], fill=DARK)
    d.ellipse([bw * .1, bh * .45, bw * .9, bh * .9], fill=RED)
    for k in range(7):
        chip(d, bw * (.25 + .08 * k), bh * (.68 + .06 * math.sin(k)), bw * .09, k)
    fT = font("impact.ttf", int(bw * .24))
    d.text((bw / 2, bh * .16), "FLARE", font=fT, fill=GOLD, anchor="mm")
    d.text((bw / 2, bh * .33), "BITES", font=fT, fill=CREAM, anchor="mm")
    d.text((bw / 2, bh * .44), "CHILI · LIME CRISPS", font=font("bahnschrift.ttf", int(bw * .06)), fill=LIME, anchor="mm")
    return im
