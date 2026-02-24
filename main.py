"""
Ponto de entrada do pipeline de dados.
Orquestra as etapas de ingestão, transformação
e carregamento, executando o fluxo completo do Data lake financeiro
"""
import os
from dotenv import load_dotenv
from src.config import get_spark_session
from src.extract import fetch_stock_data, json_to_spark
#---------------------------------------------
load_dotenv()

print("API KEY:", os.getenv("ALPHA_VANTAGE_API_KEY"))
# https://www.alphavantage.co/support/#api-key
API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
SYMBOL = "PETR4.SA"

def main():
    spark = get_spark_session()

    raw_json = fetch_stock_data(API_KEY, SYMBOL)
    print("RAW JSON:", raw_json)
    print("Quantidade de registros:", len(raw_json))
    df_raw = json_to_spark(spark, raw_json)

    df_raw.show(5)

    df_raw.write \
    .mode("overwrite") \
    .parquet("data/bronze/petr4")

    spark.stop()

#---------------------------------------------
if __name__ == "__main__":
    main()