from pyspark.sql import SparkSession
#must set this env variable to avoid warnings
import os
os.environ['PYARROW_IGNORE_TIMEZONE'] = '1'
import pandas as pd
import pyspark.pandas as ps

#initialize spark session
spark = SparkSession.builder \
        .appName("Pandas Integration With Sparl") \
        .config("spark.sql.ansi.enabled", "false") \
        .config("spark.executorEnv.PYARROW_IGNORE_TIMEZONE", "1") \
        .getOrCreate()

#Create a pandas dataframe
pandas_df = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "name": ["Alice", "Bob", "Charlie", "Davod", "Emma"],
    "age": [25, 30, 35, 40, 45]
})

print("Pandas Dataframe:")
print(pandas_df)

#Convert Pandas Dataframe to Spark DataFrame
spark_df = spark.createDataFrame(pandas_df)

print("\nSchema of Spark DataFrame:")
spark_df.printSchema()

print("\nSpark DataFrame:")
spark_df.show()

#Perform transformation on Spark DataFrame
filtered_spark_df = spark_df.filter(spark_df.age > 30)
print("\nFiltered Spark Dataframe (age > 30)")
filtered_spark_df.show()

#Convert Spark DataFrame back to Pandas DataFrame
converted_pandas_df = filtered_spark_df.toPandas()
print("\Converted Pandas Dataframe:")
print(converted_pandas_df)

#Use pandas-on-spark for scalable Pandas operations
ps_df = ps.DataFrame(pandas_df)

#Perform a Pandas-like operation in Spark
print("\nUsing pandas-on-spark (incrementing age by 1):")
ps_df["age"] = ps_df["age"] + 1
print(ps_df)

#Convert pandas-on-spark DataFrame to Spark DataFrame
converted_spark_df = ps_df.to_spark()
print("\nConverted Spark DataFrame from pandas-on-Spark")
converted_spark_df.show()

#Stop Spark session
spark.stop()








