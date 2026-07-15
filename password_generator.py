import random
import string

def generate_password(length):
    characters = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def check_strength(password):
    length = len(password)
    if length < 6:
        return "Weak"
    elif length < 10:
        return "Medium"
    else:
        return "Strong"

print("🔐 Secure Password Generator 🔐")

try:
    length = int(input("Enter password length: "))
    
    if length <= 0:
        print("Length must be greater than zero.")
    else:
        pwd = generate_password(length)
        strength = check_strength(pwd)
        
        print("\nGenerated Password:", pwd)
        print("Password Strength:", strength)

except ValueError:
    print("Please enter a valid number.")

print("Hello")