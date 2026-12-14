int_var = 100
float_var = 10.5
str_var = "python"
list_var = [1, 2, 3]
dict_var = {"name": "reddy", "age": 25}
set_var = {1, 2, 3}
tuple_var = (10,20,30)

print(int_var, type(int_var))
print(float_var, type(float_var))
print(str_var, type(str_var))
print(list_var, type(list_var))
print(dict_var, type(dict_var))
print(set_var, type(set_var))
print(tuple_var, type(tuple_var))

sales = [12000, 0, 8500, 15000, -200, 9800]

total = 0

for sale in sales:
    if sale <= 0:
        print("skipped invaild value",sale)
        continue
    total += sale
    print("added", sale, "total", total)

    if total > 30000:
        break

if total > 30000:
    print("target reached. stopped at", total)
elif total == 30000:
        print("target reached. stopped at", total)
else:
         print("target not reached. total is", total)








# sales = [12000, 0, 8500, 15000, -200, 9800]
# total = 0
# i = 0

# while i < len(sales):
#     x = sales[i]
#     i += 1

#     if x <= 0:
#         print("Skipped invalid value", x)
#         continue

#     total += x
#     print("Added", x, "total", total)

#     if total > 30000:
#         break

# if total > 30000:
#     print("Target reached. Stopped at", total)
# else:
#     print("Target not reached.")
