from pyspark.sql import SparkSession

def run():
    spark = SparkSession.builder.appName("CreditRisk").getOrCreate()

    df = spark.read.csv(
        "data/raw/german_credit_data.csv",
        header=True,
        inferSchema=True
    )

    return df