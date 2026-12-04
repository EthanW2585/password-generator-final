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

    print(generate_password(length, include_numbers, include_symbols))


if __name__ == "__main__":
    main()