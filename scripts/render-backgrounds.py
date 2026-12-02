"""Rebuild decorative PNG backgrounds using only Python's standard library.

Run: python3 scripts/render-backgrounds.py
Rasterizing the gradients avoids repeated software gradient shading on scroll.
"""
from pathlib import Path
import math
import struct
import zlib

OUTPUT = Path(__file__).resolve().parents[1] / 'assets' / 'backgrounds'
OUTPUT.mkdir(parents=True, exist_ok=True)


def png(name, width, height, pixel):
    def chunk(kind, data):
        return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
    rows = b''.join(b'\0' + bytes(v for x in range(width) for v in pixel(x, y)) for y in range(height))
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0))
    data += chunk(b'IDAT', zlib.compress(rows, 9)) + chunk(b'IEND', b'')
    (OUTPUT / name).write_bytes(data)
    print(name, len(data), 'bytes')


def mix(a, b, t):
    return tuple(round(x + (y - x) * max(0, min(1, t))) for x, y in zip(a, b))


def hero(x, y):
    t = y / 1999
    color = mix((247, 251, 254), (236, 245, 251), t / .45) if t < .45 else mix((236, 245, 251), (255, 254, 250), (t - .45) / .55)
    alpha = .045 * max(0, 1 - t / .84)
    for line in (x < 2, y % 116 < 2):
        if line:
            color = mix(color, (8, 127, 192), alpha)
    return (*color, 255)


def connection(x, y):
    color = (9, 27, 52)
    alpha = .05 * max(0, 1 - y / 1999 / .72)
    for line in (x < 2, y % 116 < 2):
        if line:
            color = mix(color, (85, 196, 250), alpha)
    return (*color, 255)


def glow(x, y):
    radius = math.hypot(x - 255.5, y - 255.5) / (255.5 * math.sqrt(2))
    if radius < .42:
        rgba = mix((93, 189, 232, 51), (209, 232, 245, 20), radius / .42)
    else:
        rgba = (209, 232, 245, round(20 * max(0, 1 - (radius - .42) / .28)))
    return rgba


png('hero.png', 116, 2000, hero)
png('connection.png', 116, 2000, connection)
png('glow.png', 512, 512, glow)
png('utility.png', 1, 512, lambda x, y: (*mix((247, 251, 254), (231, 242, 249), y / 511), 255))
png('pricing-glow.png', 512, 512, lambda x, y: (93, 189, 232, round(36 * max(0, 1 - math.hypot(x - 255.5, y - 255.5) / 255.5))))
