#!/usr/bin/env python3
"""Generates the Guava OS wallpaper collection: smooth, lit 'silk' surfaces (procedural, no third-party images).

Usage:  python3 tools/make-wallpapers.py [output_dir]
Needs:  numpy, scipy, pillow
"""
import sys, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

W, H = 2560, 1440
OUT = sys.argv[1] if len(sys.argv) > 1 else 'config/includes.chroot_after_packages/usr/share/backgrounds/guava'
os.makedirs(OUT, exist_ok=True)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
u, v = xx / W, yy / H


def hexc(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255.0


def ramp(t, stops):
    """Colour ramp: stops = [(pos, '#hex'), ...]; t in [0,1]."""
    t = np.clip(t, 0, 1)
    out = np.zeros(t.shape + (3,), np.float32)
    for (p0, c0), (p1, c1) in zip(stops[:-1], stops[1:]):
        m = (t >= p0) & (t <= p1)
        k = ((t - p0) / (p1 - p0 + 1e-9))
        k = k * k * (3 - 2 * k)
        out[m] = (hexc(c0) * (1 - k[..., None]) + hexc(c1) * k[..., None])[m]
    return out


def silk(seed, waves, warp=0.35, light=(-0.45, -0.55, 0.70), relief=0.22, spec=0.30, ambient=0.62):
    """Height field from a few low-frequency waves; shaded like satin."""
    rng = np.random.default_rng(seed)
    wu = u * (W / H)
    h = np.zeros((H, W), np.float32)
    px, py = wu.copy(), v.copy()
    for i in range(2):  # domain warp for organic folds
        px = px + warp * 0.18 * np.sin(py * 3.1 + rng.random() * 6.28 + i)
        py = py + warp * 0.18 * np.sin(px * 2.7 + rng.random() * 6.28 + i)
    for (fx, fy, amp) in waves:
        ph = rng.random() * 6.28
        h += amp * np.sin(px * fx + py * fy + ph)
    h = gaussian_filter(h, 3.0)
    gy, gx = np.gradient(h)
    nx, ny, nz = -gx * H * relief, -gy * H * relief, np.ones_like(h)
    ln = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    nx, ny, nz = nx / ln, ny / ln, nz / ln
    L = np.array(light, np.float32); L /= np.linalg.norm(L)
    diff = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    Hh = L + np.array([0, 0, 1], np.float32); Hh /= np.linalg.norm(Hh)
    sp = np.clip(nx * Hh[0] + ny * Hh[1] + nz * Hh[2], 0, 1) ** 38
    return h, diff, sp


def compose(name, stops, seed, waves, grain=0.012, vignette=0.18, tone=(0.0, 1.0), **kw):
    h, diff, sp = silk(seed, waves, **kw)
    t = (h - h.min()) / (h.max() - h.min())
    t = tone[0] + t * (tone[1] - tone[0])
    # blend a diagonal sweep into the ramp so colour flows across the screen
    t = np.clip(0.8 * t + 0.2 * (0.2 + 0.6 * (u * 0.6 + v * 0.4)), 0, 1)
    base = ramp(t, stops)
    shade = (0.62 + 0.52 * diff)[..., None]
    img = base * shade + sp[..., None] * 0.04
    d = np.sqrt(((u - 0.5) * 1.1) ** 2 + (v - 0.5) ** 2)
    img *= (1 - vignette * np.clip(d * 1.3, 0, 1) ** 2)[..., None]
    rng = np.random.default_rng(seed + 7)
    img = np.clip(img + rng.normal(0, grain, (H, W, 1)).astype(np.float32), 0, 1)
    Image.fromarray((img * 255).astype(np.uint8)).save(os.path.join(OUT, name), quality=88, optimize=True, subsampling=0)
    print('wrote', name)


compose('guava-silk.jpg',
        [(0.0, '#3b0f4a'), (0.30, '#b3205f'), (0.55, '#ff4f7b'), (0.78, '#ff8a6a'), (1.0, '#ffc08a')],
        3, [(3.6, 1.3, 1.0), (1.9, -2.6, 0.9), (5.8, 2.4, 0.35), (0.9, 3.3, 0.6)])
compose('guava-lagoon.jpg',
        [(0.0, '#04182e'), (0.35, '#0a4f7a'), (0.65, '#13a3b4'), (1.0, '#8be3c9')],
        11, [(3.1, 1.6, 1.0), (1.6, -3.1, 0.85), (5.2, 2.1, 0.35), (0.8, 2.9, 0.6)])
compose('guava-dusk.jpg',
        [(0.0, '#0b0b2b'), (0.35, '#35207a'), (0.65, '#8a3fb5'), (1.0, '#e46fa8')],
        21, [(2.7, 2.0, 1.0), (1.4, -2.5, 0.85), (4.8, 1.5, 0.35), (0.7, 3.0, 0.6)])
compose('guava-meadow.jpg',
        [(0.0, '#0e3b2c'), (0.4, '#1f8a55'), (0.75, '#7ed56f'), (1.0, '#dff5a5')],
        31, [(3.4, 1.2, 1.0), (1.8, -2.8, 0.85), (5.4, 2.3, 0.35), (0.9, 3.1, 0.6)], vignette=0.14)
compose('guava-graphite.jpg',
        [(0.0, '#0a0b0e'), (0.5, '#2a2d36'), (1.0, '#6a7080')],
        41, [(2.5, 1.8, 1.0), (1.3, -2.3, 0.85), (4.4, 1.2, 0.3), (0.8, 2.8, 0.6)], spec=0.2, vignette=0.22)
