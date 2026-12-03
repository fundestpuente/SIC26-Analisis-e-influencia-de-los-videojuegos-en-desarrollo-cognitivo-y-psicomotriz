"""Análisis y gráficas de igd_data.csv (Estudio IGD).

Uso: python analysis/igd_data.py
Requiere el archivo en data/igd_data.csv
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df_igd = pd.read_csv("data/igd_data.csv")

# Limpieza y normalización de columnas
df_igd.columns = df_igd.columns.str.strip().str.lower().str.replace(" ", "_")

print("--- Estadísticas Descriptivas: igd_data.csv ---")
print(df_igd.describe().T)

for col_frec in ["platform", "favorite_game", "gamer_status"]:
    if col_frec in df_igd.columns:
        print(f"\n--- Distribución de Frecuencias: {col_frec} ---")
        print(df_igd[col_frec].value_counts(normalize=True) * 100)

if "playing_hours" in df_igd.columns and "cgpa" in df_igd.columns:
    print("\n--- Matriz de Correlación (Horas de Juego vs CGPA) ---")
    print(df_igd[["playing_hours", "cgpa"]].corr())

# ---------------------------------------------------------------
# Gráficas
# Nota: las gráficas usan los nombres originales de la encuesta
# (ya normalizados a minúsculas con guiones bajos).
# ---------------------------------------------------------------
df_limpio = df_igd.copy()

# Años jugando = edad actual - edad de inicio (variable derivada)
col_edad = "what_is_your_age"
col_inicio = "at_what_age_you_had_started_playing_games"
if col_edad in df_limpio.columns and col_inicio in df_limpio.columns:
    df_limpio["anios_jugando"] = df_limpio[col_edad] - df_limpio[col_inicio]

sns.set_theme(style="whitegrid")

# GRÁFICO 1: Juegos más adictivos
col = "which_type_of_game_you_addict_more"
if col in df_limpio.columns:
    plt.figure(figsize=(10, 5))
    conteo = df_limpio[col].value_counts()
    sns.barplot(x=conteo.index, y=conteo.values, hue=conteo.index, palette="viridis", legend=False)
    plt.title("Distribución de videojuegos considerados más adictivos")
    plt.xlabel("Videojuego")
    plt.ylabel("Cantidad de estudiantes")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()

# GRÁFICO 2: Horas promedio de juego diario
col_horas = "the_average_time_you_spend_playing_games"
if col_horas in df_limpio.columns:
    plt.figure(figsize=(10, 5))
    sns.histplot(data=df_limpio, x=col_horas, bins=9, kde=True, color="steelblue")
    plt.title("Distribución del tiempo promedio diario dedicado a videojuegos")
    plt.xlabel("Horas promedio de juego al día")
    plt.ylabel("Frecuencia (estudiantes)")
    plt.tight_layout()
    plt.show()

# GRÁFICO 3: Horas de juego por plataforma y género
col_plat = "do_you_play_games_on_mobile_or_pc"
if {col_plat, col_horas, "gender"} <= set(df_limpio.columns):
    plt.figure(figsize=(10, 5))
    sns.boxplot(data=df_limpio, x=col_plat, y=col_horas, hue="gender")
    plt.title("Horas diarias de juego por plataforma y género")
    plt.xlabel("Plataforma de juego")
    plt.ylabel("Horas promedio de juego")
    plt.legend(title="Género")
    plt.tight_layout()
    plt.show()

# GRÁFICO 4: Matriz de correlación
cols_numericas = [
    "what_is_your_age",
    "your_current_cgpa",
    "your_higher_secondary_schoolh_sc_or_a_level_or_equivalent_result",
    "at_what_age_you_had_started_playing_games",
    "when_you_go_to_sleep",
    "the_average_time_you_spend_playing_games",
    "how_many_time_you_spend_with_family_and_friend",
    "anios_jugando",
]
cols_ok = [c for c in cols_numericas if c in df_limpio.columns]
if len(cols_ok) > 1:
    plt.figure(figsize=(10, 7))
    sns.heatmap(df_limpio[cols_ok].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Matriz de correlación de variables numéricas (IGD Data)")
    plt.tight_layout()
    plt.show()
