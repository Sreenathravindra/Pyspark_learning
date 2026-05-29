
from pyspark.sql import  SparkSession

spark = SparkSession.builder.appName("Pyspark_quesitons").getOrCreate()

df_emp = spark.read.csv(r"C:\Users\user\Downloads\sql_practice_datasets\employees.csv", header= True, inferSchema=True)
df_dept = spark.read.csv(r"C:\Users\user\Downloads\sql_practice_datasets\departments.csv", header= True, inferSchema=True)

df_1 = df_emp.join(df_dept, on='department_id',how = 'left').filter(df_emp.department_id.isNull())
df_1.show()
