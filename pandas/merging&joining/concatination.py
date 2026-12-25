# concatination ka matlab hai dataset ko ek sath comine krna vertically ya horizontally 

import pandas as pd

df_Region1 = pd.DataFrame({
    "CustomerID": [1, 2, 3],
    "CustomerName": ["John", "Alice", "Bob",],
     })

df_Region2 = pd.DataFrame({
    "CustomerID": [5, 4, 6],
    "CustomerName": ["Talha", "samad", "wali",]
})

df_concat = pd.concat([df_Region1, df_Region2], axis=0, ignore_index= True) # axis=0 means vertically combine the dataframes
print(df_concat)
