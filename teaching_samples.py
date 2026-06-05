# ============================================================================
# CLASS 12 PYTHON PROGRAMMING - TEACHING SAMPLE CODE
# Topics: Lists, Tuples, Dictionaries, and If-Else Conditions
# ============================================================================

print("=" * 80)
print("PART 1: LISTS - ORDERED, MUTABLE COLLECTION")
print("=" * 80)

# Lists are collections of items that can be modified (mutable)
# Items can be of any data type and are indexed starting from 0

# Creating a list
fruits = ["Apple", "Banana", "Orange", "Mango"]
print("\nOriginal List of Fruits:", fruits)

# Accessing list elements using index
print("First fruit (index 0):", fruits[0])
print("Last fruit (using negative index -1):", fruits[-1])

# List slicing - extracting a portion of the list
print("Fruits from index 1 to 2:", fruits[1:3])  # Note: end index is exclusive

# Adding elements to a list
fruits.append("Grapes")  # Add single element at the end
print("After adding Grapes:", fruits)

fruits.extend(["Pineapple", "Kiwi"])  # Add multiple elements
print("After adding Pineapple and Kiwi:", fruits)

# Inserting element at specific position
fruits.insert(2, "Strawberry")  # Insert at index 2
print("After inserting Strawberry at index 2:", fruits)

# Removing elements from a list
fruits.remove("Strawberry")  # Remove by value
print("After removing Strawberry:", fruits)

removed_item = fruits.pop()  # Remove last item and store it
print(f"Removed item: {removed_item}, Remaining list: {fruits}")

# List length
print("Number of fruits in the list:", len(fruits))

# List with mixed data types
mixed_list = [10, "Hello", 3.14, True, None]
print("\nMixed data types list:", mixed_list)

# List operations
numbers = [1, 2, 3, 4, 5]
print("\nNumbers list:", numbers)
print("Sum of numbers:", sum(numbers))
print("Maximum number:", max(numbers))
print("Minimum number:", min(numbers))

# Iterating through a list
print("\nIterating through fruits:")
for fruit in fruits:
    print(f"  - {fruit}")


print("\n" + "=" * 80)
print("PART 2: TUPLES - ORDERED, IMMUTABLE COLLECTION")
print("=" * 80)

# Tuples are like lists but cannot be modified (immutable)
# They use parentheses () instead of square brackets []

# Creating a tuple
colors = ("Red", "Green", "Blue", "Yellow")
print("\nOriginal Tuple of Colors:", colors)

# Accessing tuple elements (same as lists)
print("First color (index 0):", colors[0])
print("Last color (index -1):", colors[-1])

# Tuple slicing
print("Colors from index 1 to 2:", colors[1:3])

# Tuple length
print("Number of colors:", len(colors))

# Tuple unpacking - assigning elements to variables
color1, color2, color3, color4 = colors
print(f"\nUnpacked colors: {color1}, {color2}, {color3}, {color4}")

# Finding index of an element
print("Index of 'Green':", colors.index("Green"))

# Counting occurrences of an element
repeated_tuple = (1, 2, 2, 3, 2, 4)
print(f"\nTuple with repeats: {repeated_tuple}")
print("Count of 2 in the tuple:", repeated_tuple.count(2))

# Tuple concatenation
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined_tuple = tuple1 + tuple2
print(f"\nCombining tuples: {tuple1} + {tuple2} = {combined_tuple}")

# Iterating through a tuple
print("\nIterating through colors:")
for color in colors:
    print(f"  - {color}")

# Note: Tuples cannot be modified
print("\n[Note: Tuples are immutable. We cannot add, remove, or modify elements]")


print("\n" + "=" * 80)
print("PART 3: DICTIONARIES - KEY-VALUE PAIRS")
print("=" * 80)

# Dictionaries store data as key-value pairs
# Keys must be unique and immutable (strings, numbers, tuples)
# Values can be any data type

# Creating a dictionary
student = {
    "name": "Rajesh Kumar",
    "roll_no": 15,
    "class": "XII-A",
    "percentage": 85.5
}
print("\nStudent Dictionary:", student)

# Accessing values using keys
print("Student Name:", student["name"])
print("Student Percentage:", student["percentage"])

# Adding new key-value pairs
student["email"] = "rajesh@school.com"
print("After adding email:", student)

# Modifying existing values
student["percentage"] = 87.0
print("After updating percentage:", student)

# Removing key-value pairs
del student["email"]
print("After removing email:", student)

# Using pop() to remove and get value
roll = student.pop("roll_no")
print(f"Removed roll_no: {roll}, Remaining dict: {student}")

# Checking if a key exists
if "name" in student:
    print("\n'name' key exists in the dictionary")

# Getting all keys
print("\nAll keys:", list(student.keys()))

# Getting all values
print("All values:", list(student.values()))

# Getting all key-value pairs
print("All items:", list(student.items()))

# Dictionary with multiple students
students_data = {
    "Student1": {"name": "Priya", "marks": 92},
    "Student2": {"name": "Amit", "marks": 88},
    "Student3": {"name": "Zara", "marks": 95}
}
print("\n\nMultiple Students Dictionary:")
print(students_data)

# Accessing nested dictionary
print("First student's name:", students_data["Student1"]["name"])
print("First student's marks:", students_data["Student1"]["marks"])

