print("ADD TO WISHLIST HERE:")    
import csv
import view
with open("wishlist.csv", "w", newline="") as f:
    a="yes"
    while a.lower() == "yes":
        import view

        n=input("Enter product id to add to wishlist: ")
        found = False
        with open("products.csv", "r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0] == n:
                    print("\nProduct added to wishlist successfully!")
                    found = True
            if found == False:
                print("\nProduct not found.")
        with open("wishlist.csv", "a", newline="") as f: 
            writer = csv.writer(f)
            with open("products.csv", "r", newline="") as pf:
                pr = csv.reader(pf)
                for prow in pr:
                    if prow[0] == n:
                        writer.writerow([prow[0], prow[1], prow[2], prow[3], prow[4]])
        a=input("Do you want to add more products to wishlist? (yes/no): ")
    else:
        print("\nYour wishlist has been updated.")
        print("press 1 to view your wishlist")
        print("press 2 to go back to main menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            with open("wishlist.csv", "r", newline="") as f:
                reader = csv.reader(f)
                print("\nYour Wishlist:")
                for row in reader:
                    print("\t\t\t".join(row))
            print("Returning to main menu...")
            import a_login
        elif choice == "2":
            import a_login
        else:
            print("\nInvalid choice. Returning to main menu.")
            import a_login
