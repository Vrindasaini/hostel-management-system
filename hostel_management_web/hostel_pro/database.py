import sqlite3
from datetime import datetime
import hashlib

class Database:
    def __init__(self, db_name='hostel_pro.db'):
        self.db_name = db_name
        self.create_tables()
        self.create_default_admin()
        self.create_default_menu()
    
    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn
    
    def create_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            created_at TEXT NOT NULL
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            address TEXT,
            guardian_name TEXT,
            guardian_phone TEXT,
            room_id INTEGER,
            admission_date TEXT NOT NULL,
            status TEXT DEFAULT 'Active',
            photo TEXT,
            FOREIGN KEY (room_id) REFERENCES rooms (id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS rooms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_number TEXT UNIQUE NOT NULL,
            floor INTEGER NOT NULL,
            capacity INTEGER NOT NULL,
            occupied INTEGER DEFAULT 0,
            room_type TEXT NOT NULL,
            rent REAL NOT NULL,
            amenities TEXT,
            status TEXT DEFAULT 'Available'
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            payment_date TEXT NOT NULL,
            payment_type TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            month_year TEXT,
            status TEXT DEFAULT 'Completed',
            receipt_no TEXT,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            complaint_type TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TEXT NOT NULL,
            resolved_at TEXT,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            visitor_name TEXT NOT NULL,
            visitor_phone TEXT NOT NULL,
            purpose TEXT,
            check_in TEXT NOT NULL,
            check_out TEXT,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS notices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT DEFAULT 'Normal',
            created_at TEXT NOT NULL,
            valid_until TEXT
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS mess_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            plan_type TEXT NOT NULL,
            monthly_charge REAL NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT,
            status TEXT DEFAULT 'Active',
            FOREIGN KEY (student_id) REFERENCES students (id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS mess_menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day TEXT NOT NULL,
            meal_type TEXT NOT NULL,
            items TEXT NOT NULL,
            created_at TEXT NOT NULL
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS mess_attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            breakfast INTEGER DEFAULT 0,
            lunch INTEGER DEFAULT 0,
            dinner INTEGER DEFAULT 0,
            FOREIGN KEY (student_id) REFERENCES students (id),
            UNIQUE(student_id, date)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS mess_bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            month_year TEXT NOT NULL,
            base_charge REAL NOT NULL,
            meals_taken INTEGER NOT NULL,
            extra_charges REAL DEFAULT 0,
            total_amount REAL NOT NULL,
            status TEXT DEFAULT 'Pending',
            generated_date TEXT NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS mess_feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            feedback TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS mess_options (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            food_type TEXT NOT NULL,
            dietary_restrictions TEXT,
            allergies TEXT,
            meal_time_preference TEXT,
            special_requirements TEXT,
            tiffin_service INTEGER DEFAULT 0,
            custom_meals TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT,
            FOREIGN KEY (student_id) REFERENCES students (id),
            UNIQUE(student_id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS mess_special_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            request_type TEXT NOT NULL,
            description TEXT NOT NULL,
            date_needed TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TEXT NOT NULL,
            resolved_at TEXT,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )''')
        
        conn.commit()
        conn.close()
    
    def create_default_admin(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', ('admin',))
        if not cursor.fetchone():
            password = hashlib.sha256('admin123'.encode()).hexdigest()
            cursor.execute('INSERT INTO users (username, password, role, created_at) VALUES (?, ?, ?, ?)',
                         ('admin', password, 'Admin', datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
            conn.commit()
        conn.close()
    
    def create_default_menu(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) as count FROM mess_menu')
        if cursor.fetchone()['count'] == 0:
            default_menu = [
                ('Monday', 'Breakfast', 'Tea, Bread, Butter, Boiled Eggs'),
                ('Monday', 'Lunch', 'Rice, Dal, Roti, Vegetable Curry, Salad'),
                ('Monday', 'Dinner', 'Rice, Roti, Paneer Curry, Dal, Curd'),
                ('Tuesday', 'Breakfast', 'Tea, Poha, Banana'),
                ('Tuesday', 'Lunch', 'Rice, Sambar, Roti, Dry Vegetable, Pickle'),
                ('Tuesday', 'Dinner', 'Rice, Roti, Mixed Veg, Dal, Raita'),
                ('Wednesday', 'Breakfast', 'Tea, Upma, Coconut Chutney'),
                ('Wednesday', 'Lunch', 'Rice, Rajma, Roti, Aloo Gobi, Salad'),
                ('Wednesday', 'Dinner', 'Rice, Roti, Chicken Curry, Dal, Salad'),
                ('Thursday', 'Breakfast', 'Tea, Paratha, Curd, Pickle'),
                ('Thursday', 'Lunch', 'Rice, Kadhi, Roti, Bhindi Fry, Papad'),
                ('Thursday', 'Dinner', 'Rice, Roti, Egg Curry, Dal, Curd'),
                ('Friday', 'Breakfast', 'Tea, Idli, Sambar, Chutney'),
                ('Friday', 'Lunch', 'Rice, Chole, Roti, Mixed Veg, Salad'),
                ('Friday', 'Dinner', 'Fried Rice, Manchurian, Spring Roll'),
                ('Saturday', 'Breakfast', 'Tea, Dosa, Sambar, Chutney'),
                ('Saturday', 'Lunch', 'Biryani, Raita, Papad, Salad'),
                ('Saturday', 'Dinner', 'Rice, Roti, Fish Curry, Dal, Salad'),
                ('Sunday', 'Breakfast', 'Tea, Puri, Aloo Sabzi'),
                ('Sunday', 'Lunch', 'Special Thali, Sweet Dish'),
                ('Sunday', 'Dinner', 'Rice, Roti, Paneer Butter Masala, Dal, Ice Cream')
            ]
            created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            for menu in default_menu:
                cursor.execute('INSERT INTO mess_menu (day, meal_type, items, created_at) VALUES (?, ?, ?, ?)',
                             (menu[0], menu[1], menu[2], created_at))
            conn.commit()
        conn.close()
    
    def verify_user(self, username, password):
        conn = self.get_connection()
        cursor = conn.cursor()
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, hashed_password))
        user = cursor.fetchone()
        conn.close()
        return dict(user) if user else None
    
    def add_student(self, name, age, gender, phone, email, address, guardian_name, guardian_phone, room_id=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            admission_date = datetime.now().strftime('%Y-%m-%d')
            cursor.execute('''INSERT INTO students (name, age, gender, phone, email, address, 
                            guardian_name, guardian_phone, room_id, admission_date)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                         (name, age, gender, phone, email, address, guardian_name, guardian_phone, room_id, admission_date))
            conn.commit()
            student_id = cursor.lastrowid
            conn.close()
            return student_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def get_all_students(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''SELECT s.*, r.room_number, r.room_type FROM students s 
                        LEFT JOIN rooms r ON s.room_id = r.id ORDER BY s.id DESC''')
        students = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return students
    
    def remove_student(self, student_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT room_id FROM students WHERE id = ?', (student_id,))
        result = cursor.fetchone()
        if result and result['room_id']:
            cursor.execute('UPDATE rooms SET occupied = occupied - 1 WHERE id = ?', (result['room_id'],))
        cursor.execute('UPDATE students SET status = ? WHERE id = ?', ('Inactive', student_id))
        conn.commit()
        conn.close()
    
    def add_room(self, room_number, floor, capacity, room_type, rent, amenities):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''INSERT INTO rooms (room_number, floor, capacity, room_type, rent, amenities)
                            VALUES (?, ?, ?, ?, ?, ?)''', (room_number, floor, capacity, room_type, rent, amenities))
            conn.commit()
            room_id = cursor.lastrowid
            conn.close()
            return room_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def get_all_rooms(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms ORDER BY floor, room_number')
        rooms = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return rooms
    
    def get_available_rooms(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms WHERE occupied < capacity')
        rooms = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return rooms
    
    def assign_room(self, student_id, room_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT room_id FROM students WHERE id = ?', (student_id,))
        result = cursor.fetchone()
        if result and result['room_id']:
            cursor.execute('UPDATE rooms SET occupied = occupied - 1 WHERE id = ?', (result['room_id'],))
        cursor.execute('UPDATE students SET room_id = ? WHERE id = ?', (room_id, student_id))
        cursor.execute('UPDATE rooms SET occupied = occupied + 1 WHERE id = ?', (room_id,))
        conn.commit()
        conn.close()
    
    def add_payment(self, student_id, amount, payment_type, payment_method, month_year):
        conn = self.get_connection()
        cursor = conn.cursor()
        payment_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        receipt_no = f"RCP{datetime.now().strftime('%Y%m%d%H%M%S')}"
        cursor.execute('''INSERT INTO payments (student_id, amount, payment_date, payment_type, 
                        payment_method, month_year, receipt_no) VALUES (?, ?, ?, ?, ?, ?, ?)''',
                     (student_id, amount, payment_date, payment_type, payment_method, month_year, receipt_no))
        conn.commit()
        conn.close()
        return receipt_no
    
    def get_all_payments(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''SELECT p.*, s.name as student_name FROM payments p
                        JOIN students s ON p.student_id = s.id ORDER BY p.payment_date DESC LIMIT 50''')
        payments = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return payments
    
    def get_pending_payments(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        current_month = datetime.now().strftime('%Y-%m')
        cursor.execute('''SELECT s.id, s.name, s.phone, r.rent FROM students s
                        LEFT JOIN rooms r ON s.room_id = r.id WHERE s.status = 'Active' 
                        AND s.id NOT IN (SELECT student_id FROM payments WHERE month_year = ? AND payment_type = 'Rent')''',
                     (current_month,))
        pending = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return pending
    
    def add_complaint(self, student_id, complaint_type, description):
        conn = self.get_connection()
        cursor = conn.cursor()
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('INSERT INTO complaints (student_id, complaint_type, description, created_at) VALUES (?, ?, ?, ?)',
                     (student_id, complaint_type, description, created_at))
        conn.commit()
        conn.close()
    
    def get_all_complaints(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''SELECT c.*, s.name as student_name FROM complaints c
                        JOIN students s ON c.student_id = s.id ORDER BY c.created_at DESC''')
        complaints = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return complaints
    
    def resolve_complaint(self, complaint_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        resolved_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('UPDATE complaints SET status = ?, resolved_at = ? WHERE id = ?', ('Resolved', resolved_at, complaint_id))
        conn.commit()
        conn.close()
    
    def add_visitor(self, student_id, visitor_name, visitor_phone, purpose):
        conn = self.get_connection()
        cursor = conn.cursor()
        check_in = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('INSERT INTO visitors (student_id, visitor_name, visitor_phone, purpose, check_in) VALUES (?, ?, ?, ?, ?)',
                     (student_id, visitor_name, visitor_phone, purpose, check_in))
        conn.commit()
        conn.close()
    
    def checkout_visitor(self, visitor_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        check_out = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('UPDATE visitors SET check_out = ? WHERE id = ?', (check_out, visitor_id))
        conn.commit()
        conn.close()
    
    def get_active_visitors(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''SELECT v.*, s.name as student_name FROM visitors v
                        JOIN students s ON v.student_id = s.id WHERE v.check_out IS NULL ORDER BY v.check_in DESC''')
        visitors = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return visitors
    
    def add_notice(self, title, description, priority, valid_until):
        conn = self.get_connection()
        cursor = conn.cursor()
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('INSERT INTO notices (title, description, priority, created_at, valid_until) VALUES (?, ?, ?, ?, ?)',
                     (title, description, priority, created_at, valid_until))
        conn.commit()
        conn.close()
    
    def get_active_notices(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        today = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('SELECT * FROM notices WHERE valid_until >= ? ORDER BY priority DESC, created_at DESC', (today,))
        notices = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return notices
    
    def get_dashboard_stats(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM students WHERE status = 'Active'")
        total_students = cursor.fetchone()['count']
        cursor.execute("SELECT COUNT(*) as count FROM rooms")
        total_rooms = cursor.fetchone()['count']
        cursor.execute("SELECT COUNT(*) as count FROM rooms WHERE occupied < capacity")
        available_rooms = cursor.fetchone()['count']
        current_month = datetime.now().strftime('%Y-%m')
        cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM payments WHERE month_year = ?", (current_month,))
        monthly_revenue = cursor.fetchone()['total']
        cursor.execute("SELECT COUNT(*) as count FROM complaints WHERE status = 'Pending'")
        pending_complaints = cursor.fetchone()['count']
        cursor.execute("SELECT COUNT(*) as count FROM visitors WHERE check_out IS NULL")
        active_visitors = cursor.fetchone()['count']
        cursor.execute('''SELECT month_year, SUM(amount) as total FROM payments
                        GROUP BY month_year ORDER BY month_year DESC LIMIT 6''')
        revenue_data = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return {
            'total_students': total_students,
            'total_rooms': total_rooms,
            'available_rooms': available_rooms,
            'occupied_rooms': total_rooms - available_rooms,
            'monthly_revenue': monthly_revenue,
            'pending_complaints': pending_complaints,
            'active_visitors': active_visitors,
            'revenue_data': revenue_data
        }
    
    def add_mess_member(self, student_id, plan_type, monthly_charge):
        conn = self.get_connection()
        cursor = conn.cursor()
        start_date = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('INSERT INTO mess_members (student_id, plan_type, monthly_charge, start_date) VALUES (?, ?, ?, ?)',
                     (student_id, plan_type, monthly_charge, start_date))
        conn.commit()
        conn.close()
    
    def get_all_mess_members(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''SELECT mm.*, s.name as student_name, s.room_id, r.room_number FROM mess_members mm
                        JOIN students s ON mm.student_id = s.id LEFT JOIN rooms r ON s.room_id = r.id
                        WHERE mm.status = 'Active' ORDER BY s.name''')
        members = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return members
    
    def remove_mess_member(self, member_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        end_date = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('UPDATE mess_members SET status = ?, end_date = ? WHERE id = ?', ('Inactive', end_date, member_id))
        conn.commit()
        conn.close()
    
    def get_mess_menu(self, day=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        if day:
            cursor.execute('SELECT * FROM mess_menu WHERE day = ? ORDER BY meal_type', (day,))
        else:
            cursor.execute('SELECT * FROM mess_menu ORDER BY day, meal_type')
        menu = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return menu
    
    def update_menu_item(self, menu_id, items):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('UPDATE mess_menu SET items = ? WHERE id = ?', (items, menu_id))
        conn.commit()
        conn.close()
    
    def mark_mess_attendance(self, student_id, date, breakfast, lunch, dinner):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO mess_attendance (student_id, date, breakfast, lunch, dinner) VALUES (?, ?, ?, ?, ?)',
                         (student_id, date, breakfast, lunch, dinner))
        except sqlite3.IntegrityError:
            cursor.execute('UPDATE mess_attendance SET breakfast = ?, lunch = ?, dinner = ? WHERE student_id = ? AND date = ?',
                         (breakfast, lunch, dinner, student_id, date))
        conn.commit()
        conn.close()
    
    def get_mess_attendance(self, date):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''SELECT ma.*, s.name as student_name, s.room_id FROM mess_attendance ma
                        JOIN students s ON ma.student_id = s.id WHERE ma.date = ?''', (date,))
        attendance = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return attendance
    
    def generate_mess_bill(self, student_id, month_year):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM mess_members WHERE student_id = ? AND status = ?', (student_id, 'Active'))
        member = cursor.fetchone()
        if not member:
            conn.close()
            return None
        cursor.execute('''SELECT COALESCE(SUM(breakfast), 0) as breakfast_count,
                        COALESCE(SUM(lunch), 0) as lunch_count, COALESCE(SUM(dinner), 0) as dinner_count
                        FROM mess_attendance WHERE student_id = ? AND date LIKE ?''', (student_id, f'{month_year}%'))
        meals = cursor.fetchone()
        total_meals = meals['breakfast_count'] + meals['lunch_count'] + meals['dinner_count']
        cursor.execute('SELECT * FROM mess_bills WHERE student_id = ? AND month_year = ?', (student_id, month_year))
        existing_bill = cursor.fetchone()
        base_charge = member['monthly_charge']
        total_amount = base_charge
        generated_date = datetime.now().strftime('%Y-%m-%d')
        if existing_bill:
            cursor.execute('UPDATE mess_bills SET base_charge = ?, meals_taken = ?, total_amount = ? WHERE id = ?',
                         (base_charge, total_meals, total_amount, existing_bill['id']))
        else:
            cursor.execute('''INSERT INTO mess_bills (student_id, month_year, base_charge, meals_taken, total_amount, generated_date)
                            VALUES (?, ?, ?, ?, ?, ?)''', (student_id, month_year, base_charge, total_meals, total_amount, generated_date))
        conn.commit()
        conn.close()
        return total_amount
    
    def get_mess_bills(self, month_year=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        if month_year:
            cursor.execute('''SELECT mb.*, s.name as student_name, mm.plan_type FROM mess_bills mb
                            JOIN students s ON mb.student_id = s.id
                            LEFT JOIN mess_members mm ON s.id = mm.student_id AND mm.status = 'Active'
                            WHERE mb.month_year = ? ORDER BY s.name''', (month_year,))
        else:
            cursor.execute('''SELECT mb.*, s.name as student_name, mm.plan_type FROM mess_bills mb
                            JOIN students s ON mb.student_id = s.id
                            LEFT JOIN mess_members mm ON s.id = mm.student_id AND mm.status = 'Active'
                            ORDER BY mb.month_year DESC, s.name LIMIT 50''')
        bills = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return bills
    
    def pay_mess_bill(self, bill_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('UPDATE mess_bills SET status = ? WHERE id = ?', ('Paid', bill_id))
        conn.commit()
        conn.close()
    
    def add_mess_feedback(self, student_id, rating, feedback):
        conn = self.get_connection()
        cursor = conn.cursor()
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('INSERT INTO mess_feedback (student_id, rating, feedback, created_at) VALUES (?, ?, ?, ?)',
                     (student_id, rating, feedback, created_at))
        conn.commit()
        conn.close()
    
    def get_mess_feedback(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''SELECT mf.*, s.name as student_name FROM mess_feedback mf
                        JOIN students s ON mf.student_id = s.id ORDER BY mf.created_at DESC LIMIT 50''')
        feedback = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return feedback
    
    def get_mess_stats(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM mess_members WHERE status = 'Active'")
        total_members = cursor.fetchone()['count']
        today = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('''SELECT COALESCE(SUM(breakfast), 0) as breakfast, COALESCE(SUM(lunch), 0) as lunch,
                        COALESCE(SUM(dinner), 0) as dinner FROM mess_attendance WHERE date = ?''', (today,))
        today_attendance = dict(cursor.fetchone())
        cursor.execute("SELECT COUNT(*) as count FROM mess_bills WHERE status = 'Pending'")
        pending_bills = cursor.fetchone()['count']
        cursor.execute("SELECT AVG(rating) as avg_rating FROM mess_feedback")
        avg_rating = cursor.fetchone()['avg_rating'] or 0
        conn.close()
        return {
            'total_members': total_members,
            'today_breakfast': today_attendance['breakfast'],
            'today_lunch': today_attendance['lunch'],
            'today_dinner': today_attendance['dinner'],
            'pending_bills': pending_bills,
            'avg_rating': round(avg_rating, 1)
        }
    
    def add_mess_options(self, student_id, food_type, dietary_restrictions, allergies, 
                         meal_time_preference, special_requirements, tiffin_service, custom_meals):
        conn = self.get_connection()
        cursor = conn.cursor()
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        try:
            cursor.execute('''INSERT INTO mess_options (student_id, food_type, dietary_restrictions, allergies, meal_time_preference, 
                            special_requirements, tiffin_service, custom_meals, created_at)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                         (student_id, food_type, dietary_restrictions, allergies, meal_time_preference,
                          special_requirements, tiffin_service, custom_meals, created_at))
        except sqlite3.IntegrityError:
            updated_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            cursor.execute('''UPDATE mess_options SET food_type = ?, dietary_restrictions = ?, allergies = ?, 
                            meal_time_preference = ?, special_requirements = ?, tiffin_service = ?, custom_meals = ?, updated_at = ?
                            WHERE student_id = ?''',
                         (food_type, dietary_restrictions, allergies, meal_time_preference,
                          special_requirements, tiffin_service, custom_meals, updated_at, student_id))
        conn.commit()
        conn.close()
    
    def get_mess_options(self, student_id=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        if student_id:
            cursor.execute('''SELECT mo.*, s.name as student_name FROM mess_options mo
                            JOIN students s ON mo.student_id = s.id WHERE mo.student_id = ?''', (student_id,))
            option = cursor.fetchone()
            conn.close()
            return dict(option) if option else None
        else:
            cursor.execute('''SELECT mo.*, s.name as student_name, s.room_id, r.room_number FROM mess_options mo
                            JOIN students s ON mo.student_id = s.id LEFT JOIN rooms r ON s.room_id = r.id
                            ORDER BY s.name''')
            options = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return options
    
    def add_special_request(self, student_id, request_type, description, date_needed):
        conn = self.get_connection()
        cursor = conn.cursor()
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('''INSERT INTO mess_special_requests (student_id, request_type, description, date_needed, created_at)
                        VALUES (?, ?, ?, ?, ?)''', (student_id, request_type, description, date_needed, created_at))
        conn.commit()
        conn.close()
    
    def get_special_requests(self, status=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        if status:
            cursor.execute('''SELECT msr.*, s.name as student_name, s.room_id, r.room_number FROM mess_special_requests msr
                            JOIN students s ON msr.student_id = s.id LEFT JOIN rooms r ON s.room_id = r.id
                            WHERE msr.status = ? ORDER BY msr.date_needed, msr.created_at DESC''', (status,))
        else:
            cursor.execute('''SELECT msr.*, s.name as student_name, s.room_id, r.room_number FROM mess_special_requests msr
                            JOIN students s ON msr.student_id = s.id LEFT JOIN rooms r ON s.room_id = r.id
                            ORDER BY msr.status, msr.date_needed''')
        requests = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return requests
    
    def resolve_special_request(self, request_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        resolved_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('UPDATE mess_special_requests SET status = ?, resolved_at = ? WHERE id = ?',
                     ('Resolved', resolved_at, request_id))
        conn.commit()
        conn.close()
    
    def get_mess_options_stats(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT food_type, COUNT(*) as count FROM mess_options GROUP BY food_type')
        food_type_stats = {row['food_type']: row['count'] for row in cursor.fetchall()}
        cursor.execute('SELECT COUNT(*) as count FROM mess_options WHERE tiffin_service = 1')
        tiffin_users = cursor.fetchone()['count']
        cursor.execute('''SELECT COUNT(*) as count FROM mess_options 
                        WHERE dietary_restrictions IS NOT NULL AND dietary_restrictions != ""''')
        dietary_restrictions_count = cursor.fetchone()['count']
        cursor.execute('''SELECT COUNT(*) as count FROM mess_options 
                        WHERE allergies IS NOT NULL AND allergies != ""''')
        allergies_count = cursor.fetchone()['count']
        cursor.execute("SELECT COUNT(*) as count FROM mess_special_requests WHERE status = 'Pending'")
        pending_requests = cursor.fetchone()['count']
        conn.close()
        return {
            'vegetarian': food_type_stats.get('Vegetarian', 0),
            'non_vegetarian': food_type_stats.get('Non-Vegetarian', 0),
            'vegan': food_type_stats.get('Vegan', 0),
            'eggetarian': food_type_stats.get('Eggetarian', 0),
            'tiffin_users': tiffin_users,
            'dietary_restrictions': dietary_restrictions_count,
            'allergies': allergies_count,
            'pending_requests': pending_requests
        }