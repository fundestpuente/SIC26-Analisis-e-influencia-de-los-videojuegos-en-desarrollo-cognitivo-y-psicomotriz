"""Análisis experimental de Tabella dati_1.sav (rendimiento cognitivo).

Uso: python analysis/tabella_dati.py
Requiere el archivo en data/Tabella dati_1.sav
(pandas.read_spss necesita el paquete pyreadstat).
"""
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_spss("data/Tabella dati_1.sav", convert_categoricals=False)

# Colores por grupo experimental / control
EXPERIMENTAL_HABITUALES_COLOR = "#3498DB"
EXPERIMENTAL_OCASIONALES_COLOR = "#85C1E9"
CONTROL_HABITUALES_COLOR = "#E67E22"
CONTROL_OCASIONALES_COLOR = "#F5B041"

GRUPO_EXPERIMENTAL = 1
GRUPO_CONTROL = 2
OCASIONALES = 0
HABITUALES = 1

modulo = df.columns[0]
sexo = df.columns[1]
eta = df.columns[2]
grupo = df.columns[3]
categoria = df.columns[4]
columnas_analisis = df.columns[5:]

for col in columnas_analisis:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df[grupo] = pd.to_numeric(df[grupo], errors="coerce")
df[categoria] = pd.to_numeric(df[categoria], errors="coerce")

tareas = {
    "VISUAL SEARCH TASK": "VRT_RT",
    "GO / NO-GO TASK": "GONOGO_RT",
    "AIM TRAINER RESEARCH TASK": "AURT_RT",
    "N-BACK WORKING MEMORY TASK": "WMTNB_RT",
    "AUDITORY SEARCH TASK": "AMTR_RT",
}

columnas_disponibles = {str(col).strip().upper(): col for col in df.columns}


def calcular_resultado(datos, columna):
    valores = datos[columna].dropna()
    if len(valores) == 0:
        return "—"
    media = valores.mean()
    desviacion = valores.std()
    if pd.isna(desviacion):
        return f"{media:.2f} (N/A)"
    return f"{media:.2f} ({desviacion:.2f})"


# Tablas de resultados por tarea y fase (1 a 4)
for nombre_tarea, prefijo in tareas.items():
    print("\n" + "=" * 90)
    print(nombre_tarea)
    print("=" * 90)

    fases = {n: columnas_disponibles.get(f"{prefijo}_{n}".upper()) for n in range(1, 5)}

    resultados = []
    grupos = [("Experimental Group", GRUPO_EXPERIMENTAL), ("Control Group", GRUPO_CONTROL)]
    categorias = [("Habitual Video-gamers", HABITUALES), ("Occasional Video-gamers", OCASIONALES)]

    for nombre_grupo, codigo_grupo in grupos:
        for nombre_categoria, codigo_categoria in categorias:
            datos = df[(df[grupo] == codigo_grupo) & (df[categoria] == codigo_categoria)]
            fila = {"Groups": f"{nombre_grupo} - {nombre_categoria}"}
            for numero in range(1, 5):
                columna = fases[numero]
                fila[f"Phase {numero}"] = calcular_resultado(datos, columna) if columna else "—"
            resultados.append(fila)

    print(pd.DataFrame(resultados).to_string(index=False))
    print("\n")

# Gráficos comparativos (barras en las 2 primeras tareas, líneas en el resto)
grupos_grafico = [
    {"nombre": "Experimental - Habitual", "grupo": GRUPO_EXPERIMENTAL, "categoria": HABITUALES, "color": EXPERIMENTAL_HABITUALES_COLOR},
    {"nombre": "Experimental - Occasional", "grupo": GRUPO_EXPERIMENTAL, "categoria": OCASIONALES, "color": EXPERIMENTAL_OCASIONALES_COLOR},
    {"nombre": "Control - Habitual", "grupo": GRUPO_CONTROL, "categoria": HABITUALES, "color": CONTROL_HABITUALES_COLOR},
    {"nombre": "Control - Occasional", "grupo": GRUPO_CONTROL, "categoria": OCASIONALES, "color": CONTROL_OCASIONALES_COLOR},
]

fases_nombre = ["Phase 1", "Phase 2", "Phase 3", "Phase 4"]
posiciones = np.arange(4)

for indice, (nombre_tarea, prefijo) in enumerate(tareas.items()):
    medias = {}
    for item in grupos_grafico:
        valores_fases = []
        for fase in range(1, 5):
            nombre_columna = f"{prefijo}_{fase}".upper()
            if nombre_columna not in columnas_disponibles:
                valores_fases.append(np.nan)
                continue
            columna_real = columnas_disponibles[nombre_columna]
            datos = df[(df[grupo] == item["grupo"]) & (df[categoria] == item["categoria"])]
            valores_fases.append(datos[columna_real].mean())
        medias[item["nombre"]] = valores_fases

    fig, ax = plt.subplots(figsize=(11, 6))
    if indice < 2:
        ancho = 0.19
        for i, item in enumerate(grupos_grafico):
            ax.bar(posiciones + (i - 1.5) * ancho, medias[item["nombre"]],
                   width=ancho, label=item["nombre"], color=item["color"])
    else:
        for item in grupos_grafico:
            ax.plot(posiciones, medias[item["nombre"]], marker="o", markersize=7,
                    linewidth=2.5, label=item["nombre"], color=item["color"])
    ax.set_xticks(posiciones)
    ax.set_xticklabels(fases_nombre)
    ax.set_title(nombre_tarea, fontsize=15, fontweight="bold")
    ax.set_xlabel("Phases", fontsize=12)
    ax.set_ylabel("Mean Response Time (ms)", fontsize=12)
    ax.legend(title="Groups", loc="best", fontsize=9)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.show()
