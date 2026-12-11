#!/usr/bin/env python3
"""Generates the boot-time artwork: logo PNGs, Plymouth splash, GRUB theme and BIOS menu background.

Needs: pillow, cairosvg (and the Inter font; falls back to DejaVu).
"""
import io, os, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = 'config/includes.chroot_after_packages/usr/share'
LOGO = BASE + '/guava/logo.svg'
FONTS = ['/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', '/usr/share/fonts/truetype/inter/Inter-SemiBold.ttf',
         '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']


def font(size):
    for f in FONTS:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def logo(px):
    png = cairosvg.svg2png(url=LOGO, output_width=px, output_height=px)
    return Image.open(io.BytesIO(png)).convert('RGBA')


def gradient(w, h, top, bottom):
    img = Image.new('RGB', (w, h))
    px = img.load()
    for y in range(h):
        t = y / (h - 1)
        c = tuple(int(top[i] * (1 - t) + bottom[i] * t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return img


def glow(img, cx, cy, r, color, alpha):
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color + (alpha,))
    layer = layer.filter(ImageFilter.GaussianBlur(r / 2.2))
    out = img.convert('RGBA')
    out.alpha_composite(layer)
    return out.convert('RGB')


def text_center(img, text, y, size, fill, spacing=0):
    d = ImageDraw.Draw(img)
    f = font(size)
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = (img.width - total) / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + spacing


def pasted(img, im, cx, cy):
    img = img.convert('RGBA')
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
    return img.convert('RGB')


# ---- logo PNGs used by the installer and icons ----
logo(256).save(BASE + '/guava/logo-256.png')
logo(512).save(BASE + '/guava/logo-512.png')

# ---- Plymouth (transparent logo block + progress bar pieces) ----
ply = BASE + '/plymouth/themes/guava'
os.makedirs(ply, exist_ok=True)
block = Image.new('RGBA', (520, 330), (0, 0, 0, 0))
block.alpha_composite(logo(168), (176, 0))
d = ImageDraw.Draw(block)
text_center_img = Image.new('RGBA', block.size, (0, 0, 0, 0))
d2 = ImageDraw.Draw(text_center_img)
f = font(52)
w = d2.textlength('Guava OS', font=f)
d2.text(((520 - w) / 2, 196), 'Guava OS', font=f, fill=(255, 255, 255, 255))
f2 = font(20)
txt = 'ALPHA'
sp = 9
tw = sum(d2.textlength(c, font=f2) for c in txt) + sp * (len(txt) - 1)
x = (520 - tw) / 2
for c in txt:
    d2.text((x, 270), c, font=f2, fill=(255, 150, 185, 255))
    x += d2.textlength(c, font=f2) + sp
block.alpha_composite(text_center_img)
block.save(ply + '/logo.png')
track = Image.new('RGBA', (240, 5), (0, 0, 0, 0))
ImageDraw.Draw(track).rounded_rectangle((0, 0, 239, 4), radius=2, fill=(255, 255, 255, 45))
track.save(ply + '/track.png')
chunk = Image.new('RGBA', (80, 5), (0, 0, 0, 0))
px = chunk.load()
for xx in range(80):
    t = xx / 79
    for yy in range(5):
        px[xx, yy] = (int(255 * (1 - t) + 140 * t), int(95 * (1 - t) + 235 * t), int(150 * (1 - t) + 170 * t), 255)
m = Image.new('L', (80, 5), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, 79, 4), radius=2, fill=255)
chunk.putalpha(m)
chunk.save(ply + '/chunk.png')

# ---- GRUB theme: logo in the middle, menu below ----
gt = BASE + '/guava/grub-theme'
os.makedirs(gt, exist_ok=True)
bg = gradient(1920, 1080, (20, 16, 31), (44, 22, 66))
bg = glow(bg, 960, 420, 520, (255, 79, 134), 70)
bg = glow(bg, 1500, 900, 420, (90, 45, 192), 60)
bg = pasted(bg, logo(250), 960, 400)
text_center(bg, 'Guava OS', 560, 64, (255, 255, 255), 0)
bg.save(gt + '/background.png')
for name, wd in (('select_c.png', 8), ('select_w.png', 22), ('select_e.png', 22)):
    im = Image.new('RGBA', (wd, 44), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    col = (255, 79, 134, 235)
    if name == 'select_c.png':
        dd.rectangle((0, 0, wd, 44), fill=col)
    elif name == 'select_w.png':
        dd.pieslice((0, 0, 44, 44), 90, 270, fill=col)
    else:
        dd.pieslice((wd - 44, 0, wd + 22, 44), 270, 90, fill=col)
    im.save(gt + '/' + name)

# ---- BIOS (syslinux) menu background 640x480 ----
bios = gradient(640, 480, (20, 16, 31), (44, 22, 66))
bios = glow(bios, 320, 150, 190, (255, 79, 134), 60)
bios = pasted(bios, logo(120), 320, 120)
text_center(bios, 'Guava OS', 190, 30, (255, 255, 255), 0)
bios.save(BASE + '/guava/boot-bios.png')
print('boot assets written')
