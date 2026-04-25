import tkinter as tk
from tkinter import messagebox
from tkinter import colorchooser

# Create the main window
root = tk.Tk()
root.title('Drawing Pad App')
root.geometry('600x600')
root.configure(bg='#f0f0f0')

# Setting default colors and thickiness
default_color = 'black'
default_thickiness = 2


# Create main canvas
canvas = tk.Canvas(root, width=500, height=400, bg='white', relief='ridge', bd=2)
canvas.pack(pady=20)

# Drawing Function
def draw(event):
    x, y = event.x, event.y
    canvas.create_oval(
        x - default_thickiness, y - default_thickiness,
        x + default_thickiness, y + default_thickiness,
        fill=default_color, outline=default_color
        
    )
    
def clear_canvas():
    canvas.delete('all')

# Change the colors
def change_colors():
    global default_color
    color = colorchooser.askcolor()[1]
    if color:
        default_color = color
        
# Change Thickiness color
def change_thickiness(value):
    global default_thickiness
    default_thickiness = int(value)
    
# Bind Drawing
canvas.bind('<B1- Motion>', draw)

# Control Panel
control_frame = tk.Frame(root, bg='#f0f0f0')
control_frame.pack(pady=10)

# Color Button
color_bt = tk.Button(control_frame, text='Choose Your color', command=change_colors, bg='#4CAF50', fg='black', font=('Arial', 10)) 
color_bt.grid(row=0, column=0, padx=10)

# Clear Button
clear_bt = tk.Button(control_frame, text='Clear Canvas', command=clear_canvas, bg='#f44336', fg='black', font=('Arial', 10))
clear_bt.grid(row=0, column=0, padx=10)

# Thickiness Conmtroll
thick_label = tk.Label(control_frame, text='Thickiness', bg='#f0f0f0', font=('Arial', 10) )
thick_label.grid(row=0, column=2, padx=10)

thick_slider = tk.Scale(control_frame, from_=1, to=10, orient='horizontal', command=change_thickiness, bg='#f0f0f0')
thick_slider.set(2)
thick_slider.grid(row=0, column=3, padx=10)
   
                    




# run the application
root.mainloop() 