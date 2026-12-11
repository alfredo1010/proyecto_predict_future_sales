"""Proyecto 3, fase 0: archivos que necesitan el API y la web app.

Genera en ``data/processed/proyecto3/`` (no se versiona aquí; se copia a los repositorios nuevos):

- ``ventas_mensuales.parquet``: unidades e ingresos netos por mes, tienda y producto. Alimenta el
  Dashboard y permite a la web app calcular los lags del modelo sin cargar ``sales_train.csv``.
- ``precios_mensuales.parquet``: precio promedio de cada producto por mes (para ``precio_previo``).
- ``catalogo_tiendas.parquet``, ``catalogo_categorias.parquet``, ``catalogo_productos.parquet``:
  nombres originales (ruso) con su ID y los mapeos en español (ciudad, tipo de tienda, grupo).
- ``contrato_entrada.json``: columnas que espera ``models/pipeline_completo.pkl`` (orden, tipo,
  descripción, rangos y valores típicos observados en los meses 0-33).

Uso: ``python -m predict_future_sales.exportar_proyecto3``
"""

import json
from pathlib import Path

import joblib
import lightgbm
from loguru import logger
import numpy as np
import pandas as pd
import sklearn
import typer

from predict_future_sales.config import MODELS_DIR, PROCESSED_DATA_DIR
from predict_future_sales.dataset import (
    MAPEO_TIENDAS_DUPLICADAS,
    cargar_datos,
    cargar_ventas_limpias,
)
from predict_future_sales.features import (
    LIMITES_OBJETIVO,
    MES_TEST,
    agregar_grupo_categoria,
    agregar_info_tienda,
    construir_tabla_modelo,
)

app = typer.Typer()
SALIDA = PROCESSED_DATA_DIR / "proyecto3"

DESCRIPCIONES = {
    "date_block_num": "Mes a predecir (0 = ene-2013, 33 = oct-2015, 34 = nov-2015). El modelo no lo usa",
    "shop_id": "ID de la tienda",
    "item_id": "ID del producto",
    "item_category_id": "ID de la categoría del producto (debe ser la del producto)",
    "par_lag_1": "Unidades del par tienda-producto 1 mes antes, recortadas a [0, 20]",
    "par_lag_2": "Unidades del par tienda-producto 2 meses antes, recortadas a [0, 20]",
    "par_lag_3": "Unidades del par tienda-producto 3 meses antes, recortadas a [0, 20]",
    "par_lag_12": "Unidades del par tienda-producto 12 meses antes, recortadas a [0, 20]",
    "item_lag_1": "Promedio de unidades del producto por tienda 1 mes antes",
    "tienda_lag_1": "Promedio de unidades por producto en la tienda 1 mes antes",
    "tienda_lag_12": "Promedio de unidades por producto en la tienda 12 meses antes",
    "categoria_lag_1": "Promedio de unidades por par en la categoría 1 mes antes",
    "categoria_lag_12": "Promedio de unidades por par en la categoría 12 meses antes",
    "precio_previo": "Precio promedio del producto en su último mes con ventas anterior al mes a predecir",
    "meses_desde_primera_venta": "Meses desde la primera venta del producto (solo meses anteriores)",
}
TIPOS = {
    "date_block_num": "entero",
    "shop_id": "entero",
    "item_id": "entero",
    "item_category_id": "entero",
}


def _redondear(valor: float) -> float | None:
    """Convierte a float de Python con 4 decimales (o None si es nulo)."""
    return None if pd.isna(valor) else round(float(valor), 4)


def exportar_agregados(ventas: pd.DataFrame, items: pd.DataFrame) -> None:
    """Guarda ventas y precios mensuales (los únicos datos de ventas que usará la web app)."""
    detalle = ventas.assign(ingresos=ventas["item_price"] * ventas["item_cnt_day"])
    mensual = (
        detalle.groupby(["date_block_num", "shop_id", "item_id"], as_index=False)
        .agg(unidades=("item_cnt_day", "sum"), ingresos=("ingresos", "sum"))
        .merge(items[["item_id", "item_category_id"]], on="item_id", how="left")
        .astype(
            {
                "date_block_num": "int8",
                "shop_id": "int8",
                "item_id": "int16",
                "item_category_id": "int8",
                "unidades": "int32",
                "ingresos": "float64",
            }
        )
    )
    precios = (
        ventas.groupby(["item_id", "date_block_num"], as_index=False)["item_price"]
        .mean()
        .rename(columns={"item_price": "precio_medio"})
        .astype({"item_id": "int16", "date_block_num": "int8", "precio_medio": "float32"})
    )
    mensual.to_parquet(SALIDA / "ventas_mensuales.parquet", index=False)
    precios.to_parquet(SALIDA / "precios_mensuales.parquet", index=False)
    logger.info(
        f"ventas_mensuales: {len(mensual):,} filas · precios_mensuales: {len(precios):,} filas"
    )


