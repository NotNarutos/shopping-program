import csv
print("CARTIFY CONTENTS:")
print("PRODUCT NAME | PRICE | QUANTITIY")
print("---------------------------------")
with open("cart.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    for row in reader:
        print(f"{row[0]} | {row[1]} | {row[2]}")
x=input("\nDO YOU WANT TO CHECKOUT(yes/no): ").lower()
if x == "yes":
    print("\nCHECKOUT SUCCESSFUL! THANK YOU FOR SHOPPING WITH US!")
    with open("cart.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Product Name", "Price", "Quantity"])
        import checkout
else:
    print("\nReturning to main menu...")
    import a_login