"""
Figuras de las secciones 4.1 y 4.2 de la tesis (curva del VCO y barrido).

    python figuras_vco.py    ->   vco/*.pdf  y los numeros por consola

Lee las mediciones de VCO/ y de GPRv2/docs/PWM/mediciones/ y no las modifica.
"""
import csv
import glob
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import PchipInterpolator

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))
ZERO = os.path.join(RAIZ, "GPRv2", "docs", "PWM", "mediciones",
                    "2026-11-06-siglent_vco+triangular")
T = 99.95                    # ms, periodo medido con el Tektronix
VMIN, VMAX = 0.12, 3.06      # V, vertices de la triangular medidos con el Tektronix
C1, C2, GRIS, TINTA = "#2a78d6", "#eb6834", "#8a8984", "#333333"

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e4e4e4",
    "grid.linewidth": 0.6, "axes.edgecolor": GRIS, "text.color": TINTA,
    "axes.labelcolor": TINTA, "xtick.color": TINTA, "ytick.color": TINTA,
    "lines.linewidth": 1.4, "pdf.fonttype": 42, "axes.formatter.use_locale": True})
matplotlib.rcParams["axes.unicode_minus"] = True


def coma(eje, dec):
    eje.set_major_formatter(lambda x, _: f"{x:.{dec}f}".replace(".", ",").replace("-", "−"))


def curva(nombre):
    def num(s):
        return float(s.replace(",", "."))
    with open(os.path.join(RAIZ, "VCO", nombre), encoding="utf-8-sig") as f:
        filas = list(csv.DictReader(f))
    return np.array([num(r["Vin"]) for r in filas]), np.array([num(r["Freq"]) for r in filas])


def guardar(fig, nombre):
    fig.savefig(os.path.join(AQUI, "vco", nombre), bbox_inches="tight")
    plt.close(fig)


# ---- 4.1: curva estatica --------------------------------------------------
va, fa = curva("Caracteristica VCO.csv")
vo, fo = curva("Caracteristica VCO 2026-10-19.csv")
est = PchipInterpolator(vo, fo)


def sensibilidad(v, f):
    """Diferencias centradas: pendiente entre el punto anterior y el siguiente."""
    return (f[2:] - f[:-2]) / (v[2:] - v[:-2]), v[1:-1]


sens, vm = sensibilidad(vo, fo)
sensa, vma = sensibilidad(va, fa)
dif = fo - PchipInterpolator(va, fa, extrapolate=True)(vo)
uso = vo <= VMAX
enuso = (vm <= VMAX) & (vm >= VMIN)
print("rango octubre: %.1f a %.1f MHz" % (fo[0], fo[-1]))
print("f(%.2f) = %.1f, f(%.2f) = %.1f MHz" % (VMIN, est(VMIN), VMAX, est(VMAX)))
print("sensibilidad en uso: %.0f a %.0f MHz/V" % (sens[enuso].min(), sens[enuso].max()))
usoa = (vma <= VMAX) & (vma >= VMIN)
print("sensibilidad agosto en uso: %.0f a %.0f MHz/V; maximos en %.2f V (ago) y %.2f V (oct)" % (
    sensa[usoa].min(), sensa[usoa].max(), vma[sensa.argmax()], vm[sens.argmax()]))
for n, v, x in (("agosto", vma, sensa), ("octubre", vm, sens)):
    k = (v > 1.05) & (v < 1.65)
    print(n, " ".join("%.2f V:%.0f" % q for q in zip(v[k], x[k])))
print("octubre - agosto: media %.1f, rms %.1f, de %.1f a %.1f MHz" % (
    dif[uso].mean(), np.sqrt(np.mean(dif[uso] ** 2)), dif[uso].min(), dif[uso].max()))

fig, ax = plt.subplots(3, 1, figsize=(6.0, 5.0), sharex=True,
                       gridspec_kw={"height_ratios": [2, 1, 1]})
ax[0].plot(va, fa, "-o", color=C2, ms=4, label="agosto")
ax[0].plot(vo, fo, "--s", color=C1, ms=3, label="octubre")
ax[0].set_ylabel("Frecuencia [MHz]")
ax[0].legend(loc="upper left", frameon=False)
ax[1].plot(vma, sensa, "-o", color=C2, ms=4, label="agosto")
ax[1].plot(vm, sens, "--s", color=C1, ms=3, label="octubre")
ax[1].legend(loc="lower left", frameon=False)
ax[1].set_ylabel("Sensibilidad\n[MHz/V]")
ax[2].axhline(0, color=GRIS, lw=0.8)
ax[2].plot(vo, dif, "-o", color=TINTA, ms=3)
ax[2].set_ylabel("Octubre − agosto\n[MHz]")
ax[2].set_xlabel("Tensión de control $V_{in}$ [V]")
for a in ax:
    a.axvspan(VMIN, VMAX, color="#000000", alpha=0.045, lw=0)
coma(ax[2].xaxis, 1)
coma(ax[2].yaxis, 0)
fig.align_ylabels(ax)
fig.tight_layout()
guardar(fig, "vco_estatica.pdf")

