"""
Presentacion de las mediciones del 14-12-2026 con la plantilla de FIUBA.

    python slides/figuras_slides.py --fiuba        (figuras con fondo blanco)
    uv run --with python-pptx python armar_presentacion_fiuba.py

Usa la plantilla y las funciones de docs/presentacion/armar_presentacion.py.
Sale presentacion_14-12-2026_fiuba.pptx en esta carpeta.
"""
import os
import sys

ACA = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.join(ACA, "..", "..", "docs", "presentacion")
sys.dont_write_bytecode = True
sys.path.insert(0, PRES)
from armar_presentacion import *  # noqa: E402,F403

FIGS = os.path.join(ACA, "slides", "fiuba")
SALIDA = os.path.join(ACA, "presentacion_14-12-2026_fiuba.pptx")
fig = lambda n: os.path.join(FIGS, n + ".png")
B = {"negrita": True}

NOTAS = {
    "portada": (
        'Hoy muestro tres cosas que medimos el lunes 14: cómo calibramos '
        'la distancia, cómo se ve un bidón con agua comparado con una '
        'placa metálica, y un B-scan de un matafuegos. '),
    "radar": (
        'Este es el radar que armamos. A la izquierda, en el laboratorio; '
        'a la derecha, ya montado en el hall donde medimos. Las dos '
        'bocinas son las antenas y la caja lleva la electrónica.'),
    "jornada": (
        'Las tres mediciones son de la misma tarde, con el mismo radar. '
        'La sala vacía también quedó grabada y se usa para restar el '
        'fondo. La resolución de 15 cm sale del ancho de banda: c sobre '
        'dos veces 1006 MHz. Con la ventana de Hann el pico queda más '
        'ancho, unos 30 cm. '),
    "calibracion": (
        'El tiempo corre hacia abajo y la distancia hacia la derecha. '
        'La franja amarilla es la placa. Cada línea de puntos sube desde '
        'una marca del piso hasta el eco de la placa en esa marca: cae '
        'justo en el centro. La placa se queda quieta unos 8 segundos y '
        'después salta a la siguiente. Las franjas más tenues a los '
        'costados son lóbulos laterales y ecos de la sala.'),
    "corrimiento": (
        'La lectura cruda incluye el tiempo que la señal tarda en los '
        'cables y las antenas, por eso da más que la distancia real. Como '
        'la pendiente es casi 1, alcanza con restar un número fijo. Los '
        '1,9 cm son el residuo de los mismos cinco puntos con los que se '
        'calibró, no una prueba independiente. '),
    "placa-bidon": (
        'Los dos radargramas usan la misma escala de color, así que se '
        'pueden comparar directamente. El bidón pasa por las mismas '
        'marcas que la placa, pero su eco es mucho más débil. En la '
        'última posición casi se pierde, y su eco cae en 1,90 m: puede '
        'haber estado en 1,80 o en 2,00. '),
    "niveles": (
        '14 dB es unas 25 veces menos potencia y 21 dB unas 140 veces '
        'menos. La comparación mezcla material, tamaño y forma, así que '
        'no alcanza para decir cuánto refleja el agua por sí sola. El '
        'nivel está en unidades del conversor, no es una potencia '
        'calibrada. '),
    "foto-matafuegos": (
        'La foto es de esa tarde, a las 19:11, entre las dos últimas '
        'pasadas. El radar está apoyado en el banco y en la notebook se ve '
        'el radargrama en vivo.'),
    "pasadas": (
        'Cuando el matafuegos está de costado, el camino es más largo; '
        'cuando pasa enfrente, es mínimo. Eso dibuja la hipérbola. La '
        'velocidad sale de los 4 metros en 11,15 y 11,6 segundos que '
        'anotó Martín. La primera pasada no tiene datos anotados, por eso '
        'su eje está en segundos; ahí el mínimo dio 0,80 m. La segunda '
        'mitad de cada pasada sale más sucia, quizás por la persona que '
        'lo movía. '),
    "enfocado": (
        'A la izquierda está lo que mide el radar: cuando el matafuegos '
        'está de costado queda más lejos, y por eso el eco dibuja una '
        'curva. A la derecha está la misma medición enfocada. Para cada '
        'punto de la imagen se calcula qué curva dejaría un objeto puesto '
        'ahí y se suman los ecos a lo largo de esa curva. Donde de verdad '
        'hay un objeto, los ecos se refuerzan; en el resto, se cancelan. '
        'Para eso hay que saber en qué posición estaba el matafuegos en '
        'cada momento, y ahí entra la velocidad. Los colores de los dos '
        'gráficos no usan la misma escala. Si preguntan el nombre: '
        'retroproyección. '
        ' La posición la calculamos con la velocidad promedio, 4 metros '
        'dividido el tiempo anotado. Se podría medir directamente con '
        'un sensor de distancia conectado al ESP32.'),
    "cierre": (
        'El sistema completo funciona: adquisición, calibración y '
        'procesamiento. Todas estas mediciones fueron en aire y con '
        'los blancos movidos a mano.'),
}