def exportar_catalogos(datos: dict[str, pd.DataFrame], ventas: pd.DataFrame) -> None:
    """Guarda los catálogos con los nombres originales y los mapeos en español."""
    test = datos["test"]
    meses_tienda = ventas.groupby("shop_id")["date_block_num"].agg(
        primer_mes="min", ultimo_mes="max"
    )
    tiendas = (
        agregar_info_tienda(datos["shops"])
        .rename(columns={"shop_name": "nombre_tienda"})
        .merge(meses_tienda, on="shop_id", how="left")
    )
    tiendas["activa"] = tiendas["shop_id"].isin(ventas["shop_id"])
    tiendas["en_test"] = tiendas["shop_id"].isin(test["shop_id"])
    tiendas["unificada_en"] = tiendas["shop_id"].map(MAPEO_TIENDAS_DUPLICADAS).astype("Int16")

    categorias = agregar_grupo_categoria(datos["item_categories"]).rename(
        columns={"item_category_name": "nombre_categoria"}
    )
    meses_item = ventas.groupby("item_id")["date_block_num"].agg(
        primer_mes="min", ultimo_mes="max"
    )
    productos = (
        datos["items"]
        .rename(columns={"item_name": "nombre_producto"})
        .merge(meses_item, on="item_id", how="left")
    )
    productos["en_test"] = productos["item_id"].isin(test["item_id"])
    productos[["primer_mes", "ultimo_mes"]] = productos[["primer_mes", "ultimo_mes"]].astype(
        "Int16"
    )

    tiendas.to_parquet(SALIDA / "catalogo_tiendas.parquet", index=False)
    categorias.to_parquet(SALIDA / "catalogo_categorias.parquet", index=False)
    productos.to_parquet(SALIDA / "catalogo_productos.parquet", index=False)
    logger.info(
        f"catálogos: {len(tiendas)} tiendas · {len(categorias)} categorías · {len(productos):,} productos"
    )


def exportar_contrato(ventas: pd.DataFrame, items: pd.DataFrame) -> None:
    """Describe las columnas que espera el pipeline completo, con rangos observados en los meses 0-33."""
    modelo = joblib.load(MODELS_DIR / "pipeline_completo.pkl")
    columnas = list(modelo.feature_names_in_)
    tabla = construir_tabla_modelo(ventas, items)
    columnas_contrato = []
    for col in columnas:
        serie = tabla[col].astype("float64")
        validos = serie.dropna()
        columnas_contrato.append(
            {
                "nombre": col,
                "descripcion": DESCRIPCIONES[col],
                "tipo": TIPOS.get(col, "decimal"),
                "obligatoria": col != "date_block_num",
                "acepta_null": True,
                "min_observado": _redondear(validos.min()),
                "max_observado": _redondear(validos.max()),
                "mediana": _redondear(validos.median()),
                "percentil_99": _redondear(validos.quantile(0.99)),
                "pct_nulos_entrenamiento": _redondear(serie.isna().mean() * 100),
            }
        )
    contrato = {
        "modelo": "models/pipeline_completo.pkl",
        "estimador": type(modelo.steps[-1][1]).__name__,
        "orden_columnas": columnas,
        "rango_prediccion_esperado": list(LIMITES_OBJETIVO),
        "mes_test": MES_TEST,
        "versiones": {
            "python": "3.12",
            "scikit-learn": sklearn.__version__,
            "lightgbm": lightgbm.__version__,
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "joblib": joblib.__version__,
        },
        "notas": [
            (
                "El API debe ordenar las columnas según orden_columnas antes de predecir "
                "(el pipeline asigna nombres por posición en el paso Mapper)."
            ),
            "Columnas extra se ignoran; date_block_num es opcional (el modelo no lo usa).",
            "Cualquier columna puede venir en null: el pipeline imputa.",
            "Rangos calculados sobre los meses 0-33 de la cuadrícula del proyecto 2.",
        ],
        "columnas": columnas_contrato,
    }
    (SALIDA / "contrato_entrada.json").write_text(
        json.dumps(contrato, ensure_ascii=False, indent=2)
    )
    logger.info(f"contrato_entrada.json: {len(columnas)} columnas")


@app.command()
def main(salida: Path = SALIDA) -> None:
    """Genera todos los archivos del proyecto 3 en ``data/processed/proyecto3/``."""
    salida.mkdir(parents=True, exist_ok=True)
    datos = cargar_datos()
    ventas = cargar_ventas_limpias()
    exportar_agregados(ventas, datos["items"])
    exportar_catalogos(datos, ventas)
    exportar_contrato(ventas, datos["items"])
    for archivo in sorted(salida.iterdir()):
        logger.info(f"{archivo.name}: {archivo.stat().st_size / 1e6:.2f} MB")
    logger.success("Archivos del proyecto 3 generados.")


if __name__ == "__main__":
    app()
