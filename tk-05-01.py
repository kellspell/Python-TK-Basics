import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title('Validation Example')
root.geometry('600x600')
root.configure(bg='#f0f0f0')

# User credentials 
USERNAME = 'Bob',
PASSWORD = 'Bob123'  

# Labels
tk.Label(root, text='Username:').pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text='Password:').pack()
password_entry = tk.Entry(root, show='*')
password_entry.pack()

# Authentication Function
def login():
    username = username_entry.get()
    password = password_entry.get()
    if username == USERNAME and password == PASSWORD:
        messagebox.showinfo('Logging Successfully', 'Welcome Admin')
    else:
        messagebox.showerror('Login Failed, Ivalid password or username') 
        
# Login Button
login_btn = tk.Button(root, text='Login', command=login) 
login_btn.pack()   


    
# run the application
root.mainloop() 