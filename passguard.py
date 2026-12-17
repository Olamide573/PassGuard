import getpass
import math
import string
import re
import hashlib
import requests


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

def calculate_entropy(password):
    pool_size = 0
    
    if any(c.islower() for c in password):
        pool_size += 26
    if any(c.isupper() for c in password):
        pool_size += 26
    if any(c.isdigit() for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += len(string.punctuation)
        
    return len(password) * math.log2(pool_size) if pool_size else 0

def check_weak_patterns(password):
    patterns = ["qwerty", "1234", "asdf", "zxcv"]
    
    if any (p in password.lower() for p in patterns):
        return 1
    
    if re.search(r"(.)\1{2,}", password):
        return 1
    if re.search(r"(19|20)\d{2}", password):
        return 1
    
    return 0


def calculate_score(password):
    score = (
        check_length(password) +
        check_lowercase(password) +
        check_uppercase(password) +
        check_digits(password) +
        check_symbols(password)
    )
    
    if check_weak_patterns(password):
        score -= 1
        
    return max(score, 0)

password = getpass.getpass("Enter your password: ")
score = calculate_score(password)
print("Password Strength Score:", score,"/ 5")