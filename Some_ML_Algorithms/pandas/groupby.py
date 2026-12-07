import pandas as pd 
import numpy as np

data = {'Company':['GOOG','GOOG','MSFT','MSFT','FB','FB'],
       'Person':['Sam','Charlie','Amy','Vanessa','Carl','Sarah'],
       'Sales':[200,120,340,124,243,350]}

df = pd.DataFrame(data)

print(df)

byComp = df.groupby("Company")

print(byComp["Sales"].mean())   #to calculate the mean 

# print(byComp.sum())    # to calculate the sum

# print(byComp["Sales"].std())        # to calculate the standard deviation

# print(byComp.count())

# print(byComp.max())

# print(df.groupby("Company").describe())

