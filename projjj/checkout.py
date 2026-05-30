import csv
print("CHECKOUT")
print("Calculating total...")
total = 0.0
with open("cart.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)  
    for row in reader:
            price = float(row[1])
            quantity = int(row[2])
            print("Adding", row[0], "to total: $", price, "x", quantity)
            total += price * quantity
print("Total amount to be paid: $",total)
with open("login.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    for row in reader:
        print("Processing payment for user with id:",row[0],"and username", row[1])
        print("Delivering to:", row[4], row[5])

print("Thank you for your purchase!")
import a_login