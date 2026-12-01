"""Animated full ad, same 2:3 frame as the teaser so it overlays the print exactly.
Renders PNG frames then encodes iPhone-safe H.264 with ffmpeg. 8 s loop @30fps, 720x1080."""
import math, os, random, subprocess, shutil, sys

NO_BAG = "--no-bag" in sys.argv  # 3D page shows a 3D bag instead, so skip the flat bag and chips
from PIL import Image, ImageDraw, ImageEnhance
from art import teaser, bag, chip, font, DARK, CREAM, GOLD, LIME, RED

W, H, FPS, SEC = 720, 1080, 30, 8
root = os.path.join(os.path.dirname(__file__), "..")
tmp = os.path.join(root, "build_frames"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)

base = teaser(W, H)
dark = ImageEnhance.Brightness(base).enhance(0.25)
B = bag(W)
random.seed(3)
chips = [(random.uniform(0, 6.28), random.uniform(.25, .55), random.uniform(.03, .06), random.uniform(0, 6.28)) for _ in range(28)]


def ease(t):  # clamp + ease-out-back (bounce)
    t = max(0, min(1, t)); c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def clamp(t):
    return max(0, min(1, t))


for f in range(FPS * SEC):
    t = f / FPS
    im = Image.blend(base, dark, clamp(t / .6)).convert("RGBA")
    d = ImageDraw.Draw(im)
    if .5 < t < .75:  # flash = "the poster wakes up"
        im = Image.blend(im, Image.new("RGBA", (W, H), CREAM + (255,)), 1 - abs(t - .62) / .13 * 1)
        d = ImageDraw.Draw(im)
    # chips burst out from the bag centre, then drift
    cx, cy = W / 2, H * .55
    for a, dist, r, rot in ([] if NO_BAG else chips):
        p = ease((t - 1.3) / .8)
        if p <= 0: continue
        x = cx + math.cos(a) * dist * W * p + math.sin(t * 2 + a) * 6
        y = cy + math.sin(a) * dist * W * p + math.cos(t * 1.7 + a) * 6
        chip(d, x, y, r * W, rot + t * 1.5)
    # bag drops in with bounce and slight wobble
    s = ease((t - .7) / .7)
    if s > 0 and not NO_BAG:
        b = B.resize((max(1, int(B.width * s)), max(1, int(B.height * s)))).rotate(math.sin(t * 3) * 4, expand=True)
        im.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))
    # headline slams in word by word
    fH = font("impact.ttf", int(W * .15))
    for i, (word, col, start) in enumerate([("TOO HOT", GOLD, 2.4), ("TO PRINT.", CREAM, 2.9)]):
        k = clamp((t - start) / .25)
        if k > 0:
            sz = 1 + (1 - k) * 1.5
            txt = Image.new("RGBA", (W, int(W * .2)), (0, 0, 0, 0))
            ImageDraw.Draw(txt).text((W / 2, W * .1), word, font=fH, fill=col + (int(255 * k),), anchor="mm")
            txt = txt.resize((int(txt.width * sz), int(txt.height * sz)))
            im.alpha_composite(txt, (int(W / 2 - txt.width / 2), int(H * (.1 + .12 * i) - txt.height / 2 + W * .05)))
    # tagline + CTA bar
    k = clamp((t - 4) / .5)
    if k > 0:
        d = ImageDraw.Draw(im)
        y = H - int(H * .13 * k)
        d.rectangle([0, y, W, H], fill=LIME)
        d.text((W / 2, y + H * .045), "CHILI · LIME · NO MERCY", font=font("impact.ttf", int(W * .07)), fill=DARK, anchor="mm")
        d.text((W / 2, y + H * .095), "In stores now", font=font("bahnschrift.ttf", int(W * .04)), fill=DARK, anchor="mm")
    im.convert("RGB").save(os.path.join(tmp, f"{f:04d}.png"))

out = os.path.join(root, "assets", "ad_3d.mp4" if NO_BAG else "ad.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%04d.png"),
                "-c:v", "libx264", "-crf", "23", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
shutil.rmtree(tmp)
print(out, os.path.getsize(out) // 1024, "KB")
