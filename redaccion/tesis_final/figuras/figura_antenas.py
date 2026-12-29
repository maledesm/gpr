"""Foto de las dos antenas bocina, para la seccion 3.3.

Deja el fondo en blanco. Las bocinas y los cables quedan como en la foto. La
original (la captura del telefono recortada) queda en
arquitectura/antenas_original.jpg.
"""
import os
import cv2
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "arquitectura")
im = Image.open(os.path.join(AQUI, "antenas_original.jpg")).convert("RGB")
im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
K = im.width / 874                       # contornos medidos sobre 874 px de ancho

ATRAS = [(250.5, 19), (330, 92), (412, 170), (454, 177), (560, 192), (607, 199), (702, 212), (728, 325), (695, 380), (600, 367),
         (500, 351), (395, 335), (292, 374), (220, 335), (186, 292), (180.5, 198)]
ADELANTE = [(162, 271), (270, 358), (383, 447), (580, 469), (774, 492), (804, 610), (828, 693), (777, 741),
            (600, 727), (480, 708), (367, 692), (280, 723), (102, 793), (26.5, 638), (64, 545), (100.5, 445),
            (131, 355)]
CABLE = [[(682, 232), (690, 218), (705, 206), (725, 201), (750, 211), (775, 238), (792, 280), (803, 340),
          (807, 400), (804, 450), (795, 500), (780, 550), (755, 600)],
         [(740, 560), (765, 530), (782, 508), (775, 540), (750, 600)],
         [(750, 600), (700, 665), (645, 737), (600, 767), (555, 787), (545, 806)],
         [(755, 600), (705, 668), (648, 737), (625, 765), (600, 795), (575, 822)]]


def poligonos(lista):
    m = np.zeros((im.height, im.width), np.uint8)
    for p in lista:
        cv2.fillPoly(m, [np.round(np.array(p) * K).astype(np.int32)], 255)
    return m


foto = np.asarray(im)
bocinas = gaussian_filter(poligonos([ATRAS, ADELANTE]) / 255, 1.5)

franja = np.zeros((im.height, im.width), np.uint8)
for p in CABLE:
    cv2.polylines(franja, [np.round(np.array(p) * K).astype(np.int32)], False, 255, round(13 * K))
lum = gaussian_filter(foto.astype(float).mean(2), 0.8)
color = gaussian_filter(foto.astype(float), (0.8, 0.8, 0))
color = color.max(2) - color.min(2)
cables = franja / 255 * np.clip((88 - lum) / 35, 0, 1) * np.clip((45 - color) / 15, 0, 1)

a = np.maximum(bocinas, cables)[..., None]
im = Image.fromarray((foto * a + 255 * (1 - a)).round().astype(np.uint8))
im = im.crop([round(v * K) for v in (12, 8, 842, 803)])
im.save(os.path.join(AQUI, "antenas.jpg"), quality=90)
print(im.size)
