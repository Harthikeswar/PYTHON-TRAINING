import pandas as pd

orders_data = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900
"""
with open("orders.csv", "w") as f:
    f.write(orders_data)

df = pd.read_csv("orders.csv")
df = df.drop_duplicates()
df["amount"] = df["amount"].fillna(df["amount"].median())
df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)
orders = df

cust_data = """customer_id,name,city
101,Arun,Chennai
102,Priya,Mumbai
103,Rahul,Chennai
105,Divya,Bangalore
"""
with open("customers.csv", "w") as f:
    f.write(cust_data)
customers = pd.read_csv("customers.csv")

inner = pd.merge(orders, customers, on="customer_id", how="inner")
print(f"Inner join rows: {len(inner)} (customer 104 dropped)")
print(inner)

left = pd.merge(customers, orders, on="customer_id", how="left")
no_orders = left[left["order_id"].isna()]["name"]
print("No orders:", ", ".join(no_orders))

outer = pd.merge(orders, customers, on="customer_id", how="outer", indicator=True)
orphans = outer[outer["_merge"] == "left_only"]["customer_id"]
print("Order without customer: customer_id", ", ".join(map(str, orphans)))

feb = pd.DataFrame({
    "order_id": ["6", "7"],
    "customer_id": [101, 103],
    "amount": [200.0, 400.0],
})
all_orders = pd.concat([orders, feb], ignore_index=True)
result = all_orders.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count"),
)
print(result)

#inner: used when we only want recorsd tat exist in both tables, like orders with a known customer
#left: used to keep everything from main table and find gaps, such as customers eho never ordered
#outer: keep everything from both tables