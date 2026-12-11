# CLAUDE.md — Contexto del proyecto para Claude Code

Este archivo lo lee Claude Code automáticamente al abrir el proyecto. Contiene el **enunciado completo**
de las dos fases del proyecto (fuente oficial, transcrita de los PDF del curso) y las **reglas de trabajo del equipo**:
- **Proyecto #1 — EDA:** secciones 2 a 4 de este archivo (terminado).
- **Proyecto #2 — Pipeline de ML:** secciones 5 y 6 de este archivo (terminado).
- **Proyecto #3 — API y web app:** secciones 7 y 8 de este archivo (en curso; lo realiza Alfredo).
Todo el equipo trabaja con Claude Code dentro de VSCode, cada integrante en su propia rama.

Archivos de contexto del proyecto:

| Archivo | Para quién | Contenido |
|---|---|---|
| `CLAUDE.md` | La IA (y el equipo) | Enunciado completo + reglas de trabajo |
| `README.md` | Personas | Descripción, integrantes, instalación del entorno, datos, entregables |
| `docs/DECISIONES.md` | Ambos | Bitácora de decisiones (qué se decidió, quién, por qué) |

**Antes de proponer un tratamiento de datos o un cambio de enfoque, revisa `docs/DECISIONES.md`**
y no contradigas una decisión registrada sin señalarlo explícitamente.

---

## 1. Reglas de trabajo del equipo

### Idioma
- Todo el contenido (markdown del notebook, interpretaciones, comentarios, commits, documentación) en **español**.
- Nombres de variables y funciones en código pueden ir en inglés o español, pero de forma consistente.

### Git y ramas
- **Nunca trabajar directamente en `main`.** `main` solo recibe cambios vía Pull Request.
- Ramas de trabajo (una por integrante; ver DEC-005):
  - `alfredo` → Alfredo
  - `mario` → Mario
  - `marco` → Marco
- Cada integrante trabaja **solo en su rama** el bloque que se le asigne (ver sección 3).
  La sección 10 (conclusiones) la redacta el responsable del bloque 3, y los otros dos la revisan y aportan antes de integrarla (DEC-012).
- **Antes de cada commit y push, validar la rama actual** (`git branch --show-current`).
- **Cada integrante hace sus propios commits desde su propia computadora**, con su nombre y correo
  configurados en git (`git config --global user.name` / `user.email`). El historial de commits
  es la **evidencia de que los tres trabajaron**; no hacer commits en nombre de otro integrante.
- Hacer `git pull` de `main` (y merge a la rama propia) antes de empezar a trabajar cada día.
- Commits pequeños y descriptivos en español, p. ej. `Sección 4: análisis de duplicados en sales_train`.

### Notebook compartido
- Proyecto #1: el entregable es **un solo notebook**: `notebooks/01_exploratory_data_analysis.ipynb`, con secciones
  ya creadas para los 10 puntos del enunciado.
- Proyecto #2: un notebook por punto (`02_feature_exploration`, `03_feature_creation`, `04_model_training_n_tunning`,
  `05_inference_calculation`); ver sección 5.
- Los `.ipynb` generan conflictos de merge difíciles. Regla del equipo: **avisar al grupo antes y después
  de modificar el notebook**, editar solo las celdas de la sección propia y no reordenar/borrar celdas ajenas.
- Funciones reutilizables (carga de datos, limpieza, gráficas comunes) van al paquete `predict_future_sales/`
  (`dataset.py`, `features.py`, `plots.py`) y se importan desde el notebook, para reducir conflictos.

### Archivos de contexto (CLAUDE.md, README.md, docs/DECISIONES.md)
- `docs/DECISIONES.md` es **solo-agregar (append-only)**: cada decisión es una entrada nueva al final.
  No se editan ni borran entradas anteriores; si una decisión cambia, se agrega una entrada nueva que la reemplaza
  y se referencia la anterior. Así casi nunca habrá conflictos de merge.
- Los cambios a `CLAUDE.md` se hacen en **PRs pequeños y separados**, y se avisa al equipo.
- Cuando se tome una decisión de tratamiento de datos (nulos, duplicados, outliers, agregación, selección de series, etc.),
  **registrarla en `docs/DECISIONES.md`** en el mismo commit en que se implementa.

### Entorno y dependencias
- Python **3.12**. Entorno conda llamado `predict_future_sales` (también se soporta `venv` + `pip`; ver README).
- `requirements.txt` es la **fuente única de dependencias**. `environment.yml` instala desde él.
  Para agregar una librería: añadirla a `requirements.txt`, reinstalar, y avisar al equipo. No instalar
  paquetes "por fuera" que el notebook necesite sin registrarlos.
- La versión instalada de pandas es 3.x (copy-on-write activo y dtype `str` por defecto para texto):
  no depender de comportamientos de pandas 1.x/2.x como modificar un DataFrame vía encadenamiento.

### Datos
- Los CSV de Kaggle van en `data/raw/` y **nunca se suben al repositorio** (~100 MB; ya excluidos en `.gitignore`).
- `data/raw/` es inmutable: no modificar los archivos originales. Datos transformados → `data/interim/` o `data/processed/`.
- Rutas: usar las constantes de `predict_future_sales/config.py` (`RAW_DATA_DIR`, `PROCESSED_DATA_DIR`, `FIGURES_DIR`, …),
  no rutas absolutas.
- Gráficas que se quieran conservar fuera del notebook → `reports/figures/`.

### Estructura del proyecto (cookiecutter-data-science v2)
```
├── CLAUDE.md                <- Este archivo
├── README.md                <- Documentación para personas
├── docs/DECISIONES.md       <- Bitácora de decisiones
├── environment.yml          <- Entorno conda (instala desde requirements.txt)
├── requirements.txt         <- Dependencias (fuente única)
├── pyproject.toml           <- Metadatos del paquete y config de ruff
├── Makefile                 <- Comandos útiles (make requirements, make lint, make format)
├── data/
│   ├── raw/                 <- CSV originales de Kaggle (no versionados)
│   ├── interim/             <- Datos intermedios
│   ├── processed/           <- Datos finales para modelado
│   └── external/            <- Datos de terceros
├── notebooks/
│   ├── 01_exploratory_data_analysis.ipynb   <- Notebook entregable del EDA (Proyecto #1)
│   ├── 02_feature_exploration.ipynb         <- Proyecto #2, punto 1: selección de lags y transformaciones
│   ├── 03_feature_creation.ipynb            <- Proyecto #2, punto 2: pipeline de preprocesamiento (.pkl)
│   ├── 04_model_training_n_tunning.ipynb    <- Proyecto #2, punto 3: 15 modelos, gana LightGBM (.pkl completo)
│   └── 05_inference_calculation.ipynb       <- Proyecto #2, punto 4: predicciones (reports/submission.csv)
├── reports/figures/         <- Figuras exportadas
├── references/              <- Diccionarios de datos, material de apoyo
├── models/                  <- Proyecto #2: archivos .pkl de los pipelines
└── predict_future_sales/    <- Paquete Python con código reutilizable
    ├── config.py            <- Rutas del proyecto
    ├── dataset.py           <- Carga / preparación de datos
    ├── features.py          <- Construcción de variables
    ├── plots.py             <- Funciones de visualización
    ├── transformers.py      <- Proyecto #2: transformadores propios del pipeline (Mapper, etc.)
    ├── exportar_proyecto3.py <- Proyecto #3: datos ligeros y contrato de entrada para el API y la web app
    └── modeling/            <- (etapas futuras) entrenamiento y predicción
```

