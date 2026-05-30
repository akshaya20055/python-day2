def validate_password(password):
    if len(password) >= 8:
        return "Valid Password"

    else:
        return "Password must contain at least 8 characters"


password = input("Enter password: ")

print(validate_password(password))
