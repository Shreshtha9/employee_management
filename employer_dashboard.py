import tkinter as tk
from tkinter import messagebox, ttk
from pymongo import MongoClient
from datetime import datetime
from db_operations import get_leave_reports
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib
matplotlib.use('TkAgg')

# Colors and styling
BG_COLOR = "#f0f8ff"
BUTTON_COLOR = "#4CAF50"
BUTTON_HOVER = "#45a049"
TEXT_COLOR = "#2c3e50"
HEADER_COLOR = "#3498db"
ACCENT_COLOR = "#e74c3c"

def show_employer_dashboard(user_id, user):
    root = tk.Tk()
    root.title(f"Employer Dashboard - {user['name']}")
    root.configure(bg=BG_COLOR)
    root.geometry("900x700")

    # Header frame
    header_frame = tk.Frame(root, bg=HEADER_COLOR, height=80)
    header_frame.pack(fill="x", pady=(0, 20))
    
    tk.Label(header_frame, text=f"Welcome {user['name']}", font=("Arial", 20, "bold"), 
             bg=HEADER_COLOR, fg="white").pack(pady=20)
    
    # Main content frame
    content_frame = tk.Frame(root, bg=BG_COLOR)
    content_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Function to add a new employee
    def add_employee():
        add_employee_window = tk.Toplevel(root)
        add_employee_window.title("Add Employee")

        tk.Label(add_employee_window, text="Name:").grid(row=0, column=0)
        name_entry = tk.Entry(add_employee_window)
        name_entry.grid(row=0, column=1)

        tk.Label(add_employee_window, text="Department:").grid(row=1, column=0)
        department_entry = tk.Entry(add_employee_window)
        department_entry.grid(row=1, column=1)

        tk.Label(add_employee_window, text="Position:").grid(row=2, column=0)
        position_entry = tk.Entry(add_employee_window)
        position_entry.grid(row=2, column=1)

        def save_employee():
            new_employee = {
                'employee_id': db.employees.count_documents({}) + 1,
                'name': name_entry.get(),
                'department': department_entry.get(),
                'position': position_entry.get(),
                'employer_id': user_id
            }
            db.employees.insert_one(new_employee)
            messagebox.showinfo("Success", "Employee added successfully.")
            add_employee_window.destroy()

        tk.Button(add_employee_window, text="Save", command=save_employee).grid(row=3, column=1)

    # Function to approve or disapprove leaves
    def approve_leave():
        approve_leave_window = tk.Toplevel(root)
        approve_leave_window.title("Leave Requests")

        tk.Label(approve_leave_window, text="Pending Leave Requests:", font=("Arial", 14)).pack(pady=10)

        # Frame to hold leave requests
        leave_frame = tk.Frame(approve_leave_window)
        leave_frame.pack(padx=10, pady=10)

        leaves = db['leaves'].find({'status': None})  # Fetch all pending leaves

        if leaves.count() > 0:
            for leave in leaves:
                # Create a row for each leave request
                leave_row = tk.Frame(leave_frame)
                leave_row.pack(pady=5)

                leave_info = f"Employee ID: {leave['employee_id']}, Leave Type: {leave['leave_type']}, From {leave['start_date'].date()} to {leave['end_date'].date()}"
                tk.Label(leave_row, text=leave_info).pack(side=tk.LEFT)

                def update_leave(status, leave_id=leave['_id']):  # Use leave's MongoDB ID
                    db['leaves'].update_one({'_id': leave_id}, {'$set': {'status': status}})
                    messagebox.showinfo("Success", f"Leave {status} successfully.")
                    approve_leave_window.destroy()

                tk.Button(leave_row, text="Approve", command=lambda leave_id=leave['_id']: update_leave('Approved', leave_id)).pack(side=tk.LEFT, padx=5)
                tk.Button(leave_row, text="Disapprove", command=lambda leave_id=leave['_id']: update_leave('Disapproved', leave_id)).pack(side=tk.LEFT, padx=5)

        else:
            tk.Label(approve_leave_window, text="No pending leaves found.").pack()

    # New Feature: View all employees
    def view_employees():
        view_employee_window = tk.Toplevel(root)
        view_employee_window.title("Employee Details")

        tk.Label(view_employee_window, text="Employee List:", font=("Arial", 14)).pack(pady=10)

        # Frame to hold the employee details
        employee_frame = tk.Frame(view_employee_window)
        employee_frame.pack(padx=10, pady=10)

        employees = db['employees'].find()  # Fetch all employee records

        if employees.count() > 0:
            for employee in employees:
                employee_info = f"Employee ID: {employee['employee_id']}, Name: {employee['name']}, Department: {employee['department']}, Position: {employee['position']}"
                tk.Label(employee_frame, text=employee_info).pack(pady=5)
        else:
            tk.Label(view_employee_window, text="No employees found.").pack()

    def view_reports():
        reports_window = tk.Toplevel(root)
        reports_window.title("Leave Reports & Analytics")
        reports_window.geometry("800x600")
        
        # Create notebook for different report tabs
        notebook = ttk.Notebook(reports_window)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Leaves by Status tab
        status_frame = ttk.Frame(notebook)
        notebook.add(status_frame, text="Leaves by Status")
        
        reports = get_leave_reports()
        
        # Leaves by Status
        tk.Label(status_frame, text="Leaves by Status:", font=("Arial", 14, "bold")).pack(pady=10)
        status_tree = ttk.Treeview(status_frame, columns=("Status", "Count"), show="headings")
        status_tree.heading("Status", text="Status")
        status_tree.heading("Count", text="Count")
        status_tree.column("Status", width=150)
        status_tree.column("Count", width=100)
        
        for status_data in reports.get('leaves_by_status', []):
            status_tree.insert("", "end", values=(status_data['_id'], status_data['count']))
        
        status_tree.pack(pady=10)
        
        # Leaves by Type tab
        type_frame = ttk.Frame(notebook)
        notebook.add(type_frame, text="Leaves by Type")
        
        tk.Label(type_frame, text="Leaves by Type:", font=("Arial", 14, "bold")).pack(pady=10)
        type_tree = ttk.Treeview(type_frame, columns=("Type", "Count"), show="headings")
        type_tree.heading("Type", text="Leave Type")
        type_tree.heading("Count", text="Count")
        type_tree.column("Type", width=150)
        type_tree.column("Count", width=100)
        
        for type_data in reports.get('leaves_by_type', []):
            type_tree.insert("", "end", values=(type_data['_id'], type_data['count']))
        
        type_tree.pack(pady=10)
        
        # Monthly Trends tab
        trend_frame = ttk.Frame(notebook)
        notebook.add(trend_frame, text="Monthly Trends")
        
        tk.Label(trend_frame, text="Monthly Leave Trends:", font=("Arial", 14, "bold")).pack(pady=10)
        trend_tree = ttk.Treeview(trend_frame, columns=("Month", "Leave Count", "Total Days"), show="headings")
        trend_tree.heading("Month", text="Month")
        trend_tree.heading("Leave Count", text="Leave Count")
        trend_tree.heading("Total Days", text="Total Days")
        trend_tree.column("Month", width=100)
        trend_tree.column("Leave Count", width=100)
        trend_tree.column("Total Days", width=100)
        
        month_names = {
            1: "January", 2: "February", 3: "March", 4: "April",
            5: "May", 6: "June", 7: "July", 8: "August",
            9: "September", 10: "October", 11: "November", 12: "December"
        }
        
        for trend_data in reports.get('monthly_trends', []):
            month_name = month_names.get(trend_data['_id'], f"Month {trend_data['_id']}")
            trend_tree.insert("", "end", values=(
                month_name,
                trend_data['count'],
                trend_data.get('total_days', 0)
            ))
        
        trend_tree.pack(pady=10)
        
        # Visual Analytics tab
        analytics_frame = ttk.Frame(notebook)
        notebook.add(analytics_frame, text="Visual Analytics")
        
        tk.Label(analytics_frame, text="Visual Analytics Dashboard", font=("Arial", 14, "bold")).pack(pady=10)
        
        # Create a frame for charts
        charts_frame = ttk.Frame(analytics_frame)
        charts_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Status Pie Chart
        status_fig, status_ax = plt.subplots(figsize=(6, 4))
        status_data = reports.get('leaves_by_status', [])
        if status_data:
            labels = [item['_id'] for item in status_data]
            sizes = [item['count'] for item in status_data]
            colors = ['#4CAF50', '#FFC107', '#F44336']  # Green, Yellow, Red for Approved, Pending, Disapproved
            status_ax.pie(sizes, labels=labels, colors=colors[:len(labels)], autopct='%1.1f%%', startangle=90)
            status_ax.set_title('Leave Status Distribution')
            status_canvas = FigureCanvasTkAgg(status_fig, charts_frame)
            status_canvas.draw()
            status_canvas.get_tk_widget().pack(side="left", padx=10, pady=10)
        
        # Type Bar Chart
        type_fig, type_ax = plt.subplots(figsize=(6, 4))
        type_data = reports.get('leaves_by_type', [])
        if type_data:
            types = [item['_id'] for item in type_data]
            counts = [item['count'] for item in type_data]
            type_ax.bar(types, counts, color=['#3498db', '#e74c3c', '#f39c12'])
            type_ax.set_title('Leaves by Type')
            type_ax.set_ylabel('Number of Leaves')
            type_canvas = FigureCanvasTkAgg(type_fig, charts_frame)
            type_canvas.draw()
            type_canvas.get_tk_widget().pack(side="right", padx=10, pady=10)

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
    
    # Action buttons with icons
    create_styled_button(button_frame, "👥 Add Employee", add_employee).pack(side="left", padx=10, pady=5)
    create_styled_button(button_frame, "📋 View Leave Requests", approve_leave).pack(side="left", padx=10, pady=5)
    create_styled_button(button_frame, "👨‍💼 View Employees", view_employees).pack(side="left", padx=10, pady=5)
    create_styled_button(button_frame, "📊 Reports & Analytics", view_reports).pack(side="left", padx=10, pady=5)

    # Logout button
    logout_frame = tk.Frame(content_frame, bg=BG_COLOR)
    logout_frame.pack(pady=20)
    create_styled_button(logout_frame, "🚪 Logout", root.destroy, ACCENT_COLOR).pack()

    root.mainloop()
