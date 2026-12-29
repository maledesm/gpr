# Pendientes de la tesis

Lo que falta medir, confirmar o conseguir. Cuando algo se resuelve se tilda (`[x]` en las listas, ✅ en las
tablas) y se anota al lado el resultado, o dónde quedó. En qué está cada sección se ve en [CHECKLIST.md](CHECKLIST.md).

La meta es terminar en marzo de 2027. En verano la facultad cierra, pero hay permiso para ir al
laboratorio, que es donde está el radar. Conviene ir una sola vez, con los capítulos 7, 9 y 11 en
borrador, porque al escribirlos pueden aparecer otros datos que falten.

## 1. Visita al laboratorio

Fecha: ____________  Quiénes: ____________

### Resumen

| | Medición | Para qué sección |
|---|---|---|
| **Importante** | A. Placa detrás de una puerta o una pared | 11.4, y sostiene el título |
| **Importante** | B. Placa con y sin el filtro de RF | 11.3 |
| **Importante** | C. Tensiones, consumo y autonomía | 10.2 y 10.4 |
| **Importante** | D. Anotar qué módulos tiene la caja | 3.2 |
| **Importante** | J. Comparar la placa de adquisición con el esquemático | 8.2 |
| Optativa | E. Potencia a la salida del filtro | 7.5 y 1.4 |
| Optativa | F. Placa en distancias que no se usaron para calibrar | 11.2 |
| Optativa | G. Dos blancos que se acercan | 11.5 |
| Optativa | H. Placa cada vez más lejos | 11.5 |
| Optativa | I. Curva del barrido con el propio radar | 9.3 |

Si alcanza el tiempo para una sola, es la A.

### Cuidados

- **El amplificador de potencia nunca se prende sin carga.** Se apaga antes de tocar cualquier cable de RF.
- TX nunca va directo a RX.
- Nadie se para delante de las bocinas mientras se transmite.
- El filtro tiene conectores SMA a 90° que son frágiles.

El detalle está en el procedimiento de armado
(`GPRv2/docs/ARMADO/procedimiento/armado_y_mediciones.pdf`).

### Antes de salir

- [ ] Confirmar el permiso y qué puerta o pared se puede usar
- [ ] `git pull`, y `GPRv3/verificar.bat` tiene que dar 58 OK
- [ ] Notebook y powerbank cargados
- [ ] Cable USB del ESP32, multímetro y medidor de consumo USB si se consigue
- [ ] Cinta métrica y cinta de papel para marcar el piso
- [ ] Destornilladores y barrel SMA, para sacar el filtro
- [ ] Atenuador de valor conocido y pendrive, para las optativas E e I
- [ ] Esta lista, impresa o en el celular

### Cómo se graba

1. Abrir `GPRv3/vivo.bat` y poner el alcance en 8 m.
2. Marcar la casilla **grabar crudo (.gpr3)**. Arranca apagada, y sin el crudo después no se puede volver
   a procesar.
3. Dejar todo quieto entre 20 y 30 s, y desmarcar la casilla. Queda un archivo por medición.
4. **Anotar la hora en la planilla.** El nombre del archivo es la fecha y la hora. El 14/12 quedaron
   capturas sin identificar por no anotarlo.
5. Sacar una foto de cada armado.

### Preparación

- [ ] Anotar la hora en que se prende el powerbank, con la carga completa (sirve para C)
- [ ] En el panel no aparece `SIN SYNC`, y `desbordes` y `descartados` están en 0
- [ ] Calibrar con la placa a 0,70, 1,00, 1,20, 1,50 y 2,00 m, medidos desde la boca de las bocinas. El
  14/12 dio un corrimiento de 2,08 m. Anotar cuánto da ahora: ______ m
- [ ] No mover las bocinas ni cambiar los cables hasta terminar A

### A. Placa detrás de una puerta o una pared

Lo más práctico es una puerta de madera. Abierta da la referencia en aire y cerrada da la medición a
través del material, sin mover nada más. No sirve una puerta metálica ni una con chapa adentro.

Las bocinas van de un lado, a unos 70 cm de la puerta, y la placa del otro lado, a unos 80 cm, para que los
dos ecos queden separados. La placa se centra en el vano, y no puede haber nadie cerca.

- [ ] Anotar material y espesor: ____________ y ______ cm
- [ ] Medir con cinta de la boca a la puerta (______ m) y de la boca a la placa (______ m)
- [ ] **A1**, puerta abierta, sin placa
- [ ] **A2**, puerta abierta, con placa
- [ ] **A3**, puerta cerrada, sin placa
- [ ] **A4**, puerta cerrada, con placa
- [ ] **A5**, puerta cerrada, con la placa 20 cm más lejos

