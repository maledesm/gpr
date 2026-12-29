"""Foto del prototipo recibido, para la seccion 3.1.

Corrige la luz, deja el fondo en blanco (mesa, carton, marcas de lapiz y
restos de pegamento) y numera los modulos. Los modulos y los cables quedan como
en la foto. La original queda en
arquitectura/prototipo_original.jpg.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "arquitectura")
im = ImageOps.exif_transpose(Image.open(os.path.join(AQUI, "prototipo_original.jpg"))).convert("RGB")
K = im.width / 1500                      # coordenadas medidas sobre 1500 px de ancho
X0, Y0, X1, Y1 = 125, 285, 945, 1475
im = im.crop([round(v * K) for v in (X0, Y0, X1, Y1)])

# Luz: el carton es blanco, se estima su brillo por zona y se empareja.
a = np.asarray(im).astype(float)
n = 8
h, w = (d // n for d in a.shape[:2])
yy, xx = np.mgrid[0:h, 0:w] * n
chico = a[::n, ::n][:h, :w]
lum = chico.mean(2)
sat = chico.max(2) - chico.min(2)
papel = (lum > 135) & (sat < 45) & (xx > 0.12 * a.shape[1])
def base(x, y):
    x, y = x / a.shape[1], y / a.shape[0]
    return np.stack([np.ones_like(x), x, y, x * y, x * x, y * y], -1)
Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(float)
B = base(X, Y)
for c in range(3):
    m = papel.copy()
    for _ in range(4):                   # descarta lo que no es carton
        coef = np.linalg.lstsq(base(xx[m] * 1.0, yy[m] * 1.0), chico[m][:, c], rcond=None)[0]
        r = chico[..., c] - base(xx * 1.0, yy * 1.0) @ coef
        m = papel & (np.abs(r) < 18)
    a[..., c] *= 238 / np.clip(B @ coef, 120, None)
a = 255 * (np.clip(a, 0, 255) / 255) ** 0.88
im = Image.fromarray(a.astype(np.uint8)).resize((im.width * 2, im.height * 2), Image.LANCZOS)

# --- Fondo blanco -----------------------------------------------------------
# Coordenadas en pixeles de la imagen ya recortada y ampliada (1654 x 2400).
# G corre las que se midieron sobre la mitad de abajo.
from scipy.ndimage import binary_dilation, gaussian_filter, label, uniform_filter
G = 1170


def baja(p):
    return [(x, y + G) for x, y in p]


def caja(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


MODULOS = [
    # alimentacion, amplificador y VCO
    [(2, 552), (64, 541), (55, 508), (128, 495), (142, 526), (182, 520), (170, 490), (243, 478),
     (262, 497), (350, 476), (497, 945), (150, 1035)],
    [(752, 22), (1048, 58), (1063, 326), (763, 300)],
    [(722, 386), (985, 412), (975, 641), (715, 615)],
    caja(880, 290, 915, 400), caja(783, 384, 860, 412), caja(862, 391, 934, 412),
    # atenuador y LNA de transmision
    caja(838, 622, 893, 806), [(828, 804), (902, 808), (895, 926), (822, 920)], caja(824, 918, 888, 1022),
    [(832, 1025), (957, 1040), (950, 1162), (828, 1158)],
    caja(777, 1078, 832, 1112), caja(800, 1038, 834, 1064), caja(797, 1130, 832, 1156),
    caja(948, 1094, 978, 1128), caja(885, 1160, 945, 1203), caja(814, 1158, 878, 1260),
    baja(caja(812, 0, 875, 188)), baja(caja(800, 175, 885, 195)),
    # divisor y sus dos salidas
    baja([(668, 185), (1015, 195), (1003, 545), (650, 532)]),
    baja(caja(692, 530, 785, 553)), baja(caja(702, 550, 776, 802)),
    baja([(678, 806), (806, 806), (806, 860), (816, 870), (814, 925), (804, 935), (804, 1035), (816, 1050),
          (816, 1135), (800, 1165), (690, 1165), (676, 1145), (676, 1060), (690, 1035), (690, 985), (678, 975),
          (680, 930), (672, 920), (672, 868), (680, 850)]),
    baja(caja(706, 1160, 774, 1193)), baja(caja(722, 1190, 784, 1240)),
    baja(caja(870, 540, 945, 556)), baja(caja(882, 550, 937, 740)),
    # mezclador y salida de IF
    baja([(848, 725), (980, 722), (980, 765), (938, 768), (938, 818), (980, 818), (980, 852), (938, 852),
          (935, 868), (848, 866), (845, 838), (825, 838), (825, 812), (845, 812), (845, 775), (825, 775),
          (825, 748), (848, 748)]),
    baja(caja(876, 864, 933, 940)), baja(caja(862, 938, 946, 1130)), baja(caja(870, 1125, 938, 1146)),
    baja(caja(880, 1140, 933, 1240)),
    # LNA de recepcion y cable de la antena
    baja(caja(938, 766, 1112, 818)), baja([(1108, 778), (1248, 773), (1236, 896), (1108, 893)]),
    baja(caja(1112, 737, 1138, 782)), baja(caja(1154, 716, 1186, 780)), baja(caja(1203, 737, 1229, 778)),
    baja(caja(1146, 888, 1180, 904)), baja(caja(1062, 838, 1112, 886)),
    baja(caja(1245, 768, 1328, 808)), baja(caja(1322, 740, 1390, 836)), baja(caja(1383, 720, 1524, 850)),
    baja(caja(1518, 758, 1660, 804)),
    # borneras y punta de la pinza roja
    [(1458, 998), (1530, 995), (1545, 1030), (1540, 1068), (1470, 1060)],
    [(1545, 950), (1592, 968), (1556, 1032), (1524, 1022)],
    baja([(1222, 95), (1312, 95), (1315, 165), (1222, 168)]),
]
# De esos, los conectores, que tienen sombra al costado
CONECTORES = [
    caja(838, 622, 893, 806), caja(824, 918, 888, 1022), caja(777, 1078, 832, 1112),
    caja(800, 1038, 834, 1064), caja(797, 1130, 832, 1156), caja(948, 1094, 978, 1128),
    caja(814, 1158, 878, 1260), baja(caja(812, 0, 875, 174)), baja(caja(702, 553, 776, 802)),
    baja(caja(692, 530, 785, 553)), baja(caja(870, 546, 945, 556)), baja(caja(882, 556, 937, 724)),
    baja(caja(876, 868, 933, 940)), baja(caja(862, 938, 946, 1130)), baja(caja(870, 1125, 938, 1146)),
    baja(caja(938, 722, 980, 768)), baja(caja(938, 818, 980, 852)), baja(caja(825, 748, 845, 838)),
    baja(caja(980, 766, 1108, 818)), baja(caja(1112, 737, 1138, 772)), baja(caja(1154, 716, 1186, 772)),
    baja(caja(1203, 737, 1229, 772)), baja(caja(1062, 838, 1106, 886)), baja(caja(1248, 768, 1328, 808)),
    baja(caja(1322, 740, 1390, 836)), baja(caja(1383, 720, 1524, 850)), baja(caja(706, 1160, 774, 1193)),
    baja(caja(672, 806, 816, 1165)), caja(880, 290, 915, 383), caja(885, 1163, 945, 1203),
    baja(caja(722, 1190, 784, 1240)), baja(caja(1518, 758, 1660, 804)),
]
# Cables: se toma lo oscuro o con color dentro de una franja. (ancho, puntos)
CABLES = [
    (34, [(770, 125), (660, 180), (560, 280), (540, 330), (580, 400), (640, 445), (650, 500), (600, 610),
          (500, 730), (420, 780)]),
    (34, [(770, 158), (670, 195), (615, 290), (612, 370), (650, 460), (705, 560), (712, 610), (660, 690),
          (560, 735), (410, 745)]),
    (34, [(800, 375), (720, 358), (630, 380), (540, 430), (510, 490), (505, 570), (460, 640), (390, 705)]),
    (34, [(836, 396), (825, 375), (780, 350), (720, 345), (640, 385), (590, 460), (545, 560), (470, 640), (385, 680)]),
    (46, [(960, 305), (968, 395), (990, 500), (1060, 580), (1170, 625), (1300, 625), (1430, 600), (1660, 508)]),
    (40, [(995, 305), (985, 395), (1000, 480), (1060, 545), (1170, 625), (1300, 660), (1450, 672), (1560, 665),
          (1660, 618)]),
    (44, [(955, -5), (1050, 140), (1110, 290), (1160, 480), (1190, 750), (1210, 960)]),
    (100, [(1210, 960), (1225, 1100), (1232, 1240)]), (56, baja([(1232, 0), (1240, 90), (1235, 165)])),
    (50, [(840, -5), (1050, 185), (1300, 390), (1660, 735)]),
    (50, [(1600, 675), (1630, 715), (1665, 775)]), (120, [(1665, 790), (1600, 900), (1562, 975)]),
    (36, [(365, 960), (370, 1050), (400, 1140), (450, 1185), (520, 1195), (700, 1175), (830, 1167),
          (990, 1185), (1110, 1165), (1250, 1085), (1330, 1045), (1460, 1015), (1500, 1015)]),
    (36, [(400, 960), (412, 1060), (420, 1180)] + baja([(418, 0), (425, 150), (460, 260), (540, 340), (620, 365),
          (700, 355), (820, 300), (960, 215), (1080, 140), (1140, 100)]) + [(1160, 1245), (1250, 1165),
          (1360, 1095), (1490, 1025)]),
    (36, baja([(1000, 200), (1060, 150), (1155, 105), (1230, 115)])),
    (34, baja([(995, 215), (985, 260), (1010, 340), (1060, 430), (1090, 540), (1097, 700), (1095, 880)])),
    (32, [(945, 1185), (1010, 1215)] + baja([(1090, 110), (1150, 190), (1220, 300), (1310, 400), (1400, 450),
          (1480, 440), (1530, 380), (1535, 330), (1500, 230), (1450, 110), (1435, 0)]) + [(1445, 1110),
          (1480, 1040)]),
]
# Los dos cables claros con rayas: se conserva la franja con el blanco subido.
RAYADOS = [
    (22, [(1205, 1085), (1160, 1095), (1120, 1140), (1112, 1185)] + baja([(1130, 60), (1165, 100), (1215, 120)])),
    (22, [(1265, 1100), (1310, 1125), (1350, 1160), (1385, 1215)] + baja([(1392, 70), (1370, 140), (1290, 185),
          (1200, 205), (1140, 180), (1090, 130), (1030, 60), (950, 15)])),
    (24, baja([(1220, 120), (1110, 135), (1020, 105), (920, 85), (810, 75), (720, 110), (660, 180), (643, 250),
          (655, 330), (690, 385), (760, 460), (880, 550), (960, 640), (1010, 710), (1060, 820), (1085, 855)])),
]


# Restos del carton que caen dentro de una franja
SACAR = [caja(1160, 725, 1177, 775), [(440, 774), (482, 745), (482, 790), (440, 805)], [(1625, 640), (1660, 628), (1660, 712), (1640, 694)],
         caja(1255, 940, 1275, 1020)]


def franjas(lista):
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for ancho, p in lista:
        d.line(p, fill=255, width=ancho, joint="curve")
    return gaussian_filter(np.asarray(m, float) / 255, 2)


foto = np.asarray(im, float)
m = Image.new("L", im.size, 0)
d = ImageDraw.Draw(m)
for p in MODULOS:
    d.polygon(p, fill=255)
modulos = np.asarray(m) > 0
suave = gaussian_filter(foto, (0.8, 0.8, 0))
lum, sat = suave.mean(2), suave.max(2) - suave.min(2)
# Sombra sobre el carton al costado de los conectores: gris parejo que toca el borde
gris = foto.mean(2)
ruido = np.sqrt(np.clip(uniform_filter(gris ** 2, 5) - uniform_filter(gris, 5) ** 2, 0, None))
m = Image.new("L", im.size, 0)
d = ImageDraw.Draw(m)
for q in CONECTORES:
    d.polygon(q, fill=255)
zona = np.asarray(m) > 0
liso = zona & (ruido < 7) & (sat < 48) & (lum > 105)
borde = zona & binary_dilation(~zona, iterations=3)
etiq, _ = label(liso)
toca = np.unique(etiq[borde & liso])
sombra = np.isin(etiq, toca[toca > 0])
sombra = binary_dilation(sombra, iterations=2) & zona & (lum > 90)
modulos = gaussian_filter((modulos & ~sombra).astype(float), 1.1)
m = Image.new("L", im.size, 0)
d = ImageDraw.Draw(m)
for q in SACAR:
    d.polygon(q, fill=255)
sacar = np.asarray(m) > 0
tinta = np.clip(np.maximum((140 - lum) / 40, (sat - 58) / 30), 0, 1)
alfa = np.maximum(modulos, franjas(CABLES) * tinta * ~sacar)[..., None]
claro = np.clip((foto - 20) / 185, 0, 1) * 255
r = franjas(RAYADOS)[..., None]
base_blanca = claro * r + 255 * (1 - r)
res = foto * alfa + base_blanca * (1 - alfa)
# Motas sueltas y grises muy claros que quedan del carton
etiq, n = label(res.min(2) < 215)
area = np.bincount(etiq.ravel())
area[0] = 0
grande = binary_dilation((area > 900)[etiq], iterations=3) | (modulos > 0.01)     # los modulos no se tocan
res = np.where(grande[..., None], res, 255)
im = Image.fromarray(res.round().astype(np.uint8))

ROTULOS = [(1, 470, 325), (2, 622, 628), (3, 490, 715), (4, 480, 830), (5, 420, 1090),
           (6, 708, 1345), (7, 628, 1322), (8, 180, 505)]
FUENTE = ImageFont.truetype("arialbd.ttf", round(26 * K * 2))
d = ImageDraw.Draw(im)
RAD = 19 * K * 2
for num, x, y in ROTULOS:
    cx, cy = (x - X0) * K * 2, (y - Y0) * K * 2
    d.ellipse([cx - RAD, cy - RAD, cx + RAD, cy + RAD], fill="white", outline="black", width=5)
    d.text((cx, cy), str(num), fill="black", font=FUENTE, anchor="mm")
im.save(os.path.join(AQUI, "prototipo.jpg"), quality=90)
print(im.size)
# Control: dentro de los modulos la imagen tiene que ser la de la foto
ctl = (modulos > 0.995) & (r[..., 0] == 0)
print("diferencia maxima en los modulos:", np.abs(res - foto)[ctl].max())
