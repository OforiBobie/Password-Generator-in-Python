import random
import string

def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length should be at least 4 characters.")

    # Define character pools
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    # Ensure password has at least one of each type
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols),
        random.choice(letters.upper())
    ]

    # Fill the rest of the password length
    all_chars = letters + digits + symbols
    password += random.choices(all_chars, k=length - len(password))

    # Shuffle to avoid predictable patterns
    random.shuffle(password)

    return ''.join(password)

# Example usage
print("Your random password is:", generate_password(16))