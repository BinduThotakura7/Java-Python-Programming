# ============================================================
#                  INPUT FUNCTION PRACTICE
# ============================================================

# PROBLEM STATEMENT:
# Accept the user's name and combine it with "Hello " and "!"
# to display a personalized greeting.


# SAMPLE INPUT:
# Bindu


# EXPECTED OUTPUT:
# Hello Bindu!


# CONCEPTS USED:
# print(), input(), string literals, string concatenation
# and nested function calls.


# ============================================================
#               METHOD 1: NESTED FUNCTION CALLS
# ============================================================

# APPROACH:
# Accept user input and concatenate three strings within
# a single print() statement.

print("Hello " + input("What is your name? ") + "!")


# ============================================================
#                  METHOD 2: USING VARIABLES
# ============================================================

# APPROACH:
# Store the user's name in a variable and concatenate it.

# name = input("What is your name? ")
# print("Hello " + name + "!")


# ============================================================
#                   METHOD 3: USING F-STRINGS
# ============================================================

# APPROACH:
# Embed the variable directly within a formatted string.

# name = input("What is your name? ")
# print(f"Hello {name}!")


# TIME COMPLEXITY: O(n) - Linear Time
# Reading, concatenating and printing n characters takes O(n) time.


# SPACE COMPLEXITY: O(n) - Linear Space
# Memory is required to store the input and generated string.

# n = Number of characters in the user's name.
# All three methods have the same overall Big O complexity.


# EDGE CASES:
# 1. Empty input.
# 2. Single-character input.
# 3. Names containing spaces or special characters.
# 4. Very long input.


# TEST CASES:
# Input           Expected Output
# --------------------------------------
# Bindu           Hello Bindu!
# Python          Hello Python!
# John Smith      Hello John Smith!
# A               Hello A!
# ""              Hello !


# KEY TAKEAWAYS:
# 1. input() accepts user input and returns a string.
# 2. print() displays output in the console.
# 3. The + operator combines multiple strings.
# 4. Spaces must be explicitly included during concatenation.
# 5. Inner function calls are evaluated before outer calls.
# 6. Strings are immutable.
# 7. F-strings simplify string formatting.


# BEST APPROACH:
# Method 1 reinforces nested function calls and concatenation.
# Method 3 provides readable and concise string formatting.


# ============================================================
#                      END OF PRACTICE
# ============================================================