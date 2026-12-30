def divide(a,b):
    try: 
        return a/b
    except ZeroDivisionError:
        print("Error: Cannot divide by Zero")

