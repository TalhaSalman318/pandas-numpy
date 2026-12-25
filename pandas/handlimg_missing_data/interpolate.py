# interpolate() methond is used to fill the missing values in the dataframe using linear interpolation method.
# ye trend follow krta hai 10 , 20 , --, 40 ,50  hein to ye missing value ko 30 se fill kr dega. 

import pandas as pd

data ={
"Name": ["John","Shees", "Bob" , "Talha" ,  "Ali" , "Ahmed" , "Hassan" , "Hussain" , "Zain" , "Zeeshan"],
"Age": [25, None, 22 , 28 , 35 , 40 , 45 , 50 , 55 , 60],
"Salary": [50000, 40000, 70000 , 80000 , 90000 , 100000 , 110000 , 120000 , 130000 , 140000],
"performance":[80, 99, 70 , 85 , 95 , 75 , 65 , 55 , 45 , 35],
"city": ["New York", "karchi", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"]
}
df = pd.DataFrame(data)
# liear , polynmail , time --> ye 3 important hein 
df["Age"] = df["Age"].interpolate(method="time")
print(df)

""""
1 timer series data 
2 numeric data with trends 
3 avoid dropping rows
"""""
