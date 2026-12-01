# Draws the app icon with code: a stack of bevelled tetromino blocks on a dark tile.
from PIL import Image, ImageDraw
import sys
out = sys.argv[1]
def shade(c, a):
    return tuple(int(v + (255 - v) * a) if a >= 0 else int(v * (1 + a)) for v in c)
def icon(size, maskable):
    S = 4 * size
    im = Image.new('RGB', (S, S), (11, 14, 26))
    d = ImageDraw.Draw(im)
    for y in range(S):  # soft top glow
        t = y / S; c = (int(26 - 15 * t), int(32 - 18 * t), int(72 - 46 * t))
        d.line([(0, y), (S, y)], fill=c)
    safe = 0.62 if maskable else 0.78
    cell = S * safe / 4
    ox = (S - cell * 4) / 2; oy = (S - cell * 4) / 2
    blocks = [  # real pieces on a 4x4 grid: T on top, vertical I on the right, O bottom-left, a gap in col 2
        (1, 0, (180, 76, 255)), (0, 1, (180, 76, 255)), (1, 1, (180, 76, 255)), (2, 1, (180, 76, 255)),
        (3, 0, (0, 229, 255)), (3, 1, (0, 229, 255)), (3, 2, (0, 229, 255)), (3, 3, (0, 229, 255)),
        (0, 2, (255, 213, 0)), (1, 2, (255, 213, 0)), (0, 3, (255, 213, 0)), (1, 3, (255, 213, 0)),
    ]
    p = cell * 0.13
    for cx, cy, col in blocks:
        x, y = ox + cx * cell, oy + cy * cell
        d.rectangle([x, y, x + cell, y + cell], fill=col)
        d.polygon([(x, y), (x + cell, y), (x + cell - p, y + p), (x + p, y + p), (x + p, y + cell - p), (x, y + cell)], fill=shade(col, 0.45))
        d.polygon([(x + cell, y + cell), (x, y + cell), (x + p, y + cell - p), (x + cell - p, y + cell - p), (x + cell - p, y + p), (x + cell, y)], fill=shade(col, -0.4))
        d.rectangle([x + p, y + p, x + cell - p, y + cell - p], fill=shade(col, 0.15))
        d.rectangle([x, y, x + cell, y + cell], outline=(7, 9, 18), width=max(2, int(S / 160)))
    return im.resize((size, size), Image.LANCZOS)
icon(192, False).save(out + '/icon-192.png')
icon(512, False).save(out + '/icon-512.png')
icon(512, True).save(out + '/icon-maskable-512.png')
icon(180, False).save(out + '/apple-touch-icon.png')
