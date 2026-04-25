import tkinter as tk

# Create the main window
root = tk.Tk()
root.title('My First GUI app')
root.geometry('500x500')


# Add widgets, labels, and Buttons
label = tk.Label(root, text='Enter your name: ', font=('Arial',15), bg='#f0f0f0')
label.pack(pady=10) # Automatically add padding to the window

# Add a simgle line text field
entry = tk.Entry(root, width=20)
entry.pack(pady=10)

# Create a on click function
def on_click():
    text = entry.get()
    label.config(text=f'Hello, {text}!')
    
def clear():
    entry.delete(0, tk.END)
        
    
# Create a button    
button = tk.Button(root, text='Click Me', command=on_click)
button.pack(pady=10)

# Create a reset button    
button = tk.Button(root, text='Reset Me', command=clear)
button.pack(pady=10)

# run the application
root.mainloop()
