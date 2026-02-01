#  attendance
attendance = {}


#  mark attendance
def mark_attendance():
    emp_id = input("Enter Employee ID: ")
    status = input("Enter attendance (P/A): ").upper()
    
    if status == "P" or status == "A":
        attendance[emp_id] = status
        print("Attendance marked.")
    else:
        print("Invalid status. Use P or A.")


#  calculate working days
def calculate_working_days():
    present_days = 0
    for status in attendance.values():
        if status == "P":
            present_days += 1
    return present_days


# Function to generate attendance report
def generate_report():
    if not attendance:
        print("No attendance records found.")
        return
    
    print("\n--- Attendance Report ---")
    for emp_id, status in attendance.items():
        print("Employee ID:", emp_id, "Status:", status)
    
    total_present = calculate_working_days()
    print("Total Present Days:", total_present)


# Main menu function
def main():
    while True:
        print("\n--- Attendance Menu ---")
        print("1. Mark Attendance")
        print("2. View Attendance Report")
        print("3. Exit")
        
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            mark_attendance()
        elif choice == 2:
            generate_report()
        elif choice == 3:
            print("Exiting Attendance System.")
            break
        else:
            print("Invalid choice.")


# Program execution starts here
main()
