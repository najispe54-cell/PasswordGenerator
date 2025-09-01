import string
import random

def generate_password(length=12):
    # Characters to use in password
    letters = string.ascii_letters    # a-z, A-Z
    digits = string.digits            # 0-9
    symbols = string.punctuation      # !@#$%^&*() etc.

    # Ensure password has at least one of each
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password length
    if length < 3:
        length = 3  # minimum length to include all types
    all_chars = letters + digits + symbols
    password += random.choices(all_chars, k=length-3)

    # Shuffle the password
    random.shuffle(password)
    return ''.join(password)

# Main program
if __name__ == "__main__":
    length = int(input("Enter desired password length: "))
    new_password = generate_password(length)
    print("Generated Password:", new_password)


