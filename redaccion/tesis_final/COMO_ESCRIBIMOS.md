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
| 6 | Subirla y actualizar la checklist | Claude, cuando se lo pedimos |
| 7 | Que la lea el otro | Nosotros |

Los pasos 4 y 5 se repiten hasta que no queden notas. Suelen alcanzar dos vueltas.

En qué está cada sección se ve en [CHECKLIST.md](CHECKLIST.md). Hay que actualizarla cada vez que una
cambia de estado, como se explica en [Actualizar la checklist](#actualizar-la-checklist).

### 1. Elegir una sección

Una o dos por vez. El orden y las páginas de cada una están en
[PLAN_REDACCION.md](PLAN_REDACCION.md), y cuáles están libres, en [CHECKLIST.md](CHECKLIST.md).

Antes de empezar hacé `git pull`, y avisale al otro cuál agarraste, así no la tocan los dos.

### 2. Contar cómo fue

Abrí Claude Code en la carpeta del repo y pegá esto, cambiando la sección:

```text
Vamos a escribir la sección 4.3 de la tesis. Leé primero COMO_ESCRIBIMOS.md, GUIA_ESTILO.md y la
parte de esa sección en PLAN_REDACCION.md, que están en redaccion/tesis_final. Marcala como empezada
por mí en CHECKLIST.md. Juntá los datos que haya en el repo y haceme las preguntas que necesites
antes de escribir. Lo que no tenga respaldo dejalo como \pendiente{}.
```

Contestá como si se lo contaras a un compañero, sin cuidar la redacción. Sirve sobre todo lo que no
está en ningún archivo:

- por qué se hizo así y no de otra forma
- qué salió mal
- qué se decidió y con quién se habló

Si no te acordás de algo, decilo. Es mejor un pendiente que un dato inventado.

### 3. Armar el borrador

Claude escribe en `capitulos/`, compara cada número con su medición, revisa el estilo y compila.
Lo que falta confirmar aparece **en rojo** en el PDF y se anota en [PENDIENTES.md](PENDIENTES.md).

Cada vez que se agrega o se mueve una foto, una figura o una tabla, Claude revisa dónde quedó **antes de
avisar que terminó**:

1. Corre `python revisar_figuras.py`, que avisa si alguna cayó en otra sección, lejos de donde se la nombra
   o sola en una hoja.
2. Mira las páginas del PDF. La figura tiene que estar en su sección, cerca del texto que la nombra, sin
   cortar otra sección ni dejar media hoja en blanco.
3. Si dos figuras muestran lo mismo, por ejemplo una foto y su dibujo con medidas, van juntas.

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

### 6. Subirla y actualizar la checklist

La sección se puede subir cuando:

- [ ] no queda nada en rojo
- [ ] cada número sale de una medición o de una cita
- [ ] la leíste en voz alta y suena a algo que dirías
- [ ] podés defenderla frente al jurado sin mirar el texto

Decile a Claude "subí la 4.3 y marcala como corregida por mí". La sección y la checklist se suben
juntas.

### 7. Que la lea el otro

El otro hace `git pull`, copia el PDF con otro nombre, por ejemplo `tesis_martin.pdf`, y deja sus notas
ahí. Cuando no tiene más nada para corregir, le pide a su Claude que la marque como corregida por él.
La sección está terminada cuando los dos tienen ✅.

## Actualizar la checklist

La lista está en [CHECKLIST.md](CHECKLIST.md) y se puede ver desde el celular en
<https://github.com/maledesm/gpr/blob/main/redaccion/tesis_final/CHECKLIST.md>. Muestra lo último que se
subió, así que un cambio sin subir no lo ve el otro.

| Cuando | Qué se cambia en la fila | Qué decirle a Claude |
|---|---|---|
| Empezás una sección | Tu columna: 🔄. **Escribió** sigue en ⬜ | "marcá la 4.5 como empezada por mí y subilo" |
| Ya hay un borrador | **Escribió**: tu nombre | Lo hace Claude solo |
| La corregiste y no le cambiarías nada | Tu columna: ✅ | "marcá la 4.5 como corregida por mí y subilo" |
| Estás leyendo una del otro | Tu columna: 🔄 | "estoy leyendo la 4.3, marcala" |
| Cambió el texto después de un ✅ | La columna del que no pidió el cambio vuelve a ⬜ | Lo hace Claude solo |
| Se agrega o se saca una sección | Se agrega o se saca la fila | Lo hace Claude solo |

Lo que tiene que hacer Claude en cada cambio:

1. Hacer `git pull` antes de tocar el archivo.
2. Cambiar solo la fila de esa sección. El ✅ de una persona se pone únicamente si esa persona lo dijo.
3. Correr `python actualizar_checklist.py`, que rehace el resumen de arriba. Ese resumen no se edita a
   mano.
4. Subir `CHECKLIST.md` y avisar qué fila cambió. Si la persona no pidió subir la sección, se sube solo
   la checklist.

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
| Revisar dónde cayó cada figura | `python revisar_figuras.py` |
| Compilar | `.\compilar.bat` |
| Rehacer el resumen de la checklist | `python actualizar_checklist.py` |

Hace falta Python con PyMuPDF (`pip install pymupdf`) y MiKTeX.

## Qué hay en cada archivo

| Archivo | Para qué |
|---|---|
| [CHECKLIST.md](CHECKLIST.md) | Qué está escrito y quién lo corrigió |
| `actualizar_checklist.py` | Rehace el resumen de la checklist. Lo corre Claude |
| [PENDIENTES.md](PENDIENTES.md) | Qué falta medir, confirmar o conseguir, y el paso a paso de la visita al laboratorio |
| [PLAN_REDACCION.md](PLAN_REDACCION.md) | Páginas por sección y qué datos se contradicen |
| [GUIA_ESTILO.md](GUIA_ESTILO.md) | Cómo escribimos y qué frases evitamos |
| `capitulos/` | El texto, un archivo por capítulo |
| `comentarios/` | Los PDF con notas de cada vuelta |
