name = "ugenthiran mohanram"

name_initials = name.split()[0][0].upper() + name.split()[1][0].upper()

word_initials = "".join([word[0].upper() for word in name.split()])

print("Initials:", name_initials, "\nWord Initials:", word_initials)