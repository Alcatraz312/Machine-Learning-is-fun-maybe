import pandas as pd 
import numpy as np 

df = pd.DataFrame({'col1':[1,2,3,4],'col2':[444,555,666,444],'col3':['abc','def','ghi','xyz']})

print(df.head())

print(df["col2"].unique())   #to get unique values

print(df["col2"].nunique())

print(df['col2'].value_counts())

print(df[(df["col2"] > 2) & (df['col2'] == 444)])

print(df["col3"].apply(len))

print(df.columns)

print(df.index)

print(df.sort_values("col2"))

print(df.isnull())

