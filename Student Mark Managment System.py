# Student Mangament Marks System

# Global Varibale
Passing_marks = 40

# Function Default Parameter
def student_info(name ="Student"):
    return name

# Function with args
def calculate_total(*marks):
    return sum(marks)

# lambda function
calculate_percentage=lambda total,subjects:(total/(subjects*100)*100)

# Conditional statement
def get_grade(percentage):
    grade = " "
    if percentage >= 80:
        grade = "A+"

    elif percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= Passing_marks:
        grade = "D"
    else:
        grade = "Failed"
    return  grade

# Function with kwargs
def display_report(**data):
    for keys,value in data.items():
        print(keys,":",value)

# Functions calling
name = student_info("Farwa")
total = calculate_total(83,78,90)
percentage = calculate_percentage(total,3)
grade= get_grade(percentage)


display_report(
    Name = name,
    Total_marks = total,
    Percentage = percentage,
    Grade = grade
)

# Project End






























