# Task 1: Calculate Factorial Using a Function

# Define the factorial function
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Sample call
num = 5
print(f"The factorial of {num} is: {factorial(num)}")


# Task 2: Using the Math Module for Calculations

import math

# Take input from the user
num = float(input("Enter a number: "))

# Perform calculations using math module
square_root = math.sqrt(num)
natural_log = math.log(num)   # log base e
sine_value = math.sin(num)    # input is in radians

# Display results
print(f"Square root of {num} is: {square_root}")
print(f"Natural logarithm (base e) of {num} is: {natural_log}")
print(f"Sine of {num} radians is: {sine_value}")
