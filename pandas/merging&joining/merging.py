import pandas as pd

df_customers = pd.DataFrame({
    "CustomerID": [1, 2, 3],
    "CustomerName": ["John", "Alice", "Bob",],
     })

df_orders = pd.DataFrame({
    "OrderID": [101, 102, 103],
    "CustomerID": [1, 2, 6],
    "OrderAmount": [250, 150, 300]
})
df_merged = pd.merge(df_customers, df_orders, on="CustomerID", how="right")
print(df_merged)