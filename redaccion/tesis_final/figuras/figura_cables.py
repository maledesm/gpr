"""
Figuras y numeros de los cables: seccion 4.4 y apendice D.2 de la tesis.

    python figura_cables.py    ->   cables/cables_perdidas.pdf     perdida por metro (4.4)
                                    cables/cables_indicios.pdf     S11 y desvio de fase (D.2)
                                    cables/cables_fase.pdf         fase de S21 y su recta (D.2)
                                    cables/cables_reflexiones.pdf  reflexiones en el tiempo (D.2)

Lee los .s2p del VNA de GPRv2/docs/CABLES/ y no los modifica.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "GPRv2", "docs", "CABLES"))
C = 299792458.0
BANDA = (983e6, 1999e6)      # barrido del radar (seccion 4.2)
CABLES = [("RG-58, 2,6 m", "RG58_2m6.s2p", 2.6, "#eb6834", "-"),
          ("RG-58, 3 m", "RG58_3m.s2p", 3.0, "#eda100", "--"),
          ("RG-213 A, 1 m", "RG213_A_1m.s2p", 1.0, "#2a78d6", "-"),
          ("RG-213 B, 1 m", "RG213_B_1m.s2p", 1.0, "#1baf7a", "--")]
GRIS, TINTA = "#8a8984", "#333333"

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e4e4e4",
    "grid.linewidth": 0.6, "axes.edgecolor": GRIS, "text.color": TINTA,
    "axes.labelcolor": TINTA, "xtick.color": TINTA, "ytick.color": TINTA, "pdf.fonttype": 42})


def leer(nombre):
    """f [Hz] y S11, S21, S22 complejos de un .s2p en dB y angulo."""
    with open(os.path.join(DATOS, nombre), encoding="utf-8", errors="replace") as fh:
        lineas = [l for l in fh if l.strip() and not l.startswith("!")]
    assert lineas[0].upper().split()[:4] == ["#", "HZ", "S", "DB"], lineas[0]
    d = np.array([[float(x) for x in l.split()] for l in lineas[1:]])
    s = lambda k: 10 ** (d[:, k] / 20) * np.exp(1j * np.deg2rad(d[:, k + 1]))
    return d[:, 0], s(1), s(3), s(7)


def tiempo(f, s, n=1 << 16):
    """Reflexiones contra el tiempo de ida y vuelta [ns], en dB respecto de la mayor."""
    x = np.abs(np.fft.ifft(s * np.hanning(len(s)), n))[: n // 2]
    return np.arange(n // 2) / (n * (f[1] - f[0])) * 1e9, 20 * np.log10(x / x.max() + 1e-12)


def coma(eje, dec=1):
    eje.set_major_formatter(lambda x, _: f"{x:.{dec}f}".replace(".", ",").replace("-", "\u2212"))


def banda(ax):
    ax.axvspan(BANDA[0] / 1e6, BANDA[1] / 1e6, color="#000000", alpha=0.045, lw=0)
    ax.set_xlim(500, 2500)


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(os.path.join(AQUI, "cables", nombre), bbox_inches="tight")
    plt.close(fig)


db = lambda x: 20 * np.log10(np.abs(x))
os.makedirs(os.path.join(AQUI, "cables"), exist_ok=True)
datos = []
for nombre, archivo, largo, color, linea in CABLES:
    f, s11, s21, s22 = leer(archivo)
    w, fase = 2 * np.pi * f, np.unwrap(np.angle(s21))
    recta = np.polyfit(w, fase, 1)
    desvio = np.rad2deg(fase - np.polyval(recta, w))
    tau = -recta[0]
    b = (f >= BANDA[0]) & (f <= BANDA[1])
    peor = lambda s: db(s[b]).max()
    roe = lambda s: (1 + 10 ** (peor(s) / 20)) / (1 - 10 ** (peor(s) / 20))
    print("%-14s tau %.3f ns | aparente %.2f m | VF %.3f | desvio rms %.2f, max %.1f grados | "
          "perdida 1/1,5/2 GHz: %s dB | S11 %.1f dB (ROE %.2f), S22 %.1f dB (ROE %.2f) | giro %.0f grados, "
          "%.1f por punto" % (
              nombre, tau * 1e9, C * tau / 2, largo / (C * tau), np.std(desvio), np.abs(desvio).max(),
              " ".join("%.2f" % np.interp(x, f, -db(s21)) for x in (1e9, 1.5e9, 2e9)),
              peor(s11), roe(s11), peor(s22), roe(s22),
              np.rad2deg(fase[0] - fase[-1]), np.abs(np.rad2deg(np.diff(fase))).max()))
    datos.append(dict(nombre=nombre, largo=largo, color=color, linea=linea, f=f, s11=s11, s21=s21,
                      s22=s22, fase=np.rad2deg(fase - fase[0]), desvio=desvio, tau=tau))

# 4.4: perdida por metro
fig, ax = plt.subplots(figsize=(6.0, 2.3))
for d in datos:
    ax.plot(d["f"] / 1e6, -db(d["s21"]) / d["largo"], d["linea"], color=d["color"], lw=1.5, label=d["nombre"])
banda(ax)
ax.set_ylim(0, 3)
coma(ax.yaxis)
ax.set_xlabel("Frecuencia [MHz]")
ax.set_ylabel("Pérdida por metro [dB/m]")
ax.legend(frameon=False, loc="upper left")
guardar(fig, "cables_perdidas.pdf")

# D.2: adaptacion y desvio de fase
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.0, 3.4), sharex=True)
for d in datos:
    a1.plot(d["f"] / 1e6, db(d["s11"]), d["linea"], color=d["color"], lw=1.1, label=d["nombre"])
    a2.plot(d["f"] / 1e6, d["desvio"], d["linea"], color=d["color"], lw=1.2)
banda(a1), banda(a2)
a1.set_ylim(-60, 0)
coma(a1.yaxis, 0), coma(a2.yaxis, 0)
a1.set_ylabel("$|S_{11}|$ [dB]")
a2.set_ylabel("Desvío de la fase\nde $S_{21}$ [°]")
a2.set_xlabel("Frecuencia [MHz]")
fig.legend(*a1.get_legend_handles_labels(), frameon=False, loc="lower center", ncol=4,
           bbox_to_anchor=(0.54, 0.985))
fig.align_ylabels()
guardar(fig, "cables_indicios.pdf")

# D.2: fase desenrollada y recta ajustada
fig, ax = plt.subplots(figsize=(6.0, 2.4))
for d in datos:
    ax.plot(d["f"] / 1e6, d["fase"] / 360, d["linea"], color=d["color"], lw=1.6, label=d["nombre"])
ax.set_xlim(500, 2500)
coma(ax.yaxis, 0)
ax.set_xlabel("Frecuencia [MHz]")
ax.set_ylabel("Fase de $S_{21}$ [vueltas]")
ax.legend(frameon=False, loc="lower left")
guardar(fig, "cables_fase.pdf")

# D.2: reflexiones, los dos RG-58 desde los dos extremos
fig, ejes = plt.subplots(3, 1, figsize=(6.0, 4.6), sharex=True, sharey=True)
juegos = [("RG-58, 2,6 m", [(datos[0], "s11", "desde un extremo", "#2a78d6", "-"),
                            (datos[0], "s22", "desde el otro", "#eb6834", "-")]),
          ("RG-58, 3 m", [(datos[1], "s11", "desde un extremo", "#2a78d6", "-"),
                          (datos[1], "s22", "desde el otro", "#eb6834", "-")]),
          ("RG-213, 1 m", [(datos[2], "s11", "cable A", "#2a78d6", "-"),
                           (datos[3], "s11", "cable B", "#1baf7a", "--")])]
for ax, (titulo, curvas) in zip(ejes, juegos):
    for d, k, etiqueta, color, linea in curvas:
        t, x = tiempo(d["f"], d[k])
        ax.plot(t, x, linea, color=color, lw=1.2, label=etiqueta)
        m = (t > 2) & (t < 2 * d["tau"] * 1e9 - 2)
        picos = [i for i in np.flatnonzero(m) if x[i] == x[max(i - 25, 0): i + 26].max()]
        picos = sorted(picos, key=lambda i: -x[i])[:3]
        eco = x[np.abs(t - 2 * d["tau"] * 1e9) < 1].max()
        print("%-13s %s: 2tau %.2f ns, eco del extremo %.1f dB; internas %s" % (
            d["nombre"], k, 2e9 * d["tau"], eco, ", ".join("%.2f ns %.1f dB" % (t[i], x[i]) for i in picos)))
    ax.axvline(2 * curvas[0][0]["tau"] * 1e9, color=GRIS, lw=0.9, ls=":")
    ax.set_title(titulo, loc="left", fontsize=9)
    ax.legend(frameon=False, loc="upper center" if "RG-58" in titulo else "upper right")
ejes[0].set_xlim(0, 35)
ejes[0].set_ylim(-45, 3)
coma(ejes[0].yaxis, 0)
ejes[1].set_ylabel("Reflexión, respecto de la mayor [dB]")
ejes[2].set_xlabel("Tiempo de ida y vuelta [ns]")
guardar(fig, "cables_reflexiones.pdf")
