import pandas as pd 
import numpy as np

my_data = [10,20,30]
la_index = ["a","b","c"]
series = pd.Series(data = my_data, index = la_index )

print(series)

d = {
    "a" : 1,
    "b" : 2,
    "c" : 3
}

new_series = pd.Series(d)

print(new_series)
