# Random Password Generator

## Description

This project is a Python command-line application that allows
users to generate random passwords based on their preferences.
Users can choose the length of their passwords, whether to
include numbers or special characters, and how many passwords
they want to generate.

The purpose of this program is to provide a simple and convenient
way to generate passwords without having to create them manually.

## Features

- Customizable password lengths from 4 to 256 characters
- Optional numbers and special characters
- Generate between 1 and 10 passwords at once
- Secure random generation using Python's secrets module
- Input validation and error handling

## Installation

1. Install Python 3.14.
2. Download or clone this GitHub repository.
3. Open the project folder in VS Code or a terminal.

The application does not require any external libraries to run.

## Usage

Run the following command from the project folder:

```bash
python generator.py
```

The program will ask the user to enter their preferred password
length, character options, and number of passwords.

## Examples

### Example 1: Letters only

Random Password Generator

Enter password length: 16

Include numbers? (y/n): n

Include special characters? (y/n): n

How many passwords? (1-10): 1

1. aKdLmPqRsTuVwXyZ

### Example 2: Multiple passwords

Random Password Generator

Enter password length: 12

Include numbers? (y/n): y

Include special characters? (y/n): y

How many passwords? (1-10): 3

1. aB3!kL7@mP2x
2. zT8#nQ4$rW6v
3. hJ2%fD9&cM5s

### Example 3: Invalid input

If the user attempts to generate more than 10 passwords,
the program displays the following error:

Error: You must generate between 1 and 10 passwords.

## Testing

Install pytest:

```bash
python -m pip install pytest
```

Run the automated tests:

```bash
python -m pytest -v
```

The project contains eight automated tests that cover password
length, character selection, and invalid password lengths.

GitHub Actions automatically runs these tests whenever changes
are pushed to the main branch.

## Known Limitations

- The program does not store generated passwords.
- Enabling numbers or symbols does not guarantee that they
  appear in every password.
- Short passwords are supported but are not recommended for
  actual accounts.
- The application operates entirely through the command line.

## Future Improvements

A potential future improvement would be to guarantee that
each selected character type appears in every generated password.