admin_pw = "admin123"
print("\nWELCOME TO CARTIFY STORE!!!")
print("\nPLEASE SELECT AN OPTION:")
print("\n1. CUSTOMER PORTAL")
print("\n2. ADMIN PORTAL")
print("\n3. HELP")
print("\n4. Exit")
choice = input("Enter your choice (1-4): ")
if choice == "1":
    import user
elif choice == "2":
    x=input("Enter admin password: ")
    if x==admin_pw:
        print("\nLogin successful! Welcome, Admin.")
        import admin
    else:
        print("\nIncorrect password. Access denied.")
        print("\nReturning to the main menu...")
        import main
elif choice == "3":
    print("\nFor assistance, please contact our support team at support@_______store.com or call us at +91-1234567890.")
    import main
elif choice == "4":
    print("\nExiting the program....")
    print("\nTHANK YOU FOR VISITING _______ STORE.\nHOPE TO SEE YOU AGAIN.\nHAVE A GREAT DAY!")