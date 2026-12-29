passwords = {"Sandy": "1234", "Bob": "0000"}
username = input("enter username: ")
password = input("enter password: ")

if username not in passwords and password == passwords[username]:
    print(f"Access granted: {username}")
else:
    print(f"Denied: {username}")