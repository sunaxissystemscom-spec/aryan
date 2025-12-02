class BlacklistCheckValidator:
    BLACKLIST=["password","123456","test","admin123"]
    def validate(self, pwd):
        if pwd.lower() in self.BLACKLIST:
            return "Password is too common"
