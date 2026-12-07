import numpy as np
import pandas as pd 

df = pd.DataFrame(data = np.arange(0,40).reshape(8,5), columns = ["A","B","C","D","E"])
print(df)

# bool_df = df > 20

# print(bool_df)

# print(df[bool_df])

# print(df["A"] > 20)

# print(df[df["A"] > 20])

# print(df[df["A"] > 30][["B","C"]])

# #to give multiple condition
# a = df[(df["A"] > 20) & (df["B"] > 20)]
# print(a)

# #for or conditions 
# b = df[(df["A"] > 20) | (df["B"] > 20)]

newind  = "ca oa da rt it rt re ad".split()
df["neww"] = newind

df.set_index("neww", inplace= True)

