import string
import secrets

def generate_unique_id(length=12):
    characters = string.ascii_uppercase + string.ascii_lowercase + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(characters) for _ in range(length))

