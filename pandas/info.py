import pandas as pd

# read data from csv into a DataFrame
# df = pd.read_csv('practice_structural_reference.csv' , encoding="latin1") ## for cvs file

data ={
"Name": ["John", "Alice", "Bob"],
"Age": [25, 30, 22],
"city": ["New York", "Los Angeles", "Chicago"]
}

df = pd.DataFrame(data)


print ("displaying the info of the dataframe")
print (df.info())


