# VARIABLES:
# A variable is a named reference to a value or object that can
# be accessed, reused or reassigned throughout a program.

name = input("What is your name? ")
print(name)


# VARIABLE REASSIGNMENT:
# Assigns a different value to an existing variable.

name = "Jack"
print(name)

name = "John King"
print(name)


# VARIABLE REUSABILITY:
# Allows a stored value to be accessed multiple times.

print(name)
print("Hello " + name + "!")


# VARIABLE NAMES:
# Identifiers used to reference values or objects within a scope.
# Meaningful variable names improve readability and maintainability.

name = "John"
age = 25
user_name = "John King"
is_active = True
total_price = 250.50


# LENGTH FUNCTION (len()):
# A built-in function that returns the number of items in an object.
# For strings, it counts characters, including spaces and punctuation.
# It also supports lists, tuples, dictionaries and sets.
# Return type: int.

# Syntax: len(object)

print(len(name))  # Output: 4


# LENGTH WITH USER INPUT:
# Uses nested function calls to calculate the length of user input.

print(len(input("Enter a name: ")))


# LENGTH USING VARIABLES:
# Stores the input and calculated length in separate variables.

username = input("Enter a name: ")
length = len(username)

print(length)