---

## 2. Enunciado del Proyecto #1 — EDA (transcripción completa del PDF)

### PROYECTO #1 — Exploratory Data Analysis (EDA)
**Dataset:** Predict Future Sales (Kaggle)

Para completar el EDA el grupo deberá desarrollar los siguientes pasos, trabajando sobre el dataset
**Predict Future Sales** de Kaggle. El dataset contiene las ventas diarias de una cadena de tiendas rusas
(1C Company) y el objetivo final de la competencia es predecir las ventas **mensuales** de cada par
tienda-producto para noviembre de 2015. Este EDA prepara el terreno para esa etapa de *forecasting*.

> **Uso de IA:** se permite utilizar herramientas de inteligencia artificial para desarrollar este proyecto,
> específicamente **Claude Code dentro de VSCode**.

> **Descarga del dataset:** kaggle.com/competitions/competitive-data-science-predict-future-sales/data
> (requiere cuenta gratuita de Kaggle). Los archivos se colocan en `data/raw/` y **no se suben al repositorio**.

#### Archivos del dataset

| Archivo | Contenido | Columnas |
|---|---|---|
| `sales_train.csv` | Ventas diarias históricas (train): una fila por producto vendido en una tienda un día | `date`, `date_block_num`, `shop_id`, `item_id`, `item_price`, `item_cnt_day` |
| `items.csv` | Catálogo de productos | `item_name`, `item_id`, `item_category_id` |
| `item_categories.csv` | Catálogo de categorías | `item_category_name`, `item_category_id` |
| `shops.csv` | Catálogo de tiendas (sucursales) | `shop_name`, `shop_id` |
| `test.csv` | Pares tienda-producto a predecir (nov 2015) | `ID`, `shop_id`, `item_id` |

**Nota:** `date_block_num` es el número de mes consecutivo (0 = enero 2013, 33 = octubre 2015) e
`item_cnt_day` es la cantidad vendida en el día (los valores negativos representan devoluciones).
El dataset no trae una columna de ventas en dinero: el grupo deberá construirla como
`item_price x item_cnt_day`.

#### 1. Estructura del proyecto y repositorio
- a. Descargar la plantilla de **cookiecutter** (Data Science) para definir la estructura del proyecto.
- b. Crear el notebook `01_exploratory_data_analysis.ipynb`.
- c. Crear un repositorio local con **git**.
- d. Agregar la configuración necesaria en el archivo `.gitignore` (los datos de Kaggle pesan ~100 MB y no deben versionarse).
- e. Publicar el repositorio en **GitHub**.
- f. Cada miembro del equipo deberá mostrar un *screenshot* donde hace un *pull* del repositorio para trabajar de forma local en su computadora.

#### 2. Comprensión inicial del dataset
- a. Cargar los archivos del dataset y visualizar las primeras filas de cada uno.
- b. Mostrar el tamaño de cada tabla (número de filas y columnas).
- c. Describir brevemente qué representa cada columna (`date`, `date_block_num`, `shop_id`, `item_id`,
  `item_price`, `item_cnt_day`, `item_name`, `item_category_id`, `item_category_name`, `shop_name`)
  y cuál es la variable objetivo.
- d. Identificar el rango temporal de los datos (fecha mínima y máxima) y el número de meses cubiertos.

#### 3. Validación de la estructura de los datos
- a. Verificar los tipos de datos de cada variable (fecha, numérica, categórica).
- b. Confirmar que la columna `date` esté correctamente formateada como tipo *datetime* (en el archivo original
  viene como texto con formato `dd.mm.aaaa`).
- c. Validar la frecuencia temporal: los datos son transacciones diarias, por lo que se debe revisar si existen
  días sin ventas y si `date_block_num` es consistente con la fecha. Concluir a qué frecuencia conviene agregar
  (diaria, semanal o mensual).

#### 4. Análisis de valores faltantes y duplicados
- a. Identificar columnas con valores nulos y el porcentaje de datos faltantes.
- b. Definir la estrategia para tratarlos (eliminación, imputación, etc.). Revisar además valores inválidos que no
  son nulos, como **precios menores o iguales a cero** y **cantidades negativas** (devoluciones).
- c. Verificar y justificar cómo se manejarán los registros duplicados. Revisar también si existen
  **tiendas repetidas** en `shops.csv` (mismo nombre con distinto ID).

#### 5. Análisis descriptivo general
- a. Calcular métricas estadísticas básicas: media, mediana, mínimo, máximo y desviación estándar de
  `item_price`, `item_cnt_day` y de los ingresos.
- b. Analizar la distribución de ventas por:
  - i. Producto (y categoría de producto)
  - ii. Sucursal (tienda)
  - iii. Periodo de tiempo (día, semana, mes, año)

#### 6. Exploración temporal
- a. Graficar la evolución de las ventas a lo largo del tiempo.
- b. Identificar patrones de:
  - i. Tendencia
  - ii. Estacionalidad
  - iii. Picos o caídas abruptas
  - iv. Analizar si hay ciclos por días de la semana o meses del año.

#### 7. Análisis comparativo entre sucursales y productos
- a. Identificar los productos (y categorías) más vendidos y menos vendidos.
- b. Comparar el desempeño entre sucursales.
- c. Detectar *outliers* o comportamientos anómalos por sucursal o producto (por ejemplo, transacciones con
  cantidades o precios extremadamente altos).

#### 8. Visualizaciones clave (obligatorias)
- a. Serie de tiempo de ventas totales.
- b. Gráfico de barras comparando ventas por sucursal.
- c. Gráfico de barras comparando ventas por producto (top N) y por categoría.
- d. *Heatmap* o matriz para visualizar el comportamiento de las ventas en el tiempo y por sucursal/categoría.

#### 9. Autocorrelación (ACF) y autocorrelación parcial (PACF)
Para cada serie temporal específica: **ventas totales**, **ventas por sucursal**, **ventas por producto** y
**ventas por sucursal-producto**. Dado que el dataset tiene 60 tiendas y más de 21,000 productos, se trabajará
con una selección representativa (por ejemplo, las series con más ventas). Se recomienda agregar a nivel mensual
(34 observaciones) y, para la serie total, también a nivel diario.
- a. Aplicar:
  - i. Gráfico de Autocorrelación (ACF): muestra la dependencia entre la serie y sus rezagos.
  - ii. Gráfico de Autocorrelación Parcial (PACF): ayuda a identificar la cantidad de términos AR (autorregresivos)
    que deben incluirse.
