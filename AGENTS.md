# Agent Instructions

## Project Overview

This project is a Python command-line password generator.
It allows users to customize password length, include numbers
and special characters, and generate up to 10 passwords at once.

## Running the Program

Run the following command from the project directory:

```bash
python generator.py
```

## Running Tests

Install pytest:

```bash
python -m pip install pytest
```

Run the tests:

```bash
python -m pytest -v
```

## Project Structure

- generator.py: Main application and password generation functions.
- tests/test_generator.py: Automated tests.
- .github/workflows/tests.yml: GitHub Actions testing workflow.
- README.md: Project description and usage instructions.
- AGENTS.md: Instructions for future AI assistants.
- AI_USAGE.md: Documentation of AI assistance.
- .gitignore: Files and folders excluded from Git.

## Coding Conventions

- Use clear and descriptive variable and function names.
- Follow standard Python naming conventions.
- Use four spaces for indentation.
- Keep functions simple and readable.
- Test new functionality before committing changes.
- Write commit messages that clearly describe the changes made.

## Restrictions

- Do not replace the secrets module with the random module.
- Do not increase the maximum password count beyond 10
  without approval.
- Do not store generated passwords.
- Do not remove input validation.
- Do not remove or modify existing tests simply to make
  the test suite pass.
- Avoid adding unnecessary dependencies or features.
- Do not modify unrelated files. 