Qué se tiene que ver: en A4, el eco de la puerta y detrás el de la placa. Si en A5 el segundo se corre
20 cm y en A3 no está, es la placa. Comparar A4 con A2 da cuánto atenúa el material.

- [ ] Si se puede, repetir A3, A4 y A5 con una pared de durlock o de ladrillo. Ahí no hay referencia en
  aire del mismo lugar, así que se compara con la placa a la misma distancia sin pared.

Si en A4 la placa no se ve, se anota igual. También es un resultado.

### B. Placa con y sin el filtro de RF

Se hace después de A, porque hay que abrir la caja.

- [ ] **B1**, con filtro, placa a 1,00 m
- [ ] **B2**, con filtro, sin placa
- [ ] Apagar, sacar el filtro y poner el barrel SMA en su lugar
- [ ] **B3**, sin filtro, placa a 1,00 m
- [ ] **B4**, sin filtro, sin placa
- [ ] **B5**, sin filtro, placa a 1,20 m
- [ ] Apagar y volver a poner el filtro
- [ ] **B6**, con filtro, placa a 1,00 m. Tiene que dar lo mismo que B1

Qué se tiene que ver: con un corrimiento de 2,08 m, el fantasma de la placa a 1,00 m aparece cerca de los
4,1 m, y el de la placa a 1,20 m, cerca de los 4,5 m. Se corre el doble que la placa, y así se lo distingue
de un eco del lugar. Con el filtro no debería estar. No hay que calibrar de nuevo en el medio.

### C. Tensiones, consumo y autonomía

- [ ] Tensión del powerbank, con todo andando: ______ V
- [ ] Salida de cada elevador, con todo andando: ______ V y ______ V
- [ ] Corriente o potencia que entrega el powerbank: ______
- [ ] Capacidad que dice la etiqueta del powerbank: ______
- [ ] Hora de cada apagado y encendido, para sumar el tiempo de uso: ____________
- [ ] Si se agota, a qué hora: ______. Si no, la autonomía se calcula con el consumo y se dice que es
  calculada

### D. Qué módulos tiene la caja

- [ ] Foto de la etiqueta de cada módulo: VCO, amplificador de potencia, divisor, amplificador de bajo
  ruido y mezclador
- [ ] Orden real desde el VCO hasta el divisor: ____________. El plan de TPP pone el atenuador antes del
  amplificador de potencia, y el procedimiento de armado, después del filtro
- [x] Valor del atenuador de la caja: 3 dB (VAT-3A+)

### J. Placa de adquisición contra el esquemático

La Figura 8.1 se dibujó con las notas del repo (`docs/conexionado.md` y el firmware), sin seguir las pistas
de la placa. Se hace con la placa desconectada del USB y el multímetro en continuidad.

- [ ] Foto de los dos lados de la placa, y otra con los módulos fuera de los zócalos
- [ ] Filtro de los 5 V: ¿están la resistencia de 10 Ω y el capacitor de 100 µF entre el `5V` del ESP32 y el
  `5V` del PCM1808? Valores: ______ Ω y ______ µF
- [ ] Resistencia suelta de arriba a la derecha: ______ Ω, conectada entre ____________ y ____________
- [ ] Componentes verdes al lado del PCM1808. Qué son, qué valor tienen y a dónde van: ____________
- [ ] Entrada del batido: ¿el centro del SMA va directo a `LIN`, o hay algo en el medio? ____________
- [ ] Bornera: el + va a `GPIO1` y el − a masa
- [ ] `FMT`, `MD1` y `MD0` van a masa
- [ ] Corregir la figura y el texto de la 8.2 si algo no coincide, y sacar la marca roja

### Optativas

- [ ] **E. Potencia a la salida del filtro.** Con todo apagado, conectar la salida del filtro al analizador
  a través de un atenuador de valor conocido que soporte más de 0,25 W. De 0,8 a 3,2 GHz, RBW de 1 MHz, Max
  Hold y referencia en +30 dBm. Guardar la traza. Atenuador: ______ dB
- [ ] **F. Otras distancias.** Con la calibración ya hecha, placa a 0,85, 1,35 y 1,75 m. Sirve para saber
  el error real, porque los 1,9 cm de hoy salen de los mismos puntos con que se calibró. Se hace en
  minutos después de la preparación
- [ ] **G. Dos blancos.** Uno fijo y el otro cada vez más cerca en distancia, hasta que se vea un solo eco.
  Anotar la separación en cada paso
