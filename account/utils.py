import string
import secrets

def generate_unique_id(length=12):
    characters = string.ascii_uppercase + string.ascii_lowercase + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(characters) for _ in range(length))


from mega import Mega

mega = Mega()

def upload_to_mega(file_path):
    m = mega.login("aknov202005@gmail.com", "63@&Ajayraj")

    uploaded_file = m.upload(file_path)

    link = m.get_upload_link(uploaded_file)

    return link