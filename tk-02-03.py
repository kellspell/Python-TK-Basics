import tkinter as tk

# Create the main window
root = tk.Tk()
root.title('Clck Counter App')
root.geometry('500x500')
root.configure(bg='#e3f2fd')

# Counter variable 
counter = 0

def increment_counter():
    global counter
    counter += 1
    counter_label.config(text=f'Clicks: {counter}')
    
def reset_counter():
    global counter
    counter = 0
    counter_label.config(text=f'Reset')    

# Label and Button
title_label = tk.Label(root, text='Click Counter', font=('Arial', 20), bg='#e3f2fd')
title_label.pack(pady=10)

# Label and Button
counter_label = tk.Label(root, text='Clicks: 0', font=('Arial', 16), bg='#e3f2fd')
counter_label.pack(pady=10)

button = tk.Button(root, text='Click Me', command=increment_counter) 
button.pack(pady=10) 

reset_button = tk.Button(root, text='Reset', command=reset_counter) 
reset_button.pack(pady=10) 

exit_button = tk.Button(root, text='Exit', command=root.destroy, font=('Arial', 16), bg='#e3f2fd') 
exit_button.pack(pady=10) 


# run the application
root.mainloop()  