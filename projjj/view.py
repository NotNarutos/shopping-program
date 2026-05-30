import csv
import os
with open("products.csv", "r", newline="") as f:
    reader = csv.reader(f)
    headers = next(reader)
    if headers:
        print("\t\t\t".join(headers))
        print("-" * 80)
        for row in reader:
            print("\t\t\t\t".join(row))
    else:
        print("\nNo products found.")
with open("products.csv", "a+", newline="") as f:
    reader = csv.reader(f)  
    if os.path.getsize("products.csv") == 0:
        writer = csv.writer(f)
        writer.writerow(["Product ID","Product Name", "Category", "Price", "stock"])