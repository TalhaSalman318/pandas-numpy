"""""
QUESTION :

hamien 1 case solve krna hai matlab hamare pass 2 
dataframe hein ek customer profile or dosra jisme transaction 
ki histories hein ab hamaragoal ye hai hamien merge method ka 
use krke sabse phely to customer id ky basis pr sary cutomers 
ko combine krlena hai dosra concatinate ka use krke ek naya cutomer 
record bana hai or usko save krlena hai 
"""


import pandas as pd

customer_data = {
    "Customer_ID": [101, 102, 103, 104],
    "Name": ["Ali", "Ahmed", "Talha", "Hassan"],
    "Age": [25, 30, 22, 28],
    "City": ["Karachi", "Lahore", "Islamabad", "Multan"]
}

df_customers = pd.DataFrame(customer_data)
print("Customer DataFrame:")
print(df_customers)

transaction_data = {
    "Customer_ID": [101, 102, 103, 101, 104, 102],
    "Transaction_ID": [1001, 1002, 1003, 1004, 1005, 1006],
    "Amount": [5000, 3000, 7000, 2000, 4500, 6000],
    "Transaction_Type": ["Debit", "Credit", "Debit", "Credit", "Debit", "Credit"]
}

new_customer = {
    "Customer_ID": [105],
    "Name": ["Usman"],
    "Age": [26],
    "City": ["Karachi"]
}

df_new_customer = pd.DataFrame(new_customer)

print(df_new_customer)

df_transactions = pd.DataFrame(transaction_data)
print("\nTransaction DataFrame:")
print(df_transactions)


print("\nMerged DataFrame (Right Join on Customer_ID):")
df_merged = pd.merge(df_customers, df_transactions , on="Customer_ID", how="inner")
print(df_merged)



# task 2 
df_concat = pd.concat([df_customers, df_new_customer], axis=0, ignore_index=True)
print("\nConcatenated DataFrame (Adding New Customer):")
print(df_concat)

df_concat.to_csv("customers.csv", index=False) # ye line se humne updated dataframe ko csv file me save kr diya hai