# Iterating through dictionary
print("\nIterating through simple student dictionary:")
simple_student = {"name": "John", "age": 17, "class": "XII"}
for key, value in simple_student.items():
    print(f"  {key}: {value}")


print("\n" + "=" * 80)
print("PART 4: IF-ELSE CONDITIONS")
print("=" * 80)

# If-else conditions are used to make decisions in code
# Basic structure: if condition, elif other condition, else alternative

# Example 1: Simple if-else
age = 16
print(f"\nAge: {age}")
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# Example 2: if-elif-else
marks = 75
print(f"\nMarks obtained: {marks}")
if marks >= 90:
    print("Grade: A (Excellent)")
elif marks >= 80:
    print("Grade: B (Very Good)")
elif marks >= 70:
    print("Grade: C (Good)")
elif marks >= 60:
    print("Grade: D (Satisfactory)")
else:
    print("Grade: F (Fail)")

# Example 3: Nested if conditions
username = "student123"
password = "secure_pass"
entered_user = "student123"
entered_pass = "secure_pass"

print(f"\nEntered username: {entered_user}")
print(f"Entered password: {entered_pass}")

if entered_user == username:
    print("Username is correct")
    if entered_pass == password:
        print("Password is correct - Login successful!")
    else:
        print("Password is incorrect - Login failed!")
else:
    print("Username is incorrect - Login failed!")

# Example 4: Using conditions with lists
print("\nChecking if a student is in the list:")
student_list = ["Arjun", "Bhavna", "Chetan", "Divya"]
name_to_check = "Chetan"
print(f"Student list: {student_list}")
print(f"Checking for: {name_to_check}")

if name_to_check in student_list:
    print(f"Found! {name_to_check} is in the list")
    print(f"Position (index): {student_list.index(name_to_check)}")
else:
    print(f"Not found! {name_to_check} is not in the list")

# Example 5: Using conditions with dictionaries
print("\n\nAccessing marks from dictionary with condition:")
class_marks = {
    "Arjun": 85,
    "Bhavna": 92,
    "Chetan": 78,
    "Divya": 88
}
student_name = "Bhavna"
print(f"Student name to check: {student_name}")

if student_name in class_marks:
    marks = class_marks[student_name]
    print(f"{student_name}'s marks: {marks}")
    if marks >= 90:
        print("Excellent performance! Keep it up.")
    elif marks >= 80:
        print("Good performance!")
    else:
        print("Work harder to improve your marks.")
else:
    print(f"{student_name} not found in the class records")

# Example 6: Multiple conditions using logical operators
print("\n\nChecking eligibility with multiple conditions:")
age = 18
marks = 75
attendance = 85

print(f"Age: {age}, Marks: {marks}, Attendance: {attendance}%")

if age >= 18 and marks >= 70 and attendance >= 75:
    print("You are eligible for the scholarship")
else:
    print("You are not eligible for the scholarship")

# Example 7: Using 'or' operator
print("\n\nSpecial discount eligibility:")
is_student = True
is_senior_citizen = False

if is_student or is_senior_citizen:
    print("You are eligible for a special discount!")
else:
    print("No special discount available for you")

# Example 8: Using 'not' operator
print("\n\nNot operator example:")
has_laptop = False
if not has_laptop:
    print("You need to buy a laptop for coding")
else:
    print("Great! You already have a laptop")


print("\n" + "=" * 80)
print("COMBINED EXAMPLE: STUDENT GRADE MANAGEMENT SYSTEM")
print("=" * 80)

# This example combines lists, dictionaries, and if-else conditions

# Dictionary containing student records
student_records = {
    "Roll_001": {"name": "Aarav", "marks": [85, 90, 78]},
    "Roll_002": {"name": "Bhavna", "marks": [92, 88, 95]},
    "Roll_003": {"name": "Chetan", "marks": [72, 70, 68]},
    "Roll_004": {"name": "Divya", "marks": [88, 91, 89]}
}

print("\nStudent Grade Report:\n")

for roll_no, record in student_records.items():
    name = record["name"]
    marks_list = record["marks"]
    average_marks = sum(marks_list) / len(marks_list)
    
    print(f"Roll Number: {roll_no}")
    print(f"Name: {name}")
    print(f"Marks: {marks_list}")
    print(f"Average Marks: {average_marks:.2f}")
    
    # Determining grade based on average marks
    if average_marks >= 90:
        grade = "A"
        remark = "Outstanding"
    elif average_marks >= 80:
        grade = "B"
        remark = "Very Good"
    elif average_marks >= 70:
        grade = "C"
        remark = "Good"
    elif average_marks >= 60:
        grade = "D"
        remark = "Satisfactory"
    else:
        grade = "F"
        remark = "Needs Improvement"
    
    print(f"Grade: {grade} ({remark})")
    
    # Additional feedback based on performance
    if average_marks >= 85:
        print("Status: Eligible for merit scholarship")
    elif average_marks < 70 and average_marks >= 60:
        print("Status: Needs to focus on weak subjects")
    elif average_marks < 60:
        print("Status: Urgent counseling required")
    
    print("-" * 50)

print("\n" + "=" * 80)
print("END OF TEACHING SAMPLE CODE")
print("=" * 80)
