import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name='hostel.db'):
        self.db_name = db_name
        self.create_tables()
    
    def get_connection(self):
        return sqlite3.connect(self.db_name)
    
    def create_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                gender TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                room_id INTEGER,
                admission_date TEXT NOT NULL,
                FOREIGN KEY (room_id) REFERENCES rooms (id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS rooms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_number TEXT UNIQUE NOT NULL,
                capacity INTEGER NOT NULL,
                occupied INTEGER DEFAULT 0,
                room_type TEXT NOT NULL,
                rent REAL NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                payment_date TEXT NOT NULL,
                payment_type TEXT NOT NULL,
                FOREIGN KEY (student_id) REFERENCES students (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_student(self, name, age, gender, phone, email, room_id=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            admission_date = datetime.now().strftime('%Y-%m-%d')
            cursor.execute('''
                INSERT INTO students (name, age, gender, phone, email, room_id, admission_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (name, age, gender, phone, email, room_id, admission_date))
            
            conn.commit()
            student_id = cursor.lastrowid
            conn.close()
            return student_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def add_room(self, room_number, capacity, room_type, rent):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO rooms (room_number, capacity, room_type, rent)
                VALUES (?, ?, ?, ?)
            ''', (room_number, capacity, room_type, rent))
            
            conn.commit()
            room_id = cursor.lastrowid
            conn.close()
            return room_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def get_all_students(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT s.*, r.room_number, r.room_type 
            FROM students s 
            LEFT JOIN rooms r ON s.room_id = r.id
        ''')
        students = cursor.fetchall()
        conn.close()
        return students
    
    def get_all_rooms(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms')
        rooms = cursor.fetchall()
        conn.close()
        return rooms
    
    def get_available_rooms(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms WHERE occupied < capacity')
        rooms = cursor.fetchall()
        conn.close()
        return rooms
    
    def assign_room(self, student_id, room_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Check if student already has a room
        cursor.execute('SELECT room_id FROM students WHERE id = ?', (student_id,))
        result = cursor.fetchone()
        
        if result and result[0]:
            # Remove from old room
            cursor.execute('UPDATE rooms SET occupied = occupied - 1 WHERE id = ?', (result[0],))
        
        cursor.execute('UPDATE students SET room_id = ? WHERE id = ?', (room_id, student_id))
        cursor.execute('UPDATE rooms SET occupied = occupied + 1 WHERE id = ?', (room_id,))
        
        conn.commit()
        conn.close()
    
    def remove_student(self, student_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT room_id FROM students WHERE id = ?', (student_id,))
        result = cursor.fetchone()
        
        if result and result[0]:
            room_id = result[0]
            cursor.execute('UPDATE rooms SET occupied = occupied - 1 WHERE id = ?', (room_id,))
        
        cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
        conn.commit()
        conn.close()
    
    def add_payment(self, student_id, amount, payment_type):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        payment_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('''
            INSERT INTO payments (student_id, amount, payment_date, payment_type)
            VALUES (?, ?, ?, ?)
        ''', (student_id, amount, payment_date, payment_type))
        
        conn.commit()
        conn.close()
    
    def get_student_payments(self, student_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM payments WHERE student_id = ?', (student_id,))
        payments = cursor.fetchall()
        conn.close()
        return payments
    
    def search_student(self, search_term):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT s.*, r.room_number, r.room_type 
            FROM students s 
            LEFT JOIN rooms r ON s.room_id = r.id
            WHERE s.name LIKE ? OR s.email LIKE ? OR s.phone LIKE ?
        ''', (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
        students = cursor.fetchall()
        conn.close()
        return students
    
    def get_student_by_id(self, student_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
        student = cursor.fetchone()
        conn.close()
        return student
    
    def get_room_by_id(self, room_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms WHERE id = ?', (room_id,))
        room = cursor.fetchone()
        conn.close()
        return room