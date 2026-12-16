def email_builder(domain):
    def email(username):
        return f"{username}@{domain}"
    return email

gmail = email_builder("gmail.com")
yahoo = email_builder("yahoo.com")
outlook = email_builder("outlook.com")

print(gmail("ugenthiran26tvl"))