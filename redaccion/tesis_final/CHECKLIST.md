# Checklist de la tesis

<!-- RESUMEN: lo escribe actualizar_checklist.py -->
## Cómo vamos

🟩🟩🟩⬜⬜⬜⬜⬜⬜⬜ **19 de 73 secciones escritas** (26 %)

- Páginas escritas, según el largo previsto: unas 18,5 de 80
- Terminadas, con el ✅ de los dos: 0 de 73

| Capítulo | Secciones | Escritas | Santi ✅ | Martín ✅ |
|---|:-:|:-:|:-:|:-:|
| 1. Introducción | 6 | 0 | 0 | 0 |
| 2. Marco teórico | 4 | 0 | 0 | 0 |
| 3. Arquitectura recibida | 4 | 4 | 4 | 0 |
| 4. Caracterización de la cadena de RF | 5 | 5 | 5 | 0 |
| 5. Simulación electromagnética | 5 | 0 | 0 | 0 |
| 6. Generación del barrido | 6 | 0 | 0 | 0 |
| 7. Filtrado | 5 | 0 | 0 | 0 |
| 8. Adquisición | 6 | 6 | 6 | 0 |
| 9. Procesamiento | 7 | 0 | 0 | 0 |
| 10. Integración y autonomía | 4 | 0 | 0 | 0 |
| 11. Ensayos y resultados | 5 | 0 | 0 | 0 |
| 12. Conclusiones | 2 | 0 | 0 | 0 |
| Apéndice A. Esquemáticos y circuitos impresos | 2 | 0 | 0 | 0 |
| Apéndice B. Software y repositorio | 2 | 0 | 0 | 0 |
| Apéndice C. Uso de herramientas de IA | 1 | 0 | 0 | 0 |
| Apéndice D. Desarrollos matemáticos | 4 | 4 | 2 | 0 |
| Páginas preliminares | 5 | 0 | 0 | 0 |
| **Total** | **73** | **19** | **17** | **0** |

<!-- FIN RESUMEN -->

✅ listo · 🔄 en eso · ⬜ falta

**Escribió** es quien hizo el borrador. Si está en ⬜, todavía no hay texto.
**Santi** y **Martín** indican si cada uno ya la leyó y la corrigió. Una sección está terminada cuando los dos tienen ✅.

**Págs.** es el largo aproximado que debería tener cada sección, con figuras y tablas. Es una
referencia, no un límite. Los 12 capítulos suman 80 páginas, sin contar carátula, índices, referencias ni
apéndices. La 5.5 no tiene páginas porque el plan propone sacarla.

<!--
Para Claude: hacer git pull antes de editar. Cambiar solo la fila de la sección que se trabajó, sin
reordenar la tabla. Poner ✅ en la columna de una persona solo si esa persona dijo que terminó de
corregirla. Si el texto cambia después de que alguien la aprobó, volver su columna a ⬜, salvo que el
cambio lo haya pedido esa misma persona. Después correr
`python actualizar_checklist.py`, que rehace el resumen de arriba (no editarlo a mano). Subir este archivo
junto con la sección, o solo si la sección no se sube.
El detalle está en COMO_ESCRIBIMOS.md, "Actualizar la checklist".
La columna Págs. sale de PLAN_REDACCION.md: si se cambia una, cambiar la otra.
-->

## 1. Introducción (4 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 1.1 Motivación | 0,75 | ⬜ | ⬜ | ⬜ |
| 1.2 Antecedentes | 0,75 | ⬜ | ⬜ | ⬜ |
| 1.3 Objetivos y alcance | 0,75 | ⬜ | ⬜ | ⬜ |
| 1.4 Marco normativo | 0,5 | ⬜ | ⬜ | ⬜ |
| 1.5 Aportes propios | 0,75 | ⬜ | ⬜ | ⬜ |
| 1.6 Organización de la tesis | 0,5 | ⬜ | ⬜ | ⬜ |

## 2. Marco teórico (8 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 2.1 Radar FMCW | 2,5 | ⬜ | ⬜ | ⬜ |
| 2.2 Propagación en medios materiales | 2 | ⬜ | ⬜ | ⬜ |
| 2.3 No idealidades de un radar FMCW | 2 | ⬜ | ⬜ | ⬜ |
| 2.4 Procesamiento espectral | 1,5 | ⬜ | ⬜ | ⬜ |

## 3. Arquitectura recibida (4,25 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 3.1 Diagrama en bloques | 1 | Santi | ✅ | ⬜ |
| 3.2 Cadena de radiofrecuencia | 1,5 | Santi | ✅ | ⬜ |
| 3.3 Antenas | 0,75 | Santi | ✅ | ⬜ |
| 3.4 Limitaciones del prototipo | 1 | Santi | ✅ | ⬜ |

## 4. Caracterización de la cadena de RF (9,25 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 4.1 Curva de sintonía del VCO | 2 | Santi | ✅ | ⬜ |
| 4.2 Barrido dinámico del VCO | 1,5 | Santi | ✅ | ⬜ |
| 4.3 Armónicos del VCO | 3 | Santi | ✅ | ⬜ |
| 4.4 Cables | 2 | Santi | ✅ | ⬜ |
| 4.5 Resumen de fenómenos | 0,75 | Santi | ✅ | ⬜ |

