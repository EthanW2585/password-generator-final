import secrets
import string


def generate_password(length, include_numbers, include_symbols):
    characters = string.ascii_letters

    if include_numbers:
        characters += string.digits

    if include_symbols:
        characters += "!@#$%^&*"

    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    return password


def main():
    print("Random Password Generator")

    length = int(input("Enter password length: "))
    include_numbers = input("Include numbers? (y/n): ").lower() == "y"
    include_symbols = input("Include special characters? (y/n): ").lower() == "y"

    count = int(input("How many passwords? (1-10): "))

    if count < 1 or count > 10:
        print("You must generate between 1 and 10 passwords.")
        return

    for i in range(count):
        print(f"{i + 1}. {generate_password(length, include_numbers, include_symbols)}")


if __name__ == "__main__":
    main()