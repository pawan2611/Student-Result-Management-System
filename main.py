import sqlite3, hashlib

# Connect to database (creates the file if it doesn't exist)
conn = sqlite3.connect("students.db")

# Create a cursor to execute SQL commands
cursor = conn.cursor()

# Create the students table if it doesn't exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll_number TEXT UNIQUE NOT NULL,
        marks_physics INTEGER,
        marks_chemistry INTEGER,
        marks_maths INTEGER,
        marks_english INTEGER,
        marks_computer INTEGER
    )
""")

# Admin table for authentication
cursor.execute("""
    CREATE TABLE IF NOT EXISTS admin (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
""")

# Commit the changes to the database
conn.commit()
# print("Database setup complete!")

# Add a student to the database with error handling for duplicate roll numbers and input validation for marks (0-100)
def add_student(name, roll_number, marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer):
    # Validate marks
    if not all(0 <= mark <= 100 for mark in [marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer]):
        print("Error: Marks must be between 0 and 100.")
        return

    try:
        cursor.execute("""
            INSERT INTO students (name, roll_number, marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, roll_number, marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer))
        conn.commit()
        print(f"Student {name} added successfully!")
    except sqlite3.IntegrityError:
        print("Error: Roll number must be unique.")

# Test it
# add_student("Rahul Sharma", "CS001", 85, 90, 78, 88, 92)
# add_student("Priya Singh", "CS002", 92, 88, 95, 90, 85)

#######################################################################################################

# View all students and their results
def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    
    if len(students) == 0:
        print("No students found!")
        return
    
    print("\n========== STUDENT RESULTS ==========")
    for student in students:
        id, name, roll, physics, chemistry, maths, english, computer = student
        total = physics + chemistry + maths + english + computer
        percentage = (total / 500) * 100
        
        if percentage >= 60:
            grade = "First Division"
        elif percentage >= 45:
            grade = "Second Division"
        else:
            grade = "Fail"
        
        print(f"\nID: {id}")
        print(f"Name: {name}")
        print(f"Roll Number: {roll}")
        print(f"Physics: {physics} | Chemistry: {chemistry} | Maths: {maths} | English: {english} | Computer: {computer}")
        print(f"Total: {total}/500")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")
        print("--------------------------------------")

# Call the function
# view_students()

###################################################################################################

# Update marks for a student
def update_marks(roll_number, marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer):
    cursor.execute("""
        UPDATE students 
        SET marks_physics = ?, marks_chemistry = ?, marks_maths = ?, marks_english = ?, marks_computer = ?
        WHERE roll_number = ?
    """, (marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer, roll_number))
    conn.commit()
    
    if cursor.rowcount == 0:
        print("No student found with that roll number!")
    else:
        print(f"Marks updated successfully for roll number {roll_number}!")

# Delete a student from the database
def delete_student(roll_number):
    cursor.execute("DELETE FROM students WHERE roll_number = ?", (roll_number,))
    conn.commit()
    
    if cursor.rowcount == 0:
        print("No student found with that roll number!")
    else:
        print(f"Student with roll number {roll_number} deleted successfully!")

# # Test update
# print("\n--- Testing Update ---")
# update_marks("CS001", 95, 92, 88, 90, 94)

# # View after update
# print("\n--- After Update ---")
# view_students()

# # Test delete
# print("\n--- Testing Delete ---")
# delete_student("CS002")

# # View after delete
# print("\n--- After Delete ---")
# view_students()

####################################################################################################

# Search for a student by roll number
def search_student(roll_number):
    cursor.execute("SELECT * FROM students WHERE roll_number = ?", (roll_number,))
    student = cursor.fetchone()
    
    if student is None:
        print("No student found with that roll number!")
    else:
        id, name, roll, physics, chemistry, maths, english, computer = student
        total = physics + chemistry + maths + english + computer
        percentage = (total / 500) * 100
        
        if percentage >= 60:
            grade = "First Division"
        elif percentage >= 45:
            grade = "Second Division"
        else:
            grade = "Fail"
        
        print(f"\nID: {id}")
        print(f"Name: {name}")
        print(f"Roll Number: {roll}")
        print(f"Physics: {physics} | Chemistry: {chemistry} | Maths: {maths} | English: {english} | Computer: {computer}")
        print(f"Total: {total}/500")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")

