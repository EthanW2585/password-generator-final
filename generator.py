import secrets
import string


def generate_password():
    characters = string.ascii_letters
    password = ""

    for i in range(16):
        password += secrets.choice(characters)

    return password


def main():
    print("Random Password Generator")
    print(generate_password())


if __name__ == "__main__":
    main()
