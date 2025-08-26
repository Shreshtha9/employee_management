# Employee Leave Management System

A comprehensive desktop application built with Python and Tkinter for managing employee leave requests, approvals, and analytics with MongoDB backend.

## 🚀 Features

### For Employees:
- **Dashboard Interface**: Clean, modern UI with leave balance overview
- **Leave Request System**: Submit leave requests with type selection and date validation
- **Leave Status Tracking**: View current status of all submitted leave requests
- **Leave History**: Detailed history of all past leave applications
- **Real-time Balance Updates**: Automatic calculation of remaining leave days

### For Employers/Managers:
- **Employee Management**: Add new employees to the system
- **Leave Approval System**: Review and approve/disapprove pending leave requests
- **Employee Directory**: View all employees with their details
- **Advanced Analytics**: Comprehensive reports including:
  - Leaves by status (Approved, Pending, Disapproved)
  - Leaves by type (Annual, Sick, Casual)
  - Monthly leave trends and statistics
- **Dashboard Overview**: Quick access to all management functions

## 🛠️ Technology Stack

- **Frontend**: Python Tkinter with custom styling
- **Backend**: MongoDB for data persistence
- **Database Operations**: Custom Python module for database interactions
- **Reporting**: Built-in analytics and data visualization

## 📋 Prerequisites

Before running this application, ensure you have:

- Python 3.7 or higher
- MongoDB installed and running locally
- pip (Python package manager)

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/employee-leave-management-system.git
   cd employee-leave-management-system
   ```

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MongoDB**:
   - Ensure MongoDB is running on `mongodb://localhost:27017/`
   - The application will automatically create the database `employee_leave_management_system`

4. **Initialize the database** (optional):
   ```bash
   python update_db.py
   ```

## 🚀 Usage

1. **Start the application**:
   ```bash
   python app.py
   ```

2. **Login**:
   - Use the login interface to access either employee or employer dashboard
   - Demo credentials (you may need to create these in your database):
     - Employee: ID 1
     - Employer: ID 100

3. **Navigate the system**:
   - Employees can request leaves and check their status
   - Employers can manage employees and approve/reject leaves
   - Both roles can access comprehensive reports

## 📊 Database Schema

### Collections:
- **employees**: Employee details and leave balances
- **leaves**: Leave requests with status and dates
- **users**: Authentication information (to be implemented)

### Sample Data Structure:
```javascript
// Employee document
{
  employee_id: 1,
  name: "John Doe",
  department: "IT",
  position: "Developer",
  leave_balance: {
    annual: 12,
    sick: 10,
    casual: 8
  },
  join_date: ISODate("2024-01-15")
}

// Leave document
{
  employee_id: 1,
  leave_type: "annual",
  start_date: ISODate("2024-03-01"),
  end_date: ISODate("2024-03-05"),
  duration_days: 5,
  status: "Approved",
  request_date: ISODate("2024-02-25")
}
```

## 🎨 UI Features

- **Modern Design**: Clean, professional interface with color-coded elements
- **Responsive Layout**: Adapts to different screen sizes
- **Interactive Elements**: Hover effects and visual feedback
- **Tabbed Interfaces**: Organized navigation for reports and analytics
- **Real-time Updates**: Instant feedback for user actions

## 📈 Reporting & Analytics

The system provides comprehensive reports including:
- **Status Distribution**: Breakdown of leave requests by approval status
- **Type Analysis**: Distribution of different leave types
- **Monthly Trends**: Leave patterns over time with day counts
- **Employee Statistics**: Individual leave usage patterns

## 🔄 Workflow

1. Employee submits leave request through their dashboard
2. Request appears in employer's pending leaves section
3. Employer reviews and approves/disapproves the request
4. System updates leave balances and notifies employee
5. All changes are logged for reporting and analytics

## 🚧 Future Enhancements

- Email notifications for leave status updates
- Advanced user authentication system
- Mobile-responsive web version
- Integration with calendar systems
- Bulk leave operations
- Advanced filtering and search capabilities
- Export functionality for reports
- Multi-language support




## 🙏 Acknowledgments

- Built with Python and Tkinter
- MongoDB for robust data storage
- Open-source community for continuous inspiration




## 🏆 Project Status

✅ **Active Development** - The project is currently being enhanced with new features and improvements.

---

⭐ **Star this repo if you find it useful!**