########################################################################################################

# Subject-wise Analysis
def subject_analysis():
    subjects = ["marks_physics", "marks_chemistry", "marks_maths", "marks_english", "marks_computer"]
    subject_names = ["Physics", "Chemistry", "Maths", "English", "Computer"]
    
    print("\n========== SUBJECT-WISE ANALYSIS ==========")
    for i, subject in enumerate(subjects):
        cursor.execute(f"SELECT AVG({subject}), MAX({subject}), MIN({subject}) FROM students")
        avg, max_mark, min_mark = cursor.fetchone()
        print(f"{subject_names[i]} - Average: {avg:.2f}, Max: {max_mark}, Min: {min_mark}")

        # Name of the student with highest marks in this subject
        cursor.execute(f"SELECT name FROM students WHERE {subject} = ?", (max_mark,))
        top_student = cursor.fetchone()
        print(f"Top Student in {subject_names[i]}: {top_student[0] if top_student else 'None'}\n")

#######################################################################################################

# Export results to CSV
def export_to_csv(filename):
    import csv
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Roll Number", "Physics", "Chemistry", "Maths", "English", "Computer", "Total", "Percentage"])
        # writer.writerows(students)
        for student in students:
            id, name, roll, physics, chemistry, maths, english, computer = student
            total = physics + chemistry + maths + english + computer
            percentage = (total / 5)
            writer.writerow([id, name, roll, physics, chemistry, maths, english, computer, total, percentage])
    print(f"\nResults exported successfully to {filename}!")

#######################################################################################################

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def setup_admin():
    # Creates default admin if not exists
    cursor.execute("SELECT * FROM admin WHERE username = ?", ("admin",))
    if cursor.fetchone() is None:
        default_password = hash_password("admin123")
        cursor.execute("INSERT INTO admin (username, password) VALUES (?, ?)",("admin", default_password))
        conn.commit()

def setup_another_admin():
    print("\n========== SETUP NEW ADMIN ACCOUNT ==========")
    username = input("Enter new admin username: ")
    password = input("Enter new admin password: ")
    confirm_password = input("Confirm new admin password: ")
    
    if password != confirm_password:
        print("\nPasswords do not match! Admin account not created.")
        return
    
    try:
        cursor.execute("INSERT INTO admin (username, password) VALUES (?, ?)", (username, hash_password(password)))
        conn.commit()
        print(f"\nAdmin account '{username}' created successfully!")
    except sqlite3.IntegrityError:
        print("\nError: Username already exists! Please choose a different username.")

global is_logged_in
is_logged_in = False

def login():
    print("\n========== ADMIN LOGIN ==========")
    attempts = 3
    global is_logged_in
    
    while attempts > 0:
        username = input("Enter username: ")
        password = input("Enter password: ")
        hashed = hash_password(password)
        
        cursor.execute("SELECT * FROM admin WHERE username = ? AND password = ?", (username, hashed))
        
        if cursor.fetchone():
            print("\nLogin successful! Welcome Admin! 👋")
            is_logged_in = True
            return True
        else:
            attempts -= 1
            if attempts > 0:
                print(f"\nInvalid credentials! {attempts} attempt(s) remaining.")
            else:
                print("\nToo many failed attempts! Exiting...")
                return False

