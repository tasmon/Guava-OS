#!/usr/bin/env python3
"""Generates the 'Guava' xfwm4 window-decoration theme (elementary-style, light).

Usage: python3 tools/make-xfwm4-theme.py [output_dir]
Needs: pillow
"""
import os, sys
from PIL import Image, ImageDraw, ImageChops

OUT = sys.argv[1] if len(sys.argv) > 1 else 'config/includes.chroot_after_packages/usr/share/themes/Guava/xfwm4'
os.makedirs(OUT, exist_ok=True)

TH = 38          # title bar height
R = 9            # top corner radius
SS = 8           # supersampling factor
BTN_W = 38       # button width

def hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

STATES = {
    'active':   dict(top='#f6f6f6', bottom='#e2e2e2', line='#b4b4b4', hi='#ffffff', sep='#c3c3c3', glyph='#262626'),
    'inactive': dict(top='#f4f4f4', bottom='#eaeaea', line='#c9c9c9', hi='#ffffff', sep='#d6d6d6', glyph='#8a8a8a'),
}


def title_strip(st, width=64):
    """Rounded-top title strip with gradient, hairline border and top highlight."""
    c = STATES[st]
    W, H = width, TH
    mask = Image.new('L', (W * SS, H * SS), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W * SS - 1, (H + R) * SS), radius=R * SS, fill=255)
    mask = mask.crop((0, 0, W * SS, H * SS)).resize((W, H), Image.LANCZOS)
    # gradient fill
    top, bot = hexrgb(c['top']), hexrgb(c['bottom'])
    fill = Image.new('RGB', (W, H))
    px = fill.load()
    for y in range(H):
        t = y / (H - 1)
        col = tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3))
        for x in range(W):
            px[x, y] = col
    # inner highlight (1px, just inside the border)
    inner = Image.new('L', (W * SS, H * SS), 0)
    ImageDraw.Draw(inner).rounded_rectangle((SS, SS, W * SS - 1 - SS, (H + R) * SS), radius=(R - 1) * SS, fill=255)
    inner = inner.crop((0, 0, W * SS, H * SS)).resize((W, H), Image.LANCZOS)
    ring = ImageChops.subtract(mask, inner)           # 1px outline
    hi_mask = ImageChops.subtract(inner, Image.new('L', (W, H), 0))
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    img.paste(fill, (0, 0), mask)
    # top highlight line just inside border
    hi = Image.new('RGBA', (W, H), hexrgb(c['hi']) + (0,))
    hp = hi.load()
    for x in range(W):
        for y in (1,):
            a = inner.getpixel((x, y))
            hp[x, y] = hexrgb(c['hi']) + (int(a * 0.9),)
    img = Image.alpha_composite(img, hi)
    line = Image.new('RGBA', (W, H), hexrgb(c['line']) + (255,))
    line.putalpha(ring)
    img = Image.alpha_composite(img, line)
    # separator between title bar and the window contents
    d = ImageDraw.Draw(img)
    d.line((1, H - 1, W - 2, H - 1), fill=hexrgb(c['sep']) + (255,))
    return img


def save(img, name):
    img.save(os.path.join(OUT, name + '.png'))


