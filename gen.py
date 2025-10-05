def build():
    password = ""
    for _ in range(10):
        import string
        all_numbers = '1234567890'
        all_letters = string.ascii_letters
        character_set = all_letters + all_numbers
        import random
        element = random.choice(character_set)
        password += element
    return password

def passes_checks(password):
    return len(password) > 0

def generate():
    password = ""
    while not passes_checks(password):
        password = build()
    return password
        

password = generate()
print("password: {}".format(password))
