"""Análisis y gráficas de data3.csv (Hábitos y Rendimiento).

Uso: python analysis/data3.py
Requiere el archivo en data/data3.csv
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df_data3 = pd.read_csv("data/data3.csv")

# Limpieza y normalización de columnas
df_data3.columns = df_data3.columns.str.strip().str.lower().str.replace(" ", "_")

print("--- Estadísticas Descriptivas: data3.csv ---")
print(df_data3.describe().T)

if "stress_level" in df_data3.columns:
    print("\n--- Distribución Porcentual de Niveles de Estrés ---")
    print(df_data3["stress_level"].value_counts(normalize=True) * 100)

cols_habitos = [c for c in ["gaming_hours", "study_hours", "sleep_hours"] if c in df_data3.columns]
if "stress_level" in df_data3.columns and cols_habitos:
    print("\n--- Promedios de Hábitos según Nivel de Estrés ---")
    print(df_data3.groupby("stress_level")[cols_habitos].mean())

# ---------------------------------------------------------------
# Gráficas
# Nota: "grades_clean" es la columna de calificaciones ya limpia
# (numérica). Si tu CSV trae "grades" como texto, conviértela antes.
# ---------------------------------------------------------------
df_limpio = df_data3.copy()
sns.set_theme(style="whitegrid")

if "gaming_hours" in df_limpio.columns:
    plt.figure(figsize=(10, 5))
    sns.histplot(data=df_limpio, x="gaming_hours", bins=25, kde=True, color="purple")
    plt.title("Distribución de Horas de Videojuegos (Data 3)")
    plt.xlabel("Horas de Juego")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.show()

cols_num = [
    "age", "gaming_hours", "study_hours", "sleep_hours",
    "attendance", "social_activity", "device_usage",
    "reaction_time_ms", "addiction_score", "grades_clean",
]
cols_ok = [c for c in cols_num if c in df_limpio.columns]
if len(cols_ok) > 1:
    plt.figure(figsize=(10, 7))
    sns.heatmap(df_limpio[cols_ok].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Matriz de Correlación - Variables Numéricas (Data 3)")
    plt.tight_layout()
    plt.show()
