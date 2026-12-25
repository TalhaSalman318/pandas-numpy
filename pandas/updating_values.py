import pandas as pd

data ={
"Name": ["John", "Alice", "Bob" , "Talha" ,  "Ali" , "Ahmed" , "Hassan" , "Hussain" , "Zain" , "Zeeshan"],
"Age": [25, 30, 22 , 28 , 35 , 40 , 45 , 50 , 55 , 60],
"Salary": [50000, 60000, 70000 , 80000 , 90000 , 100000 , 110000 , 120000 , 130000 , 140000],
"performance":[80, 90, 70 , 85 , 95 , 75 , 65 , 55 , 45 , 35],
"city": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"]
}

df = pd.DataFrame(data)
# print(df)

# upadating values in the dataframe

# df.loc["row_index", "column_name"] = new_value ----> (Syntax to update a single value in the dataframe)
df.loc[0, "Age"] = 90
# print(df)


# incrementing values in the dataframe by 5%
df["Salary"] = df["Salary"] * 1.05
print(df)
