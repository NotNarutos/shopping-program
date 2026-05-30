import csv
print("CARTIFY CONTENTS:")
p_id = input("Enter the product ID: ").strip()
qty = int(input("Enter the quantity: ").strip())
if qty<=0:
    print("Quantity cannot be negative or zero.")
else:
    with open("products.csv", "r", newline="") as f:
        reader = csv.reader(f)
        next(reader)  
        found = False
        from user import r_id
        c_id = r_id
        for row in reader:
            if row[0].strip() == p_id:
                found = True
                price = float(row[3].strip())
                stock = int(row[4].strip())
                if qty > stock:
                    print("Not enough stock available.")
                else:
                    with open(str(c_id) + ".csv", "a", newline="") as s:
                        writer = csv.writer(s)
                        writer.writerow([row[1].strip(), price, qty])
                    print("PRODUCT ADDED TO CART!")
                break
        if found==False:
            print("Product ID not found.")
import a_login
