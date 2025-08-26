from pymongo import MongoClient
from datetime import datetime, timedelta

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['employee_leave_management_system']

def login_user(role, username, password):
    user = db.users.find_one({'name': username, 'password': password, 'role': role})
    return bool(user)

def request_leave(employee_id, leave_type, start_date, end_date, reason):
    # Calculate duration in days
    start_obj = datetime.strptime(start_date, "%Y-%m-%d")
    end_obj = datetime.strptime(end_date, "%Y-%m-%d")
    duration_days = (end_obj - start_obj).days + 1
    
    leave_data = {
        'employee_id': employee_id,
        'leave_type': leave_type,
        'start_date': start_obj,
        'end_date': end_obj,
        'duration_days': duration_days,
        'reason': reason,
        'status': 'Pending',
        'request_date': datetime.now()
    }
    db.leaves.insert_one(leave_data)
    return True

def get_leaves():
    return list(db.leaves.find())

def update_leave_status(leave_id, status, approved_by):
    db.leaves.update_one(
        {'_id': leave_id}, 
        {'$set': {
            'status': status,
            'approved_by': approved_by,
            'approval_date': datetime.now()
        }}
    )
    
    # Update leave balance if approved
    if status == 'Approved':
        leave = db.leaves.find_one({'_id': leave_id})
        if leave:
            update_leave_balance(leave['employee_id'], leave['leave_type'], leave['duration_days'])

def get_employee_leave_balance(employee_id):
    employee = db.employees.find_one({'employee_id': employee_id})
    if employee and 'leave_balance' in employee:
        return employee['leave_balance']
    return {'annual': 12, 'sick': 10, 'casual': 8}  # Default values

def update_leave_balance(employee_id, leave_type, duration_days):
    employee = db.employees.find_one({'employee_id': employee_id})
    if employee:
        current_balance = employee.get('leave_balance', {'annual': 12, 'sick': 10, 'casual': 8})
        if leave_type in current_balance:
            current_balance[leave_type] = max(0, current_balance[leave_type] - duration_days)
            db.employees.update_one(
                {'employee_id': employee_id},
                {'$set': {'leave_balance': current_balance}}
            )

def get_leave_reports():
    reports = {}
    
    # Total leaves by status
    reports['leaves_by_status'] = list(db.leaves.aggregate([
        {'$group': {'_id': '$status', 'count': {'$sum': 1}}}
    ]))
    
    # Leaves by type
    reports['leaves_by_type'] = list(db.leaves.aggregate([
        {'$group': {'_id': '$leave_type', 'count': {'$sum': 1}}}
    ]))
    
    # Monthly leave trends
    reports['monthly_trends'] = list(db.leaves.aggregate([
        {'$group': {
            '_id': {'$month': '$start_date'},
            'count': {'$sum': 1},
            'total_days': {'$sum': '$duration_days'}
        }}
    ]))
    
    return reports

def get_employee_leave_history(employee_id):
    return list(db.leaves.find({'employee_id': employee_id}).sort('start_date', -1))

def initialize_employee_leave_balance(employee_id, join_date=None):
    """Initialize leave balance for new employee"""
    default_balance = {
        'annual': 12,  # 12 days annual leave
        'sick': 10,    # 10 days sick leave
        'casual': 8    # 8 days casual leave
    }
    
    db.employees.update_one(
        {'employee_id': employee_id},
        {'$set': {
            'leave_balance': default_balance,
            'join_date': join_date or datetime.now()
        }}
    )
