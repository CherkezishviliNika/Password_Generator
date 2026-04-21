import random
import string

def generate_password(lenght):
    if lenght < 4:
        return "Password lenght should be at least 4 characters."
    
    
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    all_chars = lowercase + uppercase + digits + symbols
    for _ in range(lenght - 4):
        password.append(random.choice(all_chars))

    random.shuffle(password)

    return ''.join(password)

def main():
    print("=== Password Generator ===")

    
    try:
        length = int(input("Enter password length: "))
        password = generate_password(length)
        print(f"\n🔐 Generated Password: {password}")
    except ValueError:
        print("⚠ Please enter a valid number.")


main()