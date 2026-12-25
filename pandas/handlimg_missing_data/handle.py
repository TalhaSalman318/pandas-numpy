# dropna(axis = 0 , inplace = True)  -----> syntax to remove rows with missing values from the dataframe
# dropna(axis = 1 , inplace = True)  -----> syntax to remove columns with missing values from the dataframe

import pandas as pd

data ={
"Name": ["John", None, "Bob" , "Talha" ,  "Ali" , "Ahmed" , "Hassan" , "Hussain" , "Zain" , "Zeeshan"],
"Age": [25, None, 22 , 28 , 35 , 40 , 45 , 50 , 55 , 60],
"Salary": [50000, None, 70000 , 80000 , 90000 , 100000 , 110000 , 120000 , 130000 , 140000],
"performance":[80, None, 70 , 85 , 95 , 75 , 65 , 55 , 45 , 35],
"city": ["New York", None, "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"]
}
df = pd.DataFrame(data)

# df.dropna(inplace = True)  # removing rows with missing values from the dataframe
df.dropna(axis = 0, inplace = True)  # removing columns with missing values from the dataframe
print(df)