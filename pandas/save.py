import pandas as pd

data ={
"Name": ["John", "Alice", "Bob"],
"Age": [25, 30, 22],
"city": ["New York", "Los Angeles", "Chicago"]
}

df = pd.DataFrame(data)
print(df)

# df.to_excel('output.xlxs', index=False)  
# df.to_excel('output.xlsx', index=False)  
df.to_json('output.json', index=False)  