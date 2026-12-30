#login page
print ("welcome to login")

username = input("Enter username: ").strip()
    # getpass hides the password as you type in the terminal
    password = getpass.getpass("Enter password: ")

    if username in users and users[username] == password:
        print(f"Login successful! Welcome, {username}.")
    else:
        print("Invalid username or password.")
print ("welcome")
