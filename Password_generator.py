import random
import string
def generate_password(length, use_uppercase, use_lowercase, use_digits, use_special):
    uppercase_chars = string.ascii_uppercase
    lowercase_chars = string.ascii_lowercase
    digit_chars = string.digits
    special_chars = string.punctuation

    character_pool = ""
    if use_uppercase:
        character_pool += uppercase_chars
    if use_lowercase:
        character_pool += lowercase_chars
    if use_digits:
        character_pool += digit_chars
    if use_special:
        character_pool += special_chars
    if not character_pool:
        return 
    if length <= 0:
        return 

    password = []

    if use_uppercase:
        password.append(random.choice(uppercase_chars))
    if use_lowercase:
        password.append(random.choice(lowercase_chars))
    if use_digits:
        password.append(random.choice(digit_chars))
    if use_special:
        password.append(random.choice(special_chars))
    remaining_length = length - len(password)
    for _ in range(remaining_length):
        password.append(random.choice(character_pool))
    random.shuffle(password)
    return "".join(password)
def main():
    """
    Main function to get user input and generate a password.
    """
    print("Welcome to the Password Generator!")
    while True:
        try:
            password_length = int(input("Enter the desired password length (e.g., 12): "))
            if password_length <= 0:
                print("Password length must be a positive number. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number for the length.")
    print("\nChoose character types to include (type 'yes' or 'no'):")
    include_uppercase = input("Include uppercase letters (A-Z)? ").lower() == 'yes'
    include_lowercase = input("Include lowercase letters (a-z)? ").lower() == 'yes'
    include_digits = input("Include numbers (0-9)? ").lower() == 'yes'
    include_special = input("Include special characters (!@#$%^&* etc.)? ").lower() == 'yes'
    if not (include_uppercase or include_lowercase or include_digits or include_special):
        print("You must select at least one character type. Please restart and choose 'yes' for at least one.")
        return 
    generated_pwd = generate_password(
        password_length,
        include_uppercase,
        include_lowercase,
        include_digits,
        include_special
    )
    print(f"\nYour Generated Password: {generated_pwd}")
if __name__ == "__main__":
    main()