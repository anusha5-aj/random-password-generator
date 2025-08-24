import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        num_letters = int(entry_letters.get())
        num_digits = int(entry_digits.get())
        num_symbols = int(entry_symbols.get())

        letters = string.ascii_letters
        digits = string.digits
        symbols = "!@#$%^&*()_+=-[]{}"

        password_chars = []

        for _ in range(num_letters):
            password_chars.append(random.choice(letters))
        for _ in range(num_digits):
            password_chars.append(random.choice(digits))
        for _ in range(num_symbols):
            password_chars.append(random.choice(symbols))

        random.shuffle(password_chars)
        final_password = ''.join(password_chars)

        result_label.config(text="Generated Password: " + final_password)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers only.")

# Create GUI window
root = tk.Tk()
root.title("Password Generator")

# Labels and Entries
tk.Label(root, text="Enter number of letters:").pack(pady=5)
entry_letters = tk.Entry(root)
entry_letters.pack()

tk.Label(root, text="Enter number of digits:").pack(pady=5)
entry_digits = tk.Entry(root)
entry_digits.pack()

tk.Label(root, text="Enter number of symbols:").pack(pady=5)
entry_symbols = tk.Entry(root)
entry_symbols.pack()

# Generate Button
tk.Button(root, text="Generate Password", command=generate_password).pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", fg="blue")
result_label.pack(pady=10)

# Start GUI loop
root.mainloop()