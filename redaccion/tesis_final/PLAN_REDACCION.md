# Plan de redacción de la tesis

Armado el 28/12/2026 sobre el template de Martín (commit `50b3601`, 22/12). Se respetan sus
12 capítulos y 3 apéndices. Lo que se agrega acá es cuántas páginas lleva cada parte, de dónde
sale el material, qué falta y qué datos se contradicen.

Las rutas son relativas a la raíz del repo `gpr/`.

## 1. El hilo de la tesis

Se recibió un radar que dependía del instrumental de laboratorio. Se midió qué lo degradaba,
se corrigió cada problema por separado y se comprobó cuánto mejoró.

Cada fenómeno se presenta en el capítulo 4 y se cierra en el 11:

| Fenómeno | Se mide en | Se corrige en | Se comprueba en |
|---|---|---|---|
| VCO no lineal | 4.1 y 4.2 | 9.3, remuestreo | 11.3, con y sin corrección |
| Armónicos del VCO | 4.3 | 7.3 a 7.5, filtro de RF | 11.3, con y sin filtro |
| Retardo de cables y bocinas | 4.4 | 9.6, calibración | 11.2 |
| Dependencia del instrumental | 3.4 | 6, 8 y 10 | 10.4 |
| Acoplamiento entre antenas | 5.3 | 9.5, resta del fondo | 11.2 |

## 2. Reparto de las 80 páginas

Se cuentan solo los capítulos 1 a 12, con figuras y tablas. Carátula, índices, referencias y
apéndices van aparte.

| Cap. | Tema | Págs. | Material | Trabajo que lleva |
|---|---|---:|---|---|
| 1 | Introducción | 4 | Plan de TPP | Adaptar |
| 2 | Marco teórico | 8 | Borrador viejo y `procesamiento.tex` | Recortar y unificar |
| 3 | Arquitectura recibida | 4,25 | Plan de TPP, `GPRv2/mediciones/` | Escribir, falta la tesis de Raña |
| 4 | Caracterización de RF | **9,25** | Completo | Recortar mucho |
| 5 | Simulación electromagnética | 7 | READMEs de MEEP | Escribir |
| 6 | Generación del barrido | 6 | Borrador viejo, `PWM/README.md` | Recortar y agregar mediciones |
| 7 | Filtrado | 8 | `filtro_rf.tex` | Recortar |
| 8 | Adquisición | 5 | `GPRv3/README.md`, `docs/` | Escribir |
| 9 | Procesamiento | **10** | `procesamiento.tex`, `GPRv3/README.md` | Rehacer para GPRv3 |
| 10 | Integración y autonomía | 4 | Procedimiento de armado, fotos | Escribir, faltan mediciones |
| 11 | Ensayos y resultados | **11,5** | Mediciones del 28/9 y del 14/12 | Escribir, faltan mediciones |
| 12 | Conclusiones | 3 | | Escribir al final |
| | **Total** | **80** | | |

Los capítulos 4, 7, 9 y 11 son casi 39 páginas, casi la mitad. Ahí está el aporte.

El borrador viejo tiene 138 páginas, así que el problema en varios capítulos es recortar.

### Qué se achica aunque haya dado mucho trabajo

| Tema | Hoy (palabras, con LaTeX) | Queda en |
|---|---:|---|
| Cables | ~5600 | 2 págs.: tabla de pérdidas y retardos, y el corrimiento que producen |
| Armónicos (capítulo del VCO) | ~3900 | 3 págs. en 4.3 y el requisito del filtro en 7.1 |
| Generador de triangular | ~3800 | 6 págs. (cap. 6). Resistencias comerciales y tolerancias, al apéndice A o afuera |
| Problemas de la simulación del filtro | ~300 | 1 párrafo |
| Predistorsión con DAC | ~800 | Media página: qué se probó y por qué se dejó |
| Transformada chirp-Z | ~1000 | 1 párrafo en trabajo futuro |
| Sincronismo por ajuste de la triangular | ~1100 | Media página, como antecedente del sync por hardware |

## 3. Detalle por capítulo

### 1. Introducción (4)

| Sección | Págs. | Contenido |
|---|---:|---|
| 1.1 Motivación | 0,75 | Para qué sirve un GPR, costo de los comerciales |
| 1.2 Antecedentes | 0,75 | Prototipo de Raña y otros FMCW de bajo costo |
| 1.3 Objetivos y alcance | 0,75 | Los siete objetivos del plan |
| 1.4 Marco normativo | 0,5 | ENACOM, Res. 202/95 y 530/2000 |
| 1.5 Aportes propios | 0,75 | Tabla de heredado contra propio |
| 1.6 Organización | 0,5 | Una línea por capítulo |

