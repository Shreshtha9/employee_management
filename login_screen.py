import tkinter as tk
from tkinter import messagebox
from pymongo import MongoClient
from employee_dashboard import show_employee_dashboard
from employer_dashboard import show_employer_dashboard

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['leave_management']

def login_user(root, user_type):
    username = username_entry.get()
    password = password_entry.get()

    user = db['users'].find_one({'name': username, 'password': password})

    if user and user['role'] == user_type:
        messagebox.showinfo("Login Success", f"Welcome, {user['name']}!")
        root.destroy()  # Close login window
        if user_type == 'employee':
            show_employee_dashboard(user['_id'])  # Pass user ID to dashboard
        else:
            show_employer_dashboard(user['_id'])
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

def show_login_screen(root):
    frame = tk.Frame(root)
    frame.pack(pady=20)

    tk.Label(frame, text="Username:").grid(row=0, column=0, padx=10, pady=10)
    global username_entry
    username_entry = tk.Entry(frame)
    username_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(frame, text="Password:").grid(row=1, column=0, padx=10, pady=10)
    global password_entry
    password_entry = tk.Entry(frame, show="*")
    password_entry.grid(row=1, column=1, padx=10, pady=10)

    tk.Button(root, text="Login as Employee", command=lambda: login_user(root, 'employee')).pack(pady=10)
    tk.Button(root, text="Login as Employer", command=lambda: login_user(root, 'employer')).pack(pady=10)
