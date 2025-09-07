# Python Basics - Lesson 1
# Your journey to becoming a Python developer starts here!

print("🎉 Welcome to Python Programming!")
print("=" * 50)

# 1. Variables and Data Types
print("\n1. VARIABLES AND DATA TYPES")
print("-" * 30)

# Strings
name = "Python Learner"
print(f"Hello, {name}!")  # f-strings are awesome!

# Numbers
age = 25
pi = 3.14159
print(f"Age: {age}, Pi: {pi}")

# Boolean
is_student = True
print(f"Is student: {is_student}")

# 2. Basic Operations
print("\n2. BASIC OPERATIONS")
print("-" * 30)

# Arithmetic
a = 10
b = 3
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")  # Integer division
print(f"{a} % {b} = {a % b}")    # Modulus (remainder)

# 3. Control Flow
print("\n3. CONTROL FLOW")
print("-" * 30)

# If-else statements
temperature = 22
if temperature > 30:
    print("It's hot outside! ☀️")
elif temperature > 20:
    print("Nice weather! 😊")
else:
    print("It's cold! ❄️")

# 4. Lists (Arrays)
print("\n4. LISTS")
print("-" * 30)

fruits = ["apple", "banana", "orange", "grape"]
print("Fruits list:", fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Adding to list
fruits.append("mango")
print("After adding mango:", fruits)

# 5. Loops
print("\n5. LOOPS")
print("-" * 30)

# For loop
print("Counting fruits:")
for i, fruit in enumerate(fruits, 1):
    print(f"{i}. {fruit}")

# While loop
print("\nCountdown:")
count = 5
while count > 0:
    print(count)
    count -= 1
print("Blast off! 🚀")

# 6. Functions
print("\n6. FUNCTIONS")
print("-" * 30)

def greet_person(name, time_of_day="day"):
    """Greet a person with optional time of day"""
    return f"Good {time_of_day}, {name}! 👋"

# Using the function
message = greet_person("Student", "morning")
print(message)
print(greet_person("Developer"))

# 7. Practice Exercise
print("\n7. PRACTICE EXERCISE")
print("-" * 30)
print("Create a function that calculates the area of a circle")
print("Hint: area = π * radius²")

def calculate_circle_area(radius):
    """Calculate area of a circle"""
    return 3.14159 * radius ** 2

# Test the function
print(f"Area of circle with radius 5: {calculate_circle_area(5):.2f}")

print("\n" + "=" * 50)
print("🎓 Great job! You've completed Lesson 1!")
print("Next: Practice these concepts and try modifying the code!")
print("Run this file with: python lesson_1_basics.py")
