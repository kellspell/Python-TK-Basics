import tkinter as tk

# Create the main window
root = tk.Tk()
root.title('My First GUI app')
root.geometry('500x500')


# Event handling 
def on_enter(event):
    button.config(text='Mouse_Over')

def on_leave(event):
    button.config(text='Mouse_Out')
    
# Create a button
button = tk.Button(root, text='Hover Me')
button.pack(padx=10)

# Bind Event
button.bind('<Enter>', on_enter)
button.bind('<Leave>', on_leave)            
    

    
# run the application
root.mainloop()    