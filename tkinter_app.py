import tkinter as tk

root = tk.Tk()
root.title("My first tkinter app")
root.geometry("300x200")

label = tk.Label(root, text="Hello, Tkinter!", font=("Arial", 16))
label.pack(pady=20)

def onclick():
    label.config(text="Button Clicked!")

button = tk.Button(root, text="Click Me", command=onclick)
button.pack(pady=10)

root.mainloop()