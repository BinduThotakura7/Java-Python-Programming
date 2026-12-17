# ============================================================
#                PRACTICE 1: VARIABLE ASSIGNMENT
# ============================================================

# PROBLEM STATEMENT:
# Store the user's name in a variable called username.
# Calculate its length and store it in a variable called length.


# SAMPLE INPUT:
# Bindu

# EXPECTED OUTPUT:
# 5


# CONCEPTS USED:
# Variables, assignment operator, input(), len(), print().


# APPROACH:
# Store the input and its length in separate variables.


# SOLUTION:

username = input("What is your name? ")
length = len(username)

print(length)


# ALTERNATIVE SOLUTION:
# Using nested function calls without variables.

# print(len(input("What is your name? ")))

# Note: This method does not satisfy the variable requirement.


# TIME COMPLEXITY: O(n)
# Reading n characters takes O(n) time.
# len() takes O(1) time for built-in strings.

# SPACE COMPLEXITY: O(n)
# Stores the input string containing n characters.


# EDGE CASES:
# 1. Empty input.
# 2. Single-character input.
# 3. Input containing spaces, numbers or special characters.


# KEY TAKEAWAYS:
# 1. Variables allow values to be accessed and reused.
# 2. input() returns a string.
# 3. len() returns an integer.
# 4. Meaningful variable names improve readability.


# ============================================================
#                 PRACTICE 2: VARIABLE SWAPPING
# ============================================================

# PROBLEM STATEMENT:
# glass1 contains milk and glass2 contains juice.
# Swap their contents using exactly three lines of code.
# Use only variables in the swapping logic.


# EXPECTED OUTPUT:
# juice
# milk


# CONCEPTS USED:
# Assignment, reassignment, temporary variables,
# multiple assignment and tuple unpacking.


# ============================================================
#                 METHOD 1: TEMPORARY VARIABLE
# ============================================================

# APPROACH:
# Preserve the original value using a temporary variable.

glass1 = "milk"
glass2 = "juice"

temp = glass1
glass1 = glass2
glass2 = temp

print(glass1)
print(glass2)


# DRY RUN:
# Statement         glass1      glass2      temp
# ------------------------------------------------
# Initial values    milk        juice       -
# temp = glass1     milk        juice       milk
# glass1 = glass2   juice       juice       milk
# glass2 = temp     juice       milk        milk


# ============================================================
#                  METHOD 2: MULTIPLE ASSIGNMENT
# ============================================================

# APPROACH:
# Evaluate both values before assigning them in reverse order.

glass3 = "milk"
glass4 = "juice"

glass3, glass4 = glass4, glass3

print(glass3)
print(glass4)


# TIME COMPLEXITY: O(1)
# Both methods perform a fixed number of assignments.

# AUXILIARY SPACE COMPLEXITY: O(1)
# Only a constant amount of additional reference storage is used.

# Complexity applies to swapping, excluding printing.


# EDGE CASES:
# 1. Both variables contain identical values.
# 2. One or both variables contain empty strings.
# 3. Variables contain different data types.


# KEY TAKEAWAYS:
# 1. Swapping exchanges the values referenced by variables.
# 2. Temporary variables prevent original values from being lost.
# 3. Multiple assignment supports swapping in one statement.
# 4. Assignment changes references rather than copying objects.


# BEST APPROACH:
# Method 1 satisfies the three-line exercise requirement.
# Method 2 is more concise and Pythonic.


# ============================================================
#                      END OF PRACTICE
# ============================================================