from database import Database

# Initialize database
db = Database()

print("Adding sample data to the database...")

# Add Rooms
print("\n1. Adding Rooms...")
rooms_data = [
    ('A101', 1, 2, 'Double', 50000, 'AC, WiFi, Attached Bathroom'),
    ('A102', 1, 2, 'Double', 50000, 'AC, WiFi, Attached Bathroom'),
    ('B201', 2, 3, 'Triple', 40000, 'Fan, WiFi, Common Bathroom'),
    ('B202', 2, 3, 'Triple', 40000, 'Fan, WiFi, Common Bathroom'),
    ('C301', 3, 1, 'Single', 70000, 'AC, WiFi, Attached Bathroom, Study Table'),
]

for room in rooms_data:
    room_id = db.add_room(*room)
    if room_id:
        print(f"   ✓ Added Room {room[0]}")
    else:
        print(f"   ✗ Room {room[0]} already exists")

# Add Students
print("\n2. Adding Students...")
students_data = [
    ('Rahul Kumar', 20, 'M', '9876543210', 'rahul@example.com', 
     '123 Main Street, Delhi', 'Mr. Kumar', '9876543211'),
    ('Priya Sharma', 19, 'F', '9876543220', 'priya@example.com',
     '456 Park Avenue, Mumbai', 'Mrs. Sharma', '9876543221'),
    ('Amit Patel', 21, 'M', '9876543230', 'amit@example.com',
     '789 Lake Road, Ahmedabad', 'Mr. Patel', '9876543231'),
    ('Sneha Singh', 20, 'F', '9876543240', 'sneha@example.com',
     '321 Hill View, Bangalore', 'Mr. Singh', '9876543241'),
    ('Ravi Verma', 22, 'M', '9876543250', 'ravi@example.com',
     '654 Garden Street, Pune', 'Mrs. Verma', '9876543251'),
    ('Anjali Gupta', 19, 'F', '9876543260', 'anjali@example.com',
     '987 River Side, Kolkata', 'Mr. Gupta', '9876543261'),
    ('Vikram Reddy', 21, 'M', '9876543270', 'vikram@example.com',
     '147 Beach Road, Chennai', 'Mrs. Reddy', '9876543271'),
    ('Pooja Mehta', 20, 'F', '9876543280', 'pooja@example.com',
     '258 Valley View, Jaipur', 'Mr. Mehta', '9876543281'),
]

student_ids = []
for student in students_data:
    student_id = db.add_student(*student)
    if student_id:
        print(f"   ✓ Added Student {student[0]} (ID: {student_id})")
        student_ids.append(student_id)
    else:
        print(f"   ✗ Student {student[0]} already exists")

# Assign Rooms to Students
print("\n3. Assigning Rooms to Students...")
room_assignments = [
    (1, 1),  # Student 1 -> Room 1
    (2, 1),  # Student 2 -> Room 1
    (3, 2),  # Student 3 -> Room 2
    (4, 2),  # Student 4 -> Room 2
    (5, 3),  # Student 5 -> Room 3
    (6, 3),  # Student 6 -> Room 3
    (7, 4),  # Student 7 -> Room 4
    (8, 5),  # Student 8 -> Room 5
]

for student_id, room_id in room_assignments:
    try:
        db.assign_room(student_id, room_id)
        print(f"   ✓ Assigned Student {student_id} to Room {room_id}")
    except Exception as e:
        print(f"   ✗ Error assigning Student {student_id} to Room {room_id}: {e}")

# Add Mess Members
print("\n4. Adding Mess Members...")
mess_plans = [
    (1, 'Full Board', 35000),
    (2, 'Full Board', 35000),
    (3, 'Two Meals', 28000),
    (4, 'Full Board', 35000),
    (5, 'Two Meals', 28000),
    (6, 'Full Board', 35000),
    (7, 'Single Meal', 20000),
    (8, 'Full Board', 35000),
]

for student_id, plan_type, charge in mess_plans:
    try:
        db.add_mess_member(student_id, plan_type, charge)
        print(f"   ✓ Added Student {student_id} to Mess ({plan_type})")
    except Exception as e:
        print(f"   ✗ Error adding Student {student_id} to mess: {e}")

# Add Mess Options for some students
print("\n5. Adding Mess Preferences...")
mess_options_data = [
    (1, 'Vegetarian', 'No onion, No garlic', '', 'Regular', '', 0, 'Extra spicy'),
    (2, 'Non-Vegetarian', '', 'Shellfish', 'Early', 'Medical diet', 1, 'Less oil'),
    (3, 'Vegan', 'No dairy, No eggs', 'Peanuts', 'Late', '', 0, ''),
    (4, 'Eggetarian', '', '', 'Regular', '', 1, 'Extra chapati'),
]

for option in mess_options_data:
    try:
        db.add_mess_options(*option)
        print(f"   ✓ Added preferences for Student {option[0]}")
    except Exception as e:
        print(f"   ✗ Error adding preferences for Student {option[0]}: {e}")

# Add some payments
print("\n6. Adding Sample Payments...")
from datetime import datetime
current_month = datetime.now().strftime('%Y-%m')

payments_data = [
    (1, 5000, 'Rent', 'UPI', current_month),
    (2, 5000, 'Rent', 'Cash', current_month),
    (3, 4000, 'Rent', 'Card', current_month),
    (1, 3500, 'Rent', 'UPI', current_month),
    (2, 3500, 'Rent', 'Cash', current_month),
]

for payment in payments_data:
    try:
        receipt_no = db.add_payment(*payment)
        print(f"   ✓ Added payment for Student {payment[0]} - Receipt: {receipt_no}")
    except Exception as e:
        print(f"   ✗ Error adding payment: {e}")

# Add some complaints
print("\n7. Adding Sample Complaints...")
complaints_data = [
    (1, 'Maintenance', 'AC not working properly in room A101'),
    (3, 'Facility', 'WiFi connection is very slow'),
]

for complaint in complaints_data:
    try:
        db.add_complaint(*complaint)
        print(f"   ✓ Added complaint for Student {complaint[0]}")
    except Exception as e:
        print(f"   ✗ Error adding complaint: {e}")

# Add a notice
print("\n8. Adding Sample Notice...")
try:
    db.add_notice(
        'Hostel Maintenance',
        'The hostel will undergo maintenance work on Sunday. Water supply will be affected between 9 AM to 12 PM.',
        'High',
        '2025-12-31'
    )
    print("   ✓ Added sample notice")
except Exception as e:
    print(f"   ✗ Error adding notice: {e}")

# Add mess feedback
print("\n9. Adding Mess Feedback...")
feedback_data = [
    (1, 5, 'Excellent food quality and taste!'),
    (2, 4, 'Good food, but sometimes portions are small'),
    (3, 3, 'Average taste, needs improvement'),
]

for feedback in feedback_data:
    try:
        db.add_mess_feedback(*feedback)
        print(f"   ✓ Added feedback from Student {feedback[0]}")
    except Exception as e:
        print(f"   ✗ Error adding feedback: {e}")

print("\n" + "="*50)
print("✓ Sample data added successfully!")
print("="*50)
print("\nYou can now:")
print("1. Login to the system (username: admin, password: admin123)")
print("2. View students, rooms, and mess members")
print("3. Test all features with the sample data")
print("\nTo reset and add fresh data, delete 'hostel_pro.db' and run this script again.")