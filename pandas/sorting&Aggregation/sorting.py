import pandas as pd

data = {
    "Name": ["John", "Shees", "Bob", "Talha", ],
    "Age": [25, None, 22, 28],
    "Salary": [50000, 40000, 70000, 80000 ]
    }

df = pd.DataFrame(data)
print("Sorted age in descending order")
# for single column
# df.sort_values(by="Age", ascending=False ,inplace=True) # agar ascending = True hoga to ascending order me sort karega aur agar ascending = False hoga to descending order me sort karega.  

# for multiple collumn 
df.sort_values(by=["Age", "Salary"], ascending=[False, False] ,inplace=True)

print(df)
