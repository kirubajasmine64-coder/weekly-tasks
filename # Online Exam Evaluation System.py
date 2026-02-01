# Online Exam 

def validate_answers(correct, student):
    score = 0
    for i in range(len(correct)):
        if correct[i] == student[i]:
            score += 1
    return score

def calculate_score(score, total):
    return (score / total) * 100

def generate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "Fail"

# Example usage
correct_answers = ['A', 'B', 'C', 'D']
student_answers = ['A', 'B', 'A', 'D']

score = validate_answers(correct_answers, student_answers)
percentage = calculate_score(score, len(correct_answers))
grade = generate_grade(percentage)

print("Score:", score)
print("Percentage:", percentage)
print("Grade:", grade)
