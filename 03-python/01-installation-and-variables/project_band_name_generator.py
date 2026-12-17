# ============================================================
#               DAY 01 - BAND NAME GENERATOR
# ============================================================

# PROBLEM STATEMENT:
# 1. Display a welcome message.
# 2. Accept the city where the user grew up.
# 3. Accept the user's pet name.
# 4. Combine both names to generate a band name.
# 5. Display the input cursor on a new line.


# SAMPLE INPUT:
# City Name: Hyderabad
# Pet Name: Bruno


# EXPECTED OUTPUT:
# Welcome to the Band Name Generator! 😄
# Which city did you grow up in?
# Hyderabad
# What is the name of your pet?
# Bruno
# Your band name could be Hyderabad Bruno


# CONCEPTS USED:
# print(), input(), variables, string literals, string concatenation,
# newline escape sequences and variable naming conventions.


# ============================================================
#              METHOD 1: STRING CONCATENATION
# ============================================================

# APPROACH:
# Store user inputs in variables and combine them using the + operator.

print("Welcome to the Band Name Generator! 😄")

city_name = input("Which city did you grow up in?\n")
pet_name = input("What is the name of your pet?\n")

print("Your band name could be " + city_name + " " + pet_name)


# ============================================================
#              METHOD 2: USING A SEPARATE VARIABLE
# ============================================================

# APPROACH:
# Store the generated band name in a separate variable for reuse.

# print("Welcome to the Band Name Generator! 😄")

# city_name = input("Which city did you grow up in?\n")
# pet_name = input("What is the name of your pet?\n")

# band_name = city_name + " " + pet_name

# print("Your band name could be " + band_name)


# ============================================================
#                  METHOD 3: USING F-STRINGS
# ============================================================

# APPROACH:
# Embed variables directly within a formatted string using curly braces.

# print("Welcome to the Band Name Generator! 😄")

# city_name = input("Which city did you grow up in?\n")
# pet_name = input("What is the name of your pet?\n")

# print(f"Your band name could be {city_name} {pet_name}")


# ============================================================
#            METHOD 4: MULTIPLE PRINT ARGUMENTS
# ============================================================

# APPROACH:
# Pass multiple arguments to print(), which separates them
# with a space by default.

# print("Welcome to the Band Name Generator! 😄")

# city_name = input("Which city did you grow up in?\n")
# pet_name = input("What is the name of your pet?\n")

# print("Your band name could be", city_name, pet_name)


# ============================================================
#                     COMPLEXITY ANALYSIS
# ============================================================

# TIME COMPLEXITY: O(n + m) - Linear Time
# Reading, combining and displaying both input strings.

# SPACE COMPLEXITY: O(n + m) - Linear Space
# Stores the user's input strings and any generated string.

# n = Length of city_name.
# m = Length of pet_name.

# All four methods have the same overall time and space complexity.


# EDGE CASES:
# 1. Empty city or pet name.
# 2. Names containing multiple words.
# 3. Leading or trailing spaces.
# 4. Numbers and special characters.
# 5. Mixed uppercase and lowercase characters.
# 6. Very long input.

# Note: The current implementation does not validate user input.


# TEST CASES:
# City Name      Pet Name       Expected Band Name
# ------------------------------------------------------
# Hyderabad      Bruno          Hyderabad Bruno
# New York       Rocky          New York Rocky
# Dallas         Little Snow    Dallas Little Snow
# Dallas         Bruno123       Dallas Bruno123
# Dallas         Rocky!         Dallas Rocky!
# hyderabad      bruno          hyderabad bruno
# ""             ""             " "


# KEY TAKEAWAYS:
# 1. input() accepts user input and returns a string.
# 2. Variables store references to values for reuse.
# 3. The + operator combines strings.
# 4. \n displays the input cursor on a new line.
# 5. F-strings simplify string formatting.
# 6. print() separates multiple arguments with spaces by default.
# 7. Meaningful variable names improve readability.


# BEST APPROACH:
# Method 2: Preferred for learning variables and reusability.
# Method 3: Preferred for concise and readable string formatting.


# ============================================================
#                       END OF PROJECT
# ============================================================