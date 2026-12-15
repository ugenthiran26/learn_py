try:
    num = int(input("Enter the number:"))
    result = 10/num
except ValueError:
    print("Enter a valid number")
except ZeroDivisionError:
    print("Division by zero is not allowed")
else:
    print("The result is:", result)
finally:
    print("Execution completed")