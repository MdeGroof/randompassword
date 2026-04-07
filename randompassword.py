## Random password generator
## Takes int for password length
import secrets
import string
import sys

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python script.py <length>")
        sys.exit(1)

    length = int(sys.argv[1])
    print(generate_password(length))
