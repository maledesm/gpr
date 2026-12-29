"""
Figura de la seccion 4.3 de la tesis (armonicos del VCO).

    python figura_armonicos.py    ->   vco/vco_armonicos.pdf  y los numeros por consola

Lee las trazas en Max Hold de GPRv2/docs/PWM/mediciones/ y no las modifica.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
MED = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "GPRv2", "docs", "PWM", "mediciones"))
# Las tres capturas mas completas. La primera del 2/11 (18:14:59) tiene huecos grandes.
TRAZAS = [("2/11, 18:15", "2026-11-02_vco_maxhold/SSA_261102181509.csv", "^"),
          ("2/11, 18:16", "2026-11-02_vco_maxhold/SSA_261102181608.csv", "s"),
          ("6/11", "2026-11-06-siglent_vco+triangular/SSA_261106172246.csv", "o")]
FMIN, FMAX = 983, 1999       # MHz, extremos del barrido (seccion 4.2)
VENTANA = 30                 # MHz a cada lado para buscar el maximo
C1, C2, C3, GRIS, TINTA = "#2a78d6", "#eb6834", "#1baf7a", "#8a8984", "#333333"

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e4e4e4",
    "grid.linewidth": 0.6, "axes.edgecolor": GRIS, "text.color": TINTA,
    "axes.labelcolor": TINTA, "xtick.color": TINTA, "ytick.color": TINTA, "pdf.fonttype": 42})


def leer(ruta):
    lineas = open(os.path.join(MED, ruta), encoding="utf-8", errors="replace").read().splitlines()
    d = [[float(x) for x in l.split(",")[:2]] for l in lineas[lineas.index("Trace Data") + 1:] if l.strip()]
    f, p = np.array(d).T
    return f / 1e6, p


def menos(eje):
    eje.set_major_formatter(lambda x, _: f"{x:.0f}".replace("-", "−"))


fig, ax = plt.subplots(2, 1, figsize=(6.0, 4.4), gridspec_kw={"height_ratios": [1.3, 1]})
todos = []
for (nombre, ruta, marca), color in zip(TRAZAS, (C3, C2, C1)):
    f, p = leer(ruta)
    maximo = lambda x: p[np.abs(f - x) <= VENTANA].max()
    # 2 f1 - VENTANA tiene que quedar por encima de la fundamental
    f1 = np.arange(1025, (f[-1] - VENTANA) / 2 + 1, 25)
    nivel = np.array([maximo(2 * x) - maximo(x) for x in f1])
    todos.append(nivel)
    print(" ".join("%d:%.1f" % q for q in zip(f1, nivel)))
    print("%s: %.0f a %.0f MHz, de %.1f a %.1f dB, media %.1f" % (
        nombre, f1[0], f1[-1], nivel.min(), nivel.max(), nivel.mean()))
    print("   final del barrido %.1f dBm, comienzo del armonico %.1f dBm, piso %.1f dBm" % (
        p[(f > 1900) & (f < 1966)].max(), p[(f > 2010) & (f < 2100)].max(), np.median(p[f < 950])))
    ax[1].plot(f1, nivel, "-" + marca, color=color, ms=4, lw=1.2, label=nombre)
todos = np.concatenate(todos)
print("todas: de %.1f a %.1f dB, media %.1f" % (todos.min(), todos.max(), todos.mean()))
print("superposicion: %d a %d MHz" % (2 * FMIN, FMAX))

f, p = leer(TRAZAS[-1][1])
for m, c, n in ((f <= FMAX, C1, "fundamental"), (f >= FMAX, C2, "segundo armónico")):
    ax[0].plot(f[m], p[m], color=c, lw=0.8, label=n)
ax[0].axvspan(2 * FMIN, FMAX, color="#000000", alpha=0.18, lw=0, label="superposición")
ax[0].set_ylim(-34, 12)
ax[0].set_xlim(800, 3200)
ax[0].set_xlabel("Frecuencia [MHz]")
ax[0].set_ylabel("Potencia [dBm]")
ax[0].legend(frameon=False, ncol=3, loc="upper center")
ax[1].set_ylim(-20, 0)
ax[1].set_yticks(range(-20, 1, 5))
ax[1].set_xlabel("Frecuencia de la fundamental [MHz]")
ax[1].set_ylabel("Segundo armónico\n[dBc]")
ax[1].legend(frameon=False, ncol=3, loc="upper center")
for a in ax:
    menos(a.yaxis)
fig.align_ylabels(ax)
fig.tight_layout()
fig.savefig(os.path.join(AQUI, "vco", "vco_armonicos.pdf"), bbox_inches="tight")
