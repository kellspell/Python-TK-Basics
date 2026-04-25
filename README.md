# Python Tkinter Basics

A hands-on learning project covering the fundamentals of building desktop GUI applications with Python's `tkinter` library. Each file focuses on a specific concept, progressing from simple windows to complete mini-applications.

---

## Prerequisites

- Python 3.x
- `tkinter` is included with the standard Python installation (no extra install needed)

---

## Concepts Covered

### 1. Window & Widget Basics — `tk-01.py`
- Creating the main window with `tk.Tk()`
- Setting window title and size with `.title()` and `.geometry()`
- `Label` widget — display text with custom font and background color
- `Entry` widget — single-line text input field
- `Button` widget — trigger actions via `command=`
- `pack()` layout manager with `pady` for spacing
- Reading input with `entry.get()`
- Updating a label dynamically with `widget.config()`
- Clearing an entry field with `entry.delete(0, tk.END)`

### 2. Event Handling & Mouse Events — `tk-02.py`
- Binding events to widgets with `widget.bind()`
- Mouse hover events: `<Enter>` and `<Leave>`
- Dynamically changing button text on mouse events

### 3. Global Variables & Dynamic Updates — `tk-02-01.py`
- Using the `global` keyword inside callback functions
- Building a click counter that updates a label in real time

### 4. Button State Management — `tk-02-02.py`
- Enabling and disabling buttons with `state='normal'` / `state='disabled'`
- Toggle behavior between two buttons

### 5. Styled Counter App — `tk-02-03.py`
- Custom background colors on root and widgets with `bg=`
- Increment and reset counter logic
- Using `root.destroy` as the exit command

### 6. messagebox & Input Validation — `tk-03.py` / `tk-05.py`
- Importing and using `tkinter.messagebox`
- `messagebox.showerror()` for error feedback
- `messagebox.showinfo()` for success feedback
- `try/except` blocks for catching invalid numeric input
- `.strip()` to detect empty text fields
- Using `lambda` to chain multiple actions in a single button command

### 7. Login Form & Password Fields — `tk-05-01.py`
- Masked input with `Entry(show='*')`
- Simple credential validation logic
- Combining `showinfo` and `showerror` for authentication feedback

### 8. Canvas & Drawing App — `tk-04.py`
- `Canvas` widget for freehand drawing
- Binding mouse drag events with `<B1-Motion>`
- Drawing shapes with `canvas.create_oval()`
- Clearing the canvas with `canvas.delete('all')`
- `colorchooser.askcolor()` to open a color picker dialog
- `Scale` widget (slider) for adjustable brush thickness
- `Frame` widget for grouping controls
- `grid()` layout manager with `row`, `column`, and `padx`

### 9. Listbox & Scrollbar — `tk-06.py` (Todo List)
- `Listbox` widget for displaying a list of items
- `Scrollbar` linked to a `Listbox` via `yscrollcommand`
- Adding items with `listbox.insert(tk.END, ...)`
- Getting the selected item with `listbox.curselection()`
- Deleting single or all items from a `Listbox`
- Combining `Frame` + `grid()` for a button toolbar

### 10. ttk Widgets, CSV & Data Persistence — `tk-07.py` (Expenses Tracker)
- `ttk.Combobox` for a styled dropdown menu
- `tk.StringVar` for data binding with widgets
- Reading and writing CSV files with Python's `csv` module
- Checking for file existence with `os.path.exists()`
- `messagebox.askyesno()` for confirmation dialogs
- Calculating and displaying a running total
- Loading persisted data on app startup

---

## Project Files

| File | Topic | Description |
|------|-------|-------------|
| `tk-01.py` | Widgets & Layout | Hello world GUI — label, entry, and buttons with pack |
| `tk-02.py` | Events | Mouse hover event binding |
| `tk-02-01.py` | State | Click counter using a global variable |
| `tk-02-02.py` | State | Toggle button enable/disable states |
| `tk-02-03.py` | Styling | Styled counter app with reset and exit |
| `tk-03.py` | Validation | BMI Calculator with error handling |
| `tk-04.py` | Canvas | Freehand drawing pad with color picker and brush slider |
| `tk-05.py` | Validation | Basic form input validation with messageboxes |
| `tk-05-01.py` | Validation | Login form with masked password field |
| `tk-06.py` | Listbox | Todo List with Listbox and Scrollbar |
| `tk-07.py` | Data | Expenses Tracker with CSV persistence and ttk Combobox |

---

## Running Any Example

```bash
python tk-01.py
```

Replace `tk-01.py` with whichever file you want to run.
