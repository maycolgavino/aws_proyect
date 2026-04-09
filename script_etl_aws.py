import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, when

# 1. Inicialización del clúster Serverless
sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

# 2. Extracción (Leer desde tu Data Lake en S3)
# Reemplaza 'etl-aserradero-maycol-2026' por el nombre exacto de tu bucket
s3_path = "s3://etl-aserradero-maycol-2026/raw/datos_aserradero.csv"
df_raw = spark.read.option("header", "true").option("inferSchema", "true").csv(s3_path)

# 3. Transformación (Limpieza y Reglas de Negocio)
# Filtramos tiempos anómalos mayores a 50 segundos
df_filtered = df_raw.filter(col("DT") <= 50.0)

# Calculamos el Volumen Cilíndrico (Lg * pi * r^2)
df_transformed = df_filtered.withColumn(
    "volumen_m3", 
    col("Lg") * 3.1416 * ((col("diaMOY") / 200.0) * (col("diaMOY") / 200.0))
)

# Categorizamos el Rendimiento Operativo
df_final = df_transformed.withColumn(
    "rendimiento_tiempo",
    when(col("DT") < 15.0, "OPTIMO")
    .when((col("DT") >= 15.0) & (col("DT") <= 30.0), "ACEPTABLE")
    .otherwise("LENTO")
)

# 4. Carga temporal en S3 para evitar cuellos de botella
# AWS usa una carpeta temporal antes de inyectar a Redshift
glue_tmp_dir = "s3://etl-aserradero-maycol-2026/tmp/"

# 5. Cargar en Redshift
# IMPORTANTE: Reemplaza con tus datos reales de Redshift Serverless
df_final.write \
    .format("jdbc") \
    .option("url", "jdbc:redshift://default-workgroup.505827992388.us-east-1.redshift-serverless.amazonaws.com:5439/dev") \
    .option("dbtable", "tbl_aserradero_redshift") \
    .option("user", "admin") \
    .option("password", "Aserradero2026!") \
    .option("tempdir", glue_tmp_dir) \
    .mode("append") \
    .save()

job.commit()