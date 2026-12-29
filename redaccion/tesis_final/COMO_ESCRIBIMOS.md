# Cómo escribimos la tesis

Escribimos de a una sección. Uno cuenta lo que se hizo, Claude arma un borrador con eso y con los
datos del repo, y nosotros lo corregimos con notas sobre el PDF hasta que quede como lo diríamos.

## Los pasos

| | Paso | Quién |
|---|---|---|
| 1 | Elegir una sección | Nosotros |
| 2 | Contar cómo fue | Nosotros |
| 3 | Armar el borrador y compilar | Claude |
| 4 | Leer el PDF y dejar notas | Nosotros |
| 5 | Aplicar las notas y compilar | Claude |
| 6 | Que lo lea el otro, y subirlo | Nosotros |

Los pasos 4 y 5 se repiten hasta que no queden notas. Suelen alcanzar dos vueltas.

### 1. Elegir una sección

Una o dos por vez. El orden y las páginas de cada una están en
[PLAN_REDACCION.md](PLAN_REDACCION.md). Avisale al otro cuál agarraste, así no la tocan los dos.

Antes de empezar, hacé `git pull`.

### 2. Contar cómo fue

Abrí Claude Code en la carpeta del repo y pegá esto, cambiando la sección:

```text
Vamos a escribir la sección 4.3 de la tesis. Leé primero COMO_ESCRIBIMOS.md, GUIA_ESTILO.md y la
parte de esa sección en PLAN_REDACCION.md, que están en redaccion/tesis_final. Juntá los datos que
haya en el repo y haceme las preguntas que necesites antes de escribir. Lo que no tenga respaldo
dejalo como \pendiente{}.
```

Contestá como si se lo contaras a un compañero, sin cuidar la redacción. Sirve sobre todo lo que no
está en ningún archivo:

- por qué se hizo así y no de otra forma
- qué salió mal
- qué se decidió y con quién se habló

Si no te acordás de algo, decilo. Es mejor un pendiente que un dato inventado.

### 3. Armar el borrador

Claude escribe en `capitulos/`, compara cada número con su medición, revisa el estilo y compila.
Lo que falta confirmar aparece **en rojo** en el PDF.

### 4. Leer el PDF y dejar notas

1. Abrí `tesis.pdf` con Microsoft Edge.
2. Seleccioná la frase, clic derecho, **Agregar comentario**.
3. Escribí qué querés decir. No hace falta que quede bien redactado.
4. Guardá con **Ctrl+S**. Si no guardás, Claude no ve las notas.
5. Escribile a Claude "ya comenté".

Ejemplos de notas que funcionan:

- "esto no fue así, fue..."
- "falta contar que..."
- "no lo diría así"
- "sacar"

**No compiles mientras tengas notas sin aplicar.** Compilar reemplaza `tesis.pdf` y las borra.

### 5. Aplicar las notas

Claude guarda una copia del PDF comentado en `comentarios/`, aplica las notas y te dice qué hizo con
cada una. Si una nota no coincide con los datos, te lo tiene que avisar en vez de escribirla.

Cerrá el PDF y volvé a abrirlo para ver la versión nueva.

### 6. Que lo lea el otro, y subirlo

La sección está lista cuando:

- [ ] no queda nada en rojo
- [ ] cada número sale de una medición o de una cita
- [ ] la leíste en voz alta y suena a algo que dirías
- [ ] podés defenderla frente al jurado sin mirar el texto
- [ ] la leyó el otro

Después se sube al repo y se marca en [CHECKLIST.md](CHECKLIST.md).

## Reglas para no pisarnos

- Cada sección la trabaja uno solo por vez.
- `git pull` antes de empezar y antes de subir.
- Las notas de los dos no van sobre el mismo PDF. Para revisar algo del otro, hacé una copia, por
  ejemplo `tesis_martin.pdf`, y comentá ahí.
- Si `tesis.pdf` da conflicto en git, no hay que resolverlo a mano. Quedate con cualquiera de las dos
  versiones y volvé a compilar.

## Si lo querés hacer a mano

Desde `redaccion/tesis_final`:

| Para | Comando |
|---|---|
| Ver las notas del PDF | `python leer_comentarios.py` |
| Verlas y guardar una copia | `python leer_comentarios.py --guardar martin_1` |
| Revisar el estilo | `python revisar_estilo.py capitulos/04_caracterizacion_rf.tex` |
| Compilar | `.\compilar.bat` |

Hace falta Python con PyMuPDF (`pip install pymupdf`) y MiKTeX.

## Qué hay en cada archivo

| Archivo | Para qué |
|---|---|
| [CHECKLIST.md](CHECKLIST.md) | Qué está escrito y quién lo corrigió |
| `actualizar_checklist.py` | Rehace el resumen de la checklist. Lo corre Claude |
| [PLAN_REDACCION.md](PLAN_REDACCION.md) | Páginas por sección, qué falta medir y qué datos se contradicen |
| [GUIA_ESTILO.md](GUIA_ESTILO.md) | Cómo escribimos y qué frases evitamos |
| `capitulos/` | El texto, un archivo por capítulo |
| `comentarios/` | Los PDF con notas de cada vuelta |

## Cómo vamos

Está en [CHECKLIST.md](CHECKLIST.md), con quién escribió cada sección y quién ya la corrigió. Cuando
termines de corregir una, decile a Claude "marcá la 4.3 como corregida por mí y subilo".
