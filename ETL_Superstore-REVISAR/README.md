# ETL Superstore – Proyecto con PySpark

## Nombre
**Sara María Ojeda López**  
Materia: **Herramientas Computacionales**

---

## Descripción del Proyecto
Este proyecto implementa un flujo **ETL (Extracción, Transformación y Carga)** utilizando **PySpark**, a partir del dataset **Superstore – Retail Sales** (Kaggle).  
El objetivo es procesar los datos de ventas de una tienda minorista y generar indicadores clave que permitan el análisis de negocio.

---

## Dataset
- **Fuente:** [Kaggle – Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)  
- **Archivo utilizado:** `Sample - Superstore.csv`

---

## Fases del ETL

### 1. Extracción
- Se cargó el dataset CSV en un **DataFrame de PySpark** con opción de cabeceras y detección automática de tipos (`inferSchema`).
- Se verificó la carga mostrando las primeras filas y el esquema del DataFrame.

### 2. Transformación
- **Limpieza y conversión de tipos:**  
  - `Sales` y `Profit` se limpiaron y convirtieron a tipo numérico (`DoubleType`).  
  - `Order Date` se transformó a tipo fecha (`date`) con el formato `M/d/yyyy`.  
- **Cálculos realizados:**  
  - Ventas totales por categoría de producto.  
  - Utilidad promedio por región.  
  - Cliente con mayor gasto total en ventas.

### 3. Carga
- Los resultados se guardaron en formato **CSV** dentro de la carpeta `out/`, generando los siguientes archivos:  
  - `ventas_categoria.csv`  
  - `utilidad_region.csv`  
  - `gasto_cliente.csv`  

---

## Resultados principales
- **Ventas por categoría:** la categoría con mayores ventas fue **Technology**, seguida por **Furniture** y **Office Supplies**.  
- **Utilidad promedio por región:** la región **West** presentó la utilidad promedio más alta.  
- **Cliente con mayor gasto:** se identificó a **William Brown** (según el dataset proporcionado) como el cliente con mayor monto de compras acumulado.  

---

## Requisitos
- Python 3.x  
- Apache Spark  
- PySpark  

---

## Ejecución
1. Clonar o descargar el proyecto.  
2. Colocar el archivo `Sample - Superstore.csv` en la carpeta `dataset/`.  
3. Ejecutar el script:  
   ```bash
   python etl_superstore.py
