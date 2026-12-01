def profile(**kwargs):
    print("User Profile:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")
profile(name="Ugiee", age=22, city="Iceland")