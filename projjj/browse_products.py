import csv
def v_prod():
    with open("products.csv", "r", newline="") as f:
        reader = csv.reader(f)
        headers = next(reader)
        if headers:
            print("\t".join(headers))
            print("-" * 60)
            for row in reader:
                print("\t".join(row))
            x="yes" 
            while x.lower() == 'yes':
                import add_to_cart
                break
                x=input("WANT TO ADD ANY PRODUCT TO CART? (yes/no): ")
            a="yes"
            while a.lower() != "no":
                import wishlist
                break
                a=input("\nDo you want to add any product to wishlist? (yes/no): ")
        else:
            print("\nNo products found.")
    ans = input("\nDo you want to exit to main menu? (yes/no): ")
def s_prodt():
    search = input("Enter product name to search: ")
    with open("products.csv", "r") as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        found = False
        for row in reader:
            if row[1].lower() == search.lower():
                print("\nProduct found:", row)
                found = True
                break
                while ans.lower() == 'yes':
                    import add_to_cart
                    break
                    ans=input("WANT TO ADD ANY PRODUCT TO CART? (yes/no): ")
            a="yes"
            while a.lower() != "no":
                import wishlist
                break
                a=input("\nDo you want to add any product to wishlist? (yes/no): ")
        if found == False:
            print("\nProduct not found.")
    ans = input("\nDo you want to exit to main menu? (yes/no): ")
    if ans.lower() == "yes":
        import main
    else:
        s_prodt()

print("BROWSING PRODUCTS...")
print("\n================================")
print("\n1. View all products")
print("\n2. Search for a product")
print("\n3. Exit to main menu")
print("\n================================")
choice = input("Enter your choice (1-3): ")
ans = ""
while ans.lower() != "yes":
    if choice == "1":
        v_prod()
    elif choice == "2":
        s_prodt()
    elif choice == "3":
        print("\nExiting to main menu...")
        import a_login  
        break
    else:
        print("\nInvalid choice. Please try again.")
else:
    import browse_products