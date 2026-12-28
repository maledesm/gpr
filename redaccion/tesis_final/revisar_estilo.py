"""
Marca frases a revisar en los .tex de la tesis. No cambia nada.

    python revisar_estilo.py                      todos los capitulos
    python revisar_estilo.py capitulos/04_*.tex   uno solo

Los criterios estan en GUIA_ESTILO.md. Una marca no es un error: es un lugar
para volver a leer.
"""
import glob
import os
import re
import sys

PATRONES = [
    ("muletilla", r"\b(cabe (destacar|señalar|mencionar|aclarar)|vale (la pena|destacar|aclarar)"
                  r"|es (importante|necesario|preciso) (destacar|señalar|mencionar|notar)"
                  r"|en (este|ese) (sentido|contexto)|a lo largo de(l| este) capítulo"
                  r"|en (resumen|conclusión|definitiva)|dicho de otro modo)\b"),
    ("inflado", r"\b(fundamental(es)?|crucial(es)?|clave|robust[oa]s?|robustez|integral(es)?|óptim[oa]s?"
                r"|exhaustiv[oa]s?|significativ(o|a|os|as|amente)|notablemente|sumamente"
                r"|juega un (papel|rol)|pone de manifiesto|abanico)\b"),
    ("gerundio final", r",\s+(permitiendo|garantizando|asegurando|logrando|facilitando|evitando"
                       r"|brindando|generando|mejorando|reduciendo|proporcionando)\b"),
    ("no X sino Y", r"\bno (solo|sólo|solamente|únicamente)\b[^.]{0,120}\bsino\b"
                    r"|\bno es [^.,;:]{1,50}[,:;] (es|sino)\b"),
    ("raya", r"—|---"),
    ("negrita", r"\\textbf\{"),
    ("titulo pregunta", r"\\(sub)*section\*?\{(Por qué|Qué|Cómo|Dónde|Cuándo|Cuánto)\b"),
    ("cierre de capitulo", r"\\section\*?\{(Conclusiones del capítulo|Resumen)\}"),
]
MAX_PALABRAS = 45       # oracion larga
MAX_DOS_PUNTOS = 6.0    # cada 1000 palabras (el plan de TPP anda en 5,5)
ENTORNOS = r"tikzpicture|tabular|tabularx|equation|align|cartel|verbatim|lstlisting"


def limpiar(texto):
    """Saca comentarios, tablas, ecuaciones y carteles sin mover los renglones."""
    def hueco(m):
        return "\n" * m.group(0).count("\n")
    texto = re.sub(r"(?<!\\)%.*", "", texto)
    return re.sub(r"\\begin\{(%s)(\*?)\}.*?\\end\{\1\2\}" % ENTORNOS, hueco, texto, flags=re.S)


def prosa(texto):
    """Texto corrido aproximado, para contar palabras."""
    texto = re.sub(r"\$[^$]*\$", " N ", texto)
    texto = re.sub(r"\\(label|ref|eqref|cite|includegraphics|ruta)(\[[^\]]*\])?\{[^}]*\}", " ", texto)
    texto = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", texto)
    return re.sub(r"[{}~]", " ", texto)


def revisar(ruta):
    with open(ruta, encoding="utf-8") as f:
        texto = limpiar(f.read())
    marcas = []
    for nombre, patron in PATRONES:
        for m in re.finditer(patron, texto, flags=re.I):
            marcas.append((texto.count("\n", 0, m.start()) + 1, nombre,
                           " ".join(texto[max(0, m.start() - 30):m.end() + 30].split())))
    # Oraciones: se cortan en punto y espacio, renglon en blanco, item o titulo
    pos = 0
    for corte in re.finditer(r"[.?!]\s|\n\s*\n|\\item|\\(?:sub)*section|\\chapter|\Z", texto):
        tramo = texto[pos:corte.start()]
        largo = len(prosa(tramo).split())
        if largo > MAX_PALABRAS:
            inicio = pos + len(tramo) - len(tramo.lstrip())
            marcas.append((texto.count("\n", 0, inicio) + 1, "oracion larga",
                           "%d palabras: %s..." % (largo, " ".join(tramo.split())[:60])))
        pos = corte.end()

    cuerpo = prosa(texto)
    palabras = len(cuerpo.split())
    print("\n== %s  (%d palabras)" % (os.path.relpath(ruta), palabras))
    for renglon, nombre, detalle in sorted(marcas):
        print("  %5d  %-18s %s" % (renglon, nombre, detalle))
    if palabras > 100:
        tasa = 1000 * len(re.findall(r":\s", cuerpo)) / palabras
        aviso = "  <- muchos" if tasa > MAX_DOS_PUNTOS else ""
        print("  dos puntos: %.1f cada 1000 palabras%s" % (tasa, aviso))
    return len(marcas)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    aqui = os.path.dirname(os.path.abspath(__file__))
    pedidos = sys.argv[1:] or [os.path.join(aqui, "capitulos", "*.tex"),
                               os.path.join(aqui, "preliminares", "*.tex")]
    rutas = [r for p in pedidos for r in sorted(glob.glob(p))]
    if not rutas:
        sys.exit("No se encontro ningun archivo: " + " ".join(pedidos))
    print("\nTotal: %d marcas" % sum(revisar(r) for r in rutas))
