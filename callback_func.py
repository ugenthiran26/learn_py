def button_cick(callback):
    print("Button Clicked")
    callback()

def show_message():
    print("Hello, this is a callback function!")

button_cick(show_message)