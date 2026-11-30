correct_pin="1234"
Entered_pin=input("Enter your PIN: ")
while Entered_pin != correct_pin:
    print("Incorrect PIN. Please try again.")
    Entered_pin=input("Enter your PIN: ")
print("PIN accepted. You can now access your account.")
