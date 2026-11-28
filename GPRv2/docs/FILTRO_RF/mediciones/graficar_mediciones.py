"""
Figuras de las mediciones de los pasabajos con la FieldFox (ver LEEME.md).

Escribe cada figura dos veces: PNG en esta carpeta, para mirar, y PDF en
redaccion/figuras/filtro_rf/, para el capitulo de la tesis. Al final imprime los
numeros que usa el texto.

  medidos_placa_entera   los tres filtros antes de cortar la placa
  A_B_antes_despues      A y B antes y despues de cortar y pasar a SMA a 90 grados
  fases                  fase de S21 y S11 y retardo de grupo de los cortados

Uso:  C:/Users/tinch/venvs/gpr-win/Scripts/python.exe graficar_mediciones.py
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
TESIS = os.path.join(AQUI, "..", "..", "..", "..", "redaccion", "figuras", "filtro_rf")
os.makedirs(TESIS, exist_ok=True)

F_VCO = (0.988, 1.991)                       # GHz, banda que barre el VCO (Max Hold 2026-11-02)
COLOR = {"A_n5": "#2a78d6", "B_n7": "#2e9e44", "Brec_n7": "#e34948"}
NOMBRE = {"A_n5": "A (n=5)", "B_n7": "B (n=7, libro)", "Brec_n7": "B recortado ×0,935"}
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3,
                     "axes.spines.top": False, "axes.spines.right": False})


def leer(carpeta, archivo):
    """(f [GHz], valor) de un CSV de la FieldFox."""
    L = open(os.path.join(AQUI, carpeta, archivo)).read().splitlines()
    i, j = L.index("BEGIN"), L.index("END")
    d = np.array([[float(x) for x in l.split(",")] for l in L[i + 1:j]]).T
    return d[0] / 1e9, d[1]


def bandas(ax, armonico=True):
    ax.axvspan(*F_VCO, color="0.88", zorder=0)
    if armonico:
        ax.axvspan(2 * F_VCO[0], 2 * F_VCO[1], color="#f4a259", alpha=0.12, zorder=0)


def guardar(fig, nombre):
    fig.savefig(os.path.join(AQUI, nombre + ".png"), dpi=130, bbox_inches="tight")
    fig.savefig(os.path.join(TESIS, nombre + ".pdf"), bbox_inches="tight")
    plt.close(fig)


def fig_placa_entera():
    fig, (a, z) = plt.subplots(2, 1, figsize=(6.3, 6.4), gridspec_kw=dict(height_ratios=[2.2, 1]))
    for n in ("A_n5", "B_n7", "Brec_n7"):
        f, s = leer("1_placa_entera", f"{n}_S21_dB.csv")
        a.plot(f, s, color=COLOR[n], lw=1.3, label=NOMBRE[n])
        z.plot(f, s, color=COLOR[n], lw=1.3)
    bandas(a)
    bandas(z, False)
    a.set(xlim=(0.5, 5), ylim=(-75, 3), ylabel="$|S_{21}|$ [dB]")
    a.legend(loc="lower left", fontsize=8)
    z.set(xlim=(0.9, 2.1), ylim=(-6, 0.5), xlabel="frecuencia [GHz]", ylabel="$|S_{21}|$ [dB]")
    guardar(fig, "medidos_placa_entera")


def fig_antes_despues():
    fig, ax = plt.subplots(3, 1, figsize=(6.3, 8.2), gridspec_kw=dict(height_ratios=[2, 1, 1.2]))
    for n in ("A_n5", "B_n7"):
        for carp, ls, et in (("1_placa_entera", "--", "placa entera"),
                             ("2_cortado_SMA90", "-", "cortado, SMA a 90°")):
            f, s21 = leer(carp, f"{n}_S21_dB.csv")
            _, s11 = leer(carp, f"{n}_S11_dB.csv")
            ax[0].plot(f, s21, color=COLOR[n], ls=ls, lw=1.3, label=f"{NOMBRE[n]}, {et}")
            ax[1].plot(f, s21, color=COLOR[n], ls=ls, lw=1.3)
            ax[2].plot(f, s11, color=COLOR[n], ls=ls, lw=1.2)
    bandas(ax[0])
    bandas(ax[1], False)
    bandas(ax[2], False)
    ax[0].set(xlim=(0.5, 5), ylim=(-75, 3), ylabel="$|S_{21}|$ [dB]")
    ax[0].legend(loc="lower left", fontsize=7.5)
    ax[1].set(xlim=(0.9, 2.1), ylim=(-6, 0.5), ylabel="$|S_{21}|$ [dB]")
    ax[2].set(xlim=(0.5, 5), ylim=(-40, 2), ylabel="$|S_{11}|$ [dB]", xlabel="frecuencia [GHz]")
    guardar(fig, "A_B_antes_despues")


def fig_fases():
    fig, ax = plt.subplots(3, 1, figsize=(6.3, 7.6), sharex=True)
    for n in ("A_n5", "B_n7"):
        f, p21 = leer("2_cortado_SMA90", f"{n}_S21_fase.csv")
        _, p11 = leer("2_cortado_SMA90", f"{n}_S11_fase.csv")
        gd = -np.gradient(np.unwrap(np.radians(p21)), 2 * np.pi * f * 1e9) * 1e9
        ax[0].plot(f, p21, color=COLOR[n], lw=1.1, label=NOMBRE[n])
        ax[1].plot(f, gd, color=COLOR[n], lw=1.3)
        ax[2].plot(f, p11, color=COLOR[n], lw=1.1)
    for a in ax:
        bandas(a, False)
    ax[0].set(ylabel="fase de $S_{21}$ [°]")
    ax[0].legend(loc="upper right", fontsize=8)
    ax[1].set(ylabel="retardo de grupo [ns]", ylim=(-2, 6))
    ax[2].set(ylabel="fase de $S_{11}$ [°]", xlabel="frecuencia [GHz]", xlim=(0.5, 5))
    guardar(fig, "fases")


def numeros():
    fv = np.linspace(*F_VCO, 2001)
    w = np.hanning(len(fv))
    for carp in ("1_placa_entera", "2_cortado_SMA90"):
        for n in ("A_n5", "B_n7", "Brec_n7"):
            if not os.path.exists(os.path.join(AQUI, carp, f"{n}_S21_dB.csv")):
                continue
            f, s21 = leer(carp, f"{n}_S21_dB.csv")
            _, s11 = leer(carp, f"{n}_S11_dB.csv")
            g = lambda x: 10 ** (np.interp(x, f, s21) / 20)
            eco = np.sum(w * g(fv) ** 2) / np.sum(w)
            m2 = 2 * fv <= f[-1]
            fant = np.sum((w * g(2 * fv) ** 2)[m2]) / np.sum(w * g(fv) ** 2)
            banda = (f >= F_VCO[0]) & (f <= F_VCO[1])
            i3 = np.flatnonzero((s21 < -3) & (f > 1.2))[0]
            print(f"{carp:16s} {n:8s} S21 1,0/1,5/1,9/1,99 = "
                  + " / ".join(f"{np.interp(x, f, s21):.2f}" for x in (1.0, 1.5, 1.9, 1.99))
                  + f"  -3 dB {f[i3]:.3f}  S11 peor {s11[banda].max():.1f}"
                  + f"  rechazo min 2,3-4 {-s21[(f >= 2.3) & (f <= 4)].max():.1f}"
                  + f"  S21(5) {np.interp(5, f, s21):.1f}"
                  + f"  eco {20*np.log10(eco):.2f}  fantasma 2f {20*np.log10(fant):.1f} dB")
    for n in ("A_n5", "B_n7"):
        f, p21 = leer("2_cortado_SMA90", f"{n}_S21_fase.csv")
        ph = np.unwrap(np.radians(p21))
        b = (f >= F_VCO[0]) & (f <= F_VCO[1])
        gd = -np.gradient(ph, 2 * np.pi * f * 1e9) * 1e9
        tau = np.interp(fv, f, gd)
        print(f"{n} cortado: retardo de grupo {tau.min():.2f} a {tau.max():.2f} ns en la banda "
              f"({3e8 * (tau.max() - tau.min()) * 1e-9 / 2 * 100:.0f} cm aparentes si estuviera en un solo camino)")


if __name__ == "__main__":
    fig_placa_entera()
    fig_antes_despues()
    fig_fases()
    numeros()
