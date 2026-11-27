# Mediciones de los pasabajos de RF (FieldFox N9923A)

Todas con QuickCal de 2 puertos (`CORRECTION1 ON Q`), de 0,5 a 5 GHz, 601 puntos
(7,5 MHz de paso), exportadas como CSV desde la FieldFox. El reloj del equipo está en
2006: la fecha de los archivos no sirve. Los nombres originales eran `AutoSaveN.csv`, y
la tabla dice cuál es cuál.

S11 aparece en el CSV como "Return Loss", pero son valores en dB negativos, o sea S11.

## `1_placa_entera/`: los tres filtros en la placa sin cortar, SMA de borde

Medidos en el orden de la placa, de arriba a abajo.

| archivo | original | filtro | qué |
|---|---|---|---|
| `A_n5_S21_dB.csv` | AutoSave1 | A n=5 (J1–J2) | S21, módulo en dB |
| `A_n5_S11_dB.csv` | AutoSave2 | A n=5 | S11, módulo en dB |
| `B_n7_S21_dB.csv` | AutoSave3 | B n=7 del libro (J3–J4) | S21, módulo en dB |
| `B_n7_S11_dB.csv` | AutoSave4 | B n=7 del libro | S11, módulo en dB |
| `Brec_n7_S21_dB.csv` | AutoSave5 | B n=7 recortado ×0,935 (J5–J6) | S21, módulo en dB |
| `Brec_n7_S11_dB.csv` | AutoSave6 | B n=7 recortado ×0,935 | S11, módulo en dB |

## `2_cortado_SMA90/`: filtros separados, con SMA a 90° para la carcasa

| archivo | original | filtro | qué |
|---|---|---|---|
| `B_n7_S21_dB.csv` | AutoSave7 | B n=7 del libro | S21, módulo en dB |
| `B_n7_S11_dB.csv` | AutoSave8 | B n=7 del libro | S11, módulo en dB |
| `B_n7_S21_fase.csv` | AutoSave9 | B n=7 del libro | S21, fase en grados |
| `B_n7_S11_fase.csv` | AutoSave10 | B n=7 del libro | S11, fase en grados |
| `A_n5_S21_dB.csv` | AutoSave11 | A n=5 | S21, módulo en dB |
| `A_n5_S21_fase.csv` | AutoSave12 | A n=5 | S21, fase en grados |
| `A_n5_S11_dB.csv` | AutoSave13 | A n=5 | S11, módulo en dB |
| `A_n5_S11_fase.csv` | AutoSave14 | A n=5 | S11, fase en grados |

El B recortado ×0,935 no se midió cortado: no había más SMA a 90°, y fue el que peor
funcionó en la placa entera.
