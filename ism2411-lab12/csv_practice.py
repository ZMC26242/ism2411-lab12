# ISM2411 Lab 12 - Read a Sales CSV, Write a Cleaned Report
# Reflection Questions
#
# 1. Both Python and Excel can be used to extract, transform, and
# organize data. Python is more useful for automating repetitive
# tasks and processing large datasets without manual intervention.
# Excel, however, makes it easier to visually inspect data, make
# quick adjustments, and create charts without writing code.
#
# 2. A business could use an append-mode log file to record its
# daily sales revenue and track when sales reports were generated.
# Append mode is useful because it preserves previous records
# while adding new entries, allowing the business to maintain
# a historical record without overwriting existing information.
import csv

# Exercise 1 - Verify CSV file

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    header = next(reader)
    rows = list(reader)

    print("Header:", header)
    print("Data rows:", len(rows))
# Exercise 2 - Read and print raw rows

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
# Exercise 3 - Skip the header

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("Header:", header)

    for row in reader:
        print(row)
# Exercise 4 - Compute totals

total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        total = price * quantity
        total_revenue += total

        print(f"{product}: {quantity} units × ${price:.2f} = ${total:.2f}")

print(f"Total revenue: ${total_revenue:.2f}")
# Exercise 5 - Filter and write

original_count = 0
written_count = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)

    with open("data/cleaned.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            original_count += 1

            product = row[0]
            price = float(row[1])
            quantity = int(row[2])
            total = price * quantity

            if total > 100:
                writer.writerow([product, f"{price:.2f}", quantity, f"{total:.2f}"])
                written_count += 1

print(f"Rows written: {written_count} out of {original_count}")
# Exercise 6 - csv.DictReader

dict_total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        dict_total_revenue += total

        print(f"{product}: {quantity} units × ${price:.2f} = ${total:.2f}")

print(f"DictReader total revenue: ${dict_total_revenue:.2f}")
print(f"Totals match: {round(total_revenue, 2) == round(dict_total_revenue, 2)}")

# I would use csv.reader for simple files where column positions are known.
# I would use csv.DictReader for named columns because it improves readability.
# Exercise 7 - Sales summary by product

summary = {}

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        summary[product] = summary.get(product, 0) + total

print("Sales summary by product:")

for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")
# Exercise 8 - Append mode log

from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("data/run_log.txt", "a") as log:
    log.write(f"{timestamp} - Total revenue: ${total_revenue:.2f}\n")

print("Revenue recorded in run_log.txt")
