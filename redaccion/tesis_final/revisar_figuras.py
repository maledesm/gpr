"""Revisa que cada figura y cada tabla haya quedado dentro de su seccion.

    python revisar_figuras.py                 revisa tesis.pdf
    python revisar_figuras.py otro.pdf

Compara la seccion donde esta escrita en el .tex con la seccion en la que cae el
epigrafe en el PDF, y avisa si quedo a mas de una pagina de donde se la nombra
por primera vez. No reemplaza mirar la pagina.
"""
import glob
import os
import re
import sys

import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding="utf-8")
doc = pymupdf.open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "tesis.pdf"))

# Seccion de cada figura segun el .tex. En el texto se numeran en el mismo orden.
escrita = {}
for ruta in sorted(glob.glob(os.path.join(AQUI, "capitulos", "[0-9][0-9]_*.tex"))):
    cap = int(os.path.basename(ruta)[:2])
    sec, n = 0, {"Figura": 0, "Tabla": 0}
    texto = re.sub(r"(?<!\\)%.*", "", open(ruta, encoding="utf8").read())
    for m in re.finditer(r"\\section\{|\\begin\{(figure|table)\}", texto):
        if m[1] is None:
            sec += 1
        else:
            tipo = "Figura" if m[1] == "figure" else "Tabla"
            n[tipo] += 1
            escrita[f"{tipo} {cap}.{n[tipo]}"] = f"{cap}.{sec}"

secciones, epigrafes, menciones = [], {}, {}
inicio = 0
for pag in range(len(doc)):
    lineas = []
    for b in doc[pag].get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            lineas.append((l["bbox"][1], max(s["size"] for s in l["spans"]), t))
    if any(re.search(r"\. \. \.", t) for _, _, t in lineas):
        continue                                     # indices
    for y, cuerpo, t in sorted(lineas):
        m = re.match(r"(\d+\.\d+)(\s|$)", t)
        if m and cuerpo > 13:
            secciones.append((pag, y, m[1]))
        m = re.match(r"((?:Figura|Tabla) \d+\.\d+):", t)
        if m:
            epigrafes[m[1]] = (pag, y)
    corrido = re.sub(r"\s+", " ", doc[pag].get_text())
    for m in re.finditer(r"((?:Figura|Tabla) \d+\.\d+)(?![\d:])", corrido):
        menciones.setdefault(m[1], pag)

mal = 0
for fig, sec in escrita.items():
    if fig not in epigrafes:
        print(f"{fig}: no se encontro el epigrafe")
        mal += 1
        continue
    pag, y = epigrafes[fig]
    cae = [s for p, yy, s in secciones if (p, yy) < (pag, y)]
    cae = cae[-1] if cae else "?"
    avisos = []
    if cae != sec:
        avisos.append(f"es de la {sec} y cayo en la {cae}")
    if fig not in menciones:
        avisos.append("no se la nombra en el texto")
    elif abs(menciones[fig] - pag) > 1:
        avisos.append(f"se la nombra a {abs(menciones[fig] - pag)} paginas")
    mal += bool(avisos)
    print(f"{fig:12} pag. {doc[pag].get_label() or pag + 1:>3}  {'; '.join(avisos) or 'bien'}")
# Hojas con figuras y nada de texto corrido
for pag in sorted({p for p, _ in epigrafes.values()}):
    ys = [y for p, y in epigrafes.values() if p == pag]
    renglones = 0
    for b in doc[pag].get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            largo = l["bbox"][2] - l["bbox"][0]
            if largo > 250 and not any(-2 < l["bbox"][1] - y < 75 for y in ys):
                renglones += 1
    if renglones < 3:
        print(f"pag. {doc[pag].get_label() or pag + 1}: solo tiene figuras, mirar si queda un hueco")
        mal += 1
print(f"\n{mal} para revisar")
