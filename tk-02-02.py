import tkinter as tk

# Create the main window
root = tk.Tk()
root.title('Button State Management')
root.geometry('500x500')

def toggle_button():
    if button['state'] == 'normal':
        button.config(state='disabled')
        toggle_btn.config(text='Enable Button')
    else:
        button.config(state='normal')
        toggle_btn.config(text='Disable Button')
        
# Creating Buttons
button = tk.Button(root, text='I am Activated ')
button.pack(pady=10)

toggle_btn = tk.Button(root, text='Disabled Button', command=toggle_button) 
toggle_btn.pack(pady=10)           


# run the application
root.mainloop()  