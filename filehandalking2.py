import csv

with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age", "city"])
    writer.writerow(["Ali", 25, "Lahore"])
    writer.writerow(["Sara", 22, "Karachi"])
    writer.writerow(["Ahmed", 30, "Islamabad"])

with open("people.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], row["age"], row["city"])