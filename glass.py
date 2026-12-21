"""Liquid-glass wallpaper generator, shared with the Telegram themes (same drops, same colours)."""
import numpy as np
from PIL import Image, ImageFilter

LIGHT_WALLPAPER = dict(
    base=(238, 243, 251), sheen=18,
    glass=dict(tint=(255, 255, 255), tint_alpha=0.0, rim=0.6, shadow=0.12,
               saturate=2.6, glow=0.02), blobs=[
        ((0.15, 0.12), 0.55, (170, 205, 255)),   # sky blue
        ((0.90, 0.30), 0.50, (214, 190, 255)),   # lavender
        ((0.10, 0.62), 0.50, (176, 236, 228)),   # mint
        ((0.85, 0.85), 0.60, (255, 210, 228)),   # blush
        ((0.50, 0.45), 0.35, (255, 238, 214)),   # peach glow
    ])

DARK_WALLPAPER = dict(
    base=(9, 11, 20), sheen=10,
    glass=dict(tint=(150, 170, 230), tint_alpha=0.10, rim=0.55, shadow=0.35,
               saturate=1.3), blobs=[
        ((0.15, 0.12), 0.55, (24, 62, 150)),     # deep blue
        ((0.90, 0.30), 0.50, (82, 38, 140)),     # violet
        ((0.10, 0.62), 0.50, (12, 92, 96)),      # teal
        ((0.85, 0.85), 0.60, (120, 30, 84)),     # magenta
        ((0.50, 0.45), 0.35, (36, 44, 92)),      # indigo glow
    ])


AMOLED_WALLPAPER = dict(
    base=(0, 0, 0), sheen=0, grain=0, falloff=3.0, black_floor=3,
    glass=dict(tint=(0, 0, 0), tint_alpha=0.0, rim=0.45, shadow=0.0), blobs=[
        ((0.10, 0.08), 0.40, (16, 40, 110)),     # blue
        ((0.95, 0.35), 0.35, (52, 20, 96)),      # violet
        ((0.05, 0.70), 0.35, (6, 56, 60)),       # teal
        ((0.90, 0.92), 0.40, (80, 16, 56)),      # magenta
    ])


# ---- liquid glass shapes ---------------------------------------------------
# Glass drops lying on the wallpaper: smooth-merged circles and a capsule,
# given as (x, y, radius) in fractions of the width (x, r) and height (y).
GLASS_SHAPES = [
    [(0.80, 0.12, 0.25), (0.56, 0.19, 0.13), (0.95, 0.25, 0.11)],   # top-right cluster
    [("capsule", 0.02, 0.50, 0.42, 0.41, 0.10)],                     # pill, mid-left
    [(0.74, 0.75, 0.23), (0.50, 0.86, 0.11)],                        # bottom-right drop
    [(0.20, 0.66, 0.055)],                                           # small droplet
    [(0.18, 0.08, 0.045)],                                           # tiny droplet
]


def _smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def _glass_sdf(xx, yy, w, h, dy=0.0):
    """Signed distance (px) to the glass shapes; negative inside."""
    total = None
    for group in GLASS_SHAPES:
        g = None
        for s in group:
            if s[0] == "capsule":
                _, x1, y1, x2, y2, r = s
                ax, ay, bx, by = x1 * w, y1 * h + dy, x2 * w, y2 * h + dy
                px, py = xx - ax, yy - ay
                vx, vy = bx - ax, by - ay
                t = np.clip((px * vx + py * vy) / (vx * vx + vy * vy), 0, 1)
                d = np.hypot(px - vx * t, py - vy * t) - r * w
            else:
                cx, cy, r = s
                d = np.hypot(xx - cx * w, yy - (cy * h + dy)) - r * w
            g = d if g is None else _smin(g, d, 0.06 * w)
        total = g if total is None else np.minimum(total, g)
    return total


