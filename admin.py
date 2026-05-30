import csv

import os
def view():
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
    f.seek(0, os.SEEK_END)
    if f.tell() == 0:
        csv.writer(f).writerow(["Product ID","Product Name", "Category", "Price", "stock"])

with open("customers.csv", "w", newline="") as f:
    csv.writer(f).writerow(["Customer ID", "Name", "Phone Number"])
x="yes"
while x=="yes":
    print("\nWELCOME TO _______ STORE")
    print("\n================================")
    print("\n1. View Products")
    print("\n2. Add Product")
    print("\n3. Search Product")
    print("\n4. Update Stock")
    print("\n5. Delete Product")
    print("\n6. Ban a Customer")
    print("\n7. Exit")
    print("\n================================")
    choice = input("Enter your choice (1-7): ")

#choice 1
    if choice == "1":
        view()
#choice 2
    elif choice == "2":
        if os.path.getsize("products.csv") == 0:
            with open("products.csv", "w", newline="") as f:
                csv.writer(f).writerow(["Product ID","Product Name", "Category", "Price", "stock"])
        else:
           import products
           view()
       
#choice 3
    elif choice == "3":

        search = input("Enter product name to search: ")
        with open("products.csv", "r") as f:
            reader = csv.reader(f)
            next(reader)  # Skip header
            found = False
            for row in reader:
                if row[0].lower() == search.lower():
                    print("\nProduct found:", row)
                    found = True
                    break
            if found == False:
                print("\nProduct not found.")
#choice 4
    elif choice == "4":
        view()
        update_name = input("Enter product name to update stock: ").strip()
        if update_name == "":
            print("\nProduct name cannot be empty.")
            update_name = input("Enter product name to update stock: ").strip()
            continue
        new_stock = int(input("Enter new stock quantity: "))
        if new_stock < 0:
            print("\nStock quantity cannot be negative.")
            new_stock = int(input("Enter new stock quantity: "))
            continue
        products = []
        found = False
        with open("products.csv", "r", newline="") as f:
            reader = csv.reader(f)
            headers = next(reader, None)
            if headers:
                products.append(headers)
            for row in reader:
                if len(row) >= 4 and row[0].lower() == update_name.lower():
                    print("\nCurrent stock:", row[3])
                    row[3] = str(new_stock)
                    found = True
                products.append(row)
        if not found:
            print("\nProduct not found.")
        else:
            with open("products.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerows(products)
            print("\nStock updated successfully.")
#choice 5
    elif choice == "5":
        view()
        delete_name = input("Enter product id to delete: ").strip()
        products = []
        found = False
        with open("products.csv", "r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if not row:
                    continue
                if row[0].lower() == delete_name.lower():
                    found = True
                    continue
                products.append(row)
        with open("products.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(products)
        if found:
            print("\nProduct deleted successfully.")
        else:
           print("\nProduct not found.")
#choice 6
    elif choice == "6":
        with open("login.csv", "r", newline="") as f:
            reader = csv.reader(f)
            next(reader)  # Skip header
            customers = list(reader)
        ban = input("Enter Customer ID to ban: ").strip()
        found = False
        for row in customers:
            if len(row) == 0:
                continue
            if row[0].strip() == ban:
                found = True
                break
        if found == False:
            print("\nCustomer ID not found.")
        else:
            with open("banned_customers.csv", "a", newline="") as f:
                writer = csv.writer(f)
                if f.tell() == 0:  # Only write header if file is empty
                    writer.writerow(["Customer ID"])
                writer.writerow([ban])
                with open("login.csv", "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["ID", "Username", "pw"])
                    for row in customers:
                        if len(row) == 0:
                            continue
                        if row[0].strip() != ban:
                            writer.writerow(row)

            print("\nCustomer banned successfully.")
#choice 7
    elif choice == "7":
        x="no"
        print("\nGOING BACK TO THE LOBBY...")
        import main
    else:
        print("\nInvalid choice. Please enter a number between 1 and 7.")
    

