import csv
import random
def reg():
    import os

    with open("login.csv", "a", newline='') as f:
        writer = csv.writer(f)
        if os.stat("login.csv").st_size == 0:
            writer.writerow(["ID", "Username", "pw", "Phone Number","address","pincode"])

        username = input("Enter your username: ")
        pw = input("Enter your pw:  ")
        pw_cf = input("Confirm your pw: ")
        while pw != pw_cf:
            print("\npws do not match. Please try again.")
            pw = input("Enter your pw: ")
            pw_cf = input("Confirm your pw: ")
        ph_no = input("Enter your phone number: ")

        while ph_no.isdigit() == False or len(ph_no) != 10:
            print("\nInvalid phone number. Please enter a 10-digit number.")
            ph_no = input("Enter your phone number: ")
        add=input("Enter your address: ")
        pincode=input("Enter your area pincode: ")
        if pincode.isdigit() == False or len(pincode) != 6:
            print("\nInvalid pincode. Please enter a 6-digit number.")
            pincode = input("Enter your area pincode: ")

        print("\nRegistration successful!")

        r_id = random.randint(1000, 9999)

        print("\nYour user ID is:", r_id)

        writer.writerow([r_id, username, pw, ph_no])

def login():
    found = False
    while found == False:
        with open("login.csv", "r", newline='') as f:
            reader = csv.reader(f)

            header = next(reader, None)

            username = input("Enter your username: ")
            pw = input("Enter your pw: ")

            if header != ["ID", "Username", "pw", "Phone Number"]:
                print("\nNo users found. Please register first.")
                import user
            for row in reader:
                r_user = row[1].strip()
                r_pass = row[2].strip()
                r_id = row[0].strip()
                r_ph_no = row[3].strip()

                if r_user == username and r_pass == pw:
                    print(f"\nLogin successful! Welcome, {username}")
                    print("\nYour user ID is:", r_id)
                    print("\nYour phone number is:", len(r_ph_no)//2 * "*" + r_ph_no[-2:])

                    found = True

                    import a_login
                    break

            if found == False:
                print("\nInvalid username or pw. Please try again.")

print("\nWELCOME TO THE USER PORTAL OF CARTIFY!!!!")
print("\n================================")
print("\n1. Register")
print("\n2. Login")
print("\n3. Exit")
print("\n================================")

choice = input("Enter your choice (1-3): ")

if choice == "1":
    reg()
    import a_login

elif choice == "2":
    login()

elif choice == "3":
    print("\nExiting the program. Goodbye!")
    import main