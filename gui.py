import tkinter as tk

def on_click():
    label.config(text="Hello, " + entry.get() + "!")

root = tk.Tk()
root.title("Simple GUI")

label = tk.Label(root, text="Enter your name:")
label.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=5)

button = tk.Button(root, text="Greet", command=on_click)
button.pack(pady=10)

root.mainloop()