def change_password():
    print("\n========== CHANGE PASSWORD ==========")
    username = input("Enter username: ")
    old_password = input("Enter current password: ")
    
    cursor.execute("SELECT * FROM admin WHERE username = ? AND password = ?", (username, hash_password(old_password)))
    
    if cursor.fetchone() is None:
        print("\nInvalid username or password!")
        return
    
    new_password = input("Enter new password: ")
    confirm_password = input("Confirm new password: ")
    
    if new_password != confirm_password:
        print("\nPasswords do not match!")
        return
    
    cursor.execute("UPDATE admin SET password = ? WHERE username = ?",
                  (hash_password(new_password), username))
    conn.commit()
    print("\nPassword changed successfully!")

def remove_existing_admin():
    print("\n========== REMOVE EXISTING ADMIN ACCOUNT ==========")
    username = input("Enter admin username to remove: ")
    password = input("Enter admin password: ")
    
    cursor.execute("SELECT * FROM admin WHERE username = ? AND password = ?", (username, hash_password(password)))
    
    if cursor.fetchone() is None:
        print("\nInvalid credentials! Cannot remove admin account.")
        return
    
    cursor.execute("DELETE FROM admin WHERE username = ?", (username,))
    conn.commit()
    print(f"\nAdmin account '{username}' removed successfully!")

def logout():
    global is_logged_in
    print("\nLogged out successfully!")
    is_logged_in = False

# Menu-driven interface
def main_menu():
    print("\nWelcome to the Student Result System! 🎓 Made With ❤️ By Pawan Kumar.")
    while True:
        print("\n========== STUDENT RESULT SYSTEM ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Marks")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Subject-wise Analysis")
        print("7. Export Results to CSV")
        print("8. Change Admin Password")
        print("9. Setup Another Admin Account")
        print("10. Remove Existing Admin Account")
        print("11. Logout")
        print("12. Exit")

        choice = input("Enter your choice (1-12): ")

        if choice == '1':
            name = input("Enter student name: ")
            roll_number = input("Enter roll number: ")
            marks_physics = int(input("Enter marks in Physics: "))
            marks_chemistry = int(input("Enter marks in Chemistry: "))
            marks_maths = int(input("Enter marks in Maths: "))
            marks_english = int(input("Enter marks in English: "))
            marks_computer = int(input("Enter marks in Computer: "))
            add_student(name, roll_number, marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer)
        
        elif choice == '2':
            view_students()
        
        elif choice == '3':
            roll_number = input("Enter roll number to update: ")
            marks_physics = int(input("Enter new marks in Physics: "))
            marks_chemistry = int(input("Enter new marks in Chemistry: "))
            marks_maths = int(input("Enter new marks in Maths: "))
            marks_english = int(input("Enter new marks in English: "))
            marks_computer = int(input("Enter new marks in Computer: "))
            update_marks(roll_number, marks_physics, marks_chemistry, marks_maths, marks_english, marks_computer)
        
        elif choice == '4':
            roll_number = input("Enter roll number to delete: ")
            delete_student(roll_number)
        
        elif choice == '5':
            roll_number = input("Enter roll number to search: ")
            search_student(roll_number)
        
        elif choice == '6':
            subject_analysis()
        
        elif choice == '7':
            filename = input("Enter filename to export (e.g., student_results.csv): ")
            export_to_csv(filename)

        elif choice == '8':
            change_password()
        
        elif choice == '9':
            setup_another_admin()

        elif choice == '10':
            remove_existing_admin()

        elif choice == '11':
            logout()
            break

        elif choice == '12':
            print("Exiting the system. Goodbye!")
            conn.close()
            exit()

        else:
            print("Invalid choice! Please enter a number between 1 and 12.")
            
# Setup default admin account
setup_admin()

# Main program loop
while True:
    if login():
        main_menu()
        if not is_logged_in:
            retry = input("\nDo you want to login again? (y/n): ")
            if retry.lower() != 'y':
                print("\nExiting the system. Goodbye!")
                conn.close()
                break
    else:
        retry = input("\nDo you want to try logging in again? (y/n): ")
        if retry.lower() != 'y':
            print("\nExiting the system. Goodbye!")
            conn.close()
            break