Falta: precios de equipos comerciales con fuente, y dos o tres radares de bajo costo citables.

### 2. Marco teórico (8)

| Sección | Págs. | Contenido |
|---|---:|---|
| 2.1 Radar FMCW | 2,5 | Una sola deducción del batido, resolución y alcance no ambiguo |
| 2.2 Propagación en medios | 2 | Permitividad, atenuación, reflexión en interfaces |
| 2.3 No idealidades | 2 | Qué le hace cada una al espectro |
| 2.4 Procesamiento espectral | 1,5 | FFT, ventanas, relleno con ceros, promediado |

Va solo lo que se usa después. Fuentes: `tesis_gpr_fmcw.tex` (caps. 1 a 3) y `procesamiento.tex`.

### 3. Arquitectura recibida (4,25)

| Sección | Págs. | Contenido |
|---|---:|---|
| 3.1 Diagrama en bloques | 1 | La cadena como se recibió |
| 3.2 Cadena de RF | 1,5 | Módulos y niveles nominales, en una tabla. Los niveles no se midieron |
| 3.3 Antenas | 0,75 | Boca de 30,5 × 30,5 cm, 52,5 cm de largo, corte de la guía en 842 MHz |
| 3.4 Limitaciones | 1 | Punto de partida del resto |

Falta: la tesis de Raña no está en el repo, solo su cita. También los modelos de los módulos y sus
hojas de datos, para confirmar los +24 dBm del PA.

### 4. Caracterización de la cadena de RF (9,25)

| Sección | Págs. | Contenido |
|---|---:|---|
| 4.1 Curva del VCO | 2 | Curva estática y repetibilidad (hasta ±8 MHz entre 1,1 y 1,8 V) |
| 4.2 Barrido dinámico | 1,5 | Zero span: 983 a 1999 MHz, hasta 78 MHz de apartamiento de una recta |
| 4.3 Armónicos | 3 | Segundo armónico a −6 a −12 dBc y el fantasma que produce |
| 4.4 Cables | 2 | Pérdidas, retardo y distancia aparente. RG-58 contra RG-213 |
| 4.5 Resumen | 0,75 | Tabla de fenómeno, efecto y dónde se trata |

Había una sección de potencias por etapa. Se sacó el 29/12/2026 porque no se midieron. Los valores
nominales van a la 3.2 y las páginas que sobraban, a la 3.2 y a la 11.4.

### 5. Simulación electromagnética (7)

| Sección | Págs. | Contenido |
|---|---:|---|
| 5.1 Objetivo y herramientas | 0,75 | Qué se quería contrastar |
| 5.2 Modelo | 1,75 | Bocinas y placa en 2D, H(f) en vez de un chirp |
| 5.3 Placa y distancia | 2,5 | Medido 135,7 ± 3,4 Hz/m, simulado 139,1 ± 0,9, ideal 138,6 |
| 5.4 Armónicos | 2 | En 650 a 1400 Hz, −25,8 dB medido y simulado; sin armónicos da −27,7 |

Hay que decir que el 2D sirve para posiciones y no para niveles, y que los 4 ns de retardo interno
están ajustados y no medidos. Propuesta: sacar "Antenas en CST", porque no hay nada en el repo.
La verificación del filtro queda solo en el capítulo 7.

### 6. Generación del barrido (6)

| Sección | Págs. | Contenido |
|---|---:|---|
| 6.1 Requisitos | 0,75 | Amplitud, período, linealidad, ruido |
| 6.2 Solución con DAC | 0,5 | Por qué se dejó |
| 6.3 Generador analógico | 2 | Schmitt e integrador, restador, sync, protección |
| 6.4 Simulación | 0,75 | LTspice |
| 6.5 Circuito impreso | 0,5 | Foto o render. El esquemático va al apéndice A |
| 6.6 Mediciones | 1,5 | 0,12 a 3,06 V, no linealidad de 0,1 a 0,3 % |

Falta: repetibilidad del nivel de continua entre encendidos. Aclarar que el diseño es con TLC2272
y lo armado y medido usa LM324.

### 7. Filtrado (8)

