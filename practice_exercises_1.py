# Practice Exercises - Lesson 1
# Complete these exercises to reinforce your learning

print("🧠 Python Practice Exercises")
print("=" * 50)

# Exercise 1: Temperature Converter
print("\n1. TEMPERATURE CONVERTER")
print("-" * 30)
# Create a function that converts Celsius to Fahrenheit
# Formula: F = (C × 9/5) + 32

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    # Your code here
    return (celsius * 9/5) + 32

# Test your function
print(f"0°C = {celsius_to_fahrenheit(0):.1f}°F")  # Should be 32°F
print(f"100°C = {celsius_to_fahrenheit(100):.1f}°F")  # Should be 212°F

# Exercise 2: Even or Odd Checker
print("\n2. EVEN OR ODD CHECKER")
print("-" * 30)
# Create a function that checks if a number is even or odd

def check_even_odd(number):
    """Check if a number is even or odd"""
    # Your code here
    if number % 2 == 0:
        return "even"
    else:
        return "odd"

# Test your function
numbers = [2, 7, 10, 15, 0]
for num in numbers:
    print(f"{num} is {check_even_odd(num)}")

# Exercise 3: List Operations
print("\n3. LIST OPERATIONS")
print("-" * 30)
# Create a list of your favorite programming languages
# Then perform various operations on it

languages = ["Python", "JavaScript", "Java", "C++"]

# a) Print the list
print("Programming languages:", languages)

# b) Add a new language to the end
languages.append("Ruby")
print("After adding Ruby:", languages)

# c) Remove the second language
removed_language = languages.pop(1)
print(f"Removed {removed_language}:", languages)

# d) Insert a language at the beginning
languages.insert(0, "Go")
print("After inserting Go at start:", languages)

# Exercise 4: String Manipulation
print("\n4. STRING MANIPULATION")
print("-" * 30)
# Work with strings and string methods

sentence = "python programming is fun and powerful"

# a) Convert to uppercase
upper_sentence = sentence.upper()
print("Uppercase:", upper_sentence)

# b) Capitalize first letter of each word
title_sentence = sentence.title()
print("Title case:", title_sentence)

# c) Replace 'fun' with 'awesome'
replaced_sentence = sentence.replace("fun", "awesome")
print("Replaced:", replaced_sentence)

# d) Count occurrences of 'p'
p_count = sentence.count('p')
print(f"Number of 'p's: {p_count}")

# Exercise 5: Simple Calculator
print("\n5. SIMPLE CALCULATOR")
print("-" * 30)
# Create a function that takes two numbers and an operator

def simple_calculator(num1, num2, operator):
    """Perform basic arithmetic operations"""
    # Your code here
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operator"

# Test the calculator
print(f"5 + 3 = {simple_calculator(5, 3, '+')}")
print(f"10 - 4 = {simple_calculator(10, 4, '-')}")
print(f"6 * 7 = {simple_calculator(6, 7, '*')}")
print(f"15 / 3 = {simple_calculator(15, 3, '/')}")
print(f"5 / 0 = {simple_calculator(5, 0, '/')}")

# Exercise 6: FizzBuzz (Classic Interview Question)
print("\n6. FIZZBUZZ")
print("-" * 30)
# Print numbers from 1 to 20, but:
# - For multiples of 3, print "Fizz"
# - For multiples of 5, print "Buzz"
# - For multiples of both 3 and 5, print "FizzBuzz"

print("FizzBuzz from 1 to 20:")
for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

print("\n" + "=" * 50)
print("🎯 Excellent work! You've completed the practice exercises!")
print("Try running this file to see your solutions work:")
print("python practice_exercises_1.py")
print("\n💡 Challenge: Modify the exercises or create your own variations!")
