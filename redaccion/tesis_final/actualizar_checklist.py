"""
Recalcula el resumen de avance que está arriba de CHECKLIST.md, contando sus filas.

    python actualizar_checklist.py

Correrlo después de cambiar cualquier fila. Solo toca lo que está entre las marcas RESUMEN.
"""
import os
import re

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CHECKLIST.md")
INI, FIN = "<!-- RESUMEN: lo escribe actualizar_checklist.py -->", "<!-- FIN RESUMEN -->"
OK = "✅"


def coma(x):
    return f"{x:g}".replace(".", ",")


with open(RUTA, encoding="utf-8") as fh:
    texto = fh.read()
antes, resto = texto.split(INI)
cuerpo = resto.split(FIN)[1]

grupos, pags, pags_total = [], 0.0, 0.0
for linea in cuerpo.split("\n"):
    if linea.startswith("## "):
        grupos.append([re.sub(r" \([^)]*págs?\.\)$", "", linea[3:]), 0, 0, 0, 0, 0])
    elif grupos and linea.startswith("| ") and not re.match(r"\| (Sección|Parte) ", linea):
        celdas = [c.strip() for c in linea.strip("| ").split("|")]
        escribio, santi, martin = celdas[-3:]
        escrita = escribio != "⬜"
        g = grupos[-1]
        for i, v in enumerate((True, escrita, santi == OK, martin == OK,
                               santi == OK and martin == OK), 1):
            g[i] += v
        if len(celdas) == 5 and re.match(r"[\d,]+$", celdas[1]):
            p = float(celdas[1].replace(",", "."))
            pags_total += p
            pags += p * escrita

n, esc, san, mar, fin = (sum(g[i] for g in grupos) for i in range(1, 6))
barra = "🟩" * round(10 * esc / n) + "⬜" * (10 - round(10 * esc / n))
filas = "\n".join(f"| {g[0]} | {g[1]} | {g[2]} | {g[3]} | {g[4]} |" for g in grupos)
resumen = f"""
## Cómo vamos

{barra} **{esc} de {n} secciones escritas** ({round(100 * esc / n)} %)

- Páginas escritas, según el largo previsto: unas {coma(pags)} de {coma(pags_total)}
- Terminadas, con el ✅ de los dos: {fin} de {n}

| Capítulo | Secciones | Escritas | Santi ✅ | Martín ✅ |
|---|:-:|:-:|:-:|:-:|
{filas}
| **Total** | **{n}** | **{esc}** | **{san}** | **{mar}** |

"""
with open(RUTA, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(antes + INI + resumen + FIN + cuerpo)
print(f"{esc} de {n} escritas, Santi {san}, Martin {mar}, terminadas {fin}")
