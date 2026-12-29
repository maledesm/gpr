"""
Figuras y numeros de la adquisicion, capitulo 8 de la tesis.

    python figura_adquisicion.py  ->  adquisicion/adq_diezmado.pdf      filtro de diezmado (D.3)
                                      adquisicion/adq_sincronismo.pdf   batido cortado con la cuadrada (8.4)
                                      adquisicion/adq_triangular.pdf    triangular leida con el ADC (D.4)
                                      y por pantalla, los numeros de la 8.6

Lee las capturas de GPRv2/datos y GPRv3/datos y no las modifica.
"""
import glob
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(RAIZ, "GPRv3", "software"))
import protocolo as P  # noqa: E402

AZUL, NARANJA, GRIS, TINTA = "#2a78d6", "#eb6834", "#8a8984", "#333333"
FS, DEC = 48000, 4
SPS = FS // DEC
ESCALA = 1 << 23

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e4e4e4",
    "grid.linewidth": 0.6, "axes.edgecolor": GRIS, "text.color": TINTA,
    "axes.labelcolor": TINTA, "xtick.color": TINTA, "ytick.color": TINTA, "pdf.fonttype": 42})


def guardar(fig, nombre):
    os.makedirs(os.path.join(AQUI, "adquisicion"), exist_ok=True)
    fig.tight_layout()
    fig.savefig(os.path.join(AQUI, "adquisicion", nombre), bbox_inches="tight")
    plt.close(fig)


# --- Filtro de diezmado ------------------------------------------------------
with open(os.path.join(RAIZ, "GPRv3", "firmware", "adquisicion_sync", "nucleo.h"),
          encoding="utf-8") as fh:
    hb = np.array([int(x) for x in re.search(r"HB\[HB_TAPS\] = \{(.*?)\}", fh.read(), re.S)[1].split(",")]) / 2**30
assert len(hb) == 31
f = np.arange(0, FS / 2 + 1, 10.0)
resp = lambda h, fs: np.abs(np.exp(-2j * np.pi * np.outer(f, np.arange(len(h))) / fs) @ h)
cascada = 20 * np.log10(resp(hb, FS) * resp(hb, FS / 2) + 1e-9)
promedio = 20 * np.log10(resp(np.ones(DEC) / DEC, FS) + 1e-9)
BANDA = 4000
alias = np.any([np.abs(f - k * SPS) <= BANDA for k in (1, 2)], axis=0)
print(f"diezmado: rizado hasta {BANDA} Hz {np.ptp(cascada[f <= BANDA]):.4f} dB, "
      f"peor alias cascada {cascada[alias].max():.1f} dB, promedio {promedio[alias].max():.1f} dB, "
      f"retardo {15 / FS * 1e3 + 15 / (FS / 2) * 1e3:.2f} ms")

fig, ax = plt.subplots(figsize=(5.9, 2.5))
ax.axvspan(0, BANDA / 1e3, color=AZUL, alpha=0.10, lw=0)
for k in (1, 2):
    ax.axvspan((k * SPS - BANDA) / 1e3, min(k * SPS + BANDA, FS / 2) / 1e3, color="#000000", alpha=0.07, lw=0)
ax.plot(f / 1e3, promedio, "--", color=NARANJA, lw=1.3, label="promedio de 4 muestras (antes)")
ax.plot(f / 1e3, cascada, color=AZUL, lw=1.6, label="dos filtros seguidos (ahora)")
for x, t in ((2, "batido"), (12, "hay que eliminarlo"), (22, "eliminar")):
    ax.text(x, 3, t, ha="center", va="bottom", fontsize=8)
ax.set(xlim=(0, 24), ylim=(-120, 20), xlabel="Frecuencia de entrada [kHz]", ylabel="Ganancia [dB]")
ax.set_xticks(range(0, 25, 4))
ax.set_yticks(range(-120, 1, 20))
i11 = 1100
print(f"tono de 11 kHz: cascada {cascada[i11]:.1f} dB, promedio {promedio[i11]:.1f} dB")
ax.yaxis.set_major_formatter(lambda x, _: f"{x:.0f}".replace("-", "\u2212"))
ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2, frameon=False)
guardar(fig, "adq_diezmado.pdf")


# --- Capturas de GPRv3 -------------------------------------------------------
def leer(ruta):
    d = P.Decodificador()
    with open(ruta, "rb") as fh:
        paq = d.alimentar(fh.read())
    trozos, flancos, sps, perdidas, prox, est = [], [], None, 0, None, []
    for t, c in paq:
        if t == P.DATOS:
            i, v = P.leer_datos(c)
            perdidas += 0 if prox is None else i - prox
            prox = i + len(v)
            trozos.append((i, v))
        elif t == P.SYNC:
            flancos.append(P.leer_sync(c))
        elif t == P.INFO:
            sps = P.leer_info(c)["sps"]
        elif t == P.ESTADO:
            est.append(P.leer_estado(c))
    return trozos, np.array(flancos), sps, perdidas, d.crc_malos, est


