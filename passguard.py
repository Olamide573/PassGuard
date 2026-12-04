import getpass

def check_length(password):
    if len(password) >= 12:
        return 1
    else:
        return 0
    
def check_lowercase(password):
    for character in password:
        if character.islower():
            return 1
    return 0

def check_uppercase(password):
    for character in password:
        if character.isupper():
            return 1
    return 0

def check_digits(password):
    for character in password:
        if character.isdigit():
            return 1
    return 0
    

def check_symbols(password):
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?/"
    
    for characters in password:
        if characters in symbols:
            return 1
        
    return 0

password = "Hello@123456"

print("Length:", check_length(password))
print("Lowercase:", check_lowercase(password))
print("Uppercase:", check_uppercase(password))
print("Digits:", check_digits(password))
print("Symbols:", check_symbols(password))


def calculate_score(password):
    score = (
        check_length(password) +
        check_lowercase(password) +
        check_uppercase(password) +
        check_digits(password) +
        check_symbols(password)
    )
    
    return score

print("Total score:", calculate_score(password))