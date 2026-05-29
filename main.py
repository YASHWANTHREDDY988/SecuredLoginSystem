import hashlib

username = input("Enter Username: ")
password = input("Enter Password: ")

hashed_password = hashlib.sha256(password.encode()).hexdigest()

print("\nLogin Details")
print("Username:", username)
print("Encrypted Password:", hashed_password)