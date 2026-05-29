import pyspark
from pyspark.sql import  SparkSession

spark = SparkSession.builder.appName("Pyspark_quesitons").getOrCreate()

df_emp = spark.read.csv(r"C:\Users\user\Downloads\sql_practice_datasets\employees.csv", header= True, inferSchema=True)
df_dept = spark.read.csv(r"C:\Users\user\Downloads\sql_practice_datasets\departments.csv", header= True, inferSchema=True)

# finding employess with their department names

df_emp_with_dept = df_emp.join(df_dept, df_emp.department_id == df_dept.department_id, how = 'inner' ).\
    select(df_emp.employee_id,df_emp.employee_name,df_dept.department_name)

df_emp_with_dept.show()