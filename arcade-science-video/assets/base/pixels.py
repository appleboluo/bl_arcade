"""Shared 270 x 480 pixel canvas. Only the export step enlarges the pixels."""

from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from math import sin, cos, pi, exp, sqrt, atan2
import random, numpy as np
import os
from pathlib import Path

W, H, FPS = 270, 480, 30
Y, X = np.mgrid[:H, :W]


def clamp(a):
    return max(0, min(1, a))


def ease(t, a, b):
    u = clamp((t - a) / (b - a))
    return u * u * (3 - 2 * u)


def mix(a, b, t):
    return a + (b - a) * t


def rgb(c):
    return tuple(bytes.fromhex(c))


def canvas(bg):
    global im, d
    im = bg.copy() if isinstance(bg, Image.Image) else Image.new("RGB", (W, H), "#" + bg)
    d = ImageDraw.Draw(im)
    return im


def rect(c, x, y, u, v):
    d.rectangle((round(x), round(y), round(u), round(v)), fill="#" + c)


def poly(c, *xy):
    d.polygon(tuple(round(v) for v in xy), fill="#" + c)


def line(c, w, *xy):
    d.line(tuple(round(v) for v in xy), fill="#" + c, width=w)


def oval(c, x, y, a, b=None):
    if b is None:
        b = a
    d.ellipse((round(x - a), round(y - b), round(x + a), round(y + b)), fill="#" + c)


def glow(im, x, y, r, color, power=1):
    x, y = round(x), round(y)
    x0, y0, x1, y1 = (
        max(x - 2 * r, 0),
        max(y - 2 * r, 0),
        min(x + 2 * r, W),
        min(y + 2 * r, H),
    )
    if x0 >= x1 or y0 >= y1:
        return
    box = x0, y0, x1, y1
    fall = np.exp(-((X[y0:y1, x0:x1] - x) ** 2 + (Y[y0:y1, x0:x1] - y) ** 2) / (r * r))
    arr = np.asarray(im.crop(box)) + (fall * power)[:, :, None] * np.array(rgb(color))
    im.paste(Image.fromarray(arr.clip(0, 255).astype("uint8")), (x0, y0))


@lru_cache(None)
def font(sz, latin):
    custom = os.environ.get("ARCADE_LATIN" if latin else "ARCADE_CJK")
    candidates = [
        ("/System/Library/Fonts/" + ("Menlo.ttc" if latin else "STHeiti Medium.ttc"), 1),
        ("C:/Windows/Fonts/" + ("consolab.ttf" if latin else "msyhbd.ttc"), 0),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if latin else
         "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 0 if latin else 2),
    ]
    if custom:
        return ImageFont.truetype(custom, sz)
    for path, index in candidates:
        if Path(path).is_file():
            return ImageFont.truetype(path, sz, index=index)
    if latin:
        return font(sz, False)
    raise FileNotFoundError("请把 ARCADE_CJK 设置为支持中文的字体文件路径")


def txt(s, x, y, sz, c="fff6df", align="mm", edge=0, latin=False):
    f = font(sz, latin)
    d.text(
        (x, y),
        s,
        font=f,
        anchor=align,
        fill="#" + c,
        stroke_width=edge,
        stroke_fill="#0a0d1b",
    )


def grad(top, bot, a, b):
    for y in range(a, b):
        t = (y - a) / (b - a)
        d.line(
            (0, y, W, y),
            fill=tuple(round(mix(i, j, t)) for i, j in zip(rgb(top), rgb(bot))),
        )


def overlay(im, cx, cy, z):
    # Keep the camera at output resolution, so a pan never skips a source pixel.
    w, h = W / z, H / z
    x, y = (W - w) * cx / W, (H - h) * cy / H
    layer = Image.new("RGBA", (W, H))
    global d
    d = ImageDraw.Draw(layer)
    return im, (x, y, x + w, y + h), layer


def finish(layers, scale=4):
    im, box, layer = layers
    size = W * scale, H * scale
    out = im.resize(size, Image.Resampling.NEAREST, box)
    marks = layer.resize(size, Image.Resampling.NEAREST)
    out.paste(marks, (0, 0), marks)
    return out