def fuente_fig(slide, x, y, w, txt):    # mas grande que la original
    texto(slide, x, y, w, 0.5, txt, 14, GRIS, italica=True)


def figura(s, nombre, x, y, w, h, alt):
    im = imagen(s, fig(nombre), x, y, w, h, centrar=False)
    im._element.nvPicPr.cNvPr.set("descr", alt)
    return im


def foto(s, nombre, x, y, w, h, alt):
    im = imagen(s, os.path.join(ACA, "slides", "fotos", nombre + ".jpg"),
                x, y, w, h, centrar=False)
    im._element.nvPicPr.cNvPr.set("descr", alt)
    return im


def armar_mediciones():
    prs = Presentation(os.path.join(PRES, "plantilla_fiuba.pptx"))

    tit = prs.slides[1]
    for sh in tit.shapes:
        if not sh.has_text_frame or not sh.text_frame.text.strip():
            continue
        if sh.is_placeholder and sh.placeholder_format.type == 13:
            continue
        if sh.is_placeholder:
            poner_titulo(tit, "Radar FMCW: mediciones con blancos reales")
        else:
            for p, t in zip(sh.text_frame.paragraphs, [
                    AUTORES, "Ingeniería Electrónica — Trabajo Práctico "
                    "Profesional (TPP)", "Mediciones del 14 de diciembre de "
                    "2026"]):
                for r in p.runs[1:]:
                    r._r.getparent().remove(r._r)
                p.runs[0].text = t
    tit.notes_slide.notes_text_frame.text = NOTAS["portada"]

    s = contenido(prs, "El radar que usamos", "Armado en el laboratorio y "
                  "llevado al hall para medir", NOTAS["radar"])
    foto(s, "radar_laboratorio", X0, 1.75, 4.2, 4.8, "El radar en el "
         "laboratorio: caja blanca y dos antenas bocina")
    foto(s, "radar_hall", 4.97, 1.75, 4.2, 4.8, "El radar montado en el hall")
    vinetas(s, 9.45, 1.95, 3.4, 4.2, [
        [("Dos bocinas de chapa: ", B), ("una transmite y la otra recibe.",
                                         {})],
        [("Caja: ", B), ("lleva la electrónica del radar.", {})],
        [("Notebook: ", B), ("recibe los datos por USB y muestra el "
                             "radargrama en vivo.", {})]], 18)

    s = contenido(prs, "Tres mediciones con el mismo radar",
                  "Todo en aire, con los blancos movidos a mano",
                  NOTAS["jornada"])
    w3, g3 = 3.9, 0.265
    for i, (c, t, d) in enumerate([
            (CELESTE, "Placa metálica", ["Quieta en 0,70, 1,00, 1,20, 1,50 y "
             "2,00 m.", [("Para qué: ", B), ("calibrar la distancia.", {})]]),
            (NARANJA, "Bidón con agua", ["En las mismas marcas que la placa.",
             [("Para qué: ", B), ("comparar su eco con el del metal.", {})]]),
            (BORDO, "Matafuegos de 27 cm", ["Pasadas laterales de 4 m frente "
             "al radar.", [("Para qué: ", B), ("obtener un B-scan.", {})]])]):
        tarjeta(s, X0 + i * (w3 + g3), 2.0, w3, 2.9, c, t, d, 18)
    texto(s, X0, 5.4, X1 - X0, 0.5, "Barrido nominal de 994 a 2000 MHz, una "
          "triangular cada 97 ms. Resolución teórica en distancia: 15 cm.",
          16, GRIS)

    seccion(prs, "Placa y bidón")

    s = contenido(prs, "La placa se ve como una escalera",
                  "Cada escalón es una marca del piso", NOTAS["calibracion"])
    figura(s, "escalones", X0, 1.7, 7.9, 5.05, "Radargrama de la placa con "
           "líneas de puntos desde 0,7, 1, 1,2, 1,5 y 2 m hasta cada eco")
    vinetas(s, 8.95, 1.95, 3.8, 4.2, [
        [("Línea de puntos: ", B), ("une cada marca con su eco.", {})],
        [("Franja amarilla: ", B), ("la placa, quieta en una marca.", {})],
        [("Salto: ", B), ("la movimos a la marca siguiente.", {})]], 18)

    s = contenido(prs, "El radar lee siempre 2,08 m de más",
                  "Es un corrimiento fijo: alcanza con restarlo",
                  NOTAS["corrimiento"])
    figura(s, "recta", X0, 1.7, 7.9, 5.05, "Lectura del radar contra "
           "distancia real: la recta está 2,08 m por encima")
    dato(s, 8.95, 1.8, 3.8, "2,08", " m", "corrimiento: con la placa a "
         "1,00 m, el radar lee 3,08 m")
    dato(s, 8.95, 3.25, 3.8, "1,011", "", "pendiente medida (ideal: 1)")
    dato(s, 8.95, 4.6, 3.8, "1,9", " cm", "error máximo después de restar, "
         "en las mismas cinco marcas")
    fuente_fig(s, 8.95, 6.25, 3.8, "Lo atribuimos al retardo de los cables y "
               "las antenas.")

    s = contenido(prs, "El bidón repite la escalera, más débil",
                  "Mismas marcas y misma escala de color",
                  NOTAS["placa-bidon"])
    figura(s, "placa_bidon", X0, 1.75, X1 - X0, 4.4, "Radargramas de la placa "
           "y del bidón con las marcas en línea de puntos")
    fuente_fig(s, X0, 6.4, 11, "Línea de puntos: une cada marca con su eco. "
               "Con la sala vacía restada.")

    s = contenido(prs, "El eco del bidón es entre 14 y 21 dB menor",
                  "Devuelve mucha menos potencia que la placa",
                  NOTAS["niveles"])
    figura(s, "niveles", X0, 1.7, 7.9, 5.05, "Nivel del eco de la placa y del "
           "bidón contra la distancia")
    dato(s, 8.95, 1.8, 3.8, "1/25 a 1/140", "", "de la potencia que devuelve "
         "la placa")
    vinetas(s, 8.95, 3.35, 3.8, 3.0, [
        "La diferencia junta material, tamaño y forma: no es solo el agua.",
        "El último punto del bidón es débil: su posición es dudosa, entre "
        "1,80 y 2,00 m."], 18)

    seccion(prs, "Matafuegos")

    s = contenido(prs, "Así medimos el matafuegos",
                  "El radar quieto y el matafuegos pasando por delante",
                  NOTAS["foto-matafuegos"])
    foto(s, "matafuegos", X0, 1.75, 5.6, 5.0, "Los matafuegos con ruedas, el "
         "radar sobre un banco y la notebook con el radargrama")
    dato(s, 6.9, 1.9, 5.8, "27", " cm", "diámetro del matafuegos")
    dato(s, 6.9, 3.3, 5.8, "4", " m", "recorrido de cada pasada")
    dato(s, 6.9, 4.7, 5.8, "1,5 y 1,0", " m", "distancia al radar en las dos "
         "pasadas anotadas")

    s = contenido(prs, "Al pasar de costado dibuja una hipérbola",
                  "Lejos en los extremos, cerca cuando pasa enfrente",
                  NOTAS["pasadas"])
    figura(s, "pasadas", X0, 1.7, X1 - X0, 4.4, "Tres B-scan del matafuegos "
           "con la hipérbola esperada en línea de trazos")
    texto(s, X0, 6.2, 7.6, 0.4, [[("Distancia mínima medida: ", {}),
          ("1,36 m", B), (" (nominal 1,5) y ", {}), ("1,06 m", B),
          (" (nominal 1,0).", {})]], 16)
    fuente_fig(s, X0, 6.65, 11, "Línea de trazos: hipérbola esperada para esa "
               "distancia, a unos 0,35 m/s.")

    s = contenido(prs, "Buscamos que la curva vuelva a ser un objeto",
                  "Eso es enfocar", NOTAS["enfocado"])
    figura(s, "enfocado", X0, 1.8, 8.1, 4.7, "Antes y después de enfocar: la "
           "curva se convierte en una mancha a 1,10 m")
    vinetas(s, 9.05, 1.95, 3.75, 4.3, [
        [("Problema: ", B), ("es un solo objeto, pero al moverse deja una "
                             "curva.", {})],
        [("Solución: ", B), ("sabiendo dónde estaba en cada momento, sumamos "
                             "todos sus ecos en un mismo lugar.", {})],
        [("Resultado: ", B), ("una mancha a 1,10 m; lo anotado era 1,0 m.",
                              {})]], 18)
    fuente_fig(s, X0, 6.35, 11.3, "En la otra pasada: 1,40 m, contra 1,5 m "
               "anotado. Los dos gráficos usan escalas de color distintas.")
    texto(s, X0, 6.75, 11.3, 0.4, "Para mejorarlo se podría medir la posición "
          "con un sensor de distancia conectado al ESP32.", 16)

    s = contenido(prs, "El radar ubica blancos reales en aire",
                  notas=NOTAS["cierre"])
    for i, (c, t, d) in enumerate([
            (CELESTE, "Distancia", "Mide entre 0,7 y 2 m una vez calibrado."),
            (NARANJA, "Materiales", "Detecta metal y agua, y distingue la "
             "intensidad de sus ecos."),
            (BORDO, "Imagen", "Obtiene un B-scan que se puede enfocar.")]):
        tarjeta(s, X0 + i * (w3 + g3), 2.0, w3, 2.9, c, t, d, 20)

    # cierre al final, y afuera las dos que eran solo moldes
    lst = prs.slides._sldIdLst
    cierre = lst[4]
    lst.remove(cierre)
    lst.append(cierre)
    for idx in (3, 2):
        sid = lst[idx]
        prs.part.drop_rel(sid.rId)
        lst.remove(sid)
    prs.core_properties.title = "Radar FMCW: mediciones del 14-12-2026"
    prs.core_properties.author = AUTORES
    prs.save(SALIDA)
    print("Generado:", os.path.basename(SALIDA), len(prs.slides))


if __name__ == "__main__":
    armar_mediciones()
