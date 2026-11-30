# ISM2411 Lab 12 - Read a Sales CSV, Write a Cleaned Report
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