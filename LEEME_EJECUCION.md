# Ejecución local

Esta entrega contiene los notebooks ejecutados y los resultados guardados. Para consultarlos no hace falta reentrenar. Abrir la carpeta del proyecto en VS Code y consultar los notebooks 04 y 05 y los CSV de `reports/`.

Para reproducir desde cero:

1. Colocar en `data/raw/` los cinco CSV de Kaggle que usa el proyecto: `sales_train.csv`, `items.csv`, `item_categories.csv`, `shops.csv` y `test.csv` (`sample_submission.csv` no se necesita).
2. Elegir el entorno:
   - **Conda (entorno del proyecto):** `conda env create -f environment.yml`, seleccionar el kernel `Python (predict_future_sales)` y ejecutar el notebook 04 y luego el 05.
   - **venv:** ejecutar `EJECUTAR.bat` desde la raíz; crea `.venv` con Python 3.12, instala `requirements.txt` y ejecuta 04 y 05.
3. Guardar ambos notebooks.

Se recomiendan 32 GB de RAM (con 24 GB también funciona); el tiempo depende del equipo. No subir `.venv` ni los datos originales a GitHub. La reproducción sobrescribe los resultados guardados (`models/`, `reports/`).