## 5. Simulación electromagnética (7 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 5.1 Objetivo y herramientas | 0,75 | ⬜ | ⬜ | ⬜ |
| 5.2 Modelo del escenario | 1,75 | ⬜ | ⬜ | ⬜ |
| 5.3 Placa metálica y barrido de distancia | 2,5 | ⬜ | ⬜ | ⬜ |
| 5.4 Efecto de los armónicos | 2 | ⬜ | ⬜ | ⬜ |
| 5.5 Antenas en CST | — | ⬜ | ⬜ | ⬜ |

## 6. Generación del barrido (6 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 6.1 Requisitos | 0,75 | ⬜ | ⬜ | ⬜ |
| 6.2 Primera solución con DAC | 0,5 | ⬜ | ⬜ | ⬜ |
| 6.3 Generador analógico | 2 | ⬜ | ⬜ | ⬜ |
| 6.4 Simulación | 0,75 | ⬜ | ⬜ | ⬜ |
| 6.5 Circuito impreso | 0,5 | ⬜ | ⬜ | ⬜ |
| 6.6 Mediciones | 1,5 | ⬜ | ⬜ | ⬜ |

## 7. Filtrado (8 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 7.1 Análisis de la necesidad | 1 | ⬜ | ⬜ | ⬜ |
| 7.2 Filtro de banda base | 1 | ⬜ | ⬜ | ⬜ |
| 7.3 Diseño del filtro de RF | 2 | ⬜ | ⬜ | ⬜ |
| 7.4 Verificación electromagnética | 1,5 | ⬜ | ⬜ | ⬜ |
| 7.5 Fabricación y mediciones | 2,5 | ⬜ | ⬜ | ⬜ |

## 8. Adquisición (5 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 8.1 Requisitos | 0,5 | Santi | ✅ | ⬜ |
| 8.2 Hardware | 1 | Santi | ✅ | ⬜ |
| 8.3 Firmware | 1 | Santi | ✅ | ⬜ |
| 8.4 Sincronismo | 1 | Santi | ✅ | ⬜ |
| 8.5 Protocolo con la computadora | 0,75 | Santi | ✅ | ⬜ |
| 8.6 Validación | 0,75 | Santi | ✅ | ⬜ |

## 9. Procesamiento (10 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 9.1 Cadena de procesamiento | 1 | ⬜ | ⬜ | ⬜ |
| 9.2 Formación de rampas | 1 | ⬜ | ⬜ | ⬜ |
| 9.3 Corrección de la no linealidad | 2,5 | ⬜ | ⬜ | ⬜ |
| 9.4 Espectro y promediado | 2 | ⬜ | ⬜ | ⬜ |
| 9.5 Fondo y detección | 1,25 | ⬜ | ⬜ | ⬜ |
| 9.6 Calibración de distancia | 1 | ⬜ | ⬜ | ⬜ |
| 9.7 Software en tiempo real | 1,25 | ⬜ | ⬜ | ⬜ |

## 10. Integración y autonomía (4 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 10.1 Arquitectura final | 1 | ⬜ | ⬜ | ⬜ |
| 10.2 Alimentación | 1 | ⬜ | ⬜ | ⬜ |
| 10.3 Gabinete y armado | 1,25 | ⬜ | ⬜ | ⬜ |
| 10.4 Verificación del conjunto | 0,75 | ⬜ | ⬜ | ⬜ |

## 11. Ensayos y resultados (11,5 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 11.1 Metodología | 1 | ⬜ | ⬜ | ⬜ |
| 11.2 Placa metálica | 3 | ⬜ | ⬜ | ⬜ |
| 11.3 Efecto de cada mejora | 3 | ⬜ | ⬜ | ⬜ |
| 11.4 Ensayos en la aplicación | 3 | ⬜ | ⬜ | ⬜ |
| 11.5 Discusión | 1,5 | ⬜ | ⬜ | ⬜ |

## 12. Conclusiones (3 págs.)

| Sección | Págs. | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|:-:|
| 12.1 Conclusiones | 2 | ⬜ | ⬜ | ⬜ |
| 12.2 Trabajo futuro | 1 | ⬜ | ⬜ | ⬜ |

## Apéndice A. Esquemáticos y circuitos impresos (4 a 5 págs.)

| Sección | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|
| A.1 Generador de triangular | ⬜ | ⬜ | ⬜ |
| A.2 Filtro de RF | ⬜ | ⬜ | ⬜ |

## Apéndice B. Software y repositorio (2 págs.)

| Sección | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|
| B.1 Estructura del repositorio | ⬜ | ⬜ | ⬜ |
| B.2 Uso del sistema | ⬜ | ⬜ | ⬜ |

## Apéndice C. Uso de herramientas de IA (1 pág.)

| Sección | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|
| Todo el apéndice | ⬜ | ⬜ | ⬜ |

## Apéndice D. Desarrollos matemáticos

| Sección | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|
| D.1 Batido de los armónicos del VCO | Santi | ⬜ | ⬜ |
| D.2 Medición de los cables | Santi | ⬜ | ⬜ |
| D.3 Filtro de diezmado | Santi | ✅ | ⬜ |
| D.4 Detalles del sincronismo | Santi | ✅ | ⬜ |

## Páginas preliminares

| Parte | Escribió | Santi | Martín |
|---|:-:|:-:|:-:|
| Carátula | ⬜ | ⬜ | ⬜ |
| Resumen | ⬜ | ⬜ | ⬜ |
| Agradecimientos | ⬜ | ⬜ | ⬜ |
| Siglas | ⬜ | ⬜ | ⬜ |
| Glosario | ⬜ | ⬜ | ⬜ |

Cómo se trabaja cada sección: [COMO_ESCRIBIMOS.md](COMO_ESCRIBIMOS.md)
