import random
import string

print("Password Generator")
print("------------------")

length = int(input("Enter password length: "))

print("\nChoose password complexity:")
print("1. Only letters")
print("2. Letters + numbers")
print("3. Letters + numbers + symbols")

choice = input("Enter your choice (1/2/3): ")

if choice == "1":
    characters = string.ascii_letters
elif choice == "2":
    characters = string.ascii_letters + string.digits
elif choice == "3":
    characters = string.ascii_letters + string.digits + string.punctuation
else:
    print("Invalid choice! Using letters + numbers + symbols.")
    characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for _ in range(length):
    password += random.choice(characters)

print("\nGenerated Password:", password)

