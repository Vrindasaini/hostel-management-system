from flask import Flask, render_template_string, request, redirect, url_for, session, flash, jsonify
from database import Database
import webbrowser
from threading import Timer
from functools import wraps
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'
db = Database()

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Complete HTML Template (will be very large)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hostel Management Pro</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        :root {
            --primary: #6366f1;
            --secondary: #8b5cf6;
            --success: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --info: #3b82f6;
            --dark: #1f2937;
            --light: #f9fafb;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        
        .sidebar {
            position: fixed;
            left: 0;
            top: 0;
            width: 260px;
            height: 100vh;
            background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
            padding: 20px 0;
            overflow-y: auto;
            z-index: 1000;
            box-shadow: 4px 0 15px rgba(0,0,0,0.2);
        }
        
        .sidebar-header {
            padding: 0 20px 20px;
            border-bottom: 1px solid rgba(255,255,255,0.1);
            margin-bottom: 20px;
        }
        
        .sidebar-header h2 {
            color: white;
            font-size: 24px;
            margin-bottom: 5px;
        }
        
        .sidebar-header p {
            color: rgba(255,255,255,0.6);
            font-size: 14px;
        }
        
        .nav-item {
            padding: 12px 20px;
            color: rgba(255,255,255,0.8);
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 12px;
            transition: all 0.3s;
            cursor: pointer;
            border-left: 3px solid transparent;
        }
        
        .nav-item:hover {
            background: rgba(255,255,255,0.1);
            color: white;
            border-left-color: var(--primary);
        }
        
        .nav-item.active {
            background: rgba(99, 102, 241, 0.2);
            color: white;
            border-left-color: var(--primary);
        }
        
        .nav-item i {
            width: 20px;
            font-size: 18px;
        }
        
        .main-content {
            margin-left: 260px;
            padding: 20px;
            min-height: 100vh;
        }
        
        .top-bar {
            background: white;
            padding: 15px 30px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
        }
        
        .top-bar h1 {
            color: var(--dark);
            font-size: 28px;
        }
        
        .user-info {
            display: flex;
            align-items: center;
            gap: 15px;
        }
        
        .user-avatar {
            width: 45px;
            height: 45px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            font-size: 18px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .stat-card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            position: relative;
            overflow: hidden;
            transition: transform 0.3s;
        }
        
        .stat-card:hover {
            transform: translateY(-5px);
        }
        
        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 5px;
            background: linear-gradient(90deg, var(--primary), var(--secondary));
        }
        
        .stat-icon {
            width: 60px;
            height: 60px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 28px;
            margin-bottom: 15px;
        }
        
        .stat-card.primary .stat-icon {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        
        .stat-card.success .stat-icon {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
        }
        
        .stat-card.warning .stat-icon {
            background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
            color: white;
        }
        
        .stat-card.danger .stat-icon {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            color: white;
        }
        
        .stat-value {
            font-size: 36px;
            font-weight: bold;
            color: var(--dark);
            margin-bottom: 5px;
        }
        
        .stat-label {
            color: #6b7280;
            font-size: 14px;
            font-weight: 500;
        }
        
        .content-section {
            display: none;
            animation: fadeIn 0.3s;
        }
        
        .content-section.active {
            display: block;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        
        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 2px solid #f3f4f6;
        }
        
        .card-header h3 {
            color: var(--dark);
            font-size: 22px;
        }
        
        .form-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: var(--dark);
            font-size: 14px;
        }
        
        .form-group input,
        .form-group select,
        .form-group textarea {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e5e7eb;
            border-radius: 10px;
            font-size: 14px;
            transition: all 0.3s;
            font-family: inherit;
        }
        
        .form-group input:focus,
        .form-group select:focus,
        .form-group textarea:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
        }
        
        .form-group textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        .btn {
            padding: 12px 30px;
            border: none;
            border-radius: 10px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(99, 102, 241, 0.3);
        }
        
        .btn-success {
            background: var(--success);
            color: white;
        }
        
        .btn-danger {
            background: var(--danger);
            color: white;
        }
        
        .btn-warning {
            background: var(--warning);
            color: white;
        }
        
        .btn-sm {
            padding: 8px 16px;
            font-size: 13px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        
        th, td {
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid #f3f4f6;
        }
        
        th {
            background: #f9fafb;
            font-weight: 600;
            color: var(--dark);
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        tr:hover {
            background: #f9fafb;
        }
        
        .badge {
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            display: inline-block;
        }
        
        .badge-success { background: #d1fae5; color: #065f46; }
        .badge-danger { background: #fee2e2; color: #991b1b; }
        .badge-warning { background: #fef3c7; color: #92400e; }
        .badge-info { background: #dbeafe; color: #1e40af; }
        .badge-primary { background: #e0e7ff; color: #3730a3; }
        
        .search-box {
            position: relative;
            margin-bottom: 20px;
        }
        
        .search-box input {
            width: 100%;
            max-width: 400px;
            padding: 12px 15px 12px 45px;
            border: 2px solid #e5e7eb;
            border-radius: 10px;
        }
        
        .search-box i {
            position: absolute;
            left: 15px;
            top: 50%;
            transform: translateY(-50%);
            color: #9ca3af;
        }
        
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            z-index: 2000;
            align-items: center;
            justify-content: center;
        }
        
        .modal.active {
            display: flex;
        }
        
        .modal-content {
            background: white;
            border-radius: 15px;
            padding: 30px;
            max-width: 500px;
            width: 90%;
            max-height: 90vh;
            overflow-y: auto;
        }
        
        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }
        
        .modal-header h3 {
            font-size: 24px;
            color: var(--dark);
        }
        
        .close-modal {
            background: none;
            border: none;
            font-size: 24px;
            cursor: pointer;
            color: #6b7280;
        }
        
        .alert {
            padding: 15px 20px;
            border-radius: 10px;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 12px;
        }
        
        .alert-success {
            background: #d1fae5;
            color: #065f46;
            border-left: 4px solid var(--success);
        }
        
        .alert-danger {
            background: #fee2e2;
            color: #991b1b;
            border-left: 4px solid var(--danger);
        }
        
        .chart-container {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        
        .notice-card {
            background: white;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 15px;
            border-left: 4px solid var(--primary);
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        }
        
        .notice-card.high {
            border-left-color: var(--danger);
        }
        
        .notice-card h4 {
            color: var(--dark);
            margin-bottom: 10px;
        }
        
        .notice-card p {
            color: #6b7280;
            line-height: 1.6;
        }
        
        .notice-meta {
            display: flex;
            justify-content: space-between;
            margin-top: 15px;
            font-size: 13px;
            color: #9ca3af;
        }
        
        .empty-state {
            text-align: center;
            padding: 60px 20px;
            color: #9ca3af;
        }
        
        .empty-state i {
            font-size: 64px;
            margin-bottom: 20px;
            opacity: 0.3;
        }
        
        .logout-btn {
            padding: 10px 20px;
            background: rgba(239, 68, 68, 0.1);
            color: var(--danger);
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s;
        }
        
        .logout-btn:hover {
            background: var(--danger);
            color: white;
        }
    </style>
</head>
<body>
    <!-- Sidebar -->
    <div class="sidebar">
        <div class="sidebar-header">
            <h2><i class="fas fa-hotel"></i> HostelPro</h2>
            <p>Management System</p>
        </div>
        
        <div class="nav-item active" onclick="showSection('dashboard')">
            <i class="fas fa-home"></i>
            <span>Dashboard</span>
        </div>
        
        <div class="nav-item" onclick="showSection('students')">
            <i class="fas fa-user-graduate"></i>
            <span>Students</span>
        </div>
        
        <div class="nav-item" onclick="showSection('rooms')">
            <i class="fas fa-bed"></i>
            <span>Rooms</span>
        </div>
        
        <div class="nav-item" onclick="showSection('payments')">
            <i class="fas fa-credit-card"></i>
            <span>Payments</span>
        </div>
        
        <div class="nav-item" onclick="showSection('mess')">
            <i class="fas fa-utensils"></i>
            <span>Mess Management</span>
        </div>
        
        <div class="nav-item" onclick="showSection('complaints')">
            <i class="fas fa-exclamation-circle"></i>
            <span>Complaints</span>
        </div>
        
        <div class="nav-item" onclick="showSection('visitors')">
            <i class="fas fa-users"></i>
            <span>Visitors</span>
        </div>
        
        <div class="nav-item" onclick="showSection('notices')">
            <i class="fas fa-bullhorn"></i>
            <span>Notices</span>
        </div>
        
        <div class="nav-item" onclick="showSection('reports')">
            <i class="fas fa-chart-bar"></i>
            <span>Reports</span>
        </div>
    </div>
    
    <!-- Main Content -->
    <div class="main-content">
        <!-- Top Bar -->
        <div class="top-bar">
            <h1 id="page-title">Dashboard</h1>
            <div class="user-info">
                <div class="user-avatar">{{ session.username[0].upper() if session.username else 'A' }}</div>
                <div>
                    <div style="font-weight: 600; color: var(--dark);">{{ session.username }}</div>
                    <div style="font-size: 12px; color: #6b7280;">Administrator</div>
                </div>
                <a href="/logout" class="logout-btn">Logout</a>
            </div>
        </div>
        
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }}">
                        <i class="fas fa-check-circle"></i>
                        {{ message }}
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}
        
        <!-- Dashboard Section -->
        <div id="dashboard" class="content-section active">
            <div class="stats-grid">
                <div class="stat-card primary">
                    <div class="stat-icon"><i class="fas fa-user-graduate"></i></div>
                    <div class="stat-value">{{ stats.total_students }}</div>
                    <div class="stat-label">Total Students</div>
                </div>
                
                <div class="stat-card success">
                    <div class="stat-icon"><i class="fas fa-door-open"></i></div>
                    <div class="stat-value">{{ stats.available_rooms }}</div>
                    <div class="stat-label">Available Rooms</div>
                </div>
                
                <div class="stat-card warning">
                    <div class="stat-icon"><i class="fas fa-rupee-sign"></i></div>
                    <div class="stat-value">₹{{ "%.0f"|format(stats.monthly_revenue) }}</div>
                    <div class="stat-label">Monthly Revenue</div>
                </div>
                
                <div class="stat-card danger">
                    <div class="stat-icon"><i class="fas fa-exclamation-triangle"></i></div>
                    <div class="stat-value">{{ stats.pending_complaints }}</div>
                    <div class="stat-label">Pending Complaints</div>
                </div>
            </div>
            
            <div style="display: grid; grid-template-columns: 2fr 1fr; gap: 20px;">
                <div class="card">
                    <div class="card-header">
                        <h3>Recent Students</h3>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Name</th>
                                <th>Room</th>
                                <th>Phone</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for student in recent_students[:5] %}
                            <tr>
                                <td>{{ student.name }}</td>
                                <td>{{ student.room_number if student.room_number else 'Not Assigned' }}</td>
                                <td>{{ student.phone }}</td>
                                <td><span class="badge badge-success">Active</span></td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
                
                <div class="card">
                    <div class="card-header">
                        <h3>Quick Stats</h3>
                    </div>
                    <div style="display: flex; flex-direction: column; gap: 15px;">
                        <div style="padding: 15px; background: #f9fafb; border-radius: 10px;">
                            <div style="font-size: 24px; font-weight: bold; color: var(--primary);">{{ stats.total_rooms }}</div>
                            <div style="color: #6b7280; font-size: 14px;">Total Rooms</div>
                        </div>
                        <div style="padding: 15px; background: #f9fafb; border-radius: 10px;">
                            <div style="font-size: 24px; font-weight: bold; color: var(--success);">{{ stats.occupied_rooms }}</div>
                            <div style="color: #6b7280; font-size: 14px;">Occupied Rooms</div>
                        </div>
                        <div style="padding: 15px; background: #f9fafb; border-radius: 10px;">
                            <div style="font-size: 24px; font-weight: bold; color: var(--warning);">{{ stats.active_visitors }}</div>
                            <div style="color: #6b7280; font-size: 14px;">Active Visitors</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Students Section -->
        <div id="students" class="content-section">
            <div class="card">
                <div class="card-header">
                    <h3>Add New Student</h3>
                </div>
                <form method="POST" action="/add_student">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Full Name *</label>
                            <input type="text" name="name" required>
                        </div>
                        <div class="form-group">
                            <label>Age *</label>
                            <input type="number" name="age" required>
                        </div>
                        <div class="form-group">
                            <label>Gender *</label>
                            <select name="gender" required>
                                <option value="">Select</option>
                                <option value="M">Male</option>
                                <option value="F">Female</option>
                                <option value="Other">Other</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Phone *</label>
                            <input type="text" name="phone" required>
                        </div>
                        <div class="form-group">
                            <label>Email *</label>
                            <input type="email" name="email" required>
                        </div>
                        <div class="form-group">
                            <label>Guardian Name *</label>
                            <input type="text" name="guardian_name" required>
                        </div>
                        <div class="form-group">
                            <label>Guardian Phone *</label>
                            <input type="text" name="guardian_phone" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Address *</label>
                        <textarea name="address" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i> Add Student
                    </button>
                </form>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>All Students</h3>
                    <div class="search-box">
                        <i class="fas fa-search"></i>
                        <input type="text" id="studentSearch" placeholder="Search students..." onkeyup="searchTable('studentSearch', 'studentsTable')">
                    </div>
                </div>
                <table id="studentsTable">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>Age</th>
                            <th>Phone</th>
                            <th>Email</th>
                            <th>Room</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for student in students %}
                        <tr>
                            <td>{{ student.id }}</td>
                            <td>{{ student.name }}</td>
                            <td>{{ student.age }}</td>
                            <td>{{ student.phone }}</td>
                            <td>{{ student.email }}</td>
                            <td>{{ student.room_number if student.room_number else '-' }}</td>
                            <td><span class="badge badge-{{ 'success' if student.status == 'Active' else 'danger' }}">{{ student.status }}</span></td>
                            <td>
                                <button class="btn btn-sm btn-danger" onclick="removeStudent({{ student.id }})">
                                    <i class="fas fa-trash"></i>
                                </button>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        </div>
        
        <!-- Rooms Section -->
        <div id="rooms" class="content-section">
            <div class="card">
                <div class="card-header">
                    <h3>Add New Room</h3>
                </div>
                <form method="POST" action="/add_room">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Room Number *</label>
                            <input type="text" name="room_number" required>
                        </div>
                        <div class="form-group">
                            <label>Floor *</label>
                            <input type="number" name="floor" required>
                        </div>
                        <div class="form-group">
                            <label>Capacity *</label>
                            <input type="number" name="capacity" required>
                        </div>
                        <div class="form-group">
                            <label>Room Type *</label>
                            <select name="room_type" required>
                                <option value="">Select</option>
                                <option value="Single">Single</option>
                                <option value="Double">Double</option>
                                <option value="Triple">Triple</option>
                                <option value="Suite">Suite</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Monthly Rent (₹) *</label>
                            <input type="number" step="0.01" name="rent" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Amenities</label>
                        <input type="text" name="amenities" placeholder="AC, WiFi, Attached Bathroom">
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i> Add Room
                    </button>
                </form>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>All Rooms</h3>
                </div>
                <table>
                    <thead>
                        <tr>
                            <th>Room No</th>
                            <th>Floor</th>
                            <th>Type</th>
                            <th>Capacity</th>
                            <th>Occupied</th>
                            <th>Rent</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for room in rooms %}
                        <tr>
                            <td>{{ room.room_number }}</td>
                            <td>{{ room.floor }}</td>
                            <td>{{ room.room_type }}</td>
                            <td>{{ room.capacity }}</td>
                            <td>{{ room.occupied }}</td>
                            <td>₹{{ room.rent }}</td>
                            <td>
                                <span class="badge badge-{{ 'success' if room.occupied < room.capacity else 'danger' }}">
                                    {{ 'Available' if room.occupied < room.capacity else 'Full' }}
                                </span>
                            </td>
                            <td>
                                <button class="btn btn-sm btn-primary" onclick="showAssignModal({{ room.id }})">
                                    <i class="fas fa-link"></i> Assign
                                </button>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        </div>
        
        <!-- Payments Section -->
        <div id="payments" class="content-section">
            <div class="card">
                <div class="card-header">
                    <h3>Add Payment</h3>
                </div>
                <form method="POST" action="/add_payment">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for student in students %}
                                <option value="{{ student.id }}">{{ student.name }} (ID: {{ student.id }})</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Amount (₹) *</label>
                            <input type="number" step="0.01" name="amount" required>
                        </div>
                        <div class="form-group">
                            <label>Payment Type *</label>
                            <select name="payment_type" required>
                                <option value="">Select Type</option>
                                <option value="Rent">Rent</option>
                                <option value="Deposit">Deposit</option>
                                <option value="Fine">Fine</option>
                                <option value="Other">Other</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Payment Method *</label>
                            <select name="payment_method" required>
                                <option value="">Select Method</option>
                                <option value="Cash">Cash</option>
                                <option value="Card">Card</option>
                                <option value="UPI">UPI</option>
                                <option value="Bank Transfer">Bank Transfer</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Month-Year *</label>
                            <input type="month" name="month_year" required>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i> Add Payment
                    </button>
                </form>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>Payment History</h3>
                </div>
                <table>
                    <thead>
                        <tr>
                            <th>Receipt No</th>
                            <th>Student</th>
                            <th>Amount</th>
                            <th>Type</th>
                            <th>Method</th>
                            <th>Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for payment in payments %}
                        <tr>
                            <td>{{ payment.receipt_no }}</td>
                            <td>{{ payment.student_name }}</td>
                            <td>₹{{ payment.amount }}</td>
                            <td><span class="badge badge-info">{{ payment.payment_type }}</span></td>
                            <td>{{ payment.payment_method }}</td>
                            <td>{{ payment.payment_date[:10] }}</td>
                            <td><span class="badge badge-success">{{ payment.status }}</span></td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>Pending Payments</h3>
                </div>
                {% if pending_payments %}
                <table>
                    <thead>
                        <tr>
                            <th>Student ID</th>
                            <th>Name</th>
                            <th>Phone</th>
                            <th>Room Rent</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for pending in pending_payments %}
                        <tr>
                            <td>{{ pending.id }}</td>
                            <td>{{ pending.name }}</td>
                            <td>{{ pending.phone }}</td>
                            <td>₹{{ pending.rent if pending.rent else 'N/A' }}</td>
                            <td>
                                <span class="badge badge-warning">Pending</span>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
                {% else %}
                <div class="empty-state">
                    <i class="fas fa-check-circle"></i>
                    <h3>No Pending Payments</h3>
                    <p>All students have paid for this month!</p>
                </div>
                {% endif %}
            </div>
        </div>
        
        <!-- Complaints Section -->
        <div id="complaints" class="content-section">
            <div class="card">
                <div class="card-header">
                    <h3>Add Complaint</h3>
                </div>
                <form method="POST" action="/add_complaint">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for student in students %}
                                <option value="{{ student.id }}">{{ student.name }} (ID: {{ student.id }})</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Complaint Type *</label>
                            <select name="complaint_type" required>
                                <option value="">Select Type</option>
                                <option value="Maintenance">Maintenance</option>
                                <option value="Facility">Facility</option>
                                <option value="Service">Service</option>
                                <option value="Other">Other</option>
                            </select>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Description *</label>
                        <textarea name="description" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i> Submit Complaint
                    </button>
                </form>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>All Complaints</h3>
                </div>
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Student</th>
                            <th>Type</th>
                            <th>Description</th>
                            <th>Date</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for complaint in complaints %}
                        <tr>
                            <td>{{ complaint.id }}</td>
                            <td>{{ complaint.student_name }}</td>
                            <td><span class="badge badge-warning">{{ complaint.complaint_type }}</span></td>
                            <td>{{ complaint.description[:50] }}...</td>
                            <td>{{ complaint.created_at[:10] }}</td>
                            <td>
                                <span class="badge badge-{{ 'success' if complaint.status == 'Resolved' else 'danger' }}">
                                    {{ complaint.status }}
                                </span>
                            </td>
                            <td>
                                {% if complaint.status == 'Pending' %}
                                <button class="btn btn-sm btn-success" onclick="resolveComplaint({{ complaint.id }})">
                                    <i class="fas fa-check"></i> Resolve
                                </button>
                                {% endif %}
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        </div>
        
        <!-- Visitors Section -->
        <div id="visitors" class="content-section">
            <div class="card">
                <div class="card-header">
                    <h3>Add Visitor</h3>
                </div>
                <form method="POST" action="/add_visitor">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for student in students %}
                                <option value="{{ student.id }}">{{ student.name }} (ID: {{ student.id }})</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Visitor Name *</label>
                            <input type="text" name="visitor_name" required>
                        </div>
                        <div class="form-group">
                            <label>Visitor Phone *</label>
                            <input type="text" name="visitor_phone" required>
                        </div>
                        <div class="form-group">
                            <label>Purpose</label>
                            <input type="text" name="purpose" placeholder="Meeting, Family Visit, etc.">
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i> Add Visitor
                    </button>
                </form>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>Active Visitors</h3>
                </div>
                {% if visitors %}
                <table>
                    <thead>
                        <tr>
                            <th>Visitor Name</th>
                            <th>Phone</th>
                            <th>Visiting</th>
                            <th>Purpose</th>
                            <th>Check-in Time</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for visitor in visitors %}
                        <tr>
                            <td>{{ visitor.visitor_name }}</td>
                            <td>{{ visitor.visitor_phone }}</td>
                            <td>{{ visitor.student_name }}</td>
                            <td>{{ visitor.purpose if visitor.purpose else 'N/A' }}</td>
                            <td>{{ visitor.check_in }}</td>
                            <td>
                                <button class="btn btn-sm btn-warning" onclick="checkoutVisitor({{ visitor.id }})">
                                    <i class="fas fa-sign-out-alt"></i> Check Out
                                </button>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
                {% else %}
                <div class="empty-state">
                    <i class="fas fa-users"></i>
                    <h3>No Active Visitors</h3>
                    <p>No visitors currently in the hostel</p>
                </div>
                {% endif %}
            </div>
        </div>
        
        <!-- Notices Section -->
        <div id="notices" class="content-section">
            <div class="card">
                <div class="card-header">
                    <h3>Add Notice</h3>
                </div>
                <form method="POST" action="/add_notice">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Title *</label>
                            <input type="text" name="title" required>
                        </div>
                        <div class="form-group">
                            <label>Priority *</label>
                            <select name="priority" required>
                                <option value="Normal">Normal</option>
                                <option value="High">High</option>
                                <option value="Urgent">Urgent</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Valid Until *</label>
                            <input type="date" name="valid_until" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Description *</label>
                        <textarea name="description" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i> Post Notice
                    </button>
                </form>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>Active Notices</h3>
                </div>
                {% for notice in notices %}
                <div class="notice-card {{ 'high' if notice.priority == 'High' or notice.priority == 'Urgent' else '' }}">
                    <h4>{{ notice.title }}</h4>
                    <p>{{ notice.description }}</p>
                    <div class="notice-meta">
                        <span><i class="fas fa-calendar"></i> Posted: {{ notice.created_at[:10] }}</span>
                        <span><i class="fas fa-flag"></i> Priority: {{ notice.priority }}</span>
                        <span><i class="fas fa-clock"></i> Valid Until: {{ notice.valid_until }}</span>
                    </div>
                </div>
                {% endfor %}
            </div>
        </div>
        
        <!-- Reports Section -->
        <div id="reports" class="content-section">
            <div class="stats-grid">
                <div class="stat-card primary">
                    <div class="stat-icon"><i class="fas fa-chart-line"></i></div>
                    <div class="stat-value">{{ stats.total_students }}</div>
                    <div class="stat-label">Total Admissions</div>
                </div>
                
                <div class="stat-card success">
                    <div class="stat-icon"><i class="fas fa-rupee-sign"></i></div>
                    <div class="stat-value">₹{{ "%.0f"|format(stats.monthly_revenue) }}</div>
                    <div class="stat-label">This Month Revenue</div>
                </div>
                
                <div class="stat-card warning">
                    <div class="stat-icon"><i class="fas fa-percentage"></i></div>
                    <div class="stat-value">{{ "%.0f"|format((stats.occupied_rooms / stats.total_rooms * 100) if stats.total_rooms > 0 else 0) }}%</div>
                    <div class="stat-label">Occupancy Rate</div>
                </div>
                
                <div class="stat-card danger">
                    <div class="stat-icon"><i class="fas fa-exclamation"></i></div>
                    <div class="stat-value">{{ stats.pending_complaints }}</div>
                    <div class="stat-label">Open Complaints</div>
                </div>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>Revenue Report (Last 6 Months)</h3>
                </div>
                <div style="padding: 20px;">
                    {% if stats.revenue_data %}
                    <table>
                        <thead>
                            <tr>
                                <th>Month</th>
                                <th>Revenue</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for data in stats.revenue_data %}
                            <tr>
                                <td>{{ data.month_year }}</td>
                                <td>₹{{ data.total }}</td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                    {% else %}
                    <div class="empty-state">
                        <i class="fas fa-chart-bar"></i>
                        <h3>No Revenue Data</h3>
                        <p>Revenue data will appear once payments are recorded</p>
                    </div>
                    {% endif %}
                </div>
            </div>
            
            <div class="card">
                <div class="card-header">
                    <h3>Room Occupancy Report</h3>
                </div>
                <table>
                    <thead>
                        <tr>
                            <th>Room Type</th>
                            <th>Total Rooms</th>
                            <th>Occupied</th>
                            <th>Available</th>
                            <th>Occupancy %</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% set room_types = {} %}
                        {% for room in rooms %}
                            {% if room.room_type not in room_types %}
                                {% set _ = room_types.update({room.room_type: {'total': 0, 'occupied': 0}}) %}
                            {% endif %}
                            {% set _ = room_types[room.room_type].update({'total': room_types[room.room_type].total + 1}) %}
                            {% set _ = room_types[room.room_type].update({'occupied': room_types[room.room_type].occupied + room.occupied}) %}
                        {% endfor %}
                        
                        {% for type, data in room_types.items() %}
                        <tr>
                            <td>{{ type }}</td>
                            <td>{{ data.total }}</td>
                            <td>{{ data.occupied }}</td>
                            <td>{{ data.total - data.occupied }}</td>
                            <td>{{ "%.0f"|format((data.occupied / data.total * 100) if data.total > 0 else 0) }}%</td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        </div>
        
        <!-- Mess Management Section -->
        <div id="mess" class="content-section">
            <!-- Mess Stats -->
            <div class="stats-grid">
                <div class="stat-card primary">
                    <div class="stat-icon"><i class="fas fa-users"></i></div>
                    <div class="stat-value">{{ mess_stats.total_members }}</div>
                    <div class="stat-label">Active Members</div>
                </div>
                
                <div class="stat-card success">
                    <div class="stat-icon"><i class="fas fa-coffee"></i></div>
                    <div class="stat-value">{{ mess_stats.today_breakfast }}</div>
                    <div class="stat-label">Today's Breakfast</div>
                </div>
                
                <div class="stat-card warning">
                    <div class="stat-icon"><i class="fas fa-hamburger"></i></div>
                    <div class="stat-value">{{ mess_stats.today_lunch }}</div>
                    <div class="stat-label">Today's Lunch</div>
                </div>
                
                <div class="stat-card danger">
                    <div class="stat-icon"><i class="fas fa-pizza-slice"></i></div>
                    <div class="stat-value">{{ mess_stats.today_dinner }}</div>
                    <div class="stat-label">Today's Dinner</div>
                </div>
            </div>
            
            <!-- Mess Tabs -->
            <div class="nav-tabs" style="background: white; border-radius: 15px 15px 0 0; margin-bottom: 0;">
                <button class="nav-tab active" onclick="showMessTab('members')">Members</button>
                <button class="nav-tab" onclick="showMessTab('menu')">Menu</button>
                <button class="nav-tab" onclick="showMessTab('attendance')">Attendance</button>
                <button class="nav-tab" onclick="showMessTab('bills')">Bills</button>
                <button class="nav-tab" onclick="showMessTab('options')">Options & Preferences</button>
                <button class="nav-tab" onclick="showMessTab('requests')">Special Requests</button>
                <button class="nav-tab" onclick="showMessTab('feedback')">Feedback</button>
            </div>
            
            <!-- Members Tab -->
            <div id="mess-members" class="card" style="border-radius: 0 0 15px 15px; margin-top: 0;">
                <div class="card-header">
                    <h3>Add Mess Member</h3>
                </div>
                <form method="POST" action="/add_mess_member">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for student in students %}
                                <option value="{{ student.id }}">{{ student.name }} (ID: {{ student.id }})</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Plan Type *</label>
                            <select name="plan_type" required>
                                <option value="">Select Plan</option>
                                <option value="Full Board">Full Board (Breakfast + Lunch + Dinner)</option>
                                <option value="Two Meals">Two Meals (Lunch + Dinner)</option>
                                <option value="Single Meal">Single Meal (Lunch or Dinner)</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Monthly Charge (₹) *</label>
                            <input type="number" step="0.01" name="monthly_charge" required>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i> Add Member
                    </button>
                </form>
                
                <div style="margin-top: 30px;">
                    <h3>All Mess Members</h3>
                    <table>
                        <thead>
                            <tr>
                                <th>Student Name</th>
                                <th>Room</th>
                                <th>Plan Type</th>
                                <th>Monthly Charge</th>
                                <th>Start Date</th>
                                <th>Status</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for member in mess_members %}
                            <tr>
                                <td>{{ member.student_name }}</td>
                                <td>{{ member.room_number if member.room_number else 'N/A' }}</td>
                                <td><span class="badge badge-info">{{ member.plan_type }}</span></td>
                                <td>₹{{ member.monthly_charge }}</td>
                                <td>{{ member.start_date }}</td>
                                <td><span class="badge badge-success">{{ member.status }}</span></td>
                                <td>
                                    <button class="btn btn-sm btn-danger" onclick="removeMessMember({{ member.id }})">
                                        <i class="fas fa-trash"></i> Remove
                                    </button>
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
            
            <!-- Menu Tab -->
            <div id="mess-menu" class="card" style="border-radius: 0 0 15px 15px; margin-top: 0; display: none;">
                <div class="card-header">
                    <h3>Weekly Mess Menu</h3>
                </div>
                
                {% set days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'] %}
                {% for day in days %}
                <div style="margin-bottom: 25px; padding: 20px; background: #f9fafb; border-radius: 10px;">
                    <h4 style="color: var(--primary); margin-bottom: 15px;">
                        <i class="fas fa-calendar-day"></i> {{ day }}
                    </h4>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 15px;">
                        {% for item in mess_menu %}
                            {% if item.day == day %}
                            <div style="background: white; padding: 15px; border-radius: 8px; border-left: 4px solid 
                                {% if item.meal_type == 'Breakfast' %}#f59e0b
                                {% elif item.meal_type == 'Lunch' %}#10b981
                                {% else %}#6366f1{% endif %};">
                                <div style="font-weight: 600; color: var(--dark); margin-bottom: 8px;">
                                    <i class="fas fa-utensils"></i> {{ item.meal_type }}
                                </div>
                                <div style="color: #6b7280; font-size: 14px;">{{ item.items }}</div>
                                <button class="btn btn-sm btn-primary" style="margin-top: 10px;" 
                                        onclick="editMenu({{ item.id }}, '{{ item.items }}')">
                                    <i class="fas fa-edit"></i> Edit
                                </button>
                            </div>
                            {% endif %}
                        {% endfor %}
                    </div>
                </div>
                {% endfor %}
            </div>
            
            <!-- Attendance Tab -->
            <div id="mess-attendance" class="card" style="border-radius: 0 0 15px 15px; margin-top: 0; display: none;">
                <div class="card-header">
                    <h3>Mark Mess Attendance</h3>
                </div>
                <form method="POST" action="/mark_mess_attendance">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Date *</label>
                            <input type="date" name="date" value="{{ today_date }}" required>
                        </div>
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for member in mess_members %}
                                <option value="{{ member.student_id }}">{{ member.student_name }}</option>
                                {% endfor %}
                            </select>
                        </div>
                    </div>
                    <div class="form-grid">
                        <div class="form-group">
                            <label style="display: flex; align-items: center; gap: 10px;">
                                <input type="checkbox" name="breakfast" value="1" style="width: auto;">
                                <span>Breakfast</span>
                            </label>
                        </div>
                        <div class="form-group">
                            <label style="display: flex; align-items: center; gap: 10px;">
                                <input type="checkbox" name="lunch" value="1" style="width: auto;">
                                <span>Lunch</span>
                            </label>
                        </div>
                        <div class="form-group">
                            <label style="display: flex; align-items: center; gap: 10px;">
                                <input type="checkbox" name="dinner" value="1" style="width: auto;">
                                <span>Dinner</span>
                            </label>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-check"></i> Mark Attendance
                    </button>
                </form>
                
                <div style="margin-top: 30px;">
                    <h3>Today's Attendance</h3>
                    {% if mess_attendance %}
                    <table>
                        <thead>
                            <tr>
                                <th>Student Name</th>
                                <th>Room</th>
                                <th>Breakfast</th>
                                <th>Lunch</th>
                                <th>Dinner</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for att in mess_attendance %}
                            <tr>
                                <td>{{ att.student_name }}</td>
                                <td>{{ att.room_id if att.room_id else 'N/A' }}</td>
                                <td>
                                    {% if att.breakfast %}
                                    <span class="badge badge-success"><i class="fas fa-check"></i> Yes</span>
                                    {% else %}
                                    <span class="badge badge-danger"><i class="fas fa-times"></i> No</span>
                                    {% endif %}
                                </td>
                                <td>
                                    {% if att.lunch %}
                                    <span class="badge badge-success"><i class="fas fa-check"></i> Yes</span>
                                    {% else %}
                                    <span class="badge badge-danger"><i class="fas fa-times"></i> No</span>
                                    {% endif %}
                                </td>
                                <td>
                                    {% if att.dinner %}
                                    <span class="badge badge-success"><i class="fas fa-check"></i> Yes</span>
                                    {% else %}
                                    <span class="badge badge-danger"><i class="fas fa-times"></i> No</span>
                                    {% endif %}
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                    {% else %}
                    <div class="empty-state">
                        <i class="fas fa-clipboard-list"></i>
                        <h3>No Attendance Marked</h3>
                        <p>Mark attendance for today</p>
                    </div>
                    {% endif %}
                </div>
            </div>
            
            <!-- Bills Tab -->
            <div id="mess-bills" class="card" style="border-radius: 0 0 15px 15px; margin-top: 0; display: none;">
                <div class="card-header">
                    <h3>Generate Mess Bills</h3>
                </div>
                <form method="POST" action="/generate_mess_bills">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Month *</label>
                            <input type="month" name="month_year" value="{{ current_month }}" required>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-file-invoice"></i> Generate Bills for All Members
                    </button>
                </form>
                
                <div style="margin-top: 30px;">
                    <h3>Mess Bills</h3>
                    {% if mess_bills %}
                    <table>
                        <thead>
                            <tr>
                                <th>Student</th>
                                <th>Plan</th>
                                <th>Month</th>
                                <th>Base Charge</th>
                                <th>Meals Taken</th>
                                <th>Total Amount</th>
                                <th>Status</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for bill in mess_bills %}
                            <tr>
                                <td>{{ bill.student_name }}</td>
                                <td><span class="badge badge-info">{{ bill.plan_type }}</span></td>
                                <td>{{ bill.month_year }}</td>
                                <td>₹{{ bill.base_charge }}</td>
                                <td>{{ bill.meals_taken }}</td>
                                <td><strong>₹{{ bill.total_amount }}</strong></td>
                                <td>
                                    <span class="badge badge-{{ 'success' if bill.status == 'Paid' else 'warning' }}">
                                        {{ bill.status }}
                                    </span>
                                </td>
                                <td>
                                    {% if bill.status == 'Pending' %}
                                    <button class="btn btn-sm btn-success" onclick="payMessBill({{ bill.id }})">
                                        <i class="fas fa-check"></i> Mark Paid
                                    </button>
                                    {% endif %}
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                    {% else %}
                    <div class="empty-state">
                        <i class="fas fa-file-invoice"></i>
                        <h3>No Bills Generated</h3>
                        <p>Generate bills for the month</p>
                    </div>
                    {% endif %}
                </div>
            </div>
            
            <!-- Options & Preferences Tab -->
            <div id="mess-options" class="card" style="border-radius: 0 0 15px 15px; margin-top: 0; display: none;">
                <div class="card-header">
                    <h3>Add/Update Mess Options</h3>
                </div>
                <form method="POST" action="/add_mess_options">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for member in mess_members %}
                                <option value="{{ member.student_id }}">{{ member.student_name }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Food Type *</label>
                            <select name="food_type" required>
                                <option value="">Select Type</option>
                                <option value="Vegetarian">🥗 Vegetarian</option>
                                <option value="Non-Vegetarian">🍗 Non-Vegetarian</option>
                                <option value="Vegan">🌱 Vegan</option>
                                <option value="Eggetarian">🥚 Eggetarian</option>
                                <option value="Jain">🕉️ Jain Food</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Meal Time Preference</label>
                            <select name="meal_time_preference">
                                <option value="">No Preference</option>
                                <option value="Early">Early (Before 8 AM, 12 PM, 7 PM)</option>
                                <option value="Regular">Regular (8-9 AM, 12-1 PM, 7-8 PM)</option>
                                <option value="Late">Late (After 9 AM, 1 PM, 8 PM)</option>
                            </select>
                        </div>
                    </div>
                    
                    <div class="form-group">
                        <label>Dietary Restrictions</label>
                        <input type="text" name="dietary_restrictions" placeholder="e.g., No onion, No garlic, Gluten-free">
                    </div>
                    
                    <div class="form-group">
                        <label>Allergies</label>
                        <input type="text" name="allergies" placeholder="e.g., Peanuts, Dairy, Shellfish">
                    </div>
                    
                    <div class="form-group">
                        <label>Special Requirements</label>
                        <textarea name="special_requirements" placeholder="Any other special requirements or notes..."></textarea>
                    </div>
                    
                    <div class="form-group">
                        <label>Custom Meal Preferences</label>
                        <textarea name="custom_meals" placeholder="e.g., Extra spicy, Less oil, No green vegetables"></textarea>
                    </div>
                    
                    <div class="form-group">
                        <label style="display: flex; align-items: center; gap: 10px;">
                            <input type="checkbox" name="tiffin_service" value="1" style="width: auto;">
                            <span>Subscribe to Tiffin Service (Packed meals)</span>
                        </label>
                    </div>
                    
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-save"></i> Save Options
                    </button>
                </form>
                
                <div style="margin-top: 40px;">
                    <div class="card-header">
                        <h3>Mess Options Summary</h3>
                    </div>
                    
                    <!-- Options Stats -->
                    <div class="stats-grid" style="margin: 20px 0;">
                        <div style="background: linear-gradient(135deg, #10b981, #059669); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                            <div style="font-size: 32px; font-weight: bold;">{{ mess_options_stats.vegetarian }}</div>
                            <div>🥗 Vegetarian</div>
                        </div>
                        <div style="background: linear-gradient(135deg, #ef4444, #dc2626); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                            <div style="font-size: 32px; font-weight: bold;">{{ mess_options_stats.non_vegetarian }}</div>
                            <div>🍗 Non-Vegetarian</div>
                        </div>
                        <div style="background: linear-gradient(135deg, #8b5cf6, #7c3aed); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                            <div style="font-size: 32px; font-weight: bold;">{{ mess_options_stats.vegan }}</div>
                            <div>🌱 Vegan</div>
                        </div>
                        <div style="background: linear-gradient(135deg, #f59e0b, #d97706); color: white; padding: 20px; border-radius: 10px; text-align: center;">
                            <div style="font-size: 32px; font-weight: bold;">{{ mess_options_stats.tiffin_users }}</div>
                            <div>📦 Tiffin Users</div>
                        </div>
                    </div>
                    
                    <!-- All Options List -->
                    <h3 style="margin: 30px 0 20px 0;">All Student Preferences</h3>
                    {% if mess_options %}
                    <table>
                        <thead>
                            <tr>
                                <th>Student</th>
                                <th>Room</th>
                                <th>Food Type</th>
                                <th>Restrictions</th>
                                <th>Allergies</th>
                                <th>Meal Time</th>
                                <th>Tiffin</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for option in mess_options %}
                            <tr>
                                <td>{{ option.student_name }}</td>
                                <td>{{ option.room_number if option.room_number else 'N/A' }}</td>
                                <td><span class="badge badge-primary">{{ option.food_type }}</span></td>
                                <td>{{ option.dietary_restrictions if option.dietary_restrictions else '-' }}</td>
                                <td>{{ option.allergies if option.allergies else '-' }}</td>
                                <td>{{ option.meal_time_preference if option.meal_time_preference else '-' }}</td>
                                <td>
                                    {% if option.tiffin_service %}
                                    <span class="badge badge-success">Yes</span>
                                    {% else %}
                                    <span class="badge badge-danger">No</span>
                                    {% endif %}
                                </td>
                                <td>
                                    <button class="btn btn-sm btn-primary" onclick="viewOptionDetails({{ option.student_id }}, '{{ option.student_name }}', '{{ option.food_type }}', '{{ option.dietary_restrictions }}', '{{ option.allergies }}', '{{ option.special_requirements }}', '{{ option.custom_meals }}')">
                                        <i class="fas fa-eye"></i> View
                                    </button>
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                    {% else %}
                    <div class="empty-state">
                        <i class="fas fa-clipboard-list"></i>
                        <h3>No Options Set</h3>
                        <p>Add meal preferences for students</p>
                    </div>
                    {% endif %}
                </div>
            </div>
            
            <!-- Special Requests Tab -->
            <div id="mess-requests" class="card" style="border-radius: 0 0 15px 15px; margin-top: 0; display: none;">
                <div class="card-header">
                    <h3>Add Special Request</h3>
                </div>
                <form method="POST" action="/add_special_request">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for member in mess_members %}
                                <option value="{{ member.student_id }}">{{ member.student_name }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Request Type *</label>
                            <select name="request_type" required>
                                <option value="">Select Type</option>
                                <option value="Special Meal">🍽️ Special Meal</option>
                                <option value="Diet Change">🥗 Temporary Diet Change</option>
                                <option value="Extra Portion">➕ Extra Portion</option>
                                <option value="Skip Meal">⏭️ Skip Meal</option>
                                <option value="Guest Meal">👥 Guest Meal</option>
                                <option value="Birthday Special">🎂 Birthday Special</option>
                                <option value="Other">📝 Other</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Date Needed *</label>
                            <input type="date" name="date_needed" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Description *</label>
                        <textarea name="description" required placeholder="Describe your special request in detail..."></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-paper-plane"></i> Submit Request
                    </button>
                </form>
                
                <div style="margin-top: 40px;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
                        <h3>Special Requests</h3>
                        <div>
                            <span class="badge badge-warning" style="padding: 10px 15px; font-size: 14px;">
                                {{ mess_options_stats.pending_requests }} Pending
                            </span>
                        </div>
                    </div>
                    
                    {% if special_requests %}
                    <table>
                        <thead>
                            <tr>
                                <th>Student</th>
                                <th>Room</th>
                                <th>Request Type</th>
                                <th>Description</th>
                                <th>Date Needed</th>
                                <th>Status</th>
                                <th>Requested On</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for req in special_requests %}
                            <tr>
                                <td>{{ req.student_name }}</td>
                                <td>{{ req.room_number if req.room_number else 'N/A' }}</td>
                                <td><span class="badge badge-info">{{ req.request_type }}</span></td>
                                <td>{{ req.description[:50] }}...</td>
                                <td>{{ req.date_needed }}</td>
                                <td>
                                    <span class="badge badge-{{ 'success' if req.status == 'Resolved' else 'warning' }}">
                                        {{ req.status }}
                                    </span>
                                </td>
                                <td>{{ req.created_at[:10] }}</td>
                                <td>
                                    {% if req.status == 'Pending' %}
                                    <button class="btn btn-sm btn-success" onclick="resolveRequest({{ req.id }})">
                                        <i class="fas fa-check"></i> Resolve
                                    </button>
                                    {% else %}
                                    <span style="color: #10b981;">✓ Done</span>
                                    {% endif %}
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                    {% else %}
                    <div class="empty-state">
                        <i class="fas fa-hands-helping"></i>
                        <h3>No Special Requests</h3>
                        <p>Special requests will appear here</p>
                    </div>
                    {% endif %}
                </div>
            </div>
            
            <!-- Feedback Tab -->
            <div id="mess-feedback" class="card" style="border-radius: 0 0 15px 15px; margin-top: 0; display: none;">
                <div class="card-header">
                    <h3>Add Feedback</h3>
                </div>
                <form method="POST" action="/add_mess_feedback">
                    <div class="form-grid">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for member in mess_members %}
                                <option value="{{ member.student_id }}">{{ member.student_name }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Rating (1-5) *</label>
                            <select name="rating" required>
                                <option value="">Select Rating</option>
                                <option value="5">⭐⭐⭐⭐⭐ Excellent</option>
                                <option value="4">⭐⭐⭐⭐ Good</option>
                                <option value="3">⭐⭐⭐ Average</option>
                                <option value="2">⭐⭐ Below Average</option>
                                <option value="1">⭐ Poor</option>
                            </select>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Feedback/Comments</label>
                        <textarea name="feedback" placeholder="Your feedback about mess food and service..."></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-paper-plane"></i> Submit Feedback
                    </button>
                </form>
                
                <div style="margin-top: 30px;">
                    <div style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 25px; border-radius: 15px; text-align: center; margin-bottom: 20px;">
                        <div style="font-size: 48px; font-weight: bold;">{{ "%.1f"|format(mess_stats.avg_rating) }} ⭐</div>
                        <div style="font-size: 18px; opacity: 0.9;">Average Rating</div>
                    </div>
                    
                    <h3>Recent Feedback</h3>
                    {% for fb in mess_feedback %}
                    <div style="background: #f9fafb; padding: 20px; border-radius: 10px; margin-bottom: 15px; border-left: 4px solid var(--primary);">
                        <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 10px;">
                            <div>
                                <strong>{{ fb.student_name }}</strong>
                                <div style="color: #f59e0b; margin-top: 5px;">
                                    {% for i in range(fb.rating) %}⭐{% endfor %}
                                </div>
                            </div>
                            <div style="color: #6b7280; font-size: 13px;">{{ fb.created_at[:10] }}</div>
                        </div>
                        <p style="color: #6b7280; margin: 0;">{{ fb.feedback if fb.feedback else 'No comments' }}</p>
                    </div>
                    {% endfor %}
                </div>
            </div>
        </div>
    </div>
    
    <!-- View Option Details Modal -->
    <div id="optionDetailsModal" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3>Mess Preference Details</h3>
                <button class="close-modal" onclick="closeModal('optionDetailsModal')">&times;</button>
            </div>
            <div id="optionDetailsContent" style="line-height: 1.8;">
                <!-- Content will be filled by JavaScript -->
            </div>
        </div>
    </div>
    
    <!-- Assign Room Modal -->
    <div id="assignModal" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3>Assign Room to Student</h3>
                <button class="close-modal" onclick="closeModal('assignModal')">&times;</button>
            </div>
            <form method="POST" action="/assign_room">
                <input type="hidden" name="room_id" id="modal_room_id">
                <div class="form-group">
                    <label>Select Student *</label>
                    <select name="student_id" required>
                        <option value="">Choose Student</option>
                        {% for student in students %}
                        <option value="{{ student.id }}">{{ student.name }} (ID: {{ student.id }})</option>
                        {% endfor %}
                    </select>
                </div>
                <button type="submit" class="btn btn-primary">
                    <i class="fas fa-check"></i> Assign
                </button>
            </form>
        </div>
    </div>
    
    <!-- Edit Menu Modal -->
    <div id="editMenuModal" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3>Edit Menu Item</h3>
                <button class="close-modal" onclick="closeModal('editMenuModal')">&times;</button>
            </div>
            <form method="POST" action="/update_menu">
                <input type="hidden" name="menu_id" id="edit_menu_id">
                <div class="form-group">
                    <label>Menu Items *</label>
                    <textarea name="items" id="edit_menu_items" required></textarea>
                </div>
                <button type="submit" class="btn btn-primary">
                    <i class="fas fa-save"></i> Save Changes
                </button>
            </form>
        </div>
    </div>
    
    <script>
        // Navigation
        function showSection(sectionId) {
            // Hide all sections
            document.querySelectorAll('.content-section').forEach(section => {
                section.classList.remove('active');
            });
            
            // Remove active class from nav items
            document.querySelectorAll('.nav-item').forEach(item => {
                item.classList.remove('active');
            });
            
            // Show selected section
            document.getElementById(sectionId).classList.add('active');
            event.target.classList.add('active');
            
            // Update page title
            const titles = {
                'dashboard': 'Dashboard',
                'students': 'Students Management',
                'rooms': 'Rooms Management',
                'payments': 'Payments',
                'complaints': 'Complaints',
                'visitors': 'Visitors Log',
                'notices': 'Notice Board',
                'reports': 'Reports & Analytics',
                'mess': 'Mess Management'
            };
            document.getElementById('page-title').textContent = titles[sectionId];
        }
        
        // Mess Tabs
        function showMessTab(tabName) {
            document.getElementById('mess-members').style.display = 'none';
            document.getElementById('mess-menu').style.display = 'none';
            document.getElementById('mess-attendance').style.display = 'none';
            document.getElementById('mess-bills').style.display = 'none';
            document.getElementById('mess-options').style.display = 'none';
            document.getElementById('mess-requests').style.display = 'none';
            document.getElementById('mess-feedback').style.display = 'none';
            
            document.getElementById('mess-' + tabName).style.display = 'block';
            
            // Update active tab
            event.target.parentElement.querySelectorAll('.nav-tab').forEach(tab => {
                tab.classList.remove('active');
            });
            event.target.classList.add('active');
        }
        
        // Search table
        function searchTable(inputId, tableId) {
            const input = document.getElementById(inputId);
            const filter = input.value.toLowerCase();
            const table = document.getElementById(tableId);
            const tr = table.getElementsByTagName('tr');
            
            for (let i = 1; i < tr.length; i++) {
                const td = tr[i].getElementsByTagName('td');
                let found = false;
                
                for (let j = 0; j < td.length; j++) {
                    if (td[j]) {
                        const txtValue = td[j].textContent || td[j].innerText;
                        if (txtValue.toLowerCase().indexOf(filter) > -1) {
                            found = true;
                            break;
                        }
                    }
                }
                
                tr[i].style.display = found ? '' : 'none';
            }
        }
        
        // Modal functions
        function showAssignModal(roomId) {
            document.getElementById('modal_room_id').value = roomId;
            document.getElementById('assignModal').classList.add('active');
        }
        
        function editMenu(menuId, items) {
            document.getElementById('edit_menu_id').value = menuId;
            document.getElementById('edit_menu_items').value = items;
            document.getElementById('editMenuModal').classList.add('active');
        }
        
        function closeModal(modalId) {
            document.getElementById(modalId).classList.remove('active');
        }
        
        // Remove student
        function removeStudent(studentId) {
            if (confirm('Are you sure you want to remove this student?')) {
                fetch('/remove_student/' + studentId, {
                    method: 'POST'
                }).then(() => location.reload());
            }
        }
        
        // Resolve complaint
        function resolveComplaint(complaintId) {
            if (confirm('Mark this complaint as resolved?')) {
                fetch('/resolve_complaint/' + complaintId, {
                    method: 'POST'
                }).then(() => location.reload());
            }
        }
        
        // Checkout visitor
        function checkoutVisitor(visitorId) {
            fetch('/checkout_visitor/' + visitorId, {
                method: 'POST'
            }).then(() => location.reload());
        }
        
        // Mess functions
        function removeMessMember(memberId) {
            if (confirm('Are you sure you want to remove this mess member?')) {
                fetch('/remove_mess_member/' + memberId, {
                    method: 'POST'
                }).then(() => location.reload());
            }
        }
        
        function payMessBill(billId) {
            if (confirm('Mark this bill as paid?')) {
                fetch('/pay_mess_bill/' + billId, {
                    method: 'POST'
                }).then(() => location.reload());
            }
        }
        
        function resolveRequest(requestId) {
            if (confirm('Mark this special request as resolved?')) {
                fetch('/resolve_special_request/' + requestId, {
                    method: 'POST'
                }).then(() => location.reload());
            }
        }
        
        function viewOptionDetails(studentId, name, foodType, restrictions, allergies, special, custom) {
            const content = `
                <div style="padding: 20px;">
                    <h4 style="color: var(--primary); margin-bottom: 20px;">📋 ${name}'s Preferences</h4>
                    
                    <div style="margin-bottom: 15px;">
                        <strong style="color: var(--dark);">Food Type:</strong>
                        <div style="color: #6b7280; margin-top: 5px;">${foodType}</div>
                    </div>
                    
                    <div style="margin-bottom: 15px;">
                        <strong style="color: var(--dark);">Dietary Restrictions:</strong>
                        <div style="color: #6b7280; margin-top: 5px;">${restrictions || 'None'}</div>
                    </div>
                    
                    <div style="margin-bottom: 15px;">
                        <strong style="color: var(--dark);">Allergies:</strong>
                        <div style="color: #6b7280; margin-top: 5px;">${allergies || 'None'}</div>
                    </div>
                    
                    <div style="margin-bottom: 15px;">
                        <strong style="color: var(--dark);">Special Requirements:</strong>
                        <div style="color: #6b7280; margin-top: 5px;">${special || 'None'}</div>
                    </div>
                    
                    <div style="margin-bottom: 15px;">
                        <strong style="color: var(--dark);">Custom Meal Preferences:</strong>
                        <div style="color: #6b7280; margin-top: 5px;">${custom || 'None'}</div>
                    </div>
                </div>
            `;
            
            document.getElementById('optionDetailsContent').innerHTML = content;
            document.getElementById('optionDetailsModal').classList.add('active');
        }
        
        // Close modal on outside click
        window.onclick = function(event) {
            if (event.target.classList.contains('modal')) {
                event.target.classList.remove('active');
            }
        }
    </script>
</body>
</html>
'''

LOGIN_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Hostel Management Pro</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        
        .login-container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
            max-width: 450px;
            width: 100%;
        }
        
        .login-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }
        
        .login-header i {
            font-size: 64px;
            margin-bottom: 20px;
        }
        
        .login-header h1 {
            font-size: 32px;
            margin-bottom: 10px;
        }
        
        .login-header p {
            opacity: 0.9;
            font-size: 16px;
        }
        
        .login-body {
            padding: 40px;
        }
        
        .form-group {
            margin-bottom: 25px;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #333;
        }
        
        .form-group input {
            width: 100%;
            padding: 15px;
            border: 2px solid #e5e7eb;
            border-radius: 10px;
            font-size: 16px;
            transition: all 0.3s;
        }
        
        .form-group input:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        .btn-login {
            width: 100%;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn-login:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);
        }
        
        .alert {
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            background: #fee2e2;
            color: #991b1b;
            border-left: 4px solid #ef4444;
        }
        
        .info-box {
            background: #f9fafb;
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
            text-align: center;
        }
        
        .info-box p {
            color: #6b7280;
            margin: 5px 0;
        }
        
        .info-box strong {
            color: #667eea;
        }
    </style>
</head>
<body>
    <div class="login-container">
        <div class="login-header">
            <i class="fas fa-hotel"></i>
            <h1>HostelPro</h1>
            <p>Management System</p>
        </div>
        
        <div class="login-body">
            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, message in messages %}
                        <div class="alert">{{ message }}</div>
                    {% endfor %}
                {% endif %}
            {% endwith %}
            
            <form method="POST">
                <div class="form-group">
                    <label>Username</label>
                    <input type="text" name="username" required autofocus>
                </div>
                
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" required>
                </div>
                
                <button type="submit" class="btn-login">
                    <i class="fas fa-sign-in-alt"></i> Login
                </button>
            </form>
            
            <div class="info-box">
                <p><strong>Default Credentials:</strong></p>
                <p>Username: <strong>admin</strong></p>
                <p>Password: <strong>admin123</strong></p>
            </div>
        </div>
    </div>
</body>
</html>
'''

# Routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = db.verify_user(username, password)
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password!', 'danger')
    
    return render_template_string(LOGIN_TEMPLATE)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    stats = db.get_dashboard_stats()
    students = db.get_all_students()
    rooms = db.get_all_rooms()
    payments = db.get_all_payments()
    complaints = db.get_all_complaints()
    visitors = db.get_active_visitors()
    notices = db.get_active_notices()
    pending_payments = db.get_pending_payments()
    
    # Mess data
    mess_members = db.get_all_mess_members()
    mess_menu = db.get_mess_menu()
    mess_stats = db.get_mess_stats()
    today_date = datetime.now().strftime('%Y-%m-%d')
    mess_attendance = db.get_mess_attendance(today_date)
    current_month = datetime.now().strftime('%Y-%m')
    mess_bills = db.get_mess_bills(current_month)
    mess_feedback = db.get_mess_feedback()
    mess_options = db.get_mess_options()
    mess_options_stats = db.get_mess_options_stats()
    special_requests = db.get_special_requests()
    
    return render_template_string(HTML_TEMPLATE,
                                 stats=stats,
                                 students=students,
                                 recent_students=students,
                                 rooms=rooms,
                                 payments=payments,
                                 complaints=complaints,
                                 visitors=visitors,
                                 notices=notices,
                                 pending_payments=pending_payments,
                                 mess_members=mess_members,
                                 mess_menu=mess_menu,
                                 mess_stats=mess_stats,
                                 today_date=today_date,
                                 mess_attendance=mess_attendance,
                                 current_month=current_month,
                                 mess_bills=mess_bills,
                                 mess_feedback=mess_feedback,
                                 mess_options=mess_options,
                                 mess_options_stats=mess_options_stats,
                                 special_requests=special_requests,
                                 session=session)

@app.route('/add_student', methods=['POST'])
@login_required
def add_student():
    db.add_student(
        request.form['name'],
        int(request.form['age']),
        request.form['gender'],
        request.form['phone'],
        request.form['email'],
        request.form['address'],
        request.form['guardian_name'],
        request.form['guardian_phone']
    )
    flash('Student added successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_room', methods=['POST'])
@login_required
def add_room():
    db.add_room(
        request.form['room_number'],
        int(request.form['floor']),
        int(request.form['capacity']),
        request.form['room_type'],
        float(request.form['rent']),
        request.form.get('amenities', '')
    )
    flash('Room added successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/assign_room', methods=['POST'])
@login_required
def assign_room():
    db.assign_room(
        int(request.form['student_id']),
        int(request.form['room_id'])
    )
    flash('Room assigned successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/remove_student/<int:student_id>', methods=['POST'])
@login_required
def remove_student(student_id):
    db.remove_student(student_id)
    flash('Student removed successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_payment', methods=['POST'])
@login_required
def add_payment():
    month_year = request.form['month_year']
    receipt_no = db.add_payment(
        int(request.form['student_id']),
        float(request.form['amount']),
        request.form['payment_type'],
        request.form['payment_method'],
        month_year
    )
    flash(f'Payment added successfully! Receipt No: {receipt_no}', 'success')
    return redirect(url_for('index'))

@app.route('/add_complaint', methods=['POST'])
@login_required
def add_complaint():
    db.add_complaint(
        int(request.form['student_id']),
        request.form['complaint_type'],
        request.form['description']
    )
    flash('Complaint submitted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/resolve_complaint/<int:complaint_id>', methods=['POST'])
@login_required
def resolve_complaint(complaint_id):
    db.resolve_complaint(complaint_id)
    flash('Complaint resolved successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_visitor', methods=['POST'])
@login_required
def add_visitor():
    db.add_visitor(
        int(request.form['student_id']),
        request.form['visitor_name'],
        request.form['visitor_phone'],
        request.form.get('purpose', '')
    )
    flash('Visitor checked in successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/checkout_visitor/<int:visitor_id>', methods=['POST'])
@login_required
def checkout_visitor(visitor_id):
    db.checkout_visitor(visitor_id)
    flash('Visitor checked out successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_notice', methods=['POST'])
@login_required
def add_notice():
    db.add_notice(
        request.form['title'],
        request.form['description'],
        request.form['priority'],
        request.form['valid_until']
    )
    flash('Notice posted successfully!', 'success')
    return redirect(url_for('index'))

# Mess Management Routes
@app.route('/add_mess_member', methods=['POST'])
@login_required
def add_mess_member():
    db.add_mess_member(
        int(request.form['student_id']),
        request.form['plan_type'],
        float(request.form['monthly_charge'])
    )
    flash('Mess member added successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/remove_mess_member/<int:member_id>', methods=['POST'])
@login_required
def remove_mess_member(member_id):
    db.remove_mess_member(member_id)
    flash('Mess member removed successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/update_menu', methods=['POST'])
@login_required
def update_menu():
    db.update_menu_item(
        int(request.form['menu_id']),
        request.form['items']
    )
    flash('Menu updated successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/mark_mess_attendance', methods=['POST'])
@login_required
def mark_mess_attendance():
    breakfast = 1 if request.form.get('breakfast') else 0
    lunch = 1 if request.form.get('lunch') else 0
    dinner = 1 if request.form.get('dinner') else 0
    
    db.mark_mess_attendance(
        int(request.form['student_id']),
        request.form['date'],
        breakfast,
        lunch,
        dinner
    )
    flash('Mess attendance marked successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/generate_mess_bills', methods=['POST'])
@login_required
def generate_mess_bills():
    month_year = request.form['month_year']
    mess_members = db.get_all_mess_members()
    
    count = 0
    for member in mess_members:
        result = db.generate_mess_bill(member['student_id'], month_year)
        if result:
            count += 1
    
    flash(f'Bills generated successfully for {count} members!', 'success')
    return redirect(url_for('index'))

@app.route('/pay_mess_bill/<int:bill_id>', methods=['POST'])
@login_required
def pay_mess_bill(bill_id):
    db.pay_mess_bill(bill_id)
    flash('Bill marked as paid successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_mess_feedback', methods=['POST'])
@login_required
def add_mess_feedback():
    db.add_mess_feedback(
        int(request.form['student_id']),
        int(request.form['rating']),
        request.form.get('feedback', '')
    )
    flash('Feedback submitted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_mess_options', methods=['POST'])
@login_required
def add_mess_options():
    tiffin_service = 1 if request.form.get('tiffin_service') else 0
    
    db.add_mess_options(
        int(request.form['student_id']),
        request.form['food_type'],
        request.form.get('dietary_restrictions', ''),
        request.form.get('allergies', ''),
        request.form.get('meal_time_preference', ''),
        request.form.get('special_requirements', ''),
        tiffin_service,
        request.form.get('custom_meals', '')
    )
    flash('Mess options saved successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/add_special_request', methods=['POST'])
@login_required
def add_special_request():
    db.add_special_request(
        int(request.form['student_id']),
        request.form['request_type'],
        request.form['description'],
        request.form['date_needed']
    )
    flash('Special request submitted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/resolve_special_request/<int:request_id>', methods=['POST'])
@login_required
def resolve_special_request(request_id):
    db.resolve_special_request(request_id)
    flash('Special request resolved successfully!', 'success')
    return redirect(url_for('index'))

def open_browser():
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    Timer(1, open_browser).start()
    app.run(debug=True, use_reloader=False)
    import os

if __name__ == "__main__":
    # Render deployment compatible run
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)