# STRING MANIPULATION:
# The process of combining, transforming or formatting strings.


# STRING CONCATENATION:
# Combines two or more strings using the + operator.
# Strings are immutable, so concatenation creates a new string.

print("Hello" + "World")  # Output: HelloWorld


# NEWLINE ESCAPE SEQUENCE (\n):
# Inserts a line break within a string.

print("Hello World!\nHello World!\nHello World!")


# ADDING SPACES BETWEEN STRINGS:
# Python does not automatically insert spaces during concatenation.

# Method 1: Space at the end of the first string.
print("Hello " + "World")

# Method 2: Space at the beginning of the second string.
print("Hello" + " World")

# Method 3: Space as a separate string.
print("Hello" + " " + "World")

# Output: Hello World


# TAB ESCAPE SEQUENCE (\t):
# Inserts a horizontal tab within a string.

print("Hello\tWorld")


# BACKSLASH (\\):
# Represents a literal backslash within a string.

print("Hello\\World")


# RAW STRING:
# A string prefixed with r that treats backslashes as literal characters
# rather than interpreting standard escape sequences.

print(r"Hello\nWorld")  # Output: Hello\nWorld