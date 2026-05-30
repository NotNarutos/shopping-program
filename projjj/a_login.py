print("WELCOME!!!")
print("PLEASE SELECT AN OPTION:")
print("1. BROWSE PRODUCTS")
print("2. ADD TO CART")
print("3. VIEW CART")
print("4. CHECKOUT")
print("5. LOGOUT")
print("6. EXIT TO MAIN MENU")
choice = input("Enter your choice (1-6): ")
if choice == "1":
    import browse_products
elif choice == "2":
    import add_to_cart
elif choice == "3":
    import cart
elif choice == "4":
    import checkout
elif choice == "5":
    print("\nLogging out...")
    import user
elif choice == "6":
    print("\nEXITING TO MAIN MENU...")
    import main