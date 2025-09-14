from pyspark.sql import SparkSession
import pyspark.sql.functions as F
from pyspark.sql.types import *
import os

# Configurando a home do java e a home do spark.
#os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-17-openjdk-amd64"
os.environ["SPARK_HOME"] = os.path.expanduser("~/spark")
os.environ["PATH"] = os.path.expanduser("~/spark/bin") + ":" + os.environ["PATH"]

# Inicializa a sessão do Spark
spark = SparkSession.builder \
    .appName("KafkaStreamingTest") \
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.1,io.delta:delta-spark_2.13:4.0.0") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
    .getOrCreate()

#Todas as configurações são importantes. É necessário os Jars tanto do Kafka, quanto do Deltalake.

print("PySpark Consumer iniciado. Conectando ao Kafka...")

# Substitua estes caminhos para um local onde você tenha permissão de escrita
delta_table_path = "./delta-table/delta_table_kafka_teste"
checkpoint_path = "./delta-table/checkpoint_kafka_teste"

# Esquema do JSON que você está enviando
schema = StructType([
    StructField("conteudo", StringType(), True),
    StructField("timestamp", DoubleType(), True)
])

# Lê os dados do Kafka em modo de streaming
kafka_df = spark \
    .readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "meu_topico_de_teste") \
    .load()

# Processa o DataFrame
processed_df = kafka_df \
    .selectExpr("CAST(value AS STRING) as json_data") \
    .select(F.from_json(F.col("json_data"), schema).alias("data")) \
    .select("data.*")

# Escreve o resultado no Delta Lake
query = processed_df \
    .writeStream \
    .outputMode("append") \
    .format("delta") \
    .option("checkpointLocation", checkpoint_path) \
    .option("path", delta_table_path) \
    .start()

print("Esperando por dados do Kafka...")
# Espera a query terminar
query.awaitTermination()