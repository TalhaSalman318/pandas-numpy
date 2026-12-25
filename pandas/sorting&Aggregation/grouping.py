import pandas as pd

data = {
    "Name": ["John", "Shees", "Bob", "Talha", "samad" , "wali" , "ali" , "hassan" , "hussain" , "zeeshan"],
    "Age": [25,22, 22, 28 , 35 , 40 , 45 , 50 , 55 , 60],
    "Salary": [50000, 40000, 40000, 80000 , 190000 , 100000 , 110000 , 280000 , 330000 , 240000 ]
    }
df = pd.DataFrame(data)

# grouped = df.groupby("Age")["Salary"].sum()  #sinle column grouping
grouped = df.groupby(["Age", "Name"])["Salary"].sum() # multiple column grouping
print(grouped)