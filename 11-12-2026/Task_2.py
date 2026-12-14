import pandas as pd
import numpy as np

data = """id,name,department,salary,city
1,Arun,Sales,30000,Chennai
2,Priya,HR,45000,Chennai
3,Rahul,IT,60000,Bangalore
4,Divya,IT,75000,Chennai
5,Karthik,Finance,90000,Mumbai
6,Meena,Sales,52000,Bangalore
7,Suresh,IT,68000,Chennai
8,Anitha,HR,48000,Mumbai
"""
with open("employees.csv", "w") as f:
    f.write(data)

df = pd.read_csv("employees.csv")

print(df.head())
df.info()
print(df.describe())

# head() shows the first 5 rows, so we can quickly check the data loaded correctly.
# info() shows the number of rows, each column's name and data type, and any missing values.
# describe() gives count, mean, min, max and quartiles for numeric columns like id and salary.

print(df["name"])
print(df[["name", "salary"]])

chennai = df.loc[df["city"] == "Chennai", "name"]
print("Chennai:", ", ".join(chennai))
print(df.iloc[0:3, 1:3])

high = df[df["salary"] > 50000]
print("Salary above 50000:", len(high), "employees")

it = df[df["department"] == "IT"]
print("IT department:", ", ".join(it["name"]), f"({len(it)}) employees")

arr = np.arange(24).reshape(2, 3, 4)
for i, s in enumerate(arr):
    print(f"Slice {i} shape:", s.shape)



