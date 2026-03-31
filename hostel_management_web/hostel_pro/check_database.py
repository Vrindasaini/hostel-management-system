from database import Database

db = Database()

print("="*60)
print("DATABASE VERIFICATION")
print("="*60)

# Check students
students = db.get_all_students()
print(f"\n📚 Total Students: {len(students)}")
if students:
    print("\nStudent List:")
    for student in students:
        print(f"   ID: {student['id']}, Name: {student['name']}, Email: {student['email']}")
else:
    print("   ⚠️  NO STUDENTS FOUND!")

# Check rooms
rooms = db.get_all_rooms()
print(f"\n🏠 Total Rooms: {len(rooms)}")
if rooms:
    print("\nRoom List:")
    for room in rooms:
        print(f"   ID: {room['id']}, Room No: {room['room_number']}, Type: {room['room_type']}")
else:
    print("   ⚠️  NO ROOMS FOUND!")

# Check mess members
mess_members = db.get_all_mess_members()
print(f"\n🍽️  Total Mess Members: {len(mess_members)}")
if mess_members:
    print("\nMess Members List:")
    for member in mess_members:
        print(f"   Student: {member['student_name']}, Plan: {member['plan_type']}")
else:
    print("   ⚠️  NO MESS MEMBERS FOUND!")

# Check mess options
mess_options = db.get_mess_options()
print(f"\n⚙️  Total Mess Options Set: {len(mess_options)}")

# Check stats
stats = db.get_dashboard_stats()
print(f"\n📊 Dashboard Stats:")
print(f"   Active Students: {stats['total_students']}")
print(f"   Total Rooms: {stats['total_rooms']}")
print(f"   Available Rooms: {stats['available_rooms']}")

mess_stats = db.get_mess_stats()
print(f"\n🍴 Mess Stats:")
print(f"   Active Members: {mess_stats['total_members']}")
print(f"   Today's Breakfast: {mess_stats['today_breakfast']}")
print(f"   Today's Lunch: {mess_stats['today_lunch']}")
print(f"   Today's Dinner: {mess_stats['today_dinner']}")

print("\n" + "="*60)
if len(students) == 0:
    print("⚠️  ACTION NEEDED: Run 'python add_sample_data.py' to add test data")
else:
    print("✓ Database has data! If dropdown is empty, restart Flask app.")
print("="*60)