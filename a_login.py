print("WELCOME!!!")
print("PLEASE SELECT AN OPTION:")
print("1. BROWSE PRODUCTS")
print("2. ADD TO CART")
print("3. VIEW CART")
print("4. ADD TO WISHLIST")
print("5. CHECKOUT")
print("6. LOGOUT")
print("7. EXIT TO MAIN MENU")
choice = input("Enter your choice (1-7): ")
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
    import checkout
elif choice == "6":
    print("\nLogging out...")
    import main
elif choice == "7":
    print("\nReturning to the main menu...")
    import main 