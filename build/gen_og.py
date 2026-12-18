# -*- coding: utf-8 -*-
"""Gera site/assets/og.png (1200x630) usado como imagem de preview do site.

Requer Pillow e as fontes DejaVu (presentes na maioria das distribuicoes Linux).
Uso, a partir da raiz do repositorio: python3 build/gen_og.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site", "assets", "og.png")
D = "/usr/share/fonts/truetype/dejavu/"

W, H = 1200, 630
# Paleta: https://coolors.co/palette/b7094c-a01a58-892b64-723c70-5c4d7d-455e89-2e6f95-1780a1-0091ad
RAMP = [
    (183, 9, 76), (160, 26, 88), (137, 43, 100), (114, 60, 112), (92, 77, 125),
    (69, 94, 137), (46, 111, 149), (23, 128, 161), (0, 145, 173),
]
BG = (250, 247, 250)
INK = (27, 20, 36)
INK2 = (74, 64, 84)
MUTED = (111, 100, 121)
ACCENT = (183, 9, 76)
LINE = (228, 219, 232)
DARK = (28, 19, 38)
BRAND_STOPS = [(183, 9, 76), (114, 60, 112), (46, 111, 149)]


def lerp_color(stops, t):
    t = max(0.0, min(1.0, t))
    seg = t * (len(stops) - 1)
    i = min(int(seg), len(stops) - 2)
    f = seg - i
    a, b = stops[i], stops[i + 1]
    return tuple(round(a[k] + (b[k] - a[k]) * f) for k in range(3))


def gradient_bar(w, h, stops):
    bar = Image.new("RGB", (w, h))
    px = bar.load()
    for x in range(w):
        c = lerp_color(stops, x / max(1, w - 1))
        for y in range(h):
            px[x, y] = c
    return bar


def gradient_tile(size, stops, radius):
    tile = Image.new("RGB", (size, size))
    px = tile.load()
    for y in range(size):
        for x in range(size):
            px[x, y] = lerp_color(stops, (x + y) / (2 * (size - 1)))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    return tile, mask


def font(name, size):
    return ImageFont.truetype(os.path.join(D, name), size)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    serif = font("DejaVuSerif.ttf", 70)
    sans = font("DejaVuSans.ttf", 24)
    sans_b = font("DejaVuSans-Bold.ttf", 26)
    chip = font("DejaVuSans-Bold.ttf", 19)
    mono = font("DejaVuSansMono.ttf", 17)
    mono_b = font("DejaVuSansMono-Bold.ttf", 22)
    small = font("DejaVuSans.ttf", 13)
    tiny = font("DejaVuSansMono.ttf", 14)

    img.paste(gradient_bar(W, 8, RAMP), (0, 0))

    tile, mask = gradient_tile(46, BRAND_STOPS, 11)
    img.paste(tile, (72, 64), mask)
    d.text((95, 87), ">_", font=mono_b, fill=(255, 255, 255), anchor="mm")
    d.text((132, 74), "Código com IA", font=sans_b, fill=INK)
    d.text((132, 103), "DO PROMPT AO DEPLOY", font=small, fill=MUTED)

    cx, cy, cw, ch = 880, 160, 250, 326
    d.rounded_rectangle((cx, cy, cx + cw, cy + ch), radius=18, fill=DARK)
    for i, c in enumerate([(255, 107, 158), (185, 138, 214), (102, 210, 234)]):
        d.ellipse((cx + 22 + i * 18, cy + 22, cx + 32 + i * 18, cy + 32), fill=c)
    code = [
        ("# loop agentico", (162, 148, 184)),
        ("", None),
        ("1  especificar", (255, 143, 179)),
        ("2  escrever teste", (236, 230, 242)),
        ("3  agente implementa", (127, 217, 232)),
        ("4  revisar diff", (236, 230, 242)),
        ("5  commit pequeno", (236, 230, 242)),
        ("6  repetir", (236, 230, 242)),
        ("", None),
        ("# prova > opiniao", (162, 148, 184)),
    ]
    yy = cy + 82
    for t, c in code:
        if c:
            d.text((cx + 24, yy), t, font=mono, fill=c)
        yy += 25

    d.text((72, 206), "Código com IA:", font=serif, fill=INK)
    d.text((72, 306), "do prompt ao", font=serif, fill=INK)
    w = d.textlength("do prompt ao ", font=serif)
    d.text((72 + w, 306), "deploy", font=serif, fill=ACCENT)

    d.text((72, 432), "Curso online de codificação agêntica para devs júnior.", font=sans, fill=INK2)

    x, y = 72, 500
    for label in ["7 semanas", "encontros ao vivo", "exercícios práticos", "slides por aula"]:
        tw = d.textlength(label, font=chip)
        d.rounded_rectangle((x, y, x + tw + 36, y + 46), radius=23, fill=(255, 255, 255), outline=LINE, width=2)
        d.text((x + 18, y + 23), label, font=chip, fill=INK, anchor="lm")
        x += tw + 50

    d.line((72, 584, 1128, 584), fill=LINE, width=2)
    d.text((72, 596), "codigo-com-ia · openbot.site", font=tiny, fill=MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, optimize=True)
    print("gerado:", OUT)


if __name__ == "__main__":
    main()
