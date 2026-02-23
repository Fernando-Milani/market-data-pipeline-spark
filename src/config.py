"""
Configuração central do projeto.

Responsável por inicializar a SparkSession e definir configurações globais
do ambiente Spark, nome da aplicação e parâmetros de execução
"""

from pyspark.sql import SparkSession


def get_spark_session():
    return SparkSession.builder \
        .appName("Market Data Pipeline") \
        .master("local[*]") \
        .getOrCreate()