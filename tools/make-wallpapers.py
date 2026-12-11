#!/usr/bin/env python3
"""Generates the Guava OS wallpapers as KDE wallpaper packages (procedural, no third-party images).

Usage:  python3 tools/make-wallpapers.py [output_dir]
Needs:  numpy, pillow, cairosvg
"""
import io, math, sys, os, json
import numpy as np
import cairosvg
from PIL import Image, ImageFilter, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else 'config/includes.chroot_after_packages/usr/share/wallpapers'
NAMES = {'guava-pink.jpg': 'Guava Pink', 'guava-mint.jpg': 'Guava Mint', 'guava-night.jpg': 'Guava Night',
         'guava-cream.jpg': 'Guava Cream', 'guava-orchard.jpg': 'Guava Orchard'}
W, H = 2560, 1440


def hexc(h):
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32) / 255


def gradient(stops, angle=35):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a = math.radians(angle)
    t = (xx * math.cos(a) + yy * math.sin(a)) / (W * math.cos(a) + H * math.sin(a))
    t = np.clip(t, 0, 1)
    out = np.zeros((H, W, 3), np.float32)
    for (p0, c0), (p1, c1) in zip(stops[:-1], stops[1:]):
        m = (t >= p0) & (t <= p1)
        k = (t - p0) / (p1 - p0 + 1e-9)
        k = k * k * (3 - 2 * k)
        out[m] = (hexc(c0) * (1 - k[..., None]) + hexc(c1) * k[..., None])[m]
    return out


def glow(img, cx, cy, r, color, strength):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    w = np.exp(-d * d * 2.2) * strength
    return img * (1 - w[..., None]) + hexc(color) * w[..., None]


def slice_svg(size, rind=('#9bf0b4', '#25b36a'), flesh=('#ffe0e8', '#ff8fb0', '#ff3f7d'), seed='#fff4d6', ring='#fff6d9', outline=False, rot=0, seeds=True):
    s = size
    c = s / 2
    R = c * 0.98
    def circ(r, fill): return f'<circle cx="{c}" cy="{c}" r="{r}" fill="{fill}"/>'
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}" viewBox="0 0 {s} {s}"><defs>'
             f'<linearGradient id="rind" x1="0.1" y1="0" x2="0.9" y2="1"><stop offset="0" stop-color="{rind[0]}"/><stop offset="1" stop-color="{rind[1]}"/></linearGradient>'
             f'<radialGradient id="flesh" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{flesh[0]}"/><stop offset="0.45" stop-color="{flesh[1]}"/><stop offset="1" stop-color="{flesh[2]}"/></radialGradient>'
             '</defs>']
    if outline:
        for r, op in ((R, 0.9), (R * 0.88, 0.55), (R * 0.62, 0.35)):
            parts.append(f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{flesh[1]}" stroke-width="{s*0.006}" stroke-opacity="{op}"/>')
    else:
        parts += [circ(R, 'url(#rind)'), circ(R * 0.925, ring), circ(R * 0.885, 'url(#flesh)')]
    if seeds:
        n1, r1 = 14, R * 0.56
        for i in range(n1):
            a = 2 * math.pi * i / n1 + rot
            x, y = c + r1 * math.cos(a), c + r1 * math.sin(a)
            parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{s*0.011}" ry="{s*0.024}" fill="{seed}" fill-opacity="0.95" transform="rotate({math.degrees(a)+90} {x} {y})"/>')
        n2, r2 = 8, R * 0.28
        for i in range(n2):
            a = 2 * math.pi * (i + 0.5) / n2 + rot
            x, y = c + r2 * math.cos(a), c + r2 * math.sin(a)
            parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{s*0.008}" ry="{s*0.017}" fill="{seed}" fill-opacity="0.9" transform="rotate({math.degrees(a)+90} {x} {y})"/>')
        parts.append(f'<circle cx="{c}" cy="{c}" r="{R*0.09}" fill="{seed}" fill-opacity="0.85"/>')
    parts.append('</svg>')
    png = cairosvg.svg2png(bytestring=''.join(parts).encode())
    return Image.open(io.BytesIO(png)).convert('RGBA')


def place(canvas, sl, cx, cy, shadow=0.35, angle=0, opacity=1.0):
    sl = sl.rotate(angle, resample=Image.BICUBIC, expand=False)
    if opacity < 1:
        a = sl.getchannel('A').point(lambda v: int(v * opacity)); sl.putalpha(a)
    x, y = int(cx - sl.width / 2), int(cy - sl.height / 2)
    if shadow:
        sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
        mask = Image.new('RGBA', sl.size, (0, 0, 0, int(255 * shadow)))
        mask.putalpha(sl.getchannel('A').point(lambda v: int(v * shadow)))
        sh.paste(mask, (x + 30, y + 50), mask)
        sh = sh.filter(ImageFilter.GaussianBlur(46))
        canvas.alpha_composite(sh)
    canvas.alpha_composite(sl, (x, y))


def finish(canvas, name, grain=0.012, vignette=0.22):
    arr = np.asarray(canvas.convert('RGB')).astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx / W - 0.5) * 1.15) ** 2 + (yy / H - 0.5) ** 2)
    arr *= (1 - vignette * np.clip(d * 1.3, 0, 1) ** 2)[..., None]
    rng = np.random.default_rng(abs(sum(map(ord, name))) % 1000)
    arr = np.clip(arr + rng.normal(0, grain, (H, W, 1)).astype(np.float32), 0, 1)
    img = Image.fromarray((arr * 255).astype(np.uint8))
    title = NAMES[name]
    pkg = os.path.join(OUT, title.replace(' ', '-'))
    os.makedirs(os.path.join(pkg, 'contents', 'images'), exist_ok=True)
    img.save(os.path.join(pkg, 'contents', 'images', '2560x1440.jpg'), quality=90, optimize=True, subsampling=0)
    img.resize((400, 225), Image.LANCZOS).save(os.path.join(pkg, 'contents', 'screenshot.jpg'), quality=85)
    meta = {"KPlugin": {"Id": title.replace(' ', '-'), "Name": title, "Description": "Guava OS wallpaper",
                        "Authors": [{"Name": "Tasmon Islam", "Email": "info@linkcore.xyz"}], "License": "MIT",
                        "Website": "https://linkcore.xyz"}}
    with open(os.path.join(pkg, 'metadata.json'), 'w') as f:
        json.dump(meta, f, indent=2)
    print('wrote', title)


