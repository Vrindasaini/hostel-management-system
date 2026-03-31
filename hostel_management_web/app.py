from flask import Flask, render_template_string, request, redirect, url_for, jsonify
from database import Database
import webbrowser
from threading import Timer

app = Flask(__name__)
db = Database()

# HTML Template with modern UI
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hostel Management System</title>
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
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .nav-tabs {
            display: flex;
            background: #f8f9fa;
            border-bottom: 2px solid #dee2e6;
            overflow-x: auto;
        }
        
        .nav-tab {
            padding: 15px 25px;
            cursor: pointer;
            border: none;
            background: transparent;
            font-size: 16px;
            font-weight: 500;
            transition: all 0.3s;
            white-space: nowrap;
        }
        
        .nav-tab:hover {
            background: #e9ecef;
        }
        
        .nav-tab.active {
            background: white;
            border-bottom: 3px solid #667eea;
            color: #667eea;
        }
        
        .tab-content {
            display: none;
            padding: 30px;
            animation: fadeIn 0.3s;
        }
        
        .tab-content.active {
            display: block;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: 600;
            color: #333;
        }
        
        input, select {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.3s;
        }
        
        input:focus, select:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .btn {
            padding: 12px 30px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        .btn-danger {
            background: #dc3545;
            color: white;
        }
        
        .btn-danger:hover {
            background: #c82333;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        
        th, td {
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid #dee2e6;
        }
        
        th {
            background: #f8f9fa;
            font-weight: 600;
            color: #495057;
        }
        
        tr:hover {
            background: #f8f9fa;
        }
        
        .badge {
            padding: 5px 10px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }
        
        .badge-success {
            background: #d4edda;
            color: #155724;
        }
        
        .badge-danger {
            background: #f8d7da;
            color: #721c24;
        }
        
        .alert {
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
        }
        
        .alert-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .alert-error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .card {
            background: white;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .stat-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
        }
        
        .stat-card h3 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .stat-card p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .search-box {
            margin-bottom: 20px;
        }
        
        .search-box input {
            width: 100%;
            max-width: 500px;
        }
        
        .form-row {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏨 Hostel Management System</h1>
            <p>Manage your hostel efficiently and effectively</p>
        </div>
        
        <div class="nav-tabs">
            <button class="nav-tab active" onclick="showTab('dashboard')">📊 Dashboard</button>
            <button class="nav-tab" onclick="showTab('students')">👨‍🎓 Students</button>
            <button class="nav-tab" onclick="showTab('rooms')">🏠 Rooms</button>
            <button class="nav-tab" onclick="showTab('assign')">🔗 Assign Room</button>
            <button class="nav-tab" onclick="showTab('payments')">💰 Payments</button>
        </div>
        
        <!-- Dashboard Tab -->
        <div id="dashboard" class="tab-content active">
            <div class="stats-grid">
                <div class="stat-card">
                    <h3>{{ stats.total_students }}</h3>
                    <p>Total Students</p>
                </div>
                <div class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                    <h3>{{ stats.total_rooms }}</h3>
                    <p>Total Rooms</p>
                </div>
                <div class="stat-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                    <h3>{{ stats.available_rooms }}</h3>
                    <p>Available Rooms</p>
                </div>
                <div class="stat-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                    <h3>{{ stats.occupied_rooms }}</h3>
                    <p>Occupied Rooms</p>
                </div>
            </div>
            
            <h2>Recent Students</h2>
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Age</th>
                        <th>Gender</th>
                        <th>Phone</th>
                        <th>Email</th>
                        <th>Room</th>
                    </tr>
                </thead>
                <tbody>
                    {% for student in recent_students %}
                    <tr>
                        <td>{{ student[0] }}</td>
                        <td>{{ student[1] }}</td>
                        <td>{{ student[2] }}</td>
                        <td>{{ student[3] }}</td>
                        <td>{{ student[4] }}</td>
                        <td>{{ student[5] }}</td>
                        <td>{{ student[8] if student[8] else 'Not Assigned' }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        
        <!-- Students Tab -->
        <div id="students" class="tab-content">
            <div class="card">
                <h2>Add New Student</h2>
                <form method="POST" action="/add_student">
                    <div class="form-row">
                        <div class="form-group">
                            <label>Name *</label>
                            <input type="text" name="name" required>
                        </div>
                        <div class="form-group">
                            <label>Age *</label>
                            <input type="number" name="age" required>
                        </div>
                        <div class="form-group">
                            <label>Gender *</label>
                            <select name="gender" required>
                                <option value="">Select Gender</option>
                                <option value="M">Male</option>
                                <option value="F">Female</option>
                                <option value="Other">Other</option>
                            </select>
                        </div>
                    </div>
                    <div class="form-row">
                        <div class="form-group">
                            <label>Phone *</label>
                            <input type="text" name="phone" required>
                        </div>
                        <div class="form-group">
                            <label>Email *</label>
                            <input type="email" name="email" required>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">Add Student</button>
                </form>
            </div>
            
            <div class="search-box">
                <input type="text" id="studentSearch" placeholder="🔍 Search students by name, email, or phone..." onkeyup="searchStudents()">
            </div>
            
            <h2>All Students</h2>
            <table id="studentsTable">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Age</th>
                        <th>Gender</th>
                        <th>Phone</th>
                        <th>Email</th>
                        <th>Room</th>
                        <th>Admission Date</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for student in students %}
                    <tr>
                        <td>{{ student[0] }}</td>
                        <td>{{ student[1] }}</td>
                        <td>{{ student[2] }}</td>
                        <td>{{ student[3] }}</td>
                        <td>{{ student[4] }}</td>
                        <td>{{ student[5] }}</td>
                        <td>{{ student[8] if student[8] else 'Not Assigned' }}</td>
                        <td>{{ student[7] }}</td>
                        <td>
                            <form method="POST" action="/remove_student/{{ student[0] }}" style="display:inline;">
                                <button type="submit" class="btn btn-danger" onclick="return confirm('Are you sure?')">Remove</button>
                            </form>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        
        <!-- Rooms Tab -->
        <div id="rooms" class="tab-content">
            <div class="card">
                <h2>Add New Room</h2>
                <form method="POST" action="/add_room">
                    <div class="form-row">
                        <div class="form-group">
                            <label>Room Number *</label>
                            <input type="text" name="room_number" required>
                        </div>
                        <div class="form-group">
                            <label>Capacity *</label>
                            <input type="number" name="capacity" required>
                        </div>
                        <div class="form-group">
                            <label>Room Type *</label>
                            <select name="room_type" required>
                                <option value="">Select Type</option>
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
                    <button type="submit" class="btn btn-primary">Add Room</button>
                </form>
            </div>
            
            <h2>All Rooms</h2>
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Room Number</th>
                        <th>Type</th>
                        <th>Capacity</th>
                        <th>Occupied</th>
                        <th>Available</th>
                        <th>Rent (₹)</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for room in rooms %}
                    <tr>
                        <td>{{ room[0] }}</td>
                        <td>{{ room[1] }}</td>
                        <td>{{ room[4] }}</td>
                        <td>{{ room[2] }}</td>
                        <td>{{ room[3] }}</td>
                        <td>{{ room[2] - room[3] }}</td>
                        <td>₹{{ room[5] }}</td>
                        <td>
                            {% if room[3] < room[2] %}
                                <span class="badge badge-success">Available</span>
                            {% else %}
                                <span class="badge badge-danger">Full</span>
                            {% endif %}
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        
        <!-- Assign Room Tab -->
        <div id="assign" class="tab-content">
            <div class="card">
                <h2>Assign Room to Student</h2>
                <form method="POST" action="/assign_room">
                    <div class="form-row">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for student in students %}
                                <option value="{{ student[0] }}">{{ student[1] }} (ID: {{ student[0] }})</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Select Room *</label>
                            <select name="room_id" required>
                                <option value="">Choose Room</option>
                                {% for room in available_rooms %}
                                <option value="{{ room[0] }}">
                                    Room {{ room[1] }} - {{ room[4] }} ({{ room[2] - room[3] }} slots available)
                                </option>
                                {% endfor %}
                            </select>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">Assign Room</button>
                </form>
            </div>
        </div>
        
        <!-- Payments Tab -->
        <div id="payments" class="tab-content">
            <div class="card">
                <h2>Add Payment</h2>
                <form method="POST" action="/add_payment">
                    <div class="form-row">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for student in students %}
                                <option value="{{ student[0] }}">{{ student[1] }} (ID: {{ student[0] }})</option>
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
                    </div>
                    <button type="submit" class="btn btn-primary">Add Payment</button>
                </form>
            </div>
            
            <div class="card">
                <h2>View Student Payments</h2>
                <form method="GET" action="/view_payments">
                    <div class="form-row">
                        <div class="form-group">
                            <label>Select Student *</label>
                            <select name="student_id" required>
                                <option value="">Choose Student</option>
                                {% for student in students %}
                                <option value="{{ student[0] }}">{{ student[1] }} (ID: {{ student[0] }})</option>
                                {% endfor %}
                            </select>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">View Payments</button>
                </form>
            </div>
            
            {% if payments %}
            <h2>Payment History</h2>
            <table>
                <thead>
                    <tr>
                        <th>Payment ID</th>
                        <th>Amount (₹)</th>
                        <th>Date</th>
                        <th>Type</th>
                    </tr>
                </thead>
                <tbody>
                    {% for payment in payments %}
                    <tr>
                        <td>{{ payment[0] }}</td>
                        <td>₹{{ payment[2] }}</td>
                        <td>{{ payment[3] }}</td>
                        <td>{{ payment[4] }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            <div class="alert alert-success">
                <strong>Total Paid: ₹{{ total_paid }}</strong>
            </div>
            {% endif %}
        </div>
    </div>
    
    <script>
        function showTab(tabName) {
            // Hide all tabs
            var tabs = document.getElementsByClassName('tab-content');
            for (var i = 0; i < tabs.length; i++) {
                tabs[i].classList.remove('active');
            }
            
            // Remove active class from all nav tabs
            var navTabs = document.getElementsByClassName('nav-tab');
            for (var i = 0; i < navTabs.length; i++) {
                navTabs[i].classList.remove('active');
            }
            
            // Show selected tab
            document.getElementById(tabName).classList.add('active');
            event.target.classList.add('active');
        }
        
        function searchStudents() {
            var input = document.getElementById('studentSearch');
            var filter = input.value.toLowerCase();
            var table = document.getElementById('studentsTable');
            var tr = table.getElementsByTagName('tr');
            
            for (var i = 1; i < tr.length; i++) {
                var td = tr[i].getElementsByTagName('td');
                var found = false;
                
                for (var j = 0; j < td.length; j++) {
                    if (td[j]) {
                        var txtValue = td[j].textContent || td[j].innerText;
                        if (txtValue.toLowerCase().indexOf(filter) > -1) {
                            found = true;
                            break;
                        }
                    }
                }
                
                if (found) {
                    tr[i].style.display = '';
                } else {
                    tr[i].style.display = 'none';
                }
            }
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    students = db.get_all_students()
    rooms = db.get_all_rooms()
    available_rooms = db.get_available_rooms()
    
    # Calculate stats
    stats = {
        'total_students': len(students),
        'total_rooms': len(rooms),
        'available_rooms': len(available_rooms),
        'occupied_rooms': len(rooms) - len(available_rooms)
    }
    
    # Get recent 5 students
    recent_students = students[-5:] if len(students) > 5 else students
    
    return render_template_string(HTML_TEMPLATE, 
                                 students=students, 
                                 rooms=rooms, 
                                 available_rooms=available_rooms,
                                 stats=stats,
                                 recent_students=recent_students,
                                 payments=None,
                                 total_paid=0)

@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form['name']
    age = int(request.form['age'])
    gender = request.form['gender']
    phone = request.form['phone']
    email = request.form['email']
    
    db.add_student(name, age, gender, phone, email)
    return redirect(url_for('index'))

@app.route('/add_room', methods=['POST'])
def add_room():
    room_number = request.form['room_number']
    capacity = int(request.form['capacity'])
    room_type = request.form['room_type']
    rent = float(request.form['rent'])
    
    db.add_room(room_number, capacity, room_type, rent)
    return redirect(url_for('index'))

@app.route('/assign_room', methods=['POST'])
def assign_room():
    student_id = int(request.form['student_id'])
    room_id = int(request.form['room_id'])
    
    db.assign_room(student_id, room_id)
    return redirect(url_for('index'))

@app.route('/remove_student/<int:student_id>', methods=['POST'])
def remove_student(student_id):
    db.remove_student(student_id)
    return redirect(url_for('index'))

@app.route('/add_payment', methods=['POST'])
def add_payment():
    student_id = int(request.form['student_id'])
    amount = float(request.form['amount'])
    payment_type = request.form['payment_type']
    
    db.add_payment(student_id, amount, payment_type)
    return redirect(url_for('index'))

@app.route('/view_payments', methods=['GET'])
def view_payments():
    student_id = int(request.args.get('student_id'))
    payments = db.get_student_payments(student_id)
    total_paid = sum([p[2] for p in payments])
    
    students = db.get_all_students()
    rooms = db.get_all_rooms()
    available_rooms = db.get_available_rooms()
    
    stats = {
        'total_students': len(students),
        'total_rooms': len(rooms),
        'available_rooms': len(available_rooms),
        'occupied_rooms': len(rooms) - len(available_rooms)
    }
    
    recent_students = students[-5:] if len(students) > 5 else students
    
    return render_template_string(HTML_TEMPLATE,
                                 students=students,
                                 rooms=rooms,
                                 available_rooms=available_rooms,
                                 stats=stats,
                                 recent_students=recent_students,
                                 payments=payments,
                                 total_paid=total_paid)

def open_browser():
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    Timer(1, open_browser).start()
    app.run(debug=True, use_reloader=False)