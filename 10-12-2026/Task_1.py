import csv
import json

names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]

with open("names.txt", "w") as f:
    for name in names:
        f.write(name + "\n")

with open("names.txt", "r") as f:
    for i, line in enumerate(f, start=1):
        print(f"{i}. {line.strip()}")

students = [
    {"name": "Arun", "marks": 56},
    {"name": "Priya", "marks": 75},
    {"name": "Rahul", "marks": 77},
    {"name": "Divya", "marks": 35},
    {"name": "Karthik", "marks": 65},
]

with open("students.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(students)

with open("students.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    above = [f"{row['name']} {row['marks']}" for row in reader if int(row["marks"]) > 60]

print("Above 60: " + " | ".join(above))

with open("students.json", "w") as f:
    json.dump(students, f, indent=2)

with open("students.json", "r") as f:
    loaded = json.load(f)

try:
    with open("missing.txt", "r") as f:
        f.read()
except FileNotFoundError:
    print("missing.txt -> File not found")