- [ ] **H. Alcance.** Alejar la placa de a 1 m desde los 2 m, hasta que se pierda
- [ ] **I. Curva del barrido.** Está explicada en `GPRv3/README.md`, "Curva medida con un retardo conocido"

### Planilla

| Hora | Medición | Distancia con cinta | Lo que dio el radar | Observaciones |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

### Antes de irse

- [ ] Abrir una de las grabaciones de A y una de B con `GPRv3/analizar.bat` y ver que estén bien
- [ ] Apagar, y dejar el filtro puesto
- [ ] Copiar las trazas del analizador
- [ ] Subir `GPRv3/datos/` y la planilla al repo

## 2. Para confirmar entre nosotros

| | Qué | Quién | Sección |
|---|---|---|---|
| ⬜ | La temperatura de agosto, 23 °C, no está anotada en la planilla del VCO | Martín | 4.1 |
| ⬜ | En octubre, el tramo de 0,9 a 2,0 V se midió dos veces | Martín | 4.1 |
| ⬜ | Los 16,49 V se midieron en la entrada del VCO | Martín | 4.1 |
| ⬜ | Leer de la 4.1 a la 4.5 y el apéndice D | Martín | 4 |
| ⬜ | Está de acuerdo con sacar la sección de potencias del capítulo 4 | Martín | 4 |
| ⬜ | Leer el apéndice D completo | Santi | D |
| ⬜ | La foto del prototipo es del 29 de mayo de 2026 | Santi | 3.1 |
| ✅ | El batido se miraba con un osciloscopio y no se digitalizaba | Santi | 3.4 |
| ✅ | Raña no tenía una curva medida del VCO (Santi, 29/12) | Los dos | 3.4 |
| ⬜ | Qué se puso delante de la placa el 14/12 en la captura `19-01-48`. El eco cae 3 a 4 dB entre 13 y 22 s y entre 31 y 36 s. Si era un material, ya hay una medición a través de algo | Los dos | 11.4 |
| ⬜ | Por qué el corrimiento dio 2,69 m el 28/9 y 2,08 m el 14/12, si los cables eran los mismos | Los dos | 11.2 |
| ⬜ | La distancia al matafuegos, ¿se midió al frente o al centro? | Los dos | 11.4 |
| ⬜ | Separación entre las bocinas en los ensayos. Los 10 cm entre bordes no son seguros y se sacaron de la 3.3 | Los dos | 5 y 11 |
| ⬜ | Si queda "Antenas en CST". En el repo no hay nada de CST | Martín | 5.5 |
| ⬜ | Si se hizo la prueba de `docs/validacion_banco.md`, que está vacía. Santi recuerda pruebas básicas con el generador y el osciloscopio (29/12) | Martín | 8.6 |
| ⬜ | Si el esquemático de la placa de adquisición (Figura 8.1) es como quedó armada. Santi no lo sabe (29/12). Si Martín tampoco, se mira en el laboratorio, punto J | Martín | 8.2 |

### Los +24 dBm

El plan de TPP dice que el sistema emite unos +24 dBm. La foto del 29/5 muestra que ese número está impreso
en la etiqueta del amplificador como `+24 dBm MAX`, del lado de la entrada, o sea que es un límite. DigiKey da un punto de
compresión de 21 dBm, y después del divisor quedarían unos 18 dBm. Hay que corregirlo en la 1.4 y contarlo a
los tutores, porque el plan ya está entregado. Medirlo es la optativa E.

## 3. Para conseguir

| | Qué | Sección |
|---|---|---|
| ⬜ | La tesis de Raña. En el repo está solo la cita | 3 |
| ⬜ | Hojas de datos de Mini-Circuits del ZX60-P105LN+ y del ZX05-43MH-S+. La página no deja leerlas en forma automática, así que hay que bajarlas a mano. Hoy la tabla usa DigiKey y everything RF. Buscar la potencia máxima de entrada del amplificador | 3.2 |
| ✅ | Modelo del atenuador: es uno solo, VAT-3A+ de Mini-Circuits, 3 dB, 0 a 6 GHz, 2 W. No se cambió (Santi, 29/12) | 3.2 |
| ⬜ | Precios de equipos comerciales, con fuente | 1.1 |
| ⬜ | Dos o tres radares de bajo costo para citar | 1.2 |
| ⬜ | Preguntarle a Fano si la facultad pide un formato para declarar el uso de IA | C |

## 4. No necesita laboratorio

| | Qué | Sección |
|---|---|---|
| ⬜ | Reprocesar las capturas del 14/12 con y sin remuestreo | 11.3 |
| ⬜ | Reprocesarlas con la curva del *zero span*, que incluye al generador | 9.3 |
