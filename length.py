class LengthCheckValidator:
    def validate(self, pwd):
        if len(pwd) < 8:
            return "Password must be at least 8 characters"
