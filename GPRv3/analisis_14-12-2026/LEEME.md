# Mediciones del 14-12-2026 (GPRv3)

Crudos: `../datos/captura_14-12-2026_*.gpr3`.

- `python figuras_14-12.py` genera las figuras de esta carpeta.
- `python slides/figuras_slides.py` genera las de la presentación.
- `presentacion_14-12-2026_fiuba.pptx` (y `.pdf`) es la presentación con la plantilla de FIUBA. Se arma con
  `python slides/figuras_slides.py --fiuba` y después `uv run --with python-pptx python armar_presentacion_fiuba.py`.
  Ojo: volver a correrlo pisa lo que se haya editado a mano en el `.pptx`.
- `presentacion_14-12-2026.pdf` es la misma presentación con el diseño anterior.

| Captura | Dur. | Qué es | Seguridad |
|---|---|---|---|
| 18-27-37 | 112 s | Pruebas en la misma sala que la calibración, blanco moviéndose | identificación pendiente |
| 18-32-51 / 18-33-51 / 18-34-43 | 21 / 21 / 73 s | Pruebas en otra posición del radar, blanco a ~0,4-0,5 m; en la última la señal cae ~30 dB a los 55 s | identificación pendiente |
| 18-59-07 | 1,7 s | Arranque cortado de la calibración | alta |
| 18-59-10 | 41 s | **Calibración: placa en 0,70 / 1,00 / 1,20 / 1,50 / 2,00 m** | alta (confirmado por Santiago) |
| 19-01-11 | 34 s | Placa fija a 1,58 m (0-11 s) y después sala vacía | alta |
| 19-01-48 | 46 s | Sala vacía (0-3 s) y placa fija a 1,47 m; el eco cae 3-4 dB en 13-22 s y 31-36 s | falta saber qué se puso o se movió |
| 19-04-01 | 21 s | **Bidón con agua en las mismas marcas** | alta (confirmado por Santiago) |
| 19-06-55 | 15 s | **Matafuegos**, 1.a pasada, mínimo 0,80 m | alta; sin datos anotados |
| 19-09-20 | 17 s | **Matafuegos**, 4 m en 11,15 s, a ~1,5 m; medido 1,36 m | datos asignados por la hora de los mensajes |
| 19-11-55 | 19 s | **Matafuegos**, 4 m en 11,6 s, a ~1,0 m; medido 1,06 m | datos asignados por la hora de los mensajes |

- Calibración: d_real = d_crudo - 2,08 m. Pendiente 1,011; residuo máximo 1,9 cm (del propio ajuste).
- La marca de 1,80 m no aparece en la placa: salta de 1,52 a 2,00 m. El último escalón del bidón (1,80-1,90 m) es débil y puede ser 1,80 o 2,00.
- Matafuegos de 27 cm de diámetro (se tomó cm). El diámetro no se puede medir: la resolución es ~15 cm teórica (~30 cm con Hann) y el ajuste de la hipérbola no lo separa de la velocidad.
