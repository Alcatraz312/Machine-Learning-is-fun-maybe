import numpy as np
import pandas as pd 
from numpy.random import randn 

df = pd.DataFrame(randn(5,4), index = ["A","B","C","D","e"], columns = ["W","X","Y","Z"])

print(df)

print(df["W"])
#or
print(df.W)

print(df[["W","Z"]])   #to get multiple columns

df["new"] = df["W"] + df["Z"]   #creates a new column which is the sum of the values of W and Z column

print(df)

print(df.drop("new", axis=1))

print(df.loc["A"])   #to get a row from the dataframe 

print(df.loc["A","X"])   #to get a value from a specific cell

print(df.loc[["A","B"],["W","Y"]])   #to get a subset of the dataframe

