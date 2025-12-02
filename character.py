import re
class CharacterCheckValidator:
    def validate(self, pwd):
        if not re.search(r'[A-Z]', pwd):
            return "Must contain uppercase letter"
        if not re.search(r'[0-9]', pwd):
            return "Must contain digit"
        if not re.search(r'[^A-Za-z0-9]', pwd):
            return "Must contain special character"
