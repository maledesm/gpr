"""
Foto de la placa de adquisicion (8.2): fondo blanco, un poco mas de luz y nombres.

    python figura_placa.py   ->   adquisicion/placa.jpg

placa_original.jpg es la foto sin editar y no se sube. Se quita lo que esta fuera de la
placa y sus cables, y se borran un + y un - escritos con fibra que eran de un armado
anterior. Los componentes no se tocan.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "adquisicion")
im = Image.open(os.path.join(D, "placa_original.jpg")).convert("RGB")
W, H = im.size
e = W / 607                       # los puntos estan medidos sobre 607 px de ancho
E = 4                             # contorno suave
m = Image.new("L", (W * E, H * E), 0)
dib = ImageDraw.Draw(m)
CONTORNOS = [
    [(96, 202), (480, 210), (481, 900), (104, 893)],                              # placa
    [(284, 206), (285, 196), (290, 176), (288, 158), (282, 150), (282, 118), (292, 112), (295, 103),
     (300, 98), (300, 40), (302, 0), (325, 0), (328, 40), (328, 98), (333, 103), (337, 113),
     (347, 118), (347, 150), (340, 158), (338, 176), (342, 196), (342, 208)],     # conector y cable
    [(431, 214), (433.3, 210), (463.3, 188.5), (496.7, 169.5), (536.7, 152), (563.3, 137), (583.3, 126.5),
     (608, 115), (608, 130), (580, 145.5), (546.7, 158), (520, 172.5), (493.3, 189), (468.3, 206), (453, 218)],  # cable azul
    [(73, 634), (84, 624), (110, 622), (110, 690), (78, 681), (73, 660)],                    # bornera
]
for c in CONTORNOS:
    dib.polygon([(x * e * E, y * e * E) for x, y in c], fill=255)
m = m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6 * e))
a = np.asarray(im, float) / 255


def borrar(a, x0, y0, x1, y1, corridos):
    """Tapa el rectangulo con el pedazo vecino de placa que mejor sigue los agujeros."""
    h, w, b = y1 - y0, x1 - x0, 6
    peso = np.zeros((h, w))
    peso[b:-b, b:-b] = 1
    peso = np.asarray(Image.fromarray((peso * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(2)), float)[..., None] / 255
    borde, aca = peso[..., 0] < 0.05, a[y0:y1, x0:x1]
    mejor = None
    for dy in range(-6, 60):
        for dx in corridos:
            otro = a[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
            if otro.shape != aca.shape or y1 + dy > 890 or x0 + dx < 106 or otro.max(axis=2).min() < 0.17:
                continue
            tono = (aca[borde] - otro[borde]).mean(axis=0)
            err = ((aca[borde] - otro[borde] - tono) ** 2).mean()
            if mejor is None or err < mejor[0]:
                mejor = (err, dx, dy, otro + tono)
    print("marca borrada con el pedazo a", mejor[1:3], "error", round(mejor[0] ** 0.5, 3))
    a[y0:y1, x0:x1] = np.clip(mejor[3], 0, 1) * peso + aca * (1 - peso)


a = a.copy()
borrar(a, 157, 785, 205, 835, range(45, 85))
borrar(a, 273, 795, 318, 827, range(-60, 61))
a = np.clip(a * 1.12, 0, 1) ** 0.82
k = np.asarray(m, float)[..., None] / 255
foto = Image.fromarray(((a * k + 1 - k) * 255).round().astype("uint8"))

S = 3 / e                         # ampliada para que las letras salgan nitidas
foto = foto.resize((round(W * S), round(H * S)), Image.LANCZOS)
IZQ, DER = 560, 640
hoja = Image.new("RGB", (foto.width + IZQ + DER, foto.height - 60), "white")
hoja.paste(foto, (IZQ, 0))
d = ImageDraw.Draw(hoja)
f = ImageFont.truetype("arial.ttf", 62)
for texto, (x, y), lado in [("Entrada del\nbatido (SMA)", (290, 150), "i"), ("Módulo\nPCM1808", (377, 420), "d"),
                            ("ESP32-C3", (368, 650), "d"), ("Sincronismo", (74, 655), "i"),
                            ("USB a la\ncomputadora", (303, 735), "d")]:
    px, py = IZQ + x * 3, y * 3
    caja = d.multiline_textbbox((0, 0), texto, font=f, spacing=10)
    an, al = caja[2] - caja[0], caja[3] + caja[1]
    if lado == "i":
        tx = IZQ + 210 - 60 - an if y > 300 else IZQ + 420 - an
        d.line([(tx + an + 20, py), (px, py)], fill="black", width=5)
    else:
        tx = IZQ + 1500
        d.line([(px, py), (tx - 20, py)], fill="black", width=5)
    d.ellipse([px - 10, py - 10, px + 10, py + 10], fill="black")
    d.multiline_text((tx, py - al / 2), texto, font=f, fill="black", spacing=10, align="right" if lado == "i" else "left")
hoja.save(os.path.join(D, "placa.jpg"), quality=90)
print(im.size, hoja.size)
