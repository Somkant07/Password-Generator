import string
import random

def generate_random_string(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    
    password = ""

    for i in range(length):
        password += random.choice(chars)

    return password

length = int(input("enter password length : "))
password = generate_random_string(length)
print("Generated password:", password)