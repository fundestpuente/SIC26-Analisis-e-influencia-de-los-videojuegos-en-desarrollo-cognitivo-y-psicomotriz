# Carpeta de datos

Coloca aquí los datasets antes de ejecutar los scripts de `analysis/`:

| Archivo | Script que lo usa |
|---|---|
| `mi_dataset.xlsx` | `analysis/mi_dataset.py` |
| `igd_data.csv` | `analysis/igd_data.py` |
| `data3.csv` | `analysis/data3.py` |
| `Tabella dati_1.sav` | `analysis/tabella_dati.py` |

Los archivos están excluidos de Git mediante `.gitignore`. Si el equipo decide publicarlos,
elimina la regla `data/*` del `.gitignore` (verifica antes las licencias de cada dataset).
