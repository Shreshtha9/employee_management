import tkinter as tk
from tkinter import messagebox
from pymongo import MongoClient
from employee_dashboard import show_employee_dashboard
from employer_dashboard import show_employer_dashboard

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['employee_leave_management_system']

def show_login_screen(role):
    login_window = tk.Tk()
    login_window.title(f"{role.capitalize()} Login")

    tk.Label(login_window, text="Username:").grid(row=0, column=0, padx=10, pady=10)
    username_entry = tk.Entry(login_window)
    username_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(login_window, text="Password:").grid(row=1, column=0, padx=10, pady=10)
    password_entry = tk.Entry(login_window, show="*")
    password_entry.grid(row=1, column=1, padx=10, pady=10)

    def login_user():
        username = username_entry.get()
        password = password_entry.get()

        # Find user in the database based on username and password
        user = db['users'].find_one({'name': username, 'password': password})

        if user and user['role'] == role:  # Check for role after user is found
            messagebox.showinfo("Login Success", f"Welcome, {user['name']}!")
            login_window.destroy()  # Close the login window
            if role == 'employee':
                # Fetch employee details using user_id
                employee_details = db['employees'].find_one({'employee_id': user['user_id']})
                if employee_details:
                    show_employee_dashboard(user['user_id'], employee_details)  # Pass employee details
                else:
                    messagebox.showerror("Error", "Employee details not found.")
            else:
                show_employer_dashboard(user['user_id'], user)  # Pass user data to employer dashboard
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    tk.Button(login_window, text="Login", command=login_user).grid(row=2, columnspan=2, pady=10)

def show_role_selection_screen():
    role_selection_window = tk.Tk()
    role_selection_window.title("Select Role")

    def select_role(role):
        role_selection_window.destroy()
        show_login_screen(role)

    tk.Label(role_selection_window, text="Select your role:").pack(pady=20)
    tk.Button(role_selection_window, text="Employee", command=lambda: select_role('employee')).pack(pady=10)
    tk.Button(role_selection_window, text="Employer", command=lambda: select_role('employer')).pack(pady=10)

# Create main application window
show_role_selection_screen()
tk.mainloop()
