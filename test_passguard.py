from passguard import *

def test_length():
    assert check_length("Hello@123456") == 1
    
def test_lowercase():
    assert check_lowercase("hello") == 1
    
def test_uppercase():
    assert check_uppercase("HELLO") == 1
    
def test_digits():
    assert check_digits("12345") == 1
    
def test_symbols():
    assert check_symbols("Hello@") == 1
    
def test_score():
    assert calculate_score("Hello@123456") == 4