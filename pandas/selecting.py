import pandas as pd

data ={
"Name": ["John", "Alice", "Bob" , "Talha" ,  "Ali" , "Ahmed" , "Hassan" , "Hussain" , "Zain" , "Zeeshan"],
"Age": [25, 30, 22 , 28 , 35 , 40 , 45 , 50 , 55 , 60],
"Salary": [50000, 60000, 70000 , 80000 , 90000 , 100000 , 110000 , 120000 , 130000 , 140000],
"performance":[80, 90, 70 , 85 , 95 , 75 , 65 , 55 , 45 , 35],
"city": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"]
}

df = pd.DataFrame(data)

subset = df["Name"]
print(subset)

# selecting row in a single condition
filtered_df = df[df["Salary"] > 80000]
print(filtered_df)

# selecting row in a multiple conditions

m_filtered_df = df[(df["Salary"] > 60000) & (df["Salary"] < 90000)]

print(m_filtered_df)