# ---- 4.2: trazas de zero span ---------------------------------------------
def traza(mhz):
    for ruta in sorted(glob.glob(os.path.join(ZERO, "SSA_*.csv")), reverse=True):
        lineas = open(ruta, encoding="utf-8", errors="replace").read().splitlines()
        h = dict(l.split(",", 1) for l in lineas[:lineas.index("Trace Data")] if "," in l)
        if h["Start Frequency"] == h["Stop Frequency"] and float(h["Start Frequency"]) == mhz * 1e6:
            p = [float(l.split(",")[1]) for l in lineas[lineas.index("Trace Data") + 1:] if l.strip()]
            return np.linspace(0, float(h["Sweep Time(s)"].split(",")[0]) * 1e3, len(p)), np.array(p)


fig, ax = plt.subplots(3, 1, figsize=(6.0, 2.9), sharex=True, sharey=True)
for a, mhz in zip(ax, (1750, 1500, 1250)):
    a.plot(*traza(mhz), color=C1, lw=1)
    a.text(0.995, 0.80, "%d MHz" % mhz, transform=a.transAxes, ha="right", fontsize=8)
    coma(a.yaxis, 0)
ax[1].set_ylabel("Potencia [dBm]")
ax[2].set_xlabel("Tiempo desde el flanco de bajada del sincronismo [ms]")
ax[2].set_xlim(0, 100)
fig.tight_layout(h_pad=0.4)
guardar(fig, "vco_zerospan.pdf")

# ---- 4.2: f(t) y diferencia con la curva estatica -------------------------
f, t, _, s = np.loadtxt(os.path.join(ZERO, "zerospan_puntos.csv"), delimiter=",", skiprows=1).T
s = s == 1
tb = np.where(t < 0, t + T, t)
# Vertices: cruce de los ajustes de las dos rampas, como en analizar_zerospan.py
b = f < 1970
ps, pb = np.polyfit(t[s & b], f[s & b], 5), np.polyfit(tb[~s & b], f[~s & b], 5)
g = np.linspace(40, 60, 40001)
arriba = g[np.abs(np.polyval(ps, g) - np.polyval(pb, g)).argmin()]
g = np.linspace(-10, 10, 40001)
abajo = g[np.abs(np.polyval(ps, g) - np.polyval(pb, g + T)).argmin()]
ps = np.polyfit(t[s], f[s], 5)
fmax, fmin = np.polyval(ps, arriba), np.polyval(ps, abajo)
sub, baj = arriba - abajo, T - arriba + abajo
print("subida %.1f ms, bajada %.1f ms, %.0f a %.0f MHz (%.0f)" % (sub, baj, fmin, fmax, fmax - fmin))
frac = np.where(s, (t - abajo) / sub, 1 - (tb - arriba) / baj)     # 0 abajo, 1 arriba
desvio = f - (fmin + (fmax - fmin) * frac)
contra = f - est(VMIN + (VMAX - VMIN) * frac)
print("apartamiento de la recta: subida %.0f, bajada %.0f MHz" % (
    np.abs(desvio[s]).max(), np.abs(desvio[~s]).max()))
for n, m in (("subida", s), ("bajada", ~s)):
    print("barrido - estatica, %s: media %.1f, de %.1f a %.1f MHz" % (
        n, contra[m].mean(), contra[m].min(), contra[m].max()))

fig, ax = plt.subplots(3, 1, figsize=(6.0, 5.3), gridspec_kw={"height_ratios": [1.7, 1, 1]})
ax[0].plot([abajo, arriba, abajo + T], [fmin, fmax, fmin], "--", color=GRIS, lw=1, label="barrido lineal")
ax[0].plot(t[s], f[s], "o", color=C1, ms=4, label="subida")
ax[0].plot(tb[~s], f[~s], "s", mfc="none", color=C2, ms=4, label="bajada")
ax[0].set_xlabel("Tiempo [ms]")
ax[0].set_ylabel("Frecuencia [MHz]")
ax[0].legend(frameon=False, loc="lower center")
for a, y, texto in ((ax[1], desvio, "Apartamiento de\nla recta [MHz]"),
                    (ax[2], contra, "Barrido − estática\n[MHz]")):
    a.axhline(0, color=GRIS, lw=0.8)
    for m, mk, c, fc, n in ((s, "o", C1, C1, "subida"), (~s, "s", C2, "none", "bajada")):
        o = np.argsort(f[m])
        a.plot(f[m][o], y[m][o], "-", marker=mk, mfc=fc, color=c, ms=3.5, lw=1, label=n)
    a.set_ylabel(texto)
    coma(a.yaxis, 0)
ax[1].legend(frameon=False, loc="upper left", ncol=2)
ax[2].legend(frameon=False, loc="lower left", ncol=2)
ax[2].set_ylim(-36, 4)
ax[2].set_xlabel("Frecuencia [MHz]")
ax[1].sharex(ax[2])
ax[1].tick_params(labelbottom=False)
fig.align_ylabels(ax)
fig.tight_layout()
guardar(fig, "vco_barrido.pdf")
