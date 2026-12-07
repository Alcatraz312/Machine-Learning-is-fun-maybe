import pandas as pd 
from sqlalchemy import create_engine

df = pd.read_csv("./Refactored_Py_DS_ML_Bootcamp-master/03-Python-for-Data-Analysis-Pandas/example")

df2 = pd.read_excel("./Refactored_Py_DS_ML_Bootcamp-master/03-Python-for-Data-Analysis-Pandas/Excel_Sample.xlsx", sheet_name="Sheet1")

varb = df.to_excel("Excel_Sample2.xlsx", sheet_name="Sheet2")

# data = pd.read_html()   #returns the list of different tables on the webpage

engine = create_engine("sqlite:///:memory:")
la_table = df.to_sql("my_table", con= engine)

sqldf = pd.read_sql("my_table", con= engine)
print(sqldf)



