from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, avg, regexp_replace, to_date, when
from pyspark.sql.types import DoubleType
import os

spark = SparkSession.builder.appName("ETL_Superstore").getOrCreate()

# 2. Extracción de datos
file_path = "dataset/Sample - Superstore.csv"
df = spark.read.option("header", True).option("inferSchema", True).csv(file_path)

# Verificar carga correcta
print("Primeras filas del DataFrame:")
df.show(5)

# Identificar tipos de datos
print("Tipos de datos de cada columna:")
df.printSchema()

# 1. Convertir Sales y Profit a tipo numérico de forma segura
from pyspark.sql.functions import regexp_extract, when, isnan, isnull

# Extraer solo números válidos (con decimales opcionales y signo negativo)
df = df.withColumn("Sales_clean", regexp_extract(col("Sales"), r"^(-?\d+\.?\d*)$", 1))
df = df.withColumn("Profit_clean", regexp_extract(col("Profit"), r"^(-?\d+\.?\d*)$", 1))

# Convertir a Double, poniendo NULL si no es un número válido
df = df.withColumn("Sales", when(col("Sales_clean") != "", col("Sales_clean").cast(DoubleType())).otherwise(None))
df = df.withColumn("Profit", when(col("Profit_clean") != "", col("Profit_clean").cast(DoubleType())).otherwise(None))

# Eliminar columnas temporales
df = df.drop("Sales_clean", "Profit_clean")

# 2. Convertir Order Date a tipo fecha (formato MM/dd/yyyy o M/d/yyyy)
df = df.withColumn("Order Date", to_date(col("Order Date"), "M/d/yyyy"))

print("\nDatos después de transformaciones:")
df.printSchema()

# 3. Calcular y mostrar resultados
print("\n=== RESULTADOS ===")

# Ventas totales por categoría de producto
ventas_categoria = df.groupBy("Category").agg(_sum("Sales").alias("Total_Sales"))
print("\nVentas totales por categoría:")
ventas_categoria.show()

# Utilidad promedio por región
utilidad_region = df.groupBy("Region").agg(avg("Profit").alias("Avg_Profit"))
print("\nUtilidad promedio por región:")
utilidad_region.show()

# Cliente con mayor gasto total en ventas
gasto_cliente = df.groupBy("Customer Name").agg(_sum("Sales").alias("Total_Spent"))
cliente_top = gasto_cliente.orderBy(col("Total_Spent").desc()).limit(1)
print("\nCliente con mayor gasto total:")
cliente_top.show()

# 4. Carga de resultados
output_dir = "out"
os.makedirs(output_dir, exist_ok=True)

# Guardar como archivos CSV únicos
ventas_categoria.coalesce(1).write.mode("overwrite").option("header", True).csv(f"{output_dir}/temp_ventas")
utilidad_region.coalesce(1).write.mode("overwrite").option("header", True).csv(f"{output_dir}/temp_utilidad")
cliente_top.coalesce(1).write.mode("overwrite").option("header", True).csv(f"{output_dir}/temp_gasto")

import glob
import shutil

# Renombrar ventas_categoria
for file in glob.glob(f"{output_dir}/temp_ventas/part-*.csv"):
    shutil.move(file, f"{output_dir}/ventas_categoria.csv")
    break

# Renombrar utilidad_region  
for file in glob.glob(f"{output_dir}/temp_utilidad/part-*.csv"):
    shutil.move(file, f"{output_dir}/utilidad_region.csv")
    break

# Renombrar gasto_cliente
for file in glob.glob(f"{output_dir}/temp_gasto/part-*.csv"):
    shutil.move(file, f"{output_dir}/gasto_cliente.csv")
    break

# Limpiar directorios temporales
shutil.rmtree(f"{output_dir}/temp_ventas", ignore_errors=True)
shutil.rmtree(f"{output_dir}/temp_utilidad", ignore_errors=True)
shutil.rmtree(f"{output_dir}/temp_gasto", ignore_errors=True)

print("\nArchivos CSV generados en la carpeta 'out/':")
print("- ventas_categoria.csv")
print("- utilidad_region.csv") 
print("- gasto_cliente.csv")

spark.stop()