def glyph_button(kind, st, mode):
    """Round-hover button with a glyph. kind: close/hide/maximize/maximize-toggled/menu/shade/stick/..."""
    c = STATES[st]
    W, H = BTN_W, TH
    big = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    cx, cy = W * SS // 2, (H * SS) // 2
    rad = 12 * SS
    # always-visible round button background (modern look), stronger on hover / press
    if mode == 'prelight':
        fillc = (226, 62, 62, 255) if kind == 'close' else (0, 0, 0, 52)
    elif mode == 'pressed':
        fillc = (184, 40, 40, 255) if kind == 'close' else (0, 0, 0, 86)
    else:
        fillc = (0, 0, 0, 20) if st == 'active' else (0, 0, 0, 10)
    d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=fillc)
    col = hexrgb(c['glyph']) + (255,)
    if kind == 'close' and mode in ('prelight', 'pressed'):
        col = (255, 255, 255, 255)
    s = int(4.2 * SS)
    w = int(2.0 * SS)
    if kind == 'close':
        d.line((cx - s, cy - s, cx + s, cy + s), fill=col, width=w)
        d.line((cx - s, cy + s, cx + s, cy - s), fill=col, width=w)
    elif kind == 'hide':
        d.line((cx - s, cy + 2 * SS, cx + s, cy + 2 * SS), fill=col, width=w)
    elif kind == 'maximize':
        d.rounded_rectangle((cx - s, cy - s, cx + s, cy + s), radius=SS, outline=col, width=w)
    elif kind == 'maximize-toggled':
        d.rounded_rectangle((cx - s + SS, cy - s + SS, cx + s - SS, cy + s - SS), radius=SS, outline=col, width=w)
    elif kind == 'shade':
        d.line((cx - s, cy - s + SS, cx + s, cy - s + SS), fill=col, width=w)
        d.polygon([(cx - s, cy - s + 3 * SS), (cx + s, cy - s + 3 * SS), (cx, cy + s)], fill=col)
    elif kind == 'stick':
        d.ellipse((cx - 2 * SS, cy - 2 * SS, cx + 2 * SS, cy + 2 * SS), outline=col, width=w)
    elif kind == 'menu':
        for dy in (-3, 0, 3):
            d.line((cx - s, cy + dy * SS, cx + s, cy + dy * SS), fill=col, width=w)
    return big.resize((W, H), Image.LANCZOS)


# ---- frame pieces (active / inactive) ----
for st in ('active', 'inactive'):
    strip = title_strip(st, 64)
    c = STATES[st]
    save(strip.crop((0, 0, 10, TH)), 'top-left-' + st)
    save(strip.crop((54, 0, 64, TH)), 'top-right-' + st)
    mid = strip.crop((28, 0, 36, TH))
    for i in range(1, 6):
        save(mid, 'title-%d-%s' % (i, st))
    line = hexrgb(c['line']) + (255,)
    save(Image.new('RGBA', (1, 8), line), 'left-' + st)
    save(Image.new('RGBA', (1, 8), line), 'right-' + st)
    save(Image.new('RGBA', (8, 1), line), 'bottom-' + st)
    save(Image.new('RGBA', (2, 2), line), 'bottom-left-' + st)
    save(Image.new('RGBA', (2, 2), line), 'bottom-right-' + st)
    for kind in ('close', 'hide', 'maximize', 'maximize-toggled', 'menu', 'shade', 'shade-toggled', 'stick', 'stick-toggled'):
        base = {'shade-toggled': 'shade', 'stick-toggled': 'stick'}.get(kind, kind)
        for mode in ('', 'prelight', 'pressed'):
            name = '%s-%s' % (kind, st) if not mode else None
            if mode == '':
                save(glyph_button(base, st, ''), '%s-%s' % (kind, st))
            else:
                if st == 'active':
                    save(glyph_button(base, 'active', mode), '%s-%s' % (kind, mode))
# prelight/pressed names have no state suffix in xfwm4 (they are used for both)

with open(os.path.join(OUT, 'themerc'), 'w') as f:
    f.write('''active_text_color=#3a3a3a
inactive_text_color=#9a9a9a
active_text_shadow_color=#ffffff
inactive_text_shadow_color=#ffffff
button_offset=8
button_spacing=2
full_width_title=true
maximized_offset=0
frame_border_top=0
show_app_icon=false
title_horizontal_offset=0
title_shadow_active=frame
title_shadow_inactive=frame
title_vertical_offset_active=0
title_vertical_offset_inactive=0
shadow_delta_height=0
shadow_delta_width=0
shadow_delta_x=0
shadow_delta_y=-4
shadow_opacity=45
''')
print('wrote xfwm4 theme to', OUT)