- b. Interpretar:
  - i. ¿Existen correlaciones significativas a diferentes rezagos?
  - ii. ¿Se observa estacionalidad reflejada en patrones repetitivos?

#### 10. Insights y conclusiones del EDA
- a. Identificar variables que afectan directamente las ventas.
- b. Detectar patrones útiles para el modelo de *forecasting* (incluyendo qué porcentaje de los pares
  tienda-producto de `test.csv` tiene historial en el train).
- c. Concluir sobre la calidad y preparación del dataset para las etapas siguientes del proyecto.

#### Entregables
1. Enlace al repositorio de GitHub con la estructura de cookiecutter.
2. Notebook `01_exploratory_data_analysis.ipynb` ejecutado, con gráficas e interpretaciones escritas.
3. Screenshots del *pull* de cada integrante del equipo.

---

## 3. División del trabajo (en orden de secciones; DEC-012)

| Bloque | Tema | Secciones del enunciado |
|---|---|---|
| 1 | Comprensión y calidad de los datos | 2, 3 y 4 |
| 2 | Estadísticas, exploración temporal y comparación de tiendas/productos (Marco) | 5, 6 y 7 |
| 3 | Visualizaciones clave, ACF/PACF y conclusiones (Mario) | 8, 9 y 10 |

La sección 10 la redacta el responsable del bloque 3; los otros dos integrantes la revisan y aportan antes de
integrarla a `main`.

Ramas por integrante: `alfredo`, `mario`, `marco`. Cada uno desarrolla en su rama el bloque que le toque
e integra a `main` vía Pull Request.

Dependencias entre bloques: los bloques 2 y 3 dependen de las decisiones de limpieza del bloque 1
(precios ≤ 0, devoluciones, duplicados, tiendas repetidas), ya registradas en `docs/DECISIONES.md` (DEC-006 a DEC-011).
El bloque 3 depende además del bloque 2: las agregaciones que se construyan en las secciones 5-7 (ventas mensuales,
ingreso, ventas por tienda/categoría) deben quedar como funciones en `predict_future_sales/features.py` para que
las secciones 8 y 9 las reutilicen sin reimplementarlas.

---

## 4. Estado del avance (actualizar al terminar cada bloque)

