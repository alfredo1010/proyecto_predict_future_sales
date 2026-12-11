# Predict Future Sales — Proyecto #1: EDA

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>

Análisis exploratorio de datos (EDA) del dataset **Predict Future Sales** de Kaggle: ventas diarias de una
cadena de tiendas rusas (1C Company). El objetivo final de la competencia es predecir las ventas **mensuales**
de cada par tienda-producto para noviembre de 2015; este EDA prepara el terreno para esa etapa de *forecasting*.

**Curso:** Product Development

## Integrantes

- alfredo.mux@galileo.edu
- marco.garcia@galileo.edu
- 25005795@galileo.edu

## Ramas de trabajo

Cada integrante trabaja en su propia rama y se integra a `main` vía Pull Request:

| Integrante | Rama |
|---|---|
| Alfredo | `alfredo` |
| Mario | `mario` |
| Marco | `marco` |

## División del trabajo

| Bloque | Tema | Secciones |
|---|---|---|
| 1 | Comprensión y calidad de los datos | 2, 3 y 4 |
| 2 | Estadísticas, exploración temporal y comparación de tiendas/productos | 5, 6 y 7 |
| 3 | Visualizaciones clave, ACF/PACF y conclusiones | 8, 9 y 10 |

Los bloques siguen el orden del enunciado (DEC-012). La sección 10 la redacta el responsable del bloque 3 y la
revisan los tres. Bloque 1: Alfredo · bloque 2: Marco · bloque 3: Mario. El enunciado completo está en [CLAUDE.md](CLAUDE.md).

## Estado del avance

| Secciones | Estado | Responsable |
|---|---|---|
| 1 — Estructura y repositorio | ✅ Terminado (incluye screenshots del pull) | Alfredo |
| 2, 3, 4 — Comprensión, validación, faltantes y duplicados | ✅ Terminado | Alfredo |
| 5, 6, 7 — Descriptivo, temporal y comparación | ✅ Terminado | Marco |
| 8, 9, 10 — Visualizaciones, ACF/PACF y conclusiones | ✅ Terminado | Mario (10 revisada por los tres) |

**Parte 1 (EDA) terminada e integrada a `main`.**

El detalle (funciones para cargar los datos limpios, decisiones vigentes y hallazgos pendientes para cada sección)
está en la sección **"4. Estado del avance"** de [CLAUDE.md](CLAUDE.md) y en [docs/DECISIONES.md](docs/DECISIONES.md).

### Ponerse al día con Claude Code
Después de clonar (o hacer pull), abrir el proyecto en VSCode y pedirle a Claude Code, por ejemplo:

> *"Lee CLAUDE.md y docs/DECISIONES.md y dime qué se ha hecho, qué funciones debo usar y qué me queda pendiente para las secciones X."*

Claude Code lee `CLAUDE.md` automáticamente; ahí está el enunciado completo, las reglas del equipo y el estado del avance.
Para los datos limpios usar `cargar_ventas_limpias()` de `predict_future_sales/dataset.py` (no reimplementar la limpieza).

---

## Requisitos

