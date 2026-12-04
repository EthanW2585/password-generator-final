import string
import pytest

from generator import generate_password


def test_password_length():
    password = generate_password(16, True, True)
    assert len(password) == 16


def test_custom_length():
    password = generate_password(24, True, True)
    assert len(password) == 24


def test_letters_only():
    password = generate_password(16, False, False)
    assert password.isalpha()


def test_no_numbers():
    password = generate_password(16, False, True)
    assert not any(char.isdigit() for char in password)


def test_no_symbols():
    password = generate_password(16, True, False)
    assert password.isalnum()


def test_allowed_characters():
    password = generate_password(32, True, True)
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    assert all(char in characters for char in password)


def test_invalid_short_length():
    with pytest.raises(ValueError):
        generate_password(3, True, True)


def test_invalid_long_length():
    with pytest.raises(ValueError):
        generate_password(257, True, True) 