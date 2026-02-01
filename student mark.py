# student marks
def input_marks():
    name = input("Enter Student Name: ")
    m1 = int(input("Enter Mark of maths: "))
    m2 = int(input("Enter Mark of science: "))
    m3 = int(input("Enter Mark of latin: "))
    
    return name, m1, m2, m3


# total and average
def calculate_total_average(m1, m2, m3):
    total = m1 + m2 + m3
    average = total / 3
    return total, average


#  grade
def assign_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


#  result
def display_result(name, total, average, grade):
    print("\n--- Student Result ---")
    print("Student Name :", name)
    print("Total Marks  :", total)
    print("Average     :", average)
    print("Grade       :", grade)


# Main function
def main():
    name, m1, m2, m3 = input_marks()
    total, average = calculate_total_average(m1, m2, m3)
    grade = assign_grade(average)
    display_result(name, total, average, grade)


# Program execution starts here
main()
