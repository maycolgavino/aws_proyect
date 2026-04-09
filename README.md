# 🌲 Proyecto ETL AWS Serverless: Análisis de Rendimiento Maderero

**Ingeniero de Datos:** Maycol B. Lopez Gavino

![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=for-the-badge&logo=amazon-aws&logoColor=white)
![Apache Spark](https://img.shields.io/badge/apache_spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

## 🧠 Resumen Técnico
Este proyecto implementa una arquitectura de datos *cloud-native* y *serverless* en **Amazon Web Services (AWS)** orientada al cálculo de rendimiento y volumen de trozas de madera de un aserradero. 

El flujo (Extract, Transform, Load) se compone de:
1. **Data Lake (S3):** Ingesta de datos crudos (mediciones físicas) en formato CSV.
2. **Motor ETL (AWS Glue + PySpark):** Procesamiento distribuido para limpiar anomalías (Tiempos > 50s), estandarizar tipos de datos y aplicar reglas de negocio matemáticas (cálculo de volumen cilíndrico) y lógica condicional (categorización de rendimiento).
3. **Data Warehouse (Amazon Redshift Serverless):** Carga final de la data estructurada y enriquecida, dejándola lista para su explotación en herramientas de Business Intelligence. El entorno fue asegurado mediante el principio de mínimo privilegio con Roles de IAM y Grupos de Seguridad (VPC).

---

## 🚀 Guía de Instalación (Paso a Paso para Principiantes)

¿Quieres replicar este proyecto y no sabes nada de la nube? ¡No te preocupes!

### Paso 1: La Caja de Juguetes (Amazon S3)
Primero necesitamos un lugar donde guardar los materiales de trabajo (los datos crudos).
1. Entra a tu cuenta de AWS y busca el servicio **S3**.
2. Crea un nuevo "Bucket" (es como una gran caja virtual) y ponle un nombre único.
3. Sube el archivo `datos_aserradero.csv` dentro de ese bucket.

### Paso 2: El Gafete VIP (Seguridad IAM)
En AWS, nadie entra a ninguna parte sin permiso. Tenemos que darle una credencial especial a nuestro trabajador (el robot que hará los cálculos).
1. Busca el servicio **IAM** y ve a "Roles".
2. Crea un rol para **AWS Glue** y ponle estas tres llaves mágicas (Políticas): `AmazonS3FullAccess`, `AWSGlueServiceRole`, y `AmazonRedshiftAllCommandsFullAccess`.

### Paso 3: La Estantería Final (Amazon Redshift)
Aquí es donde pondremos los juguetes terminados, ordenados y listos para vender.
1. Busca el servicio **Redshift** y selecciona la opción "Probar Redshift Serverless".
2. Abre el Editor de Consultas y ejecuta el comando SQL (incluido en este repositorio) para crear la "estantería" vacía (la tabla) que recibirá los datos.

### Paso 4: Encender la Fábrica (AWS Glue)
¡La parte divertida! Vamos a decirle al robot cómo armar los juguetes.
1. Busca el servicio **AWS Glue** y entra a "ETL Jobs".
2. Crea un nuevo trabajo usando el "Script Editor" (Editor de código) y selecciona Spark.
3. Copia el archivo `script_etl_aws.py` de este repositorio y pégalo ahí.
4. Cambia la contraseña por la tuya, colócale el "Gafete VIP" (Rol IAM) que creamos en el paso 2, ¡y presiona **Run**!

### Paso 5: ¡Magia! ✨
Espera un par de minutos a que el trabajo termine. Ve a tu estantería en Redshift, revisa tu tabla y verás cómo los datos crudos ahora tienen cálculos matemáticos perfectos y están listos para ser analizados. ¡Felicidades, construiste tu primera arquitectura en la nube!
