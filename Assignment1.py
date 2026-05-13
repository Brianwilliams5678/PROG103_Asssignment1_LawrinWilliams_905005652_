# ============================================
# ATTENDANCE TRACKING SYSTEM
# Structured Programming Project
# ============================================

students = []


# Function to add attendance
def add_attendance():

    print("\n===== ADD ATTENDANCE =====")

    name = input("Enter student name: ")

    classes_attended = int(input("Enter classes attended: "))
    total_classes = int(input("Enter total classes: "))

    percentage = (classes_attended / total_classes) * 100

    if percentage >= 75:
        status = "Good Standing"
    else:
        status = "Low Attendance"

    student = {
        "name": name,
        "attended": classes_attended,
        "total": total_classes,
        "percentage": percentage,
        "status": status
    }

    students.append(student)

    print("\nAttendance record added successfully.\n")


# Function to display attendance report
def display_report():

    print("\n===== ATTENDANCE REPORT =====")

    if len(students) == 0:
        print("No attendance records found.\n")

    else:

        for student in students:

            print("-----------------------------------")
            print(f"Student Name: {student['name']}")
            print(f"Classes Attended: {student['attended']}")
            print(f"Total Classes: {student['total']}")
            print(f"Attendance Percentage: {student['percentage']:.2f}%")
            print(f"Status: {student['status']}")
            print("-----------------------------------")


# Function to search student
def search_student():

    print("\n===== SEARCH STUDENT =====")

    search_name = input("Enter student name to search: ")

    found = False

    for student in students:

        if student["name"].lower() == search_name.lower():

            print("\nStudent Found")
            print("-----------------------------------")
            print(f"Student Name: {student['name']}")
            print(f"Attendance Percentage: {student['percentage']:.2f}%")
            print(f"Status: {student['status']}")
            print("-----------------------------------")

            found = True

    if not found:
        print("Student not found.\n")


# Function to delete student
def delete_student():

    print("\n===== DELETE STUDENT =====")

    delete_name = input("Enter student name to delete: ")

    for student in students:

        if student["name"].lower() == delete_name.lower():

            students.remove(student)

            print("\nStudent record deleted successfully.\n")

            return

    print("Student not found.\n")


# Function to calculate average attendance
def average_attendance():

    print("\n===== AVERAGE ATTENDANCE =====")

    if len(students) == 0:

        print("No records available.\n")

    else:

        total_percentage = 0

        for student in students:
            total_percentage += student["percentage"]

        average = total_percentage / len(students)

        print(f"Average Attendance: {average:.2f}%\n")


# Function to display total students
def total_students():

    print("\n===== TOTAL STUDENTS =====")

    print(f"Total Number of Students: {len(students)}\n")


# Main Program Loop
while True:

    print("===================================")
    print("   ATTENDANCE TRACKING SYSTEM")
    print("===================================")
    print("1. Add Attendance")
    print("2. View Attendance Report")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Calculate Average Attendance")
    print("6. Display Total Students")
    print("7. Exit")
    print("===================================")

    choice = input("Enter your choice: ")

    # Add Attendance
    if choice == "1":
        add_attendance()

    # View Report
    elif choice == "2":
        display_report()

    # Search Student
    elif choice == "3":
        search_student()

    # Delete Student
    elif choice == "4":
        delete_student()

    # Average Attendance
    elif choice == "5":
        average_attendance()

    # Total Students
    elif choice == "6":
        total_students()

    # Exit Program
    elif choice == "7":

        print("\nProgram exited successfully.")
        print("Thank you for using the Attendance Tracking System.")

        break

    # Invalid Choice
    else:

        print("\nInvalid choice.")
        print("Please try again.\n")