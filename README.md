# 📊 Hábitos, Videojuegos y Rendimiento Académico

Proyecto de análisis de datos sobre los **hábitos de estudio, horas de juego, descanso, niveles de estrés y rendimiento académico** de estudiantes, desarrollado con Python, Pandas, Matplotlib/Seaborn y SPSS. Incluye además **Proyecto Almanaque**, una aplicación de escritorio para controlar el tiempo diario de videojuegos.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-data%20analysis-150458)
![Tkinter](https://img.shields.io/badge/App-Tkinter-8B7CFF)
![License](https://img.shields.io/badge/License-MIT-green)

## 👥 Equipo

| Integrante |
|---|
| Ethan Guevara |
| Juan Córdoba |
| John Cabrera |
| José Jiménez |
| Lyon |

- **Sector / actividad:** Investigación Educativa, Salud Conductual y Comportamiento Estudiantil
- **Fecha:** 02/12/2026

## 📁 Estructura del repositorio

```
.
├── analysis/
│   ├── mi_dataset.py        # Estudio cognitivo y de videojuegos (xlsx)
│   ├── igd_data.py          # Estudio IGD: análisis + gráficas (csv)
│   ├── data3.py             # Hábitos y rendimiento: análisis + gráficas (csv)
│   └── tabella_dati.py      # Estudio experimental de rendimiento cognitivo (sav)
├── app/
│   └── Proyecto_almanaque.py  # App de control de tiempo de juego (Tkinter)
├── data/                    # Aquí van los datasets (no se suben a Git)
├── docs/
│   └── documentacion_proyecto.pdf
├── requirements.txt
├── LICENSE
└── README.md
```

## 📂 Datasets y problemáticas

### 1. `mi_dataset.xlsx` — Estudio Cognitivo y de Videojuegos
- **Registros:** 154 participantes · **Variables:** 12 (`Subj, Sex, Parent, SES, Age, Gamer_status, VG, AppScore, VisSust, AudSust, WSCT, IQ`).
- **Problemática:** relación entre el estatus de jugador, las puntuaciones cognitivas, la atención sostenida y el coeficiente intelectual (IQ).
- **Pregunta:** ¿cuál es el perfil estadístico de los participantes según sus hábitos de videojuegos y cómo se relacionan con las pruebas de atención y el IQ?

### 2. `igd_data.csv` — Estudio IGD
- **Registros:** 989 estudiantes · **Variables:** 21.
- **Problemática:** el uso intensivo de videojuegos puede asociarse con alteraciones del sueño, fatiga y cambios en el rendimiento académico (CGPA).
- **Hallazgos clave:**
  - Edad promedio: **22.99 años** (inicio promedio en videojuegos a los **19.53 años**).
  - Tiempo promedio de juego: **3.77 horas diarias**; el móvil es la plataforma principal (**49.95 %**) y PUBG encabeza los juegos más adictivos.
  - **73.10 %** experimenta malestar al no poder jugar y **52.48 %** reporta fatiga.

### 3. `data3.csv` — Hábitos y Rendimiento
- **Registros:** 8,000 estudiantes · **Variables:** 14.
- **Problemática:** distribución de horas de estudio, sueño y actividad social, y su impacto en el estrés y la adicción al juego.
- **Hallazgos clave:**
  - Edad promedio: **19.98 años**.
  - Acumulados de la muestra: 374.24 h de juego, 498.31 h de estudio y 592.64 h de sueño.
  - Nivel de estrés predominante: **Medio (53.09 %)**; los juegos tipo **FPS** son los más frecuentes (3,187 registros).

### 4. `Tabella dati_1.sav` — Estudio experimental de rendimiento cognitivo
- Datos de SPSS con módulo, sexo (`sesso`), edad (`eta`), grupo (`gruppi`: 1 = Experimental, 2 = Control) y categoría de videojugador (`videogiocatori`: 0 = Ocasional, 1 = Habitual), con 4 fases consecutivas por tarea.
- **Tareas evaluadas:**
  - Visual Search Task (`VRT_RT`) — búsqueda visual
  - Go / No-Go Task (`GONOGO_RT`) — control inhibitorio
  - Aim Trainer Research Task (`AURT_RT`) — precisión y velocidad de puntería
  - N-Back Working Memory Task (`WMTNB_RT`) — memoria de trabajo
  - Auditory Search Task (`AMTR_RT`) — búsqueda auditiva

## 🚀 Instalación y uso

```bash
# 1. Clonar el repositorio
git clone https://github.com/<usuario>/<repositorio>.git
cd <repositorio>

# 2. (Opcional) entorno virtual
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

### Ejecutar los análisis
Coloca los datasets en `data/` (ver [`data/README.md`](data/README.md)) y ejecuta **desde la raíz del repositorio**:

```bash
python analysis/mi_dataset.py
python analysis/igd_data.py
python analysis/data3.py
python analysis/tabella_dati.py
```

### Ejecutar la aplicación
```bash
python app/Proyecto_almanaque.py
```
> Tkinter viene incluido con Python en Windows y macOS. En Linux: `sudo apt install python3-tk`.

## 🎮 Proyecto Almanaque (control de tiempo de juego)

Aplicación de escritorio relacionada con la problemática de las horas de juego estudiada en los datasets.

- ⏱️ **Límite diario de 3 horas**, con barra de progreso y temporizador circular.
- 💧 **Pausa obligatoria cada hora** con aviso sonoro para hidratarse y descansar la vista.
- 🌙 **Reinicio automático** del tiempo a medianoche.
- ✅ **Lista de juegos recomendados** con casillas de "Completado".
- 💾 **Guardado persistente** en JSON: `~/.proyectoalmanaque/proyectoalmanaque_data.json`.

## 🛠 Tecnologías

Python · Pandas · NumPy · Matplotlib · Seaborn · SPSS (`pyreadstat`) · Tkinter

## 📄 Licencia

Distribuido bajo licencia MIT. Consulta [`LICENSE`](LICENSE).
