user_name = input("Enter your username (5 to 15 characters): ")
password = input("Enter password: ")

# Username check: length 5-15 aur koi space nahi
if 5 <= len(user_name) <= 15 and " " not in user_name:
    print("Username is Valid")
else:
    print("Username is Invalid")

# Password check: length >= 8, sirf digits na ho, space na ho, aur kam se kam 1 special char ho
if len(password) >= 8 and not password.isdigit() and " " not in password and not password.isalnum():
    print("Password is Valid")
else:
    print("Password is Invalid")                 