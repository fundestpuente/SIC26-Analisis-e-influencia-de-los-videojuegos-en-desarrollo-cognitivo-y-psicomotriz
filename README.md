Proyecto de Análisis de Datos: Hábitos, Videojuegos y Rendimiento Académico

**Sub titulo**

**Curso:** Samsung Innovation Campus – Módulo de Python (Ecuador 2026)  
**Sección:** EC...


---

## 👥 Integrantes del Grupo
- Ethan Guevara
-Juan Córdoba
-John Cabrera
-José Jiménez
-Lyon

---

## 📝 Descripción del Proyecto
1. Dataset: mi_dataset.xlsx (Estudio Cognitivo y de Videojuegos)
Registros: 154 participantes | Variables: 12 columnas (Subj, Sex, Parent, SES, Age, Gamer_status, VG, AppScore, VisSust, AudSust, WSCT, IQ).
Problemática: Analizar la relación entre el estatus de jugador, las puntuaciones cognitivas, la atención sostenida y el coeficiente intelectual (IQ) en una muestra de estudiantes.
Pregunta principal: ¿Cuál es el perfil estadístico de los participantes según sus hábitos de videojuegos y cómo se relacionan con las pruebas de atención y capacidad intelectual (IQ)?
2. Dataset: igd_data.csv (Estudio IGD)
Registros: 989 estudiantes | Variables: 21 columnas
Problemática: El uso intensivo de videojuegos puede asociarse con alteraciones en los horarios de sueño, fatiga y variaciones en el rendimiento académico (CGPA).
Pregunta principal: ¿Cuál es el perfil estadístico de los estudiantes según sus hábitos de videojuegos (horas de juego, plataforma y título favorito) y su relación con el rendimiento académico y el descanso?
Hallazgos clave:
Edad promedio: 22.99 años (inicio promedio en videojuegos a los 19.53 años).
Tiempo promedio de juego: 3.77 horas diarias. El dispositivo móvil es la plataforma principal (49.95%) y PUBG encabeza los juegos más adictivos.
El 73.10% experimenta malestar al no poder jugar y el 52.48% reporta fatiga.
3. Dataset: data3.csv (Hábitos y Rendimiento)
Registros: 8,000 estudiantes | Variables: 14 columnas
Problemática: Analizar la distribución de horas de estudio, sueño, actividad social y su impacto en el estrés y la adicción al juego.
Pregunta principal: ¿Cómo se distribuyen los hábitos de los estudiantes y cuál es su relación con los niveles de estrés, tiempo de reacción y calificaciones?
Hallazgos clave:
Edad promedio: 19.98 años.
Promedios generales: 374.24 horas de juego, 498.31 horas de estudio y 592.64 horas de sueño acumuladas en la muestra.
El nivel de estrés predominante es Medio (53.09%), siendo los juegos tipo FPS los más frecuentes (3,187 registros).
4. Dataset: Tabella dati_1.sav (Estudio Experimental de Rendimiento Cognitivo)
Variables y Estructura: Contiene datos importados desde SPSS (.sav) divididos por Módulos, Sexo (sesso), Edad (eta), Grupos experimentales (gruppi: 1 = Experimental, 2 = Control) y Categoría de Videojugadores (videogiocatori: 0 = Ocasionales, 1 = Habituales), además de registros de tareas cognitivas en 4 fases consecutivas.
Problemática: Evaluar el impacto de la intervención y el perfil de juego en los tiempos de respuesta y precisión mediante múltiples tareas computarizadas.
Tareas evaluadas:
Visual Search Task (VRT_RT): Búsqueda visual.
Go / No-Go Task (GONOGO_RT): Control inhibitorio.
Aim Trainer Research Task (AURT_RT): Precisión y velocidad de puntería.
N-Back Working Memory Task (WMTNB_RT): Memoria de trabajo.
Auditory Search Task (AMTR_RT): Búsqueda auditiva.



---

## ⚙️ Instrucciones de Instalación y Ejecución

### Requisitos
- **Python 3.13+**
- **Librerías:** incluidas en `requirements.txt`
- **Jupyter Notebook** o **VS Code** con la extensión de Jupyter

---

### 🪜 Pasos de Ejecución

1. **Clonar el repositorio o ubicarte en la carpeta del proyecto:**
   ```bash
   git clone 
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
      ```

3. **Abrir el notebook principal:**
   ```bash
   jupyter notebook main.ipynb
      ```
   o directamente desde VS Code con la extensión de Jupyter.

---

## 📂 Estructura del Código (sugerida)
```
ANÁLISIS Y VISUALIZACIÓN DE LA CALIDAD DEL AIRE/
│
├── data/                       # Archivos de datos
│   └── .csv
│
├── graphs/                     # Gráficos generados automáticamente
│   ├── .png
│
├── src/                        # Código fuente de los módulos
│   ├── .py
│
├── main.ipynb                  # Notebook principal del proyecto
├── requirements.txt            # Dependencias del entorno
├── .gitignore
└── README.md

```

---

## ✅ Herramientas Implementadas
- **Lenguaje:** Python 3.13+
- **Librerías principales:** `pandas, numpy, matplotlib, seaborn`
- **Otras herramientas:** `Jupyter Notebook / VS Code, Git + GitHub`

---

## 🌱 Impacto del Proyecto