def base(stops, angle=35, glows=()):
    img = gradient(stops, angle)
    for g in glows:
        img = glow(img, *g)
    return Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).convert('RGBA')


# 1 Guava Pink
c = base([(0, '#2c0a3d'), (0.5, '#7a1a62'), (1, '#e0457f')], 30, [(2000, 700, 900, '#ff7aa8', 0.35), (300, 1300, 700, '#5a2dc0', 0.3)])
place(c, slice_svg(1500), 1980, 880, angle=12)
place(c, slice_svg(520), 330, 230, shadow=0.25, angle=-20, opacity=0.9)
place(c, slice_svg(260), 1130, 1180, shadow=0.2, angle=40, opacity=0.9)
finish(c, 'guava-pink.jpg')

# 2 Guava Mint
c = base([(0, '#07282a'), (0.55, '#0f5a52'), (1, '#27a383')], 40, [(500, 1100, 900, '#7bf0c0', 0.28), (2200, 200, 700, '#1c8aa0', 0.3)])
place(c, slice_svg(1400), 560, 980, angle=-18)
place(c, slice_svg(420), 2160, 330, shadow=0.25, angle=25, opacity=0.95)
finish(c, 'guava-mint.jpg')

# 3 Guava Night (outline)
c = base([(0, '#0c0818'), (0.6, '#1c1040'), (1, '#33185a')], 35, [(1900, 600, 900, '#ff4f86', 0.18), (400, 1200, 800, '#5a2dc0', 0.25)])
place(c, slice_svg(1500, outline=True, seed='#ff9fbd'), 1900, 760, shadow=0, angle=8)
place(c, slice_svg(700, outline=True, seed='#9be5b4', flesh=('#ffd','#7af0b0','#7af0b0')), 360, 1140, shadow=0, angle=-14, opacity=0.8)
finish(c, 'guava-night.jpg', vignette=0.3)

# 4 Guava Cream (light)
c = base([(0, '#fff3ee'), (0.5, '#ffd9e3'), (1, '#ffb7cd')], 35, [(300, 200, 800, '#ffffff', 0.5), (2200, 1200, 800, '#ff8fb0', 0.35)])
place(c, slice_svg(1500), 2060, 860, shadow=0.22, angle=-10)
place(c, slice_svg(460), 380, 1180, shadow=0.18, angle=30, opacity=0.95)
finish(c, 'guava-cream.jpg', grain=0.008, vignette=0.08)

# 5 Guava Orchard (pattern)
c = base([(0, '#1a0f2e'), (1, '#2b1650')], 35, [(1280, 720, 1300, '#ff4f86', 0.12)])
rng = np.random.default_rng(3)
for gx in range(-1, 9):
    for gy in range(-1, 5):
        x = 160 + gx * 330 + (165 if gy % 2 else 0)
        y = 120 + gy * 330
        place(c, slice_svg(150, seeds=True), x, y, shadow=0, angle=int(rng.integers(0, 360)), opacity=0.16)
finish(c, 'guava-orchard.jpg', vignette=0.3)
