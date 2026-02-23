"""
Camada de ingestão (Bronze).

Responsável por extrair dados brutos da fonte, csv, api, etc
e disponibilizá-los como DataFrame Spark, sem transformações
"""

import requests
import json
from pyspark.sql import SparkSession
#------------------------------------------------------------------
def fetch_stock_data(api_key: str, symbol: str):
    """
    Realiza requisição à API Alpha Vantage para obter dados históricos
    de uma ação específica.
    """
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": api_key,
        "outputsize": "compact"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()

    return response.json()



def json_to_spark(spark: SparkSession, data: dict):
    """
    Converte o JSON retornado pela API em DataFrame Spark.
    """
    time_series = data.get("Time Series (Daily)", {})
    rows = []

    for date, values in time_series.items():
        rows.append({
            "date": date,
            "open": float(values["1. open"]),
            "high": float(values["2. high"]),
            "low": float(values["3. low"]),
            "close": float(values["4. close"]),
            "volume": int(values["5. volume"])
        })

    return spark.createDataFrame(rows)