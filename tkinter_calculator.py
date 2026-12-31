import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x200")

tk.Label(root, text="Enter the first number:").pack(pady=5)
num1_entry=tk.Entry(root)
num1_entry.pack(pady=5)

tk.Label(root, text="Enter the second number:").pack(pady=5)
num2_entry=tk.Entry(root)
num2_entry.pack(pady=5)

result_label=tk.Label(root, text="Result will appear here")
result_label.pack(pady=10)

def add_numbers():
    try:
        num1=float(num1_entry.get())
        num2=float(num2_entry.get())
        result=num1+num2
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Please enter valid numbers.")

def subtract_numbers():
    try:
        num1=float(num1_entry.get())
        num2=float(num2_entry.get())
        result=num1-num2
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Please enter valid numbers.")

def multiply_numbers():
    try:
        num1=float(num1_entry.get())
        num2=float(num2_entry.get())
        result=num1*num2
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Please enter valid numbers.")

def divide_numbers():
    try:
        num1=float(num1_entry.get())
        num2=float(num2_entry.get())
        if num2==0:
            result_label.config(text="Error: Division by zero is not allowed.")
        else:
            result=num1/num2
            result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Please enter valid numbers.")

tk.Button(root, text="Add", command=add_numbers).pack(pady=5)
tk.Button(root, text="Subtract", command=subtract_numbers).pack(pady=5)
tk.Button(root, text="Multiply", command=multiply_numbers).pack(pady=5)
tk.Button(root, text="Divide", command=divide_numbers).pack(pady=5)

root.mainloop()