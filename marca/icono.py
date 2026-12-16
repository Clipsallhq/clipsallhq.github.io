# Ícono 1024x1024 de la app de TikTok de Clipsall: fondo morado-rosa, botón "play" blanco y texto "CLIPSALL".
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 1024; F = 'C:/Windows/Fonts/'
bg = Image.new('RGB', (S, S)); d = ImageDraw.Draw(bg)
for y in range(S):  # degradado rosa (arriba) a morado (abajo)
    t = y / S; d.line([(0, y), (S, y)], fill=(int(255 - 140 * t), int(62 - 30 * t), int(165 + 60 * t)))
mask = Image.new('L', (S, S), 0); m = ImageDraw.Draw(mask)
m.ellipse([292, 150, 732, 590], fill=255)                              # círculo (no rectángulo, para no parecerse al logo de YouTube)
m.polygon([(450, 265), (450, 475), (630, 370)], fill=0)                # triángulo de play recortado
fh = ImageFont.truetype(F + 'ariblk.ttf', 150)
m.text((S / 2, 800), 'CLIPS', font=fh, anchor='mm', fill=255)
fs = ImageFont.truetype(F + 'ariblk.ttf', 90)
m.text((S / 2, 920), 'ALL', font=fs, anchor='mm', fill=255)
sh = mask.filter(ImageFilter.GaussianBlur(18)).point(lambda v: v * 0.5)
bg.paste(Image.new('RGB', (S, S), (40, 0, 60)), (14, 14), sh); bg.paste(Image.new('RGB', (S, S), (255, 255, 255)), (0, 0), mask)
bg.save(sys.argv[1]); assert Image.open(sys.argv[1]).size == (S, S)
