import random
import string


# Function to generate a random password
def generate_password(length):
    characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


# Function to generate a single password
def single_password():
    try:
        length = int(input("\nEnter password length: "))

        if length < 4:
            print("❌ Password length must be at least 4 characters.")
            return

        password = generate_password(length)

        print("\n🔐 Generated Password:")
        print(password)

    except ValueError:
        print("❌ Please enter a valid number.")


# Function to generate multiple passwords
def multiple_passwords():
    try:
        count = int(input("\nHow many passwords do you want to generate? "))
        length = int(input("Enter password length: "))

        if count <= 0 or length < 4:
            print("❌ Invalid input.")
            return

        print("\n🔐 Generated Passwords:\n")

        for i in range(1, count + 1):
            print(f"{i}. {generate_password(length)}")

    except ValueError:
        print("❌ Please enter valid numeric values.")


# Function to display password strength guide
def password_strength():
    print("\n========== PASSWORD STRENGTH GUIDE ==========")
    print("1 - 5   Characters : Weak 🔴")
    print("6 - 8   Characters : Medium 🟡")
    print("9 - 12  Characters : Strong 🟢")
    print("13+     Characters : Very Strong 🔒")
    print("=============================================")


# Main Program
while True:

    print("\n===================================")
    print("     RANDOM PASSWORD GENERATOR")
    print("===================================")
    print("1. Generate Password")
    print("2. Generate Multiple Passwords")
    print("3. Password Strength Guide")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        single_password()

    elif choice == "2":
        multiple_passwords()

    elif choice == "3":
        password_strength()

    elif choice == "4":
        print("\n👋 Thank you for using the Password Generator!")
        print("Have a great day!")
        break

    else:
        print("❌ Invalid choice! Please select between 1 and 4.")