import secrets
import string


def generate_password(length, include_numbers, include_symbols):
    if length < 4 or length > 256:
        raise ValueError("Password length must be between 4 and 256.")

    characters = string.ascii_letters

    if include_numbers:
        characters += string.digits

    if include_symbols:
        characters += "!@#$%^&*"

    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    return password


def read_integer(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Please enter a whole number.") from None


def read_yes_no(prompt):
    answer = input(prompt).strip().lower()

    if answer not in ("y", "n"):
        raise ValueError("Please enter y or n.")

    return answer == "y"


def main():
    print("Random Password Generator")

    try:
        length = read_integer("Enter password length: ")
        include_numbers = read_yes_no("Include numbers? (y/n): ")
        include_symbols = read_yes_no("Include special characters? (y/n): ")
        count = read_integer("How many passwords? (1-10): ")

        if count < 1 or count > 10:
            raise ValueError("You must generate between 1 and 10 passwords.")

        for i in range(count):
            print(f"{i + 1}. {generate_password(length, include_numbers, include_symbols)}")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()