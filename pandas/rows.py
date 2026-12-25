import pandas as pd

# read data from csv into a DataFrame
df = pd.read_csv('practice_structural_reference.csv' , encoding="latin1") ## for cvs file

print ("displaying the first 10 rows of the dataframe")
print (df.head())

print ("displaying the last 10 rows of the dataframe")
print (df.tail())

