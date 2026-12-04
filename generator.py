import secrets
import string


def generate_password(length):
    characters = string.ascii_letters
    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    return password


def main():
    print("Random Password Generator")
    length = int(input("Enter password length: "))
    print(generate_password(length))


if __name__ == "__main__":
    main()