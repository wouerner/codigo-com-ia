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
BG = (251, 249, 245)
INK = (22, 24, 28)
INK2 = (74, 79, 88)
ACCENT = (209, 80, 31)
LINE = (224, 217, 204)
DARK = (23, 26, 31)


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

    d.rounded_rectangle((72, 64, 118, 110), radius=11, fill=INK)
    d.text((95, 87), ">_", font=mono_b, fill=(255, 255, 255), anchor="mm")
    d.text((132, 74), "Código com IA", font=sans_b, fill=INK)
    d.text((132, 103), "DO PROMPT AO DEPLOY", font=small, fill=(118, 124, 134))

    cx, cy, cw, ch = 880, 160, 250, 326
    d.rounded_rectangle((cx, cy, cx + cw, cy + ch), radius=18, fill=DARK)
    for i, c in enumerate([(255, 143, 94), (224, 217, 204), (154, 212, 165)]):
        d.ellipse((cx + 22 + i * 18, cy + 22, cx + 32 + i * 18, cy + 32), fill=c)
    code = [
        ("# loop agentico", (139, 147, 160)),
        ("", None),
        ("1  especificar", (255, 157, 107)),
        ("2  escrever teste", (232, 228, 218)),
        ("3  agente implementa", (154, 212, 165)),
        ("4  revisar diff", (232, 228, 218)),
        ("5  commit pequeno", (232, 228, 218)),
        ("6  repetir", (232, 228, 218)),
        ("", None),
        ("# prova > opiniao", (139, 147, 160)),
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
    for label in ["8 semanas", "encontros ao vivo", "exercícios práticos", "slides por aula"]:
        tw = d.textlength(label, font=chip)
        d.rounded_rectangle((x, y, x + tw + 36, y + 46), radius=23, fill=(255, 255, 255), outline=LINE, width=2)
        d.text((x + 18, y + 23), label, font=chip, fill=INK, anchor="lm")
        x += tw + 50

    d.line((72, 584, 1128, 584), fill=LINE, width=2)
    d.text((72, 596), "codigo-com-ia · openbot.site", font=tiny, fill=(118, 124, 134))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, optimize=True)
    print("gerado:", OUT)


if __name__ == "__main__":
    main()
