import csv
print("WELCOME TO CARTIFY STORE!!!")
print("PLEASE SELECT AN OPTION:")
print("1. BROWSE PRODUCTS")
print("2. ADD TO CART")
print("3. VIEW CART")
print("4. ADD TO WISHLIST")
print("5. VIEW WISHLIST")
print("6. CHECKOUT")
print("7. LOGOUT")
print("8. EXIT TO MAIN MENU")
choice = input("Enter your choice (1-8): ")
if choice == "1":
    import browse_products
elif choice == "2":
    import add_to_cart
elif choice == "3":
    import cart
elif choice == "4":
    import wishlist
elif choice == "5":
    print("\n")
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

elif choice == "6":
    print("\nProceeding to checkout...")
    import checkout
elif choice == "7":
    print("\nLogging out...")
    import user 
elif choice == "8":
    print("\nExiting to main menu...")
    import main