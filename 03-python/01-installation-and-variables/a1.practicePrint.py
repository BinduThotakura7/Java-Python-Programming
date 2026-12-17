# ============================================================
#                     PRINTING PRACTICE
# ============================================================

# PROBLEM STATEMENT:
# Print the given five-line recipe exactly as shown,
# including capitalization, punctuation and spacing.


# EXPECTED OUTPUT:
# 1. Mix 500g of Flour, 10g Yeast and 300ml Water in a bowl.
# 2. Knead the dough for 10 minutes.
# 3. Add 3g of Salt.
# 4. Leave to rise for 2 hours.
# 5. Bake at 200 degrees C for 30 minutes.


# CONCEPTS USED:
# print(), string literals, multiline strings, escape sequences.


# ============================================================
#              METHOD 1: MULTIPLE PRINT STATEMENTS
# ============================================================

# APPROACH:
# Use a separate print() statement for each line.

# print("1. Mix 500g of Flour, 10g Yeast and 300ml Water in a bowl.")
# print("2. Knead the dough for 10 minutes.")
# print("3. Add 3g of Salt.")
# print("4. Leave to rise for 2 hours.")
# print("5. Bake at 200 degrees C for 30 minutes.")


# ============================================================
#               METHOD 2: NEWLINE ESCAPE SEQUENCE
# ============================================================

# APPROACH:
# Use a single print() statement with \n to insert line breaks.

# print("1. Mix 500g of Flour, 10g Yeast and 300ml Water in a bowl.\n"
#       "2. Knead the dough for 10 minutes.\n"
#       "3. Add 3g of Salt.\n"
#       "4. Leave to rise for 2 hours.\n"
#       "5. Bake at 200 degrees C for 30 minutes.")


# ============================================================
#             METHOD 3: TRIPLE QUOTES (BEST APPROACH)
# ============================================================

# APPROACH:
# Use triple quotation marks to preserve multiple lines.

print("""1. Mix 500g of Flour, 10g Yeast and 300ml Water in a bowl.
2. Knead the dough for 10 minutes.
3. Add 3g of Salt.
4. Leave to rise for 2 hours.
5. Bake at 200 degrees C for 30 minutes.""")


# TIME COMPLEXITY: O(1)
# Prints a fixed amount of text.

# SPACE COMPLEXITY: O(1)
# Uses a fixed amount of memory.

# All three methods have the same Big O complexity
# for this fixed-size exercise.


# EDGE CASES:
# 1. Missing or mismatched quotation marks.
# 2. Missing parentheses.
# 3. Incorrect capitalization, spacing or punctuation.
# 4. Missing or extra line breaks.


# KEY TAKEAWAYS:
# 1. print() adds a newline by default.
# 2. \n inserts a line break within a string.
# 3. Triple quotes support multiline strings.
# 4. Method 3 is preferred for readability and maintainability.


# ============================================================
#                      END OF PRACTICE
# ============================================================