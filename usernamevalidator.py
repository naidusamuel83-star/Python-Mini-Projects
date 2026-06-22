username = input("Enter a username: ")
if len(username) >= 5 and " " not in username:
    print("Username is valid.")
else:
    print("Username is invalid. It must be at least 5 characters and contain no spaces.")