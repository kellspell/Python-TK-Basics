import csv
import os
import tkinter as tk
from tkinter import messagebox, ttk

# Global variables
EXPENSES_FILE = 'expenses.csv'



# Create the main window
root = tk.Tk()
root.title('Expenses Tracker App')
root.geometry('600x800')
root.configure(bg='#f0f4c3')

# Expenses List
expenses = []

# Load expenses from the file
def load_expenses():
    if os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                expenses.append(row)
                expenses_listbox.insert(tk.END, f"{row[0]} | ${row[1]} | {row[2]}")
                
# Save Expenses to CSV
def save_expenses():
    with open(EXPENSES_FILE, "w", newline='') as csvfile:
        writer = csv.writer(csvfile)
        for expense in expenses:
            writer.writerow(expense)
            

# Add a Expense
def add_expense():
    category = category_var.get()
    amount = amount_entry.get()
    description = description_entry.get()
    
    if not amount.isdigit() or not category or not description:
        messagebox.showerror("Invalid Input", "Please enter a valid details.")
        return
    expenses.append([category, amount, description])
    expenses_listbox.insert(tk.END, f"{category} | ${amount} | {description}")
    calculate_total()
    clear_inputs()
    save_expenses()
    
# Delete  Selected Expenses
def delete_expenses():
    selected = expenses_listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please Select a item to be Deleted")
        return
    index = selected[0]
    del expenses[index]
    expenses_listbox.delete(index) 
    calculate_total()
    clear_inputs()
    save_expenses()              
    
# Declare the clear_inputs() function
def clear_inputs():
    category_var.set("Select Category")
    amount_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END) 
    
# Calculate Total Expenses
def calculate_total():
    total = sum(float(expense[1]) for expense in expenses)
    total_label.config(text=f"Total Expenses: ${total:.2f}")
    

# Clear all Expenses
def clear_all():
    if messagebox.askyesno("Confirm", "Are you sure you want to clear all expenses?"):
        expenses.clear()
        expenses_listbox.delete(0, tk.END)
        calculate_total()
        save_expenses()
        
# GUI Layout
# Title label
title_label = tk.Label(root, text='Expenses Tracker', font=('Arial', 24), bg='#e3f2fd')
title_label.pack(pady=10)

# Input Frame
input_frame  = tk.Frame(root, bg='#e3f2fd')
input_frame.pack(pady=10)  

# Category Label
category_label = tk.Label(input_frame, text='Category', font=('Arial', 12), bg='#e3f2fd')
category_label.grid(row=0, column=0, padx=5, pady=5)
category_var = tk.StringVar(value='Select Category')
category_dropdown = ttk.Combobox(input_frame, textvariable=category_var, values=['Food', 'Transport', 'Rent', 'Utilities', 'Others'])
category_dropdown.grid(row=0, column=1, padx=5, pady=5)

# Amount
amount_label = tk.Label(input_frame, text='Amount($):', font=('Arial', 12), bg='#e3f2fd')
amount_label.grid(row=1, column=0, padx=5, pady=5)
amount_entry = tk.Entry(input_frame, font=('Arial', 12))
amount_entry.grid(row=1, column=1, padx=5, pady=5)

# Description
description_label = tk.Label(input_frame, text='Description', font=('Arial', 12), bg='#e3f2fd')
description_label.grid(row=2, column=0, padx=5, pady=5)
description_entry = tk.Entry(input_frame, font=('Arial', 12))
description_entry.grid(row=2, column=1, padx=5, pady=5)

# Buttons Frame
bt_frame = tk.Frame(root, bg='#e3f2fd')
bt_frame.pack(pady=10)


add_button = tk.Button(bt_frame, text='Add Expenses', command=add_expense,font=('Arial', 12), bg='#4caf50', fg='white' ) 
add_button.grid(row=0, column=0, padx=5)

delete_button = tk.Button(bt_frame, text='Delete Expenses', command=delete_expenses,font=('Arial', 12), bg='#f44336', fg='white' ) 
delete_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(bt_frame, text='Clear Expenses', command=clear_all,font=('Arial', 12), bg='#607d8b', fg='white' ) 
clear_button.grid(row=0, column=2, padx=5)

# Task ListBox with Scrollbar
frame = tk.Frame(root)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

expenses_listbox = tk.Listbox(frame, width=50, height=15, yscrollcommand=scrollbar.set,font=('Arial', 12))
expenses_listbox.pack(pady=10)

scrollbar.config(command=expenses_listbox.yview)

# Total Label
total_label = tk.Label(root, text='Total Expenses: $0.00', font=('Arial', 12), bg='#e3f2fd')
total_label.pack(pady=5)

# Load previous data
load_expenses()
calculate_total()

# Exit Button
exit_bt = tk.Button(root, text='Exit', command=root.destroy, font=('Arial', 12), bg='#d32f2f', fg='white' )
exit_bt.pack(pady=10)                   
                



# run the application
root.mainloop()