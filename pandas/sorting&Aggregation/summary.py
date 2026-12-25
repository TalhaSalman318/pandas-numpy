import pandas as pd 

data = {
    "Name": ["John", "Shees", "Bob", "Talha", ],
    "Age": [25, None, 22, 28],
    "Salary": [50000, 40000, 70000, 80000 ]
    }

df = pd.DataFrame(data)

avg_salary = df["Salary"].mean()
print("Average Salary:", avg_salary)