def _sample(img, x, y):
    """Bilinear lookup of img at float coordinates (clamped to the edges)."""
    h, w = img.shape[:2]
    x = np.clip(x, 0, w - 1.001)
    y = np.clip(y, 0, h - 1.001)
    x0, y0 = x.astype(np.int32), y.astype(np.int32)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    a, b = img[y0, x0], img[y0, x0 + 1]
    c, d = img[y0 + 1, x0], img[y0 + 1, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def add_glass(bg, tint, tint_alpha, rim, shadow, saturate=1.0, glow=0.10):
    """Lays refractive glass drops with bright rims over the background."""
    h, w = bg.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = _glass_sdf(xx, yy, w, h)
    gy, gx = np.gradient(d)
    n = np.hypot(gx, gy) + 1e-6
    nx, ny = gx / n, gy / n                       # outward normal
    edge = 0.085 * w                              # width of the curved rim
    bevel = 1 - np.clip(-d / edge, 0, 1)          # 1 at the rim, 0 in the flat middle
    # refraction: the curved rim bends the backdrop inwards, the middle magnifies a little
    bend = (bevel ** 2.2) * 0.075 * w
    cx, cy = w / 2, h / 2
    # each colour bends a little differently, giving a faint rainbow at the rim
    inside = np.empty_like(bg)
    for ch, k in enumerate((0.88, 1.0, 1.14)):
        rx = xx + nx * bend * k - (xx - cx) * 0.04
        ry = yy + ny * bend * k - (yy - cy) * 0.04
        inside[..., ch] = _sample(bg[..., ch:ch + 1], rx, ry)[..., 0]
    # glass deepens the colours it bends, most strongly toward the rim
    grey = inside.mean(axis=2, keepdims=True)
    boost = 1 + (saturate - 1) * (0.4 + 0.6 * bevel)[..., None]
    inside = grey + (inside - grey) * boost
    inside = inside * (1 - tint_alpha) + np.array(tint, np.float32) * tint_alpha
    # light from the top-left: bright rim facing it, softer one opposite
    lx, ly = -0.6, -0.8
    facing = nx * lx + ny * ly
    thin = np.exp(np.minimum(d, 0) / (0.006 * w)) * (d < 0.5)
    wide = np.exp(np.minimum(d, 0) / (0.03 * w)) * (d < 0.5)
    spec = thin * (0.25 + 0.75 * np.clip(facing, 0, 1)) + wide * 0.35 * np.clip(facing, 0, 1) ** 3
    spec += thin * 0.45 * np.clip(-facing, 0, 1) + wide * 0.12 * np.clip(-facing, 0, 1) ** 2
    inside += (spec * rim)[..., None] * 255
    inside += (bevel ** 3 * rim * glow)[..., None] * 255          # soft fresnel glow
    # soft shadow under each drop
    ds = _glass_sdf(xx, yy, w, h, dy=0.012 * h)
    sh = np.exp(-np.maximum(ds, 0) / (0.03 * w)) * shadow
    out = bg * (1 - sh[..., None])
    cover = np.clip(0.5 - d, 0, 1)[..., None]     # anti-aliased edge
    return out * (1 - cover) + inside * cover


def make_wallpaper(base, blobs, sheen, glass, grain=2, falloff=1.6, black_floor=0,
                   w=1080, h=2340, seed=26):
    """Blurred colour blobs (the liquid backdrop) under refractive glass drops."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    img = np.ones((h, w, 3), np.float32) * np.array(base, np.float32)
    for (cx, cy), r, col in blobs:
        cx, cy = cx * w, cy * h
        rad = r * w
        d2 = ((xx - cx) ** 2 + (yy - cy) ** 2) / (rad * rad)
        a = np.exp(-d2 * falloff)[..., None] * 0.85
        img = img * (1 - a) + np.array(col, np.float32) * a
    # glossy diagonal sheen
    band = np.clip(1 - np.abs((xx / w - yy / h * 0.45) - 0.35) * 3.0, 0, 1)
    img += (band ** 3)[..., None] * sheen
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    bg = np.array(im.filter(ImageFilter.GaussianBlur(40)), np.float32)
    px = np.clip(add_glass(bg, **glass), 0, 255).astype(np.uint8)
    if black_floor:
        # snap near-black to true black so those pixels switch off on OLED
        px[px.max(axis=2) < black_floor] = 0
    if grain:
        # subtle film grain stops banding on AMOLED/LCD panels
        g = np.random.default_rng(seed).integers(-grain, grain + 1, (h, w, 1), dtype=np.int16)
        px = np.clip(px.astype(np.int16) + g, 0, 255).astype(np.uint8)
    im = Image.fromarray(px)
    return im
