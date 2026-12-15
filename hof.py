def gmail(username, domain="gmail.com"):
    return f"{username}@{domain}"

def yahoo(username, domain="yahoo.com"):
    return f"{username}@{domain}"

def outlook(username, domain="outlook.com"):
    return f"{username}@{domain}"

def email_provider(provider, username):
    return provider(username)

print(email_provider(gmail, "kumar"))