# ============================================================
#                     DEBUGGING PRACTICE
# ============================================================

# PROBLEM STATEMENT:
# Identify and fix the errors in all five lines of code
# using Python's error messages and feedback.


# EXPECTED OUTPUT:
# Notes from Day 1
# The print statement is used to output strings
# Strings are strings of characters
# String Concatenation is done with the + sign
# New lines can be created with a \ and the letter n


# CONCEPTS USED:
# Debugging, SyntaxError, IndentationError, NameError,
# quotation marks, parentheses and escape sequences.


# ============================================================
#                       INCORRECT CODE
# ============================================================

# print(Notes from Day 1")
#  print("The print statement is used to output strings")
# print("Strings are strings of characters"
# priint("String Concatenation is done with the + sign")
# print(("New lines can be created with a \ and the letter n")


# ERROR ANALYSIS:

# Line 1: SyntaxError - Missing opening quotation mark.
# Line 2: IndentationError - Unnecessary indentation.
# Line 3: SyntaxError - Missing closing parenthesis.
# Line 4: NameError - Incorrect function name (priint).
# Line 5: SyntaxError - Unbalanced parentheses.
#         Additional issue: Unrecognized escape sequence.


# ============================================================
#            METHOD 1: CORRECTING INDIVIDUAL STATEMENTS
# ============================================================

# APPROACH:
# Correct each error individually and verify the output.

print("Notes from Day 1")
print("The print statement is used to output strings")
print("Strings are strings of characters")
print("String Concatenation is done with the + sign")
print("New lines can be created with a \\ and the letter n")


# ============================================================
#                  METHOD 2: USING RAW STRINGS
# ============================================================

# APPROACH:
# Prefix the string with r to preserve the literal backslash.

# print("Notes from Day 1")
# print("The print statement is used to output strings")
# print("Strings are strings of characters")
# print("String Concatenation is done with the + sign")
# print(r"New lines can be created with a \ and the letter n")


# ============================================================
#             METHOD 3: NEWLINE ESCAPE SEQUENCE
# ============================================================

# APPROACH:
# Use a single print() statement with \n for line breaks.

# print("Notes from Day 1\n"
#       "The print statement is used to output strings\n"
#       "Strings are strings of characters\n"
#       "String Concatenation is done with the + sign\n"
#       "New lines can be created with a \\ and the letter n")


# ============================================================
#                METHOD 4: TRIPLE QUOTATION MARKS
# ============================================================

# APPROACH:
# Use a multiline string to preserve line breaks.

# print("""Notes from Day 1
# The print statement is used to output strings
# Strings are strings of characters
# String Concatenation is done with the + sign
# New lines can be created with a \\ and the letter n""")


# TIME COMPLEXITY: O(1)
# Prints a fixed amount of text.

# SPACE COMPLEXITY: O(1)
# Uses a fixed amount of memory.

# All four methods have the same Big O complexity
# for this fixed-size exercise.


# EDGE CASES:
# 1. Missing or mismatched quotation marks.
# 2. Incorrect indentation.
# 3. Missing or extra parentheses.
# 4. Misspelled or incorrectly capitalized function names.
# 5. Invalid escape sequences.
# 6. Incorrect output formatting.


# KEY TAKEAWAYS:
# 1. Debugging identifies and fixes programming errors.
# 2. SyntaxError occurs when Python's grammar rules are violated.
# 3. IndentationError occurs when indentation is incorrect.
# 4. NameError occurs when a referenced name cannot be found.
# 5. Python is case-sensitive.
# 6. \\ represents a literal backslash.
# 7. \n represents a newline.
# 8. Raw strings preserve backslashes in most situations.
# 9. Always compare actual output with expected output.


# BEST APPROACH:
# Method 1 - Correct individual statements, because the
# primary objective of this exercise is to practice debugging.


# ============================================================
#                      END OF PRACTICE
# ============================================================