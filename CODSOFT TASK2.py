import random
import string

def generate_password(length):
    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    # Combine all characters
    all_characters = lowercase + uppercase + digits + special

    # Ensure password has at least one of each type
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special)
    ]

    # Fill the remaining length
    for _ in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle to avoid predictable pattern
    random.shuffle(password)

    return "".join(password)

def main():
    print("Password Generator")

    try:
        length = int(input("Enter desired password length (minimum 4): "))

        if length < 4:
            print("Password length should be at least 4.")
            return

        password = generate_password(length)
        print(f"\nGenerated Password: {password}")

    except ValueError:
        print("Please enter a valid number.")

# Run program
main()