# INPUT FUNCTION:
# Accepts input from the user and returns the entered value as a string.

input("What is your name? ")


# PROMPT:
# An optional message that tells the user what information to enter.

input("Enter your city: ")


# NESTED FUNCTION CALL:
# A function call whose returned value is used by another function.

print(input("What is your name? "))


# INPUT WITH STRING CONCATENATION:
# Combines user input with predefined strings to generate dynamic output.

print("Hello " + input("What is your name? ") + "!")


# LENGTH FUNCTION:
# The len() function returns the number of items in an object.
# For strings, it returns the number of characters.

print(len("Python"))       # Output: 6
print(len("Hello World"))  # Output: 11
print(len(""))             # Output: 0


# INPUT LENGTH:
# Combines input() and len() to determine the length of user input.

print(len(input("What is your name? ")))