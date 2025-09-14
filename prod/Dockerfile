FROM bitnami/spark:4.0.0

FROM maven:3.9.5-amazoncorretto-17 AS build

# Define as variáveis de ambiente para as versões dos JARs
ENV SPARK_VERSION=4.0.0
ENV DELTA_LAKE_VERSION=4.0.0
ENV KAFKA_VERSION=3.7.0

# Cria um arquivo temporário pom.xml para o Maven
WORKDIR /usr/src/app
COPY pom.xml .

RUN mvn dependency:copy-dependencies -DoutputDirectory=./target/deps

FROM bitnami/spark:4.0.0

WORKDIR /opt/bitnami/spark/jars

# Copia os JARs resolvidos pelo Maven no estágio de build para a imagem final
COPY --from=build /usr/src/app/target/deps ./

# É possível também ignorar essas duas linhas e usar um volume no Script.
WORKDIR /app
COPY spark-example.py .

# Como executar esse arquivo:

# Modo 1:

# docker run -it --rm \
# -v $(pwd)/spark-example.py:/app/spark-example.py \
# job-spark \
# spark-submit /app/spark-example.py

# Modo 2 (Se não setar um volume no script):

# docker run -d --rm \
# job-spark \
# spark-submit /app/spark-example.py