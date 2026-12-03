"""Análisis de mi_dataset.xlsx (Estudio Cognitivo y de Videojuegos).

Uso: python analysis/mi_dataset.py
Requiere el archivo en data/mi_dataset.xlsx
"""
import pandas as pd

df_mi = pd.read_excel("data/mi_dataset.xlsx")

# Limpieza y normalización de columnas
df_mi.columns = df_mi.columns.str.strip().str.lower().str.replace(" ", "_")

print("--- Estadísticas Descriptivas: mi_dataset.xlsx ---")
print(df_mi.describe().T)

# Promedios por estatus de jugador
if "gamer_status" in df_mi.columns and "iq" in df_mi.columns:
    print("\n--- Promedio de IQ y Atención según Estatus de Jugador ---")
    cols_interes = [c for c in ["iq", "vissust", "audsust", "appscore"] if c in df_mi.columns]
    print(df_mi.groupby("gamer_status")[cols_interes].mean())

# Tabla cruzada género vs estatus de jugador
if "sex" in df_mi.columns and "gamer_status" in df_mi.columns:
    print("\n--- Tabla Cruzada: Gamer Status vs Sex ---")
    print(pd.crosstab(df_mi["gamer_status"], df_mi["sex"], margins=True))
