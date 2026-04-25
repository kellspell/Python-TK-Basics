import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title('Validation Example')
root.geometry('600x600')
root.configure(bg='#f0f0f0')

# Input Fields
entry = tk.Entry(root)
entry.pack(pady=10)

# Validate inputs
def validate_input():
    user_input = entry.get()
    if user_input.strip() == "":
        messagebox.showerror("Error: ", "Input cannot be Empty")
    else:
        messagebox.showinfo('Success:', f"You entered: {user_input}")

# Button
button = tk.Button(root, text='Submit', command=validate_input)
button.pack(padx=10)  


# run the application
root.mainloop()           