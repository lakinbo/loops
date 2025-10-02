# Password creator
# Build a password validation system that keeps asking until the user creates a valid password.

# 📋 Requirements
# Ask user to create a password
# Password must be at least 8 characters long
# Password must contain at least one number
# Keep asking until password meets requirements
# Print "Password accepted!" when valid
# Handle the validation gracefully (give helpful error messages)

print("Password Creator")
print("================")
min_password = 8

while True:
    password = input("Create a password: ")

    if len(password) < min_password:
        print("Password must be at least 8 characters")
        continue

    has_number = False
    for character in password:
        if character in "0123456789":
            has_number = True
            break
    if not has_number:
        print("Password must contain at least one number")
        continue

    # has_number = False
    # for character in password:
    #     if character.isdigit() == True:
    #         has_number = True
    #         break
    #     # if character.isdigit() ==False:
    #     #     print("Password must contain at least one number")
    #     #     continue
    #     if not has_number:
    #         print("Password must contain at least one number")
    #         continue

    print("Password Accepted!")
    break