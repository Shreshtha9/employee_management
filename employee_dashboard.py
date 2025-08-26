import tkinter as tk
from tkinter import messagebox, ttk
from pymongo import MongoClient
from datetime import datetime
from db_operations import get_employee_leave_balance, get_employee_leave_history

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['employee_leave_management_system']

# Colors and styling
BG_COLOR = "#f0f8ff"
BUTTON_COLOR = "#4CAF50"
BUTTON_HOVER = "#45a049"
TEXT_COLOR = "#2c3e50"
HEADER_COLOR = "#3498db"

def show_employee_dashboard(user_id, user):
    root = tk.Tk()
    root.title(f"Employee Dashboard - {user['name']}")
    root.configure(bg=BG_COLOR)
    root.geometry("800x600")

    # Header frame
    header_frame = tk.Frame(root, bg=HEADER_COLOR, height=80)
    header_frame.pack(fill="x", pady=(0, 20))
    
    tk.Label(header_frame, text=f"Welcome {user['name']}", font=("Arial", 20, "bold"), 
             bg=HEADER_COLOR, fg="white").pack(pady=20)
    
    # Main content frame
    content_frame = tk.Frame(root, bg=BG_COLOR)
    content_frame.pack(fill="both", expand=True, padx=20, pady=20)
    
    # Employee details
    details_frame = tk.Frame(content_frame, bg=BG_COLOR)
    details_frame.pack(pady=10)
    
    tk.Label(details_frame, text=f"Position: {user.get('position', 'N/A')}", 
             font=("Arial", 12), bg=BG_COLOR, fg=TEXT_COLOR).pack()
    tk.Label(details_frame, text=f"Department: {user.get('department', 'N/A')}", 
             font=("Arial", 12), bg=BG_COLOR, fg=TEXT_COLOR).pack()
    
    # Display leave balance
    leave_balance = get_employee_leave_balance(user_id)
    balance_frame = tk.Frame(content_frame, bg=BG_COLOR, relief="solid", bd=2)
    balance_frame.pack(pady=20, padx=20, fill="x")
    
    tk.Label(balance_frame, text="Leave Balance", font=("Arial", 14, "bold"), 
             bg=BG_COLOR, fg=TEXT_COLOR).pack(pady=10)
    
    balance_grid = tk.Frame(balance_frame, bg=BG_COLOR)
    balance_grid.pack(pady=10)
    
    # Annual leave
    tk.Label(balance_grid, text="Annual Leave:", font=("Arial", 12, "bold"), 
             bg=BG_COLOR, fg=TEXT_COLOR).grid(row=0, column=0, padx=20, pady=5, sticky="w")
    tk.Label(balance_grid, text=f"{leave_balance.get('annual', 0)} days remaining", 
             font=("Arial", 12), bg=BG_COLOR, fg="#27ae60").grid(row=0, column=1, padx=20, pady=5)
    
    # Sick leave
    tk.Label(balance_grid, text="Sick Leave:", font=("Arial", 12, "bold"), 
             bg=BG_COLOR, fg=TEXT_COLOR).grid(row=1, column=0, padx=20, pady=5, sticky="w")
    tk.Label(balance_grid, text=f"{leave_balance.get('sick', 0)} days remaining", 
             font=("Arial", 12), bg=BG_COLOR, fg="#e74c3c").grid(row=1, column=1, padx=20, pady=5)
    
    # Casual leave
    tk.Label(balance_grid, text="Casual Leave:", font=("Arial", 12, "bold"), 
             bg=BG_COLOR, fg=TEXT_COLOR).grid(row=2, column=0, padx=20, pady=5, sticky="w")
    tk.Label(balance_grid, text=f"{leave_balance.get('casual', 0)} days remaining", 
             font=("Arial", 12), bg=BG_COLOR, fg="#f39c12").grid(row=2, column=1, padx=20, pady=5)

    def show_leave_status():
        leaves = list(db['leaves'].find({'employee_id': user_id}))  # Ensure correct employee_id is used
        leave_status_window = tk.Toplevel(root)
        leave_status_window.title("Leave Status")
        leave_status_window.geometry("500x300")

        if leaves:
            for leave in leaves:
                leave_info = f"Leave Type: {leave['leave_type']}, Status: {leave.get('status', 'Pending')}, From {leave['start_date'].strftime('%Y-%m-%d')} to {leave['end_date'].strftime('%Y-%m-%d')}"
                tk.Label(leave_status_window, text=leave_info, wraplength=400).pack(pady=5)
        else:
            tk.Label(leave_status_window, text="No leave applications found.").pack()

    def add_leave():
        add_leave_window = tk.Toplevel(root)
        add_leave_window.title("Request Leave")

        tk.Label(add_leave_window, text="Leave Type:").grid(row=0, column=0)
        leave_type_entry = tk.Entry(add_leave_window)
        leave_type_entry.grid(row=0, column=1)

        tk.Label(add_leave_window, text="Start Date (YYYY-MM-DD):").grid(row=1, column=0)
        start_date_entry = tk.Entry(add_leave_window)
        start_date_entry.grid(row=1, column=1)

        tk.Label(add_leave_window, text="End Date (YYYY-MM-DD):").grid(row=2, column=0)
        end_date_entry = tk.Entry(add_leave_window)
        end_date_entry.grid(row=2, column=1)

        def submit_leave():
            leave_type = leave_type_entry.get()
            start_date = start_date_entry.get()
            end_date = end_date_entry.get()

            # Validate the date input
            try:
                start_date_obj = datetime.strptime(start_date, "%Y-%m-%d")
                end_date_obj = datetime.strptime(end_date, "%Y-%m-%d")
                if start_date_obj > end_date_obj:
                    messagebox.showerror("Error", "End date must be after start date.")
                    return

                new_leave = {
                    'employee_id': user_id,
                    'leave_type': leave_type,
                    'start_date': start_date_obj,
                    'end_date': end_date_obj,
                    'status': None  # Leave status is pending initially
                }
                db['leaves'].insert_one(new_leave)
                messagebox.showinfo("Success", "Leave requested successfully.")
                add_leave_window.destroy()

            except ValueError:
                messagebox.showerror("Error", "Invalid date format. Please use YYYY-MM-DD.")

        tk.Button(add_leave_window, text="Submit", command=submit_leave).grid(row=3, column=1)

    def view_leave_history():
        history_window = tk.Toplevel(root)
        history_window.title("Leave History")
        history_window.geometry("600x400")
        
        # Create treeview for leave history
        tree = ttk.Treeview(history_window, columns=("Type", "Start Date", "End Date", "Days", "Status"), show="headings")
        tree.heading("Type", text="Leave Type")
        tree.heading("Start Date", text="Start Date")
        tree.heading("End Date", text="End Date")
        tree.heading("Days", text="Days")
        tree.heading("Status", text="Status")
        
        tree.column("Type", width=100)
        tree.column("Start Date", width=100)
        tree.column("End Date", width=100)
        tree.column("Days", width=50)
        tree.column("Status", width=80)
        
        # Get leave history
        leaves = get_employee_leave_history(user_id)
        for leave in leaves:
            tree.insert("", "end", values=(
                leave['leave_type'],
                leave['start_date'].strftime("%Y-%m-%d"),
                leave['end_date'].strftime("%Y-%m-%d"),
                leave.get('duration_days', 'N/A'),
                leave.get('status', 'Pending')
            ))
        
        tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(history_window, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    # Create styled button function
    def create_styled_button(parent, text, command, bg_color=BUTTON_COLOR):
        def on_enter(e):
            button['background'] = BUTTON_HOVER
        
        def on_leave(e):
            button['background'] = bg_color
        
        button = tk.Button(parent, text=text, command=command, 
                          bg=bg_color, fg="white", font=("Arial", 12, "bold"),
                          padx=20, pady=10, relief="flat", cursor="hand2")
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        return button

    # Buttons frame
    button_frame = tk.Frame(content_frame, bg=BG_COLOR)
    button_frame.pack(pady=30)
    
    # Action buttons
    create_styled_button(button_frame, "📋 View Leave Status", show_leave_status).pack(side="left", padx=10, pady=5)
    create_styled_button(button_frame, "📝 Request Leave", add_leave).pack(side="left", padx=10, pady=5)
    create_styled_button(button_frame, "📊 Leave History", view_leave_history).pack(side="left", padx=10, pady=5)

    # Logout button
    logout_frame = tk.Frame(content_frame, bg=BG_COLOR)
    logout_frame.pack(pady=20)
    create_styled_button(logout_frame, "🚪 Logout", root.destroy, "#e74c3c").pack()

    root.mainloop()
