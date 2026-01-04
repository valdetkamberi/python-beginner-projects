import random
import string


chars = string.ascii_letters + string.digits + string.punctuation

while True:
    try:
        length = int(input("How long do you want your password: "))
        if length < 8:
            # Use the if function to make sure the password isnt to short
            print("Password should be 8 or more characters")
            continue
            # Retry input until a valid password length is provided
        break
    except ValueError:
        # Except is used to make sure the code doesnt crash
        print("Enter a number")
        continue

password = ""
for _ in range(length):
    password += random.choice(chars)
print(f"Your generated password is {password}")