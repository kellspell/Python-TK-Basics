import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title('BMI Calculator')
root.geometry('500x500')
root.configure(bg='#e3f2fd')
    

# Title Label
title_label = tk.Label(root, text='BMI Calculator', font=('Arial', 20), bg='#e3f2fd')
title_label.pack(pady=10)

# Weight Label
weight_label = tk.Label(root, text='Enter Your Weight', font=('Arial', 12), bg='#e3f2fd')
weight_label.pack(pady=10)
# Weight Input Field
weight_entry = tk.Entry(root, font=('Arial', 12), width=15)
weight_entry.pack(pady=5)

# Hight Label
hight_label = tk.Label(root, text='Enter Your Hight (m)', font=('Arial', 12), bg='#e3f2fd')
hight_label.pack(pady=10)
# Hight Input Field
hight_entry = tk.Entry(root, font=('Arial', 12), width=15)
hight_entry.pack(pady=5)


# Result Label
result_label = tk.Label(root, text='', font=('Arial', 14), bg='#e3f2fd')
result_label.pack(pady=20)


def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        hight = float(hight_entry.get())
        if weight <= 0 or hight <= 0:
            raise ValueError('Weight and hight must be positive numbers')
        bmi = weight / (hight ** 2)
        status = ""
        if bmi < 18.5:
            status = 'Underweight'
        elif 18.5 <= bmi < 24.9:
            status = 'Normal weight'
        elif 25 <= bmi <= 29.9:
            status = 'Overweight'
        else:
            status = 'Obesity'
            
        result_label.config(text=f'BMI: {bmi:.2f}\nStatus: {status}', fg='green')
    except ValueError:
        messagebox.showerror('Invalid Input', 'Please enter a valid number for weight and height')  
                                      
    
calculate_button = tk.Button(root, text="Calculate BMI", command=calculate_bmi, font=('Arial', 12), bg='#4caf50', fg='white')
calculate_button.pack(pady=10)


reset_button = tk.Button(root, text='Reset', command=lambda: [weight_entry.delete(0, tk.END), hight_entry.delete(0, tk.END), result_label.config(text='')],font=('Arial', 12), bg='#f44336', fg='white') 
reset_button.pack(pady=5)

# run the application
root.mainloop()    