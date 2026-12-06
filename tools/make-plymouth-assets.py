#!/usr/bin/env python3
"""Generates the Guava OS boot-splash images (Plymouth theme). Needs pillow + cairosvg."""
import os, sys
import cairosvg
from PIL import Image, ImageDraw

OUT = sys.argv[1] if len(sys.argv) > 1 else 'config/includes.chroot_after_packages/usr/share/plymouth/themes/guava'
os.makedirs(OUT, exist_ok=True)
logo = open('config/includes.chroot_after_packages/usr/share/guava/logo.svg').read()
inner = logo.split('>', 1)[1].rsplit('</svg>', 1)[0]
svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="480" height="300" viewBox="0 0 480 300">'
       '<g transform="translate(176 0) scale(0.47)">' + inner + '</g>'
       '<text x="240" y="196" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="46" font-weight="700" fill="#ffffff">Guava OS</text>'
       '<text x="240" y="244" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="20" font-weight="600" letter-spacing="7" fill="#ff9fbd">ALPHA</text></svg>')
cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, 'logo.png'), output_width=480)

cairosvg.svg2png(bytestring=logo.encode(), write_to='config/includes.chroot_after_packages/usr/share/guava/logo-256.png', output_width=256)

tw, th = 240, 5
track = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
ImageDraw.Draw(track).rounded_rectangle((0, 0, tw - 1, th - 1), radius=2, fill=(255, 255, 255, 45))
track.save(os.path.join(OUT, 'track.png'))
cw = 80
chunk = Image.new('RGBA', (cw, th), (0, 0, 0, 0))
px = chunk.load()
for x in range(cw):
    t = x / (cw - 1)
    for y in range(th):
        px[x, y] = (int(255 * (1 - t) + 138 * t), int(95 * (1 - t) + 240 * t), int(150 * (1 - t) + 166 * t), 255)
mask = Image.new('L', (cw, th), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, th - 1), radius=2, fill=255)
chunk.putalpha(mask)
chunk.save(os.path.join(OUT, 'chunk.png'))
print('wrote Plymouth assets to', OUT)
