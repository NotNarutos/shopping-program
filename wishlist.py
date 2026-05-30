print("ADD TO WISHLIST HERE:")    
import csv
with open("wishlist.csv", "w", newline="") as f:
    a="yes"
    while a.lower() == "yes":
        n=input("Enter product id to add to wishlist: ")
        found = False
        with open("products.csv", "r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0] == n:
                    print("\nProduct added to wishlist successfully!")
                    found = True
                else:
                    print("\nProduct not found.")
                    break