| Sección | Págs. | Contenido |
|---|---:|---|
| 7.1 Necesidad | 1 | Por qué el armónico se filtra en RF y no en banda base |
| 7.2 Banda base | 1 | Respuesta medida del filtro prestado |
| 7.3 Diseño de RF | 2 | Especificación, prototipo y dimensiones finales en tabla |
| 7.4 Verificación | 1,5 | openEMS, convergencia y pérdidas |
| 7.5 Fabricación y mediciones | 2,5 | Tres filtros medidos, corrimiento de 4 a 5 %, elección del B |

Falta: el espectro a la salida del filtro montado (E3 y E4 del procedimiento). La baja de 67 dB
del fantasma está calculada a partir del S21 medido, no observada en el radar.

### 8. Adquisición (5)

| Sección | Págs. | Contenido |
|---|---:|---|
| 8.1 Requisitos | 0,5 | Banda del batido y rango dinámico |
| 8.2 Hardware | 1 | PCM1808 y ESP32-C3 |
| 8.3 Firmware | 1 | Sobremuestreo y diezmado |
| 8.4 Sincronismo | 1 | De leer la triangular a usar los flancos |
| 8.5 Protocolo | 0,75 | Paquetes con CRC e índice |
| 8.6 Validación | 0,75 | Margen de 7 a 10 dB sin saturar, piso de ruido |

Falta: la planilla de `docs/validacion_banco.md` está vacía. Si se hizo la prueba, hay que cargarla.

### 9. Procesamiento (10)

| Sección | Págs. | Contenido |
|---|---:|---|
| 9.1 Cadena | 1 | Diagrama |
| 9.2 Rampas | 1 | Corte, inversión de bajadas, descartes |
| 9.3 No linealidad | 2,5 | Remuestreo a paso de frecuencia fijo |
| 9.4 Espectro y promediado | 2 | Hann, promedio en potencia, prueba del coherente |
| 9.5 Fondo y detección | 1,25 | Fondo congelado, automático y puerta |
| 9.6 Calibración | 1 | Corrimiento fijo |
| 9.7 Tiempo real | 1,25 | Ventana y verificación con datos sintéticos |

`procesamiento.tex` describe GPRv2. Sirve la teoría, pero la implementación hay que reescribirla.

La 4.5 dice que la no linealidad del generador se puede corregir por software y remite a la 9.3. Hasta
ahora se usó la curva estática del VCO con una triangular recta, que no la corrige. Para mostrarlo alcanza
con reprocesar las capturas del 14/12 con la curva del *zero span*, que ya incluye al generador.

Optativo, solo si se puede: medir la curva con el propio radar ("Curva medida con un retardo conocido", en
`GPRv3/README.md`). No está previsto hacerlo, porque la facultad cierra en verano y se apunta a terminar
en marzo de 2027.

### 10. Integración y autonomía (4)

| Sección | Págs. | Contenido |
|---|---:|---|
| 10.1 Arquitectura final | 1 | Diagrama definitivo contra el del capítulo 3 |
| 10.2 Alimentación | 1 | Powerbank, elevadores, consumo |
| 10.3 Gabinete | 1,25 | Dos pisos, masas, fotos |
| 10.4 Verificación | 0,75 | Funcionamiento sin instrumental |

Falta: tensiones, consumo y autonomía. En el repo está el procedimiento pero no sus resultados.

### 11. Ensayos y resultados (11,5)

| Sección | Págs. | Contenido |
|---|---:|---|
| 11.1 Metodología | 1 | Configuración base y condiciones |
| 11.2 Placa metálica | 3 | Cinco distancias, pendiente 1,011, corrimiento de 2,08 m |
| 11.3 Efecto de cada mejora | 3 | Con y sin filtro, con y sin remuestreo, cables |
| 11.4 Aplicación | 3 | Bidón, matafuegos con B-scan, y suelo o pared si se mide |
| 11.5 Discusión | 1,5 | Cálculo, simulación y medición. Limitaciones |

Es el capítulo más incompleto. Ver el punto 4.

### 12. Conclusiones (3)

Dos páginas para revisar objetivo por objetivo y una de trabajo futuro (IQ, chirp-Z, posición con
sensor para el B-scan).

### Apéndices

A: esquemáticos y PCB (4 a 5 págs.). B: repositorio y uso (2). C: uso de herramientas de IA (1).

## 4. Mediciones que faltan

Es lo que no aparece en el repo. Puede que algo esté hecho y sin subir.

Se apunta a terminar en marzo de 2027. En verano la facultad cierra y el radar está en el laboratorio, pero
hay permiso para ir si hace falta. Conviene juntar las importantes en una sola visita y dejar las optativas
para si sobra tiempo. Esto es para organizarnos y no va en el texto de la tesis.

