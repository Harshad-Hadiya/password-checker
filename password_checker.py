password = input("Enter your password: ")

length = len(password)

has_number = any(char.isdigit() for char in password)
has_alpha = any(char.isalpha() for char in password)
has_special = any(not char.isalnum() for char in password)

if length >= 8 and has_number and has_alpha and has_special:
    print("Strong Password 💪")
else:
    print("Weak Password ❌")
