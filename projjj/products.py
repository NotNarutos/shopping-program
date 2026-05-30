products = []
import csv
with open("products.csv", "a", newline="") as f:
    writer = csv.writer(f)
    ans = "yes"
    while ans == "yes":
        p_id = input("Enter product ID: ").strip()

        if p_id.strip() == "":
            print("Product ID cannot be empty.")
            continue
        with open("products.csv", "r", newline="") as f_read:
            for p in list(csv.reader(f_read)):
                if p[0] == p_id:
                    print("Product ID already exists. Please enter a unique ID.")
                    p_id = input("Enter product ID: ").strip()
                    continue

        name = input("Enter product name: ")

        if name.strip() == "":
            print("Product name cannot be empty.")
            continue

        if name.isdigit():
            print("Product name cannot be a number.")
            continue

        category = input("Enter product category: ")

        if category.strip() == "":
            print("Product category cannot be empty.")
            continue

        if category.isdigit():
            print("Product category cannot be a number.")
            continue

        price = input("Enter product price: ")

        if price.isalpha():
            print("Product price cannot be a word.")
            continue

        price = float(price)

        if price < 0:
            print("Product price cannot be negative.")
            continue

        if price == 0:
            print("Product price cannot be zero.")
            continue

        stock = input("Enter product stock: ")

        if stock.isalpha():
            print("Product stock cannot be a word.")
            continue

        stock = int(stock)

        if stock < 0:
            print("Product stock cannot be negative.")
            continue

        products.append([p_id, name, category, price, stock])

        ans = input("Do you want to add another product? (yes/no): ").strip().lower()
    for product in products:
        writer.writerow(product)
    print("Products added successfully!")