| | Medición | Qué sostiene | Qué hace falta |
|---|---|---|---|
| **Importante** | Un blanco detrás de una pared, una madera o suelo | El título. Todo lo del 14/12 es en aire | Radar y placa |
| **Importante** | Placa con y sin filtro de RF (R3) | Que el filtro sirve en el radar real, 11.3 | Radar, placa y el adaptador para saltear el filtro |
| **Importante** | Consumo, tensiones y autonomía con powerbank | 10.2 y 10.4 | Multímetro |
| Optativa | Espectro y potencia a la salida del filtro (E3) | 7.5 y la potencia transmitida en 1.4 | Analizador y un atenuador de valor conocido |
| Optativa | Placa en distancias que no se usaron para calibrar | Exactitud. Los 1,9 cm son el residuo del propio ajuste | Radar, placa y cinta |
| Optativa | Dos blancos acercándose hasta que se junten | Resolución medida. Hoy solo está la teórica | Radar y dos blancos |
| Optativa | Placa cada vez más lejos | Alcance. Hoy se llega a 2 m | Radar, placa y lugar |
| Optativa | Curva del barrido medida con el propio radar | 9.3, corregir también al generador | Atenuador y un coaxil de retardo conocido |

La comparación con y sin remuestreo no necesita banco: sale de reprocesar los `.gpr3` del 14/12.

En la captura `19-01-48` el eco de la placa cae 3 a 4 dB entre 13 y 22 s y entre 31 y 36 s, y no
está anotado por qué. Si se había puesto algo delante de la placa, sería una medición a través de un
material. Si no se sabe, no se usa.

Si no se llega a medir a través de un material, el capítulo 11 tiene que decir que los ensayos son en aire,
y hay que hablar con los tutores sobre el título y el alcance.

## 5. Datos que se contradicen

Hay que resolverlos antes de escribir la sección correspondiente.

| Dato | Versiones | Propuesta |
|---|---|---|
| Corrimiento de distancia | 2,69 m (GPRv2, 28/9) y 2,08 m (GPRv3, 14/12) | **Sin explicar.** No son los cables: según Santiago, los dos días estaban los RG-213 de 1 m. Revisar el resto de la cadena y el procesamiento |
| Ancho de banda | 1040, 1016 y 1006 MHz | 1016 es la medida en barrido. 1006 es la que usa GPRv3 para la distancia. 1040 es de la curva vieja |
| Triangular | 0,36 a 3,36 V y 0,12 a 3,06 V | 0,12 a 3,06 V, medida con el Tektronix |
| Orden en RF | Atenuador antes del PA (plan de TPP) o después del filtro (procedimiento de armado) | Mirar la caja |
| Promedio de rampas | Magnitud (`procesamiento.tex`) y potencia (GPRv3) | Potencia |
| Promedio coherente | "Se ganarían 9 dB" y "se probó y dio 2 dB" | El medido, 2 dB, descartado |
| Sincronismo | Por software y por flancos en GPIO1 | Flancos. El otro, como antecedente |
| Estado de GPRv3 | El README dice que nunca corrió en la placa | Desactualizado, se midió el 14/12 |
| Matafuegos | 1,36 m medido contra ~1,5 m anotado, y 1,06 contra ~1,0 | Aclarar si se midió al frente o al centro (27 cm de diámetro) |

## 6. Material fuera del esqueleto

En `Tesis/` hay mediciones con VNA y NanoVNA de 2025 (abierto, corto, tierra seca y húmeda) y una
prueba FMCW del 28/4/2026. El template no las menciona. Si las de tierra se entienden bien, podrían
servir para 2.2. Si no, quedan afuera.

## 7. Orden para escribir

1. **Cap. 4**, caracterización. Tiene casi todo y fija los números que usan los demás.
2. Cap. 7, filtrado, y cap. 6, generación.
3. Cap. 9, procesamiento, y cap. 8, adquisición.
4. Cap. 5, simulación.
5. Cap. 3 y cap. 2, cuando ya se sabe qué teoría hace falta.
6. Cap. 10 y cap. 11, con las mediciones que faltan.
7. Cap. 1, cap. 12 y resumen.

Los pasos para trabajar cada sección están en [COMO_ESCRIBIMOS.md](COMO_ESCRIBIMOS.md), y en qué está cada
una, en [CHECKLIST.md](CHECKLIST.md). Si se cambia el largo de una sección, hay que cambiarlo en los dos.
