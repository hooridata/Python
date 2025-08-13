import tkinter as tk
from tkinter import messagebox, colorchooser

def wish_birthday():
    name = entry.get()
    if name.strip() == "":
        messagebox.showwarning("Input Error", "Please enter a name!")
        return
    label.config(text=f"Happy Birthday, {name}! 🎉")
    messagebox.showinfo("Birthday Wish", f"Happy Birthday, {name}! 🎂")

def choose_bg():
    color = colorchooser.askcolor()[1]
    if color:
        root.config(bg=color)
        label.config(bg=color)
        entry.config(bg=color)
        button.config(bg=color)
        color_btn.config(bg=color)

root = tk.Tk()
root.title("Birthday Wisher (Advanced)")

label = tk.Label(root, text="Enter the birthday person's name:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

button = tk.Button(root, text="Wish Happy Birthday", command=wish_birthday, font=("Arial", 12))
button.pack(pady=10)

color_btn = tk.Button(root, text="Choose Background Color", command=choose_bg, font=("Arial", 10))
color_btn.pack(pady=5)

root.mainloop()