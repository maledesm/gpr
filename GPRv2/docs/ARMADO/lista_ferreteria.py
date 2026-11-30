"""
Lista de compras de ferreteria para el armado de la carcasa del radar, en PDF (A4),
con un dibujo de cada cosa. Uso:

    C:/Users/tinch/venvs/gpr-win/Scripts/python.exe lista_ferreteria.py
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import (Polygon, Rectangle, Circle, FancyBboxPatch, Wedge,
                                RegularPolygon, Ellipse, PathPatch)
from matplotlib.path import Path

AQUI = os.path.dirname(os.path.abspath(__file__))
METAL, OSC, BORDE = "#c9ccd1", "#8d939b", "#3b3f45"
LATON, MADERA, GOMA, COBRE = "#d9b44a", "#c99a5b", "#2f2f2f", "#c87533"


# --- dibujos -------------------------------------------------------------------

def rosca(ax, x0, x1, r, paso, punta=False):
    """Cuerpo roscado horizontal de x0 a x1, radio r. Con punta, el ultimo tramo se
    afina hasta un punto y los filetes lo siguen (tornillo autorroscante)."""
    nucleo = 0.62 * r
    xt = x1 - 3.0 * r if punta else x1               # donde empieza a afinarse
    ax.add_patch(Polygon([[x0, -nucleo], [xt, -nucleo], [x1, 0], [xt, nucleo], [x0, nucleo]]
                         if punta else
                         [[x0, -nucleo], [x1, -nucleo], [x1, nucleo], [x0, nucleo]],
                         fc=OSC, ec=BORDE, lw=0.8))
    for x in np.arange(x0 + paso * 0.6, x1 - paso * 0.4, paso):
        k = 1.0 if x <= xt else max((x1 - x) / (x1 - xt), 0.0)
        if k < 0.15:
            continue
        a = r * k
        ax.add_patch(Polygon([[x - paso * 0.32, -a], [x + paso * 0.12, -a], [x + paso * 0.32, a],
                              [x - paso * 0.12, a]], fc=METAL, ec=BORDE, lw=0.7))


def cabeza(ax, tipo, x, r, h):
    """Cabeza de tornillo mirando a la izquierda, apoyada en x."""
    if tipo == "fresada":
        ax.add_patch(Polygon([[x, -r * 0.8], [x - h, -r * 2.1], [x - h, r * 2.1], [x, r * 0.8]],
                             fc=METAL, ec=BORDE, lw=1))
        ax.plot([x - h, x - h], [-r * 0.5, r * 0.5], color=BORDE, lw=2.5)
    else:  # redonda
        ax.add_patch(Wedge((x, 0), r * 2.0, 90, 270, fc=METAL, ec=BORDE, lw=1))
        ax.plot([x - r * 2.0, x - r * 1.2], [0, 0], color=BORDE, lw=2.5)


def tornillo(cab, autorroscante=False, largo=6.0, r=0.45):
    def f(ax):
        x0 = -largo / 2 + 0.6
        cabeza(ax, cab, x0, r, 0.9)
        rosca(ax, x0, largo / 2, r, 0.55 if autorroscante else 0.35, punta=autorroscante)
        ax.set_xlim(-largo / 2 - 1.2, largo / 2 + 0.6)
        ax.set_ylim(-2.2, 2.2)
    return f


def tuerca(ax):
    ax.add_patch(RegularPolygon((0, 0), 6, radius=1.6, orientation=np.pi / 6, fc=METAL, ec=BORDE, lw=1.2))
    ax.add_patch(Circle((0, 0), 0.75, fc="white", ec=BORDE, lw=1))
    for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
        ax.plot([0.55 * np.cos(a), 0.75 * np.cos(a)], [0.55 * np.sin(a), 0.75 * np.sin(a)], color=OSC, lw=0.8)
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2, 2)


def arandela(ax):
    ax.add_patch(Circle((0, 0), 1.6, fc=METAL, ec=BORDE, lw=1.2))
    ax.add_patch(Circle((0, 0), 0.7, fc="white", ec=BORDE, lw=1))
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2, 2)


def dentada(ax):
    n = 12
    pts = []
    for i in range(2 * n):
        a = i * np.pi / n
        rr = 1.75 if i % 2 == 0 else 1.35
        pts.append([rr * np.cos(a), rr * np.sin(a)])
    ax.add_patch(Polygon(pts, fc=METAL, ec=BORDE, lw=1))
    ax.add_patch(Circle((0, 0), 0.7, fc="white", ec=BORDE, lw=1))
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2, 2)


def ojal(ax):
    ax.add_patch(Circle((-1.2, 0), 1.1, fc=LATON, ec=BORDE, lw=1))
    ax.add_patch(Circle((-1.2, 0), 0.45, fc="white", ec=BORDE, lw=1))
    ax.add_patch(Rectangle((-0.3, -0.45), 1.3, 0.9, fc=LATON, ec=BORDE, lw=1))
    ax.add_patch(FancyBboxPatch((1.0, -0.6), 1.3, 1.2, boxstyle="round,pad=0.05", fc="#d23b3b", ec=BORDE, lw=1))
    ax.add_patch(Rectangle((2.3, -0.25), 0.9, 0.5, fc="#d23b3b", ec=BORDE, lw=1))
    ax.set_xlim(-2.6, 3.4); ax.set_ylim(-2, 2)


def cable(ax):
    t = np.linspace(0, 4 * np.pi, 400)
    ax.plot(1.5 * np.cos(t) * (1 - t / 30), 0.9 * np.sin(t) * (1 - t / 30), color="#1f6fd1", lw=3)
    ax.plot([1.3, 2.6], [0, -1.2], color="#1f6fd1", lw=3)
    ax.plot([2.6, 3.0], [-1.2, -1.45], color=COBRE, lw=2)
    ax.set_xlim(-2.4, 3.4); ax.set_ylim(-2, 2)


def liston(ax):
    ax.add_patch(Polygon([[-2.6, -0.6], [2.0, -0.6], [2.6, 0], [-2.0, 0]], fc="#e0b97f", ec=BORDE, lw=1))
    ax.add_patch(Rectangle((-2.6, -1.4), 4.6, 0.8, fc=MADERA, ec=BORDE, lw=1))
    ax.add_patch(Polygon([[2.0, -1.4], [2.6, -0.8], [2.6, 0], [2.0, -0.6]], fc="#a87b44", ec=BORDE, lw=1))
    for x in (-1.6, -0.4, 0.8):
        ax.plot([x, x], [-1.4, -0.6], color=BORDE, lw=0.8, ls="--")
    ax.set_xlim(-3, 3); ax.set_ylim(-2, 1.4)


def pasacable(ax):
    ax.add_patch(Ellipse((0, 0), 3.6, 3.6, fc=GOMA, ec="black", lw=1))
    ax.add_patch(Ellipse((0, 0), 2.6, 2.6, fc="#555555", ec="black", lw=0.8))
    ax.add_patch(Ellipse((0, 0), 1.3, 1.3, fc="white", ec="black", lw=1))
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2, 2)


def precinto(ax):
    t = np.linspace(-0.2, 1.75 * np.pi, 200)
    ax.plot(1.3 * np.cos(t), 1.3 * np.sin(t), color="#222222", lw=4)
    ax.add_patch(Rectangle((1.0, -0.45), 0.6, 0.6, fc="#222222"))
    ax.plot([1.3, 3.0], [-0.15, -0.15], color="#222222", lw=4)
    ax.add_patch(Rectangle((-2.5, -1.9), 1.2, 1.2, fc="white", ec=BORDE, lw=1))
    ax.add_patch(Rectangle((-2.3, -1.45), 0.8, 0.3, fc="#222222"))
    ax.set_xlim(-2.8, 3.2); ax.set_ylim(-2, 2)


def velcro(ax):
    ax.add_patch(Rectangle((-2.5, 0.2), 5.0, 0.9, fc="#3a3a3a", ec=BORDE, lw=1))
    ax.add_patch(Rectangle((-2.5, -1.1), 5.0, 0.9, fc="#5a5a5a", ec=BORDE, lw=1))
    for x in np.linspace(-2.3, 2.3, 18):
        ax.plot([x, x + 0.1], [1.1, 1.3], color="#3a3a3a", lw=1)
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2, 2)


def rollo(color, centro="white"):
    def f(ax):
        ax.add_patch(Circle((0, 0), 1.7, fc=color, ec=BORDE, lw=1))
        ax.add_patch(Circle((0, 0), 0.95, fc=centro, ec=BORDE, lw=1))
        ax.add_patch(Polygon([[1.2, -1.2], [2.9, -0.4], [2.6, 0.2], [1.6, -0.3]], fc=color, ec=BORDE, lw=1))
        ax.set_xlim(-2.4, 3.2); ax.set_ylim(-2, 2)
    return f


def termo(ax):
    for i, (c, w) in enumerate((("#d23b3b", 0.9), ("#222222", 0.7), ("#1f6fd1", 0.5), ("#2e9e44", 0.35))):
        y = 1.3 - i * 0.85
        ax.add_patch(FancyBboxPatch((-2.4, y - w / 2), 4.6, w, boxstyle="round,pad=0.02", fc=c, ec=BORDE, lw=0.8))
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2, 2)


def coaxil(ax):
    capas = ((2.6, "#222222"), (2.2, "#b0b0b0"), (1.8, "white"), (1.0, COBRE))
    for i, (l, c) in enumerate(capas):
        h = 0.9 - i * 0.2
        ax.add_patch(Rectangle((-2.6, -h / 2), l + 0.6 * i, h, fc=c, ec=BORDE, lw=0.8))
    ax.set_xlim(-2.8, 2.6); ax.set_ylim(-2, 2)


def resistencia(ax):
    ax.plot([-2.6, 2.6], [0, 0], color=OSC, lw=2)
    ax.add_patch(FancyBboxPatch((-1.2, -0.45), 2.4, 0.9, boxstyle="round,pad=0.1", fc="#e8d3a6", ec=BORDE, lw=1))
    for x, c in ((-0.7, "#ff8c00"), (-0.3, "#ff8c00"), (0.1, "#8b4513"), (0.7, LATON)):
        ax.add_patch(Rectangle((x, -0.55), 0.18, 1.1, fc=c))
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2, 2)


# --- la lista -------------------------------------------------------------------
# (dibujo, nombre, medida, cantidad, para que)
FERRETERIA = [
    (tornillo("fresada"), "Tornillo de máquina, cabeza fresada", "M3 × 16–20 mm",
     "6", "Chapa a las columnas, si el agujero de la columna es pasante (va con tuerca M3)."),
    (tornillo("fresada", True), "Tornillo autorroscante, cabeza fresada", "3,5 × 16 mm",
     "18", "Chapa a columnas con agujero ciego (6) y tacos de madera a la chapa (12)."),
    (tornillo("redonda", True), "Tornillo autorroscante para madera, cabeza redonda", "3 × 12–16 mm",
     "30", "Placas sobre los tacos (generador, ×4,95, boost, pasabajos, PCM1808, ESP32)."),
    (tornillo("redonda", True, largo=5.0, r=0.35), "Tornillo autorroscante chico, cabeza redonda", "2–2,2 × 12 mm",
     "16", "Módulos Mini-Circuits sobre tacos de madera."),
    (tornillo("redonda", largo=5.0, r=0.35), "Tornillo de máquina, cabeza redonda", "M2 × 12–16 mm",
     "16", "Módulos Mini-Circuits que van atornillados a la chapa (con tuerca M2)."),
    (tuerca, "Tuerca", "M3", "26", "Para los tornillos fresados M3 (6) y repuesto (20)."),
    (tuerca, "Tuerca", "M2", "16", "Para los tornillos M2 de los módulos."),
    (arandela, "Arandela plana", "M3", "50", "Debajo de cada tornillo de placa, para no romper el impreso."),
    (arandela, "Arandela plana", "M2", "16", "Para los tornillos M2 de los módulos."),
    (dentada, "Arandela dentada (estrella)", "M3", "10", "Donde se toma masa de la chapa o de la cinta, muerde el metal."),
    (ojal, "Terminal de ojal para crimpar", "M3, para cable de ~1 mm²", "6", "Cable de masa entre la chapa y la cinta (masa estrella)."),
    (cable, "Cable unipolar flexible", "~1 mm²", "1 m", "Masa estrella y alimentación entre pisos."),
    (liston, "Listón de madera", "10 × 10 mm (o similar)", "50 cm", "Se corta en tacos de 10 mm que reemplazan a los separadores."),
    (pasacable, "Pasacables de goma (grommet)", "según el agujero, ~6–8 mm", "6", "Agujeros de la chapa por donde cruzan cables, y salida del USB."),
    (precinto, "Precintos chicos y bases adhesivas", "~2,5 × 100 mm", "20 + 10", "Atar y fijar los cables adentro de la caja."),
    (velcro, "Velcro adhesivo", "~2 cm de ancho", "30 cm", "Sujetar el powerbank y poder sacarlo."),
    (rollo("#f2f2f2"), "Cinta doble faz gruesa (espuma)", "~2 cm de ancho", "1 rollo", "Pegar los tacos de madera sobre la cinta de abajo."),
    (termo, "Termocontraíble surtido", "2 a 8 mm", "1 surtido", "Uniones soldadas, mallas de los cables blindados, LED."),
]
ELECTRONICA = [
    (rollo(COBRE), "Cinta de cobre con adhesivo conductor", "~25–50 mm de ancho", "1 rollo",
     "Plano de masa de abajo. El adhesivo de la de aluminio no conduce."),
    (coaxil, "Cable coaxil fino (RG-174 o RG-316) o de audio mallado", "", "1–2 m",
     "Batido del pasabajos al PCM1808, triangular y sync entre pisos."),
    (resistencia, "Resistencia para el LED", "330 Ω a 1 kΩ, 1/4 W", "2", "LED del powerbank a 5 V."),
]


# --- pagina ----------------------------------------------------------------------

# Para mostrarle al ferretero: solo nombre, medida y cantidad, como se pide en el mostrador.
# (dibujo, como se pide, medida, cantidad)
FERRETERO = [
    (tornillo("fresada"), "Tornillo métrico cabeza fresada (avellanada)", "M3 × 20 mm", "6"),
    (tornillo("fresada", True), "Tornillo Parker cabeza fresada", "3,5 × 16 mm", "18"),
    (tornillo("redonda", True), "Tornillo para madera cabeza tanque", "3 × 16 mm", "30"),
    (tornillo("redonda", True, largo=5.0, r=0.35), "Tornillo Parker cabeza tanque",
     "2 o 2,2 × 12 mm", "16"),
    (tornillo("redonda", largo=5.0, r=0.35), "Tornillo métrico cabeza tanque",
     "M2 × 16 mm  (si no hay, rosca 2-56)", "16"),
    (tuerca, "Tuerca hexagonal", "M3", "26"),
    (tuerca, "Tuerca hexagonal", "M2", "16"),
    (arandela, "Arandela plana", "M3 (3 mm)", "50"),
    (arandela, "Arandela plana", "M2 (2 mm)", "16"),
    (dentada, "Arandela estrella (dentada)", "M3 (3 mm)", "10"),
    (ojal, "Terminal ojal preaislado", "para cable de 1 mm, agujero de 3 mm", "6"),
    (rollo("#f2f2f2"), "Cinta doble faz de espuma", "2 cm de ancho", "1 rollo"),
    (rollo(COBRE), "Cinta de cobre autoadhesiva", "25 a 50 mm de ancho, con adhesivo conductor", "1 rollo"),
]


def pagina_ferretero(pdf):
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.text(0.06, 0.965, "Pedido", fontsize=20, weight="bold", va="top")
    fig.text(0.06, 0.93, "Medidas en milímetros (diámetro × largo).", fontsize=10.5, color="#444444",
             va="top")
    fig.text(0.94, 0.905, "cantidad", fontsize=10, color="#444444", ha="right", va="bottom")
    alto = 0.86 / 13
    for k, (dib, nombre, medida, cant) in enumerate(FERRETERO):
        y = 0.905 - (k + 1) * alto
        ax = fig.add_axes([0.06, y + 0.006, 0.17, alto - 0.012])
        ax.set_aspect("equal"); ax.axis("off")
        dib(ax)
        fig.text(0.26, y + alto * 0.63, nombre, fontsize=12, weight="bold", va="center")
        fig.text(0.26, y + alto * 0.30, medida, fontsize=13, color="#1f4fa0", va="center")
        fig.text(0.94, y + alto * 0.48, cant, fontsize=18, weight="bold", ha="right", va="center")
        fig.add_artist(plt.Line2D([0.06, 0.94], [y, y], transform=fig.transFigure, color="#cccccc", lw=0.8))
    pdf.savefig(fig)
    plt.close(fig)


def pagina(pdf, titulo, sub, items, inicio=1):
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.text(0.06, 0.965, titulo, fontsize=17, weight="bold", va="top")
    fig.text(0.06, 0.935, sub, fontsize=9.5, color="#444444", va="top")
    alto = 0.86 / 12
    k = -1
    fila = 0
    for it in items:
        fila += 1
        y = 0.905 - fila * alto
        if isinstance(it, str):                 # titulo de seccion dentro de la pagina
            fig.text(0.06, y + alto * 0.35, it, fontsize=13, weight="bold", color="#1f4fa0", va="center")
            continue
        k += 1
        dib, nombre, medida, cant, para = it
        fig.add_artist(Rectangle((0.06, y + alto * 0.42), 0.022, 0.016, transform=fig.transFigure,
                                 fill=False, ec="#333333", lw=1.2))
        ax = fig.add_axes([0.1, y + 0.006, 0.17, alto - 0.012])
        ax.set_aspect("equal"); ax.axis("off")
        dib(ax)
        fig.text(0.30, y + alto * 0.72, f"{inicio + k}. {nombre}", fontsize=11, weight="bold", va="center")
        fig.text(0.30, y + alto * 0.46, (f"{medida}   ·   " if medida else "") + f"cantidad: {cant}",
                 fontsize=10, color="#1f4fa0", va="center")
        fig.text(0.30, y + alto * 0.20, para, fontsize=8.6, color="#444444", va="center", wrap=True)
        fig.add_artist(plt.Line2D([0.06, 0.94], [y, y], transform=fig.transFigure, color="#dddddd", lw=0.8))
    pdf.savefig(fig)
    plt.close(fig)


# Lo que ya tienen (va a "Para llevar") y lo que no se compra (2026-11-30).
YA_TENEMOS = ("Cable unipolar", "Listón", "Pasacables", "Precintos", "Termocontraíble", "Resistencia")
NO_VA = ("Velcro", "Cable coaxil")


def main():
    destino = os.path.join(AQUI, "lista_ferreteria.pdf")
    todo = FERRETERIA + ELECTRONICA
    es = lambda it, claves: any(it[1].startswith(c) for c in claves)
    ferreteria = [it for it in FERRETERIA if not es(it, YA_TENEMOS + NO_VA)]
    electronica = [it for it in ELECTRONICA if not es(it, YA_TENEMOS + NO_VA)]
    llevar = [it for it in todo if es(it, YA_TENEMOS)]
    sub = "Armado de la carcasa del GPR. Cantidades con ~50 % de repuesto."
    with PdfPages(destino) as pdf:
        pagina(pdf, "Para comprar en la ferretería", sub, ferreteria)
        pagina(pdf, "Para comprar en electrónica, y para llevar",
               "Arriba lo que hay que comprar. Abajo lo que ya tenemos y hay que acordarse de llevar.",
               electronica + ["Ya lo tenemos: acordarse de llevar"] + llevar,
               inicio=len(ferreteria) + 1)
    print(destino)
    destino = os.path.join(AQUI, "pedido_ferreteria.pdf")
    with PdfPages(destino) as pdf:
        pagina_ferretero(pdf)
    print(destino)


if __name__ == "__main__":
    main()
