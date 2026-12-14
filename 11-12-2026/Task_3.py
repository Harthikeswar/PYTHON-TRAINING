import pandas as pd

data = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900
"""
with open("orders.csv", "w") as f:
    f.write(data)

df = pd.read_csv("orders.csv")

missing = df["amount"].isna().sum()
dups = df.duplicated().sum()
print(f"Missing: amount {missing} | Duplicates: {dups}")

df = df.drop_duplicates()
median = df["amount"].median()
df["amount"] = df["amount"].fillna(median)
print(f"Median used: {median}")

df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)

result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count"),
)
print(result)