print("captura     s   perdidas crc desb desc  pico%  margen  subida[ms] sd[us]  bajada[ms] sd[us]   n")
total = rampas = 0
for ruta in sorted(glob.glob(os.path.join(RAIZ, "GPRv3", "datos", "captura_14-12-2026_*.gpr3"))):
    trozos, fl, sps, perd, crc, est = leer(ruta)
    v = np.concatenate([x for _, x in trozos])
    pico = np.abs(v).max() / ESCALA
    dur, baja = np.diff(fl[:, 2]) / 1e3, fl[:-1, 1] == 1
    total += len(v)
    rampas += len(dur)
    print(f"{ruta[-13:-5]} {len(v) / sps:6.1f} {perd:5d} {crc:5d} {est[-1]['desbordes']:4d} {est[-1]['descartados']:4d} "
          f"{100 * pico:6.1f} {-20 * np.log10(pico):6.1f}   {np.median(dur[~baja]):8.3f} {dur[~baja].std() * 1e3:7.1f} "
          f"  {np.median(dur[baja]):8.3f} {dur[baja].std() * 1e3:7.1f} {len(dur):5d}"
          f"  max {np.abs(dur[~baja] - np.median(dur[~baja])).max() * 1e3:.0f} us")
print(f"total {total} muestras, {total / 12000 / 60:.2f} min, {rampas} rampas")

# --- Sincronismo -------------------------------------------------------------
fig, a = plt.subplots(figsize=(5.9, 2.1))
fig2, b = plt.subplots(figsize=(5.9, 1.9))
d = np.loadtxt(os.path.join(RAIZ, "GPRv2", "datos", "triangular_18-09-2026_19-11-39.csv"), delimiter=",")
v, t = d[:, 0], d[:, 1] / 6000
sel = (t > 60) & (t < 80)
v, t = v[sel], t[sel]
Ts = np.linspace(0.095, 0.105, 40001)
S = np.array([np.abs(np.sum((v - v.mean()) * np.exp(-2j * np.pi * t / T))) for T in Ts])
T = Ts[S.argmax()]
arg = np.angle(np.sum((v - v.mean()) * np.exp(-2j * np.pi * t / T)))
t0 = T / (2 * np.pi) * (np.pi - arg)
fase = ((t - t0) % T) * 1e3
print(f"triangular leida: T = {T * 1e3:.3f} ms, {len(v)} lecturas")
a.plot(fase, v * 0.61e-3, ".", ms=1.6, color=NARANJA, rasterized=True)
a.set(xlabel="Tiempo dentro del período [ms]", ylabel="Tensión en el pin [V]", xlim=(0, T * 1e3))
trozos, fl, sps, *_ = leer(glob.glob(os.path.join(RAIZ, "GPRv3", "datos", "*19-01-48.gpr3"))[0])
i0 = trozos[0][0]
x = np.concatenate([q for _, q in trozos]) / ESCALA * 1.5e3
k = np.searchsorted(fl[:, 0], i0 + 28 * sps)
k += int(fl[k, 1] == 1)                       # empieza en una subida
ini = fl[k, 0]
n0, n1 = int(ini) - 120, int(fl[k + 4, 0]) + 120
b.plot((np.arange(n0, n1) - ini) / sps * 1e3, x[n0 - i0:n1 - i0], color=AZUL, lw=0.7)
for j in range(5):
    p = (fl[k + j, 0] - ini) / sps * 1e3
    b.axvline(p, color=TINTA, lw=1.0)
    if j < 4:
        q = (fl[k + j + 1, 0] - ini) / sps * 1e3
        b.text((p + q) / 2, 1.02, "bajada" if fl[k + j, 1] else "subida", ha="center", va="bottom",
               transform=b.get_xaxis_transform(), fontsize=8)
b.set(xlabel="Tiempo [ms]", ylabel="Batido [mV]", xlim=((n0 - ini) / sps * 1e3, (n1 - 1 - ini) / sps * 1e3))
b.yaxis.set_major_formatter(lambda y, _: f"{y:.0f}".replace("-", "\u2212"))
a.yaxis.set_major_formatter(lambda y, _: f"{y:.1f}".replace(".", ","))
guardar(fig, "adq_triangular.pdf")
guardar(fig2, "adq_sincronismo.pdf")