| Herramienta | Para qué |
|---|---|
| [Git](https://git-scm.com/) + cuenta de GitHub (con acceso al repo) | Control de versiones |
| Python **3.12** | Lenguaje del proyecto |
| Conda (Anaconda / Miniconda) **o** `venv` + `pip` | Gestor de entorno (cualquiera de los dos) |
| VSCode + extensiones **Python** y **Jupyter** | Editor y notebooks |
| Claude Code (extensión de VSCode) | Asistente de IA permitido en el proyecto |
| Cuenta gratuita de Kaggle | Descargar el dataset |

## Configuración del entorno

### 1. Clonar el repositorio

```bash
git clone https://github.com/alfredo1010/proyecto_predict_future_sales.git
cd proyecto_predict_future_sales
```

### 2. Configurar tu identidad en git (una sola vez por computadora)

Cada integrante hace sus commits con **su propio nombre y correo**; el historial es la evidencia del trabajo de cada uno.

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@galileo.edu"
```

### 3. Crear el entorno

**Opción A — Conda (recomendado):**

```bash
conda env create -f environment.yml
conda activate predict_future_sales
```

**Opción B — venv + pip** (requiere Python 3.12 instalado):

```bash
python3.12 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

Ambas opciones instalan las mismas librerías (`environment.yml` instala desde `requirements.txt`) y el
paquete del proyecto `predict_future_sales` en modo editable.

> Para agregar una librería: añadirla a `requirements.txt`, reinstalar
> (`conda env update -f environment.yml --prune` o `pip install -r requirements.txt`) y avisar al equipo.

### 4. Descargar los datos

1. Ir a <https://www.kaggle.com/competitions/competitive-data-science-predict-future-sales/data>
   (iniciar sesión y aceptar las reglas de la competencia).
2. Descargar y descomprimir los archivos en **`data/raw/`**:
   `sales_train.csv`, `items.csv`, `item_categories.csv`, `shops.csv`, `test.csv`.

Los datos **no se suben al repositorio** (están excluidos en `.gitignore`).

### 5. Verificar

En VSCode abrir `notebooks/01_exploratory_data_analysis.ipynb`, seleccionar el kernel del entorno
`predict_future_sales` (o `.venv`) y ejecutar las primeras celdas de carga de datos.

---

## Flujo de trabajo en equipo

1. Antes de empezar: `git checkout main && git pull`, luego cambiar a tu rama (`git checkout <tu-nombre>`) y traer los cambios de `main` (`git merge main`).
2. Trabajar solo en tu rama (`alfredo`, `mario` o `marco`); **nunca directamente en `main`**. Validar la rama con `git branch --show-current` antes de cada commit y push.
3. Avisar al equipo antes y después de modificar el notebook compartido.
4. Registrar cada decisión de tratamiento de datos en [docs/DECISIONES.md](docs/DECISIONES.md) (solo agregar entradas al final).
5. Hacer commit y push desde **tu propia computadora** y abrir un Pull Request hacia `main`.

## Entregables

- [x] Enlace al repositorio de GitHub con la estructura de cookiecutter.
- [x] Notebook `01_exploratory_data_analysis.ipynb` ejecutado, con gráficas e interpretaciones escritas.
- [x] Screenshots del *pull* de cada integrante del equipo.

---

## Organización del proyecto

```
├── CLAUDE.md              <- Contexto para Claude Code: enunciado completo y reglas de trabajo
├── README.md              <- Este archivo
├── Makefile               <- Comandos útiles (make requirements, make lint, make format)
├── environment.yml        <- Entorno conda (instala desde requirements.txt)
├── requirements.txt       <- Dependencias del proyecto
├── pyproject.toml         <- Metadatos del paquete predict_future_sales y configuración de ruff
├── data
│   ├── external           <- Datos de fuentes externas
│   ├── interim            <- Datos intermedios transformados
│   ├── processed          <- Datos finales para modelado
│   └── raw                <- Datos originales de Kaggle (inmutables, no versionados)
├── docs
│   └── DECISIONES.md      <- Bitácora de decisiones del equipo
├── models                 <- Modelos entrenados (etapas futuras)
├── notebooks
│   └── 01_exploratory_data_analysis.ipynb  <- Notebook entregable del EDA
├── references             <- Diccionarios de datos y material de apoyo
├── reports
│   └── figures            <- Gráficas exportadas
└── predict_future_sales   <- Código fuente reutilizable
    ├── __init__.py
    ├── config.py          <- Rutas y configuración
    ├── dataset.py         <- Carga y preparación de datos
    ├── features.py        <- Construcción de variables
    ├── modeling           <- Entrenamiento y predicción (etapas futuras)
    └── plots.py           <- Funciones de visualización
```

## Proyecto 2 — Pipeline Predict Future Sales

Los notebooks 02–05 cubren exploración de características, preprocesamiento, entrenamiento e inferencia. La ejecución conservada comparó 15 configuraciones en meses 0–26 / 27–33. LightGBM configuración 2 obtuvo RMSE 0.824990 y fue reajustado con meses 0–33. El notebook 05 generó 214,200 predicciones para el mes 34.

Entregables: `models/pipeline_preprocesamiento.pkl`, `models/pipeline_preprocesamiento_final.pkl`, `models/pipeline_completo.pkl`, `reports/comparacion_modelos.csv` y `reports/submission.csv`. La preparación histórica se realiza en `construir_tabla_modelo()` antes del pipeline serializado. Véanse las limitaciones de validación en el notebook 04. No se dispone de puntuación oficial de Kaggle.

Para reproducir, consultar `LEEME_EJECUCION.md`. No es necesario reentrenar para consultar los resultados guardados. No versionar `.venv` ni los datos crudos; los dos CSV de resultados sí se incluyen en la entrega.

## Proyecto 3 — API de predicción y web app

El modelo del proyecto 2 se pone a disposición del equipo de negocio con dos repositorios independientes:

| Pieza | Repositorio | Cómo se levanta |
|---|---|---|
| API de predicción (FastAPI) | [predict_future_sales_api](https://github.com/alfredo1010/predict_future_sales_api) | `uvicorn app.main:app --reload` → http://127.0.0.1:8000/docs |
| Web app (Streamlit: Dashboard + Predicción) | [predict_future_sales_webapp](https://github.com/alfredo1010/predict_future_sales_webapp) | `streamlit run app.py` → http://localhost:8501 |

Este repositorio aporta el modelo (`models/pipeline_completo.pkl`) y los datos ligeros que usa la web app, generados con
`python -m predict_future_sales.exportar_proyecto3` (ver DEC-020). Cada repositorio tiene su README con la instalación.

