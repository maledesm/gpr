"""
Lista las notas hechas sobre el PDF de la tesis (Edge, Acrobat, etc.).

    python leer_comentarios.py                       muestra las notas de tesis.pdf
    python leer_comentarios.py otro.pdf              las de otro PDF
    python leer_comentarios.py --guardar martin_1    las muestra y guarda una copia
                                                     en comentarios/martin_1.pdf

Necesita PyMuPDF:  pip install pymupdf
"""
import argparse
import os
import shutil
import sys

import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
MARCAS = (8, 9, 10, 11)      # resaltado, subrayado, ondulado, tachado


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Lista las notas hechas sobre el PDF.")
    ap.add_argument("pdf", nargs="?", default=os.path.join(AQUI, "tesis.pdf"))
    ap.add_argument("--guardar", metavar="NOMBRE", help="copia el PDF a comentarios/NOMBRE.pdf")
    op = ap.parse_args()

    n = 0
    with pymupdf.open(op.pdf) as doc:
        for hoja in doc:
            for nota in hoja.annots() or []:
                if nota.type[0] == 1:        # globito emergente, repite la nota
                    continue
                n += 1
                v = nota.vertices if nota.type[0] in MARCAS else None
                zonas = [pymupdf.Quad(v[k:k + 4]).rect for k in range(0, len(v) - 3, 4)] if v else [nota.rect]
                marcado = " ".join(" ".join(hoja.get_text("text", clip=z).split()) for z in zonas)
                r = zonas[0]
                renglon = " ".join(hoja.get_text(
                    "text", clip=pymupdf.Rect(0, r.y0 + 2, hoja.rect.width, r.y1 - 2)).split())
                print(f"{n}. página {hoja.get_label() or hoja.number + 1}")
                print(f"   marcado: {marcado or '(nada)'}")
                print(f"   renglón: {renglon or '(nada)'}")
                print(f"   nota:    {' '.join(nota.info.get('content', '').split()) or '(sin texto)'}\n")
    print(f"{n} notas en {os.path.basename(op.pdf)}")

    if op.guardar:
        destino = os.path.join(AQUI, "comentarios", op.guardar + ".pdf")
        if os.path.exists(destino):
            sys.exit(f"Ya existe {destino}. Usá otro nombre.")
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        shutil.copy2(op.pdf, destino)
        print(f"Copia guardada en {destino}")


if __name__ == "__main__":
    main()
