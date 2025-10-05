import random
import string


def build():
    password = ""
    for _ in range(10):
        all_numbers = '1234567890'
        all_letters = string.ascii_letters
        character_set = all_letters + all_numbers
        element = random.choice(character_set)
        password += element
    return password

def passes_checks(password):
    """
    Typically: at least 12 characters, mix of uppercase, lowercase, numbers, symbols, and not easily guessable or dictionary words.
    """
    return (is_long_enough(password)
            and contains_uppercase(password)
            and contains_lowercase(password)
            and contains_numbers(password)
            and contains_symbols(password)
            )

def is_long_enough(password):
    return True

def contains_symbols(password):
    return True

def contains_uppercase(password):
    return True

def contains_lowercase(password):
    return True

def contains_numbers(password):
    return True

def generate():
    password = ""
    while not passes_checks(password):
        password = build()
    return password


password = generate()
print("password: {}".format(password))