**Parte 1 (EDA) terminada e integrada a `main`** (PR #2, #3 y #4; commit `aa152a4`). El notebook se ejecuta completo sin errores.

> Si un integrante le pide a Claude "ponte al día" o "qué se ha hecho", Claude debe leer esta sección,
> `docs/DECISIONES.md` y el notebook, y resumir: qué está terminado, qué funciones usar y qué queda pendiente.

| Secciones | Estado | Responsable | Rama |
|---|---|---|---|
| 1 — Estructura y repositorio | ✅ Terminado (incluye 1.f: screenshots del pull de cada integrante) | Alfredo | `main` |
| 2, 3, 4 — Bloque 1 (comprensión, validación, faltantes/duplicados) | ✅ Terminado (PR #2) | Alfredo | `alfredo` |
| 5, 6, 7 — Bloque 2 (descriptivo, temporal, comparación) | ✅ Terminado (PR #3, DEC-013) | Marco | `marco` |
| 8, 9, 10 — Bloque 3 (visualizaciones, ACF/PACF, conclusiones) | ✅ Terminado (PR #4, DEC-014) | Mario | `mario` |

### Cómo trabajar sobre los datos limpios

El notebook ya deja la variable `sales_train` **limpia** al final de la sección 4. Para trabajar fuera del notebook
o reconstruirla desde cero, usar las funciones de `predict_future_sales/dataset.py` (no reimplementar la limpieza):

| Función / constante | Qué hace | Decisión |
|---|---|---|
| `cargar_datos()` | Lee los 5 CSV crudos de `data/raw/` en un dict (`sales_train`, `items`, `item_categories`, `shops`, `test`) | — |
| `convertir_cantidad_entera(df)` | `item_cnt_day` → `int64` | DEC-006 |
| `convertir_fecha(df)` | `date` (texto `dd.mm.aaaa`) → `datetime64` | DEC-006 |
| `limpiar_sales_train(df)` | Elimina 6 duplicados exactos, corrige el precio -1, unifica tiendas 0→57, 1→58, 11→10 | DEC-009, 010, 011 |
| `cargar_ventas_limpias()` | Atajo: todo lo anterior en un paso → `sales_train` limpio (2,935,843 filas, 57 tiendas) | — |
| `MAPEO_TIENDAS_DUPLICADAS` | `{0: 57, 1: 58, 11: 10}` | DEC-011 |

Agregaciones y utilidades de los bloques 2 y 3 (`predict_future_sales/features.py` y `plots.py`):

| Función | Qué hace | Decisión |
|---|---|---|
| `preparar_ventas(df)` | Agrega `ingresos = item_price × item_cnt_day` (netos, con devoluciones) | DEC-013 |
| `resumen_ventas(df, dims)` | Unidades netas, ingresos netos y registros por las dimensiones indicadas | DEC-013 |
| `ventas_por_periodo(df, frecuencia)` | Totales de la cadena por día (`D`), semana (`W-SUN`), mes (`MS`) o año (`YS`) | DEC-013 |
| `ventas_mensuales_por(df, dims)` | Ventas por `date_block_num` y dimensiones (representación dispersa, sin ceros) | DEC-007 |
| `serie_mensual(df, shop_id=, item_id=)` | Serie de 34 meses con ceros para una tienda, producto o par | DEC-008 |
| `agregar_grupo_categoria(item_categories)` | Agrega `grupo_categoria` (14 grupos en español, `GRUPOS_CATEGORIA_ES`) | DEC-014 |
| `matriz_mensual(df, dimension)` | Matriz dimensión × mes (0-33) para heatmaps | DEC-008 |
| `cobertura_test(test, df)` | Clasifica los pares de `test` por historial en train | — |
| `resumen_autocorrelacion(serie, nlags)` | Rezagos significativos de ACF/PACF y p-valor ADF | DEC-014 |
| `plots.py` | Colores, `barras_horizontales`, `graficar_acf_pacf`, `guardar_figura` (escribe en `reports/figures/`) | — |

**Reglas que ya están decididas (no cambiarlas sin una nueva entrada en DECISIONES.md):**
- Frecuencia de análisis **mensual** con `date_block_num`; diaria solo para la serie total (sección 9) y día de la semana (sección 6) — DEC-007.
- Las **devoluciones se conservan** (restan de las ventas netas) — DEC-009.
- Meses sin registros = **ventas 0**, no nulos — DEC-008.
- `ingresos = item_price × item_cnt_day`, netos (con devoluciones); se crea con `preparar_ventas()` — DEC-013.
- No se recortan extremos durante el EDA; recortar (p. ej. a [0, 20]) se decide en modelado — DEC-009, DEC-013.
- `shops.csv` sigue teniendo 60 filas: al cruzar con nombres de tienda, las tiendas 0, 1 y 11 ya no aparecen en `sales_train`.

### Datos clave del dataset (resultados del bloque 1)
- `sales_train`: 2,935,849 filas crudas → 2,935,843 limpias; 01-01-2013 a 31-10-2015 (1,034 días, 34 meses, `date_block_num` 0-33, 100 % consistente con la fecha).
- Catálogos: 22,170 productos, 84 categorías, 60 tiendas (57 tras unificar). `test`: 214,200 pares.
- Sin nulos. 7,356 devoluciones (0.25 %). Dispersión tienda-producto: 0.67 % diaria, 3.69 % semanal, 11.16 % mensual.
- Solo 32 de 60 tiendas venden en los 34 meses; 15 abrieron después de ene-2013 y 16 dejaron de vender antes de oct-2015.

### Hallazgos pendientes para otras secciones
- **5 / 7 / 8 (nombres en ruso, bloques 2 y 3):** está acordado (aún no hecho) traducir **solo** categorías (84) y tiendas (60) en
  `references/traduccion_categorias.csv` y `references/traduccion_tiendas.csv` (con `grupo`/`subgrupo` y `ciudad`),
  revisadas por el equipo; los productos (22,170) no se traducen salvo el top N de las gráficas. Requiere agregar
  `!references/*.csv` al `.gitignore` y registrar la decisión (será DEC-013). Los originales en ruso nunca se modifican.
- ✅ **7.c (outliers):** resuelto en 7.c y 8.b (p99.9 de cantidad = 22, máximo 2,169; tiendas de evento 9 y 20, en línea 12, nueva 36).
- ✅ **6 (temporal):** resuelto en 6 y 8.a (picos de diciembre, ciclo semanal).
- ✅ **10.b:** resuelto: 52.04 % de los pares de `test` tiene historial, 40.84 % producto conocido en par nuevo, 7.12 % producto nuevo.
- **Memoria:** `sales_train` ocupa ~290 MB; si un equipo tiene poca RAM, considerar tipos más livianos (registrar decisión).
- **Notebook:** con las gráficas crecerá de tamaño; acordar que una sola persona re-ejecute el notebook completo antes de cada integración a `main`.

---

## 5. Enunciado del Proyecto #2 — Pipeline de Machine Learning (transcripción completa del PDF)

### PROYECTO #2 — Pipeline de Machine Learning
**Ingeniería de características, entrenamiento e inferencia** · Dataset: Predict Future Sales (Kaggle)

Esta fase continúa el proyecto anterior (EDA). El grupo deberá utilizar toda la información que recabó y desarrolló
en la fase previa para construir el **pipeline completo de preprocesamiento, entrenamiento e inferencia** sobre el
dataset **Predict Future Sales** de Kaggle. Antes de iniciar, se recomienda fuertemente investigar cómo funcionan
los modelos de *forecasting* que utilizan variables externas o de segregación, de modo que los valores de **tienda y
producto** se manejen como **variables exógenas** y parte de la estructura del modelo.

> **Uso de IA:** se permite utilizar herramientas de inteligencia artificial para desarrollar este proyecto,
> específicamente **Claude Code dentro de VSCode**.

> **Variable objetivo:** `item_cnt_month`, es decir, las unidades vendidas por mes para cada par tienda-producto (se
> obtiene agregando `item_cnt_day` por `date_block_num`). El archivo `test.csv` contiene los pares tienda-producto de
> **noviembre de 2015** (`date_block_num = 34`), un mes que el modelo no ha visto. La métrica de la competencia es el **RMSE**.

#### Resumen de la fase

| Notebook | Contenido | Salida |
|---|---|---|
| `02_feature_exploration.ipynb` | Análisis y selección de las operaciones de ingeniería de características y de los *lags* | Lista escrita de variables y transformaciones |
| `03_feature_creation.ipynb` | Pipeline de sklearn con los pasos de ingeniería de características | Archivo `.pkl` del pipeline de preprocesamiento |
| `04_model_training_n_tunning.ipynb` | Entrenamiento, ajuste y selección de modelos (RMSE) | Archivo `.pkl` del pipeline completo (preprocesamiento + modelo ganador) |
| `05_inference_calculation.ipynb` | Inferencia sobre `test.csv` | Archivo `.csv` con las predicciones |

#### 1. Notebook `02_feature_exploration.ipynb`
Cree el notebook para el análisis y la selección del proceso de ingeniería de características y realice los siguientes pasos:
- a. Cargar el dataset definido en los notebooks anteriores y, utilizando la investigación desarrollada sobre las
  relaciones entre las ventas y las demás variables, determinar qué **lags** son los más adecuados para desarrollar
  modelos de *forecasting*. Se recomienda trabajar a nivel mensual por par tienda-producto, rellenando con cero
  los meses sin ventas.
- b. Aplicar **al menos una operación** de cada uno de los procesos de ingeniería de características, indicando el
  **criterio de selección** de la operación. Si el dataset está completo o no es necesario aplicar alguno de estos
  procesos, se deberá **forzar** que sea posible aplicarlos (por ejemplo, eliminando algunos datos de forma
  aleatoria). Lo importante es aplicar al menos una transformación de cada proceso. No es necesario crear
  ningún operador, ya que se definirá en la siguiente fase. Los procesos son:
  - i. Imputación de variables numéricas.
  - ii. Imputación de variables categóricas.
  - iii. Codificación de variables categóricas (por ejemplo, tienda, categoría de producto o ciudad extraída del nombre de la tienda).
  - iv. Tratamiento de *outliers* (por ejemplo, cantidades o precios extremos detectados en el EDA).
  - v. Transformación de variables numéricas.
  - vi. Escalado de características.
- c. Al finalizar, listar con palabras el proceso: definir la **lista de variables** a las que se aplicará cada
  transformación, así como los **mecanismos de mapeo** que se consideren necesarios (similares a los vistos en clase).

> **Cuidado con la fuga de información:** cada *lag* debe construirse únicamente con meses anteriores al mes que se
> predice. Para el mes 34 del test, los *lags* se obtienen de los meses 33, 32, 31, etc.

#### 2. Notebook `03_feature_creation.ipynb`
- a. Crear el proceso de elaboración del **pipeline de ingeniería de características** para el preprocesamiento de los
  datos del modelo, usando la información generada en el paso anterior.
- b. Es necesario crear el pipeline con **sklearn**. De ser necesario, puede usar el operador **Mapper** definido durante
  las sesiones de clase.
- c. Como resultado, el notebook debe generar un archivo `.pkl` donde se establezcan todos los pasos de ingeniería
  de características definidos en la fase anterior.

#### 3. Notebook `04_model_training_n_tunning.ipynb`
Defina todo el proceso de entrenamiento y selección de modelos:
- a. Utilizar **al menos 5 modelos distintos**.
- b. Optimizar hiperparámetros probando **al menos 3 configuraciones** distintas por modelo, en los casos en que
  sea posible. En total, deberán entrenarse **15 modelos**.
- c. Utilizar el **RMSE** como métrica para la selección del modelo.
- d. El modelo ganador deberá predecir las ventas (`item_cnt_month`) considerando los valores de **tienda y
  producto como variables exógenas o banderas**. Este modelo se agrega como **paso final** del pipeline de
  preprocesamiento.
- e. Como salida, el notebook deberá generar un archivo `.pkl` con el **pipeline completo**, incluyendo los pasos de
  preprocesamiento y el modelo ganador.

> **Nota importante:** para medir la eficiencia de un modelo de *forecasting* es necesario definir un set de entrenamiento y
> un set de validación, pero en este tipo de modelos se utiliza el **primer 80 % de los datos para entrenamiento y el 20 %
> restante para validación**, seleccionados de forma **secuencial y no aleatoria** (a diferencia de los modelos de regresión
> o clasificación). Con los 34 meses del dataset, esto equivale aproximadamente a entrenar con los meses `0 a 26` y validar
> con los meses `27 a 33`.

#### 4. Notebook `05_inference_calculation.ipynb`
- a. Como paso final, crear un notebook que haga uso del **pipeline completo** (archivo `.pkl` del paso anterior) para
  generar predicciones de un dataset que el modelo no ha visto anteriormente: `test.csv`.
- b. Como salida, generar un archivo `.csv` con las predicciones correspondientes al dataset de testing, con las
  columnas `ID` e `item_cnt_month` (formato de envío de Kaggle).

#### Entregables
1. Repositorio de GitHub actualizado con los notebooks `02` a `05` ejecutados, con sus explicaciones escritas.
2. Archivo `.pkl` del pipeline de ingeniería de características.
3. Archivo `.pkl` del pipeline completo (preprocesamiento + modelo ganador).
4. Archivo `.csv` con las predicciones sobre el dataset de testing.

---

## 6. Estado del avance — Proyecto #2 (actualizar al terminar cada punto)

| Punto | Notebook | Estado | Responsable | Decisiones |
|---|---|---|---|---|
| 1 | `02_feature_exploration.ipynb` | ✅ Terminado y ejecutado | Alfredo | DEC-015, DEC-016 |
| 2 | `03_feature_creation.ipynb` | ✅ Terminado y ejecutado → `models/pipeline_preprocesamiento.pkl` | Alfredo | DEC-017 |
| 3 | `04_model_training_n_tunning.ipynb` | ✅ Terminado → `models/pipeline_completo.pkl` (LightGBM, RMSE 0.82499) | Marco; revisión de Mario | DEC-018, DEC-019 |
| 4 | `05_inference_calculation.ipynb` | ✅ Terminado → `reports/submission.csv` | Marco; revisión de Mario | DEC-018, DEC-019 |

**Proyecto #2 terminado e integrado a `main`** (PR #5 desde `proyecto_2_final` y PR #6 con la revisión de Mario;
`main` en `aca8b8e`). Las ramas `proyecto_2_pipeline_predict` y `proyecto_2_final` se conservan como evidencia.

### Resultado del punto 1 (lo que necesitan los puntos 2, 3 y 4)
La **receta completa** está en la sección **1.c** de `02_feature_exploration.ipynb`. Resumen:
- **Datos:** cuadrícula mensual tienda × producto con ceros (`construir_cuadricula_mensual()`, 11,128,050 filas) con los
  pares de `test` como mes 34. **Partición:** entrenamiento 0-26, validación 27-33, test 34 (`MES_FIN_ENTRENAMIENTO`).
- **Objetivo:** `y = item_cnt_month` recortado a [0, 20] (`LIMITES_OBJETIVO`).
- **Lags** (`LAGS_SELECCIONADOS`, `agregar_lags()`, sin fuga): par 1, 2, 3, 12 · producto 1 · tienda 1, 12 · categoría 1, 12.
- **Otras variables:** `precio_previo` (`precio_previo_item()`), `meses_desde_primera_venta` (`antiguedad_item()`) y la
  bandera `item_sin_historia`; `ciudad` y `tipo_tienda` (`agregar_info_tienda()`); `grupo_categoria` (DEC-014).
- **Transformaciones:** imputación (lags y antigüedad → 0; precio → mediana de la categoría; categóricas → "Desconocido"),
  tope p99.9 al precio, `log1p` **solo** al precio (no a los lags), one-hot de grupo y tipo de tienda, frecuencia de ciudad,
  `StandardScaler`. Todo lo aprendido se ajusta **solo con los meses 0-26**.
- **32 variables de entrada.** `item_id` **no** entra como variable (empeora el modelo de árboles); sí `shop_id` e
  `item_category_id`.
- **Para el notebook 04:** reentrenar el modelo ganador con los meses 0-33 antes de predecir el mes 34 (cambio en el tiempo).
- Referencia rápida del punto 1 en validación (meses 27-33): regresión lineal RMSE 0.8730; `HistGradientBoostingRegressor`
  sin ajustar RMSE 0.8210; predecir siempre 0 = 1.116.
- El notebook 02 tarda ~8 minutos en ejecutarse completo (las comprobaciones adicionales entrenan modelos con ~9 millones de filas).

### Resultado del punto 2 (lo que necesitan los puntos 3 y 4)
- **Pipeline ajustado (meses 0-26):** `models/pipeline_preprocesamiento.pkl` (cargar con `joblib.load`). Recibe la tabla de
  `construir_tabla_modelo(ventas, items, test)` y devuelve las **32 variables**; descarta `item_id`, `date_block_num`,
  `item_cnt_month` e `y`. El objetivo es `tabla["y"]` (no entra al pipeline).
- **Clases propias** en `predict_future_sales/transformers.py` (`Mapper`, `IndicadorNulo`, `ImputadorMedianaPorGrupo`,
  `TopeCuantil`, `CodificadorFrecuencia`): el paquete debe estar instalado (`pip install -e .`) para abrir el `.pkl`.
- **Referencia en validación (27-33):** lineal 0.8730 · `HistGradientBoostingRegressor` sin ajustar 0.8237.
- **Para el notebook 04:** `Pipeline([("preprocesamiento", <pkl>), ("modelo", modelo)])`; para la predicción final,
  `sklearn.base.clone()` del pipeline completo y reajustar con los meses 0-33.
- El notebook 03 tarda ~1.5 minutos en ejecutarse.

---

## 7. Enunciado del Proyecto #3 — API de predicción y web app (transcripción completa del PDF)

### PROYECTO #3 — API de Predicción y Web App
**Disponibilización del modelo de forecasting** · Dataset: Predict Future Sales (Kaggle)

En esta fase el grupo deberá poner a disposición de un **equipo de negocio** el modelo desarrollado en el proyecto
anterior. Para ello construirá un **API de predicción** que expone el pipeline completo (archivo `.pkl`) y una **web app**
que consume ese API y además presenta un *dashboard* con la analítica de las ventas. El producto debe ayudar al
equipo de negocio a entender el comportamiento de las ventas de las tiendas y a estimar las ventas mensuales
(`item_cnt_month`) de un producto en una tienda.

> **Uso de IA:** se permite utilizar herramientas de inteligencia artificial para desarrollar este proyecto,
> específicamente **Claude Code dentro de VSCode**.

#### Arquitectura del producto
`1. Investigación` (proyectos #1 y #2, notebooks) → *modelo .pkl* → `2. API de predicción` (FastAPI, puerto 8000)
← *HTTP / JSON* ← `3. Web app` (Streamlit, puerto 8501)

| Pieza | Tecnología | Repositorio |
|---|---|---|
| Investigación | Jupyter, scikit-learn | Repositorio de los proyectos #1 y #2 (ya existente). Entrega el `.pkl` del pipeline completo |
| API | FastAPI, Uvicorn, Pydantic | Repositorio **nuevo e independiente** |
| Web app | Streamlit, Plotly, pandas, requests | Repositorio **nuevo e independiente** |

**Importante:** la web app **no carga el modelo**; solo lo utiliza a través del API.

#### 1. API de predicción
- a. Crear un repositorio **independiente** (sugerido: `predict_future_sales_api`) con git, publicarlo en GitHub y
  agregar el `.gitignore` necesario (entorno virtual, logs, etc.).
- b. Crear un entorno (conda o venv) y un `requirements.txt` con **versiones fijas**. Las versiones de scikit-learn y
  de las demás librerías del pipeline deben coincidir con las usadas en el entrenamiento.
- c. Construir el API con **FastAPI**, **Uvicorn** y **Pydantic**. El pipeline completo se carga **una sola vez** al iniciar el API.
  Debe poder levantarse así, con la documentación interactiva (Swagger) disponible en `/docs`:
  ```
  cd predict_future_sales_api
  pip install -r requirements.txt
  uvicorn app.main:app --reload        # http://127.0.0.1:8000
  ```
- d. Implementar los siguientes **endpoints**:

  | Método | Ruta | Descripción |
  |---|---|---|
  | POST | `/predict_one_row` | Predice las ventas mensuales de **un** par tienda-producto |
  | POST | `/predict_multiple_rows` | Predice las ventas mensuales de **1 a 1,000** pares tienda-producto |
  | GET | `/health` | Indica que el API está activo y que el modelo fue cargado correctamente |

- e. **Formato de entrada.** Un objeto JSON plano con los **mismos nombres de columna que espera el pipeline**
  (las definidas en el proyecto anterior). Las columnas obligatorias deben venir en el JSON aunque sea con `null`
  (el pipeline imputa los nulos); las columnas adicionales se ignoran. El grupo deberá documentar en el README
  una tabla con cada columna de entrada: nombre, descripción, tipo y valores válidos. Ejemplo *ilustrativo* (las
  columnas reales dependen del pipeline de cada grupo):
  `{"shop_id": 25, "item_id": 2252, "date_block_num": 34, "item_category_id": 37, "item_price": 899.0, "lag_1": 3, "lag_2": 1, "lag_3": null}`
- f. **Respuesta de `/predict_one_row` (200):** un JSON con el identificador único de la solicitud, la predicción y la
  fecha y hora de la solicitud (formato `YYYY-MM-DD HH:MM:SS`):
  `{"uuid": "d52a0ebc-db86-4a21-85a2-a0028d111b5d", "item_cnt_month": 2.37, "timestamp": "2026-12-04 20:10:36"}`
- g. **`/predict_multiple_rows`:** recibe un **arreglo JSON** (sin llave contenedora) de 1 a 1,000 pares y devuelve
  una lista con **un resultado por par, en el mismo orden de la entrada**, con el campo `error` en `null` o con el
  motivo del fallo. **Una fila inválida no detiene el lote**: esa fila trae `item_cnt_month: null` y las demás se
  predicen igual. El `timestamp` es el mismo para todo el lote. Responde `422` para todo el lote si el cuerpo no es
  un arreglo, está vacío o tiene más de 1,000 pares.
- h. **Errores:** `422` si falta una columna obligatoria o una columna numérica trae texto (el cuerpo trae `detail` con la
  causa); `500` si el modelo genera un valor no numérico o infinito.
- i. **Registro (logs):** guardar en `logs/api.log` cada solicitud con su `uuid` y las **advertencias**: categorías o IDs no
  vistos en el entrenamiento, valores imputados y predicciones fuera del rango esperado. El API **no rechaza**
  valores raros: advierte en el log y responde igual. Tampoco valida la coherencia entre columnas; eso le
  corresponde a la web app.
- j. Escribir un **README** con las instrucciones para levantar el API, un ejemplo de `curl` y cómo obtener el archivo
  del modelo (si no se incluye en el repositorio).

#### 2. Web app
- a. Crear un repositorio **independiente** (sugerido: `predict_future_sales_webapp`) con **Streamlit**, **Plotly**,
  **pandas** y **requests**, con versiones fijas en `requirements.txt`. Debe ejecutarse con `streamlit run app.py`
  (puerto 8501). La URL del API se configura en `core/config.py` o con la variable de entorno `SALES_API_URL`
  (por defecto `http://127.0.0.1:8000`). El Dashboard debe funcionar sin el API; la Predicción lo necesita corriendo.
- b. Organizar el código en **capas**:
  ```
  app.py                    # Entrada: configuración de página, menú y vista activa
  .streamlit/config.toml    # Tema claro y oscuro
  core/config.py            # Rutas, URL del API, menú, nombres en español
  services/data.py          # Carga de datos (con caché), filtros y agregaciones
  services/api.py           # Cliente HTTP del API y manejo de errores
  components/               # Menú, filtros, KPIs, gráficas, formularios
  views/dashboard.py        # Vista Dashboard
  views/prediccion.py       # Vista Predicción
  data/                     # Datos agregados para el dashboard
  ```
  Regla de capas: `views/` arma la pantalla, `components/` dibuja piezas reutilizables, `services/` obtiene datos (archivo o
  API) sin dibujar nada y `core/` guarda la configuración.
- c. **Navegación:** menú en la barra lateral con dos secciones, cada una como tarjeta con ícono, nombre y una frase
  descriptiva: **Dashboard** (analítica de las ventas históricas) y **Predicción** (estimación con el API, una o varias
  combinaciones tienda-producto).
- d. **Dashboard**
  - i. **Datos:** `sales_train.csv` pesa más de 100 MB y supera el límite de archivos de GitHub. No debe subirse al
    repositorio: generar un archivo **agregado y ligero** (por ejemplo, ventas por mes, tienda y categoría o producto) y
    cargarlo con caché.
  - ii. **Filtros** en una fila horizontal arriba: tienda (selección múltiple), categoría de producto (selección múltiple) y
    rango de fechas (año o mes).
  - iii. **KPIs:** unidades vendidas, ingresos, ventas mensuales promedio y tienda o producto con más ventas. Con filtros
    activos, cada KPI muestra su variación porcentual contra el total.
  - iv. **Gráficas** (una por fila y a todo el ancho), aprovechando los hallazgos del EDA: 1. evolución mensual de las ventas
    (serie de tiempo); 2. ventas por tienda (barras ordenadas); 3. ventas por categoría y productos más vendidos (barras);
    4. *heatmap* de ventas por tienda (o categoría) y mes; 5. estacionalidad: promedio de ventas por mes del año. Si se
    combinan unidades e ingresos, usar dos paneles y no doble eje Y.
  - v. Tabla desplegable con los datos filtrados.
  - vi. Columnas y categorías con **nombres en español** para negocio. Los nombres de tienda y producto vienen en ruso en el
    dataset original: mostrarlos junto con su ID.
- e. **Predicción: una combinación tienda-producto**
  - i. Formulario con todas las variables de entrada del modelo, agrupadas en **secciones plegables** (por ejemplo: tienda y
    producto, mes a predecir, historial de ventas, precio).
  - ii. **Controles según el tipo de variable:** continua (precio, ventas previas) → *slider* con el rango observado en los
    datos; discreta de conteo → campo numérico con flechas; categórica o identificador (tienda, producto, categoría) → lista
    desplegable con búsqueda (se muestra el nombre y se envía el ID).
  - iii. Valores iniciales de una **combinación típica** (mediana de las numéricas y valor más frecuente de las categóricas).
    Si un dato puede no existir, incluir la opción "No disponible" y enviarlo como `null`.
  - iv. Botón **"Predecir"** que llama a `/predict_one_row` y muestra un **modal** con la predicción de ventas del mes
    (unidades), la fecha y hora en formato `dd/mm/aaaa - HH:mm:ss` y el **UUID** de la solicitud.
  > **Sugerencia:** si el modelo usa *lags* (ventas de meses anteriores), la app puede calcularlos automáticamente desde el
  > histórico según la tienda, el producto y el mes elegidos, en lugar de pedirlos al usuario. Documentar la decisión tomada.
- f. **Predicción: varias combinaciones**
  - i. **Matriz** donde cada **fila es una variable** y cada **columna es un par tienda-producto** ("Par 1", "Par 2", ...), con
    las mismas secciones plegables.
  - ii. Mismos controles, salvo las variables continuas, que usan **campo numérico** (un *slider* no cabe en una columna angosta).
  - iii. Botones **+** (agrega un par típico al final) y **-** (quita el último). De 1 a 8 pares.
  - iv. Botón **"Predecir n pares"** que llama a `/predict_multiple_rows` y muestra un **modal con una tabla**: par,
    predicción, fecha, UUID y, si lo hay, el error de cada fila.
- g. **Manejo de errores:** distinguir y mostrar un mensaje claro, en español, para cada caso: el API no está corriendo
  (error de conexión), tardó demasiado (*timeout*) o rechazó los datos (422).
- h. **Validaciones de coherencia:** como el API no valida coherencia entre columnas, la web app deberá evitar combinaciones
  imposibles en el formulario.
- i. **Identidad visual:** paleta de colores sobria definida por el grupo, con **tema claro y oscuro** en
  `.streamlit/config.toml`. Las gráficas deben ajustar su paleta al tema activo.

#### 3. Convenciones y notas técnicas
- a. Código, comentarios, textos de la interfaz y *commits* en **español**.
- b. **PEP 8** (líneas de máximo 79 caracteres), **tipos** en parámetros y retornos y *docstrings* estilo **Google**.
- c. Dependencias con **versión fija** (`paquete==x.y.z`) y *commits* pequeños, con título corto y viñetas.
- d. Notas técnicas útiles:
  - i. **Caché de datos:** cargar los datos con `@st.cache_data` evita leerlos en cada interacción, porque Streamlit vuelve a
    ejecutar todo el script cada vez.
  - ii. **Opción nula en una lista:** usar `None` en `st.selectbox` se confunde con "sin selección". Es más seguro usar un
    código explícito (`"NA"`) y convertirlo a `null` al armar el JSON.
  - iii. **Tipos serializables:** convertir los valores de pandas o numpy (`numpy.int64`) a `int` o `float` de Python antes de
    enviarlos como JSON.
  - iv. **Fechas:** el API responde `YYYY-MM-DD HH:MM:SS`. Para mostrar `dd/mm/aaaa - HH:mm:ss` convertir con
    `datetime.strptime` y `strftime`.
  - v. **pyarrow:** `st.dataframe` lo requiere. Si falla con `Symbol not found ... protobuf`, reinstalarlo con
    `pip install --force-reinstall --no-deps pyarrow`.

#### 4. Video de presentación del proyecto
- a. Cada grupo deberá grabar un **video explicando su proyecto completo**, desde el **Proyecto #1** (EDA) hasta este
  **Proyecto #3** (API y web app): qué se encontró en los datos, cómo se construyó el pipeline y se eligió el modelo, y cómo
  funciona el producto final.
- b. **Duración:** de **5 a 12 minutos** como máximo.
- c. **Todos los miembros del equipo deben presentar**, es decir, aparecer y hablar en el video.
- d. Se recomienda incluir una demostración en vivo de la web app funcionando con el API (una predicción de una
  combinación y otra de varias).

#### Entregables
1. Repositorio de GitHub del **API de predicción**, con README y el archivo de requerimientos.
2. Repositorio de GitHub de la **web app**, con README y el archivo de requerimientos.
3. Evidencia de que ambas piezas funcionan juntas: capturas de pantalla del Dashboard y de la Predicción (una y varias
   combinaciones) con su modal de resultados.
4. **Video** de 5 a 12 minutos explicando el proyecto completo (#1 al #3), con la participación de todos los miembros del equipo.

---

## 8. Estado del avance — Proyecto #3 (actualizar al terminar cada fase)

**Responsable de todo el proyecto 3: Alfredo.** Se trabaja por fases; **no se empieza la siguiente sin que Alfredo lo
indique**. Todo se queda **local** hasta que se acuerde subirlo (no se sube nada a `main` sin recomendarlo antes).

| Fase | Dónde | Contenido | Estado |
|---|---|---|---|
| 0. Preparación | Este repositorio, rama local `proyecto_3` | Verificación del `.pkl`, contrato de entrada, datos ligeros para la web app (DEC-020) | ✅ Terminada (sin commit) |
| 1. API | Repositorio nuevo `predict_future_sales_api` (carpeta hermana en el Escritorio) | `/health`, `/predict_one_row`, `/predict_multiple_rows`, errores, logs, README | ✅ Terminada en local (git init, sin commits ni GitHub); ver su `CLAUDE.md` |
| 2. Web app: Dashboard | Repositorio nuevo `predict_future_sales_webapp` | Capas, temas, filtros, KPIs, 5 gráficas, tabla; funciona sin el API | ✅ Terminada en local (sin commits ni GitHub); ver su `CLAUDE.md` |
| 3. Web app: Predicción | Mismo repositorio | Cliente del API, un par, varios pares, errores, coherencia | ✅ Terminada en local (sin commits ni GitHub); ver el `CLAUDE.md` de la web app |
| 4. Entrega | Ambos repositorios | READMEs, capturas, documento de entregables, guion del video | ⏳ Pendiente |

Repositorios (públicos): API https://github.com/alfredo1010/predict_future_sales_api · web app
https://github.com/alfredo1010/predict_future_sales_webapp.

Decisiones ya acordadas: repositorios nuevos con los nombres sugeridos, en la cuenta `alfredo1010` y **públicos**; la
**web app calcula los lags desde el historial** (el API recibe las 15 columnas del pipeline).

### Resultado de la fase 0 (lo que necesitan las fases 1 a 3)
- **Modelo:** `models/pipeline_completo.pkl` (LightGBM). Versiones para el API: **scikit-learn 1.9.1, LightGBM 4.7.0,
  pandas 3.1.1, numpy 2.5.4, joblib 1.6.0, Python 3.12**. En macOS, LightGBM requiere OpenMP
  (`conda install -c conda-forge llvm-openmp` o `brew install libomp`). Prueba de humo: predice el mes 34 con diferencia 0
  frente a `reports/submission.csv`.
- **El `.pkl` necesita el módulo `predict_future_sales.transformers`** (clases `Mapper`, `IndicadorNulo`,
  `ImputadorMedianaPorGrupo`, `TopeCuantil`, `CodificadorFrecuencia` y la función `a_float32`) con esa misma ruta: el API
  debe incluirlo.
- **Contrato de entrada** (`data/processed/proyecto3/contrato_entrada.json`): 15 columnas en el orden de
  `feature_names_in_`; `date_block_num` opcional; todas aceptan `null`. **El API debe reordenar las columnas** (`reindex`) y
  convertirlas a `float` antes de predecir: el paso `Mapper` asigna nombres por posición.
- **Datos para la web app** (`python -m predict_future_sales.exportar_proyecto3` → `data/processed/proyecto3/`, ~9.6 MB):
  `ventas_mensuales.parquet` (mes, tienda, producto, categoría, unidades, ingresos), `precios_mensuales.parquet`,
  `catalogo_tiendas.parquet`, `catalogo_categorias.parquet`, `catalogo_productos.parquet` y `contrato_entrada.json`.
- **Cálculo de variables en la web app** (validado: predicciones idénticas a `submission.csv`). Para un par
  (`shop`, `item`) y un mes *m*, con `y = unidades` recortadas a [0, 20] por par y mes, y una cuadrícula formada en cada mes
  por todas las tiendas y productos con registros:
  - `par_lag_k` = `y(m-k, shop, item)` si la tienda y el producto tuvieron registros en *m-k* (0 si el par no vendió); si no, `null`.
  - `item_lag_1` = suma de `y` del producto en *m-1* / número de tiendas activas en *m-1* (`null` si el producto no tuvo registros).
  - `tienda_lag_k` = suma de `y` de la tienda en *m-k* / número de productos activos en *m-k* (`null` si la tienda no estuvo activa).
  - `categoria_lag_k` = suma de `y` de la categoría en *m-k* / (tiendas activas × productos activos de la categoría en *m-k*).
  - `precio_previo` = `precio_medio` del último mes anterior a *m* con ventas del producto; `meses_desde_primera_venta` =
    *m* − primer mes del producto (`null` si no hay ventas previas).

### Resultado de la fase 1 (lo que necesita la web app)
- API en `../predict_future_sales_api` (conda `predict_future_sales_api`): `uvicorn app.main:app --reload` →
  http://127.0.0.1:8000, Swagger en `/docs`. Detalle, decisiones y estado en su `CLAUDE.md` y `README.md`.
- Entrada: las 15 columnas del contrato (en cualquier orden; `date_block_num` opcional; `null` permitido; números
  estrictos: texto → 422). Salida de `/predict_one_row`: `uuid`, `item_cnt_month` (recortado a [0, 20]), `timestamp`
  (`YYYY-MM-DD HH:MM:SS`). `/predict_multiple_rows`: lista con `fila`, `uuid`, `item_cnt_month`, `timestamp` (igual
  para todo el lote) y `error`.
- Verificado: predice igual que `submission.csv` (26 pruebas automáticas).

### Resultado de la fase 2 (Dashboard)
- Web app en `../predict_future_sales_webapp` (conda `predict_future_sales_webapp`): `streamlit run app.py` →
  http://localhost:8501. Detalle, decisiones y estado en su `CLAUDE.md` y `README.md`.
- 84 categorías traducidas al español (`data/categorias_es.csv`); paleta azul petróleo con tema claro y oscuro.
- 17 pruebas automáticas (cálculos contra el EDA y la app con `streamlit.testing`).

### Resultado de la fase 3 (Predicción)
- La web app calcula las 15 variables desde el historial (tienda, producto y mes elegidos), las muestra editables en
  secciones plegables y llama al API (un par → modal; hasta 8 pares → modal con tabla). Coherencia validada en la app.
- Verificado de punta a punta: web app → API → modelo = `submission.csv`. 31 pruebas con el API encendido.

### Auditoría contra el enunciado y mejoras (2026-12-11)
- API: las solicitudes rechazadas con 422 ahora reciben `uuid` (log y respuesta). 27 pruebas.
- Web app: lags del par con slider, categoría antes que producto, par típico sin la bolsa ni servicios (31 · 5822),
  ayudas (ⓘ) en todas las variables, modal con frase interpretativa. 32 pruebas con el API encendido.
- Instalación desde cero verificada en ambos repositorios (entornos nuevos solo con `requirements-dev.txt`).
- Revisión visual con capturas de Alfredo: ejes, meses en español, botón Deploy oculto, atajos de periodo, mes como
  lista en Predicción. Par inicial y de la guía: tienda 31 · GTA V PS3 (3732).
- **Guía paso a paso** en Predicción (8 pasos con diagramas, gráficas, simulación con el API). Web app: 37 pruebas con
  el API encendido.
- Pendiente: publicación (repositorios nuevos + PR de la fase 0), capturas finales y video.
