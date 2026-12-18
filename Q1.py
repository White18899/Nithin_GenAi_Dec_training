user = input("Enter a username: ")

if user.strip() == "":
    print("Username must not contain only spaces.")
elif len(user) < 5:
    print("Username must contain at least 5 characters.")
elif user.strip().lower() == "admin":
    print("Username cannot be 'admin'.")
else:
    print("Valid username.")
