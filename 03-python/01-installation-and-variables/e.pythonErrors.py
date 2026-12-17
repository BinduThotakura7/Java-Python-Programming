# ============================================================
#                   PYTHON ERRORS PRACTICE
# ============================================================

# 01. SYNTAX AND PROGRAM LOGIC

# SyntaxError:
# Definition: Occurs when code violates Python's grammar rules.
# Example: Missing a closing quotation mark.


# IndentationError:
# Definition: Occurs when code indentation is incorrect.
# Example: Missing indentation inside an if statement.


# TabError:
# Definition: Occurs when tabs and spaces are used inconsistently.
# Example: Mixing incompatible tabs and spaces in a code block.


# Logical Error:
# Definition: Occurs when valid code produces an incorrect result.
# Example: Performing subtraction instead of addition.


# ============================================================
# 02. VARIABLES, TYPES AND OBJECTS
# ============================================================

# NameError:
# Definition: Occurs when a referenced name cannot be found.
# Example: Using an undefined variable.


# UnboundLocalError:
# Definition: Occurs when a local variable is accessed before assignment.
# Example: Reading a local counter before assigning its value.


# TypeError:
# Definition: Occurs when an operation uses incompatible data types.
# Example: Adding a string to an integer.


# ValueError:
# Definition: Occurs when a valid data type contains an unsuitable value.
# Example: Converting "Hello" into an integer.


# AttributeError:
# Definition: Occurs when an attribute or method cannot be accessed.
# Example: Calling upper() on an integer.


# AssertionError:
# Definition: Occurs when an enabled assertion evaluates to False.
# Example: Asserting that a negative number is greater than zero.


# ============================================================
# 03. ARITHMETIC ERRORS
# ============================================================

# ArithmeticError:
# Definition: Base class for arithmetic-related exceptions.
# Example: Catching a division-by-zero exception.


# ZeroDivisionError:
# Definition: Occurs when dividing a number by zero.
# Example: Dividing 10 by 0.


# OverflowError:
# Definition: Occurs when a numeric operation exceeds its supported range.
# Example: Calculating the exponential of a very large number.


# FloatingPointError:
# Definition: Indicates a reported floating-point calculation failure.
# Example: A numerical library detects an invalid floating-point operation.


# ============================================================
# 04. COLLECTIONS AND ITERATION
# ============================================================

# LookupError:
# Definition: Base class for invalid index and key lookups.
# Example: Catching a missing dictionary key exception.


# IndexError:
# Definition: Occurs when accessing an index outside a sequence's range.
# Example: Accessing index 5 in a three-element list.


# KeyError:
# Definition: Occurs when a requested mapping key does not exist.
# Example: Accessing "age" in a dictionary containing only "name".


# StopIteration:
# Definition: Signals that an iterator has no remaining elements.
# Example: Requesting another element from an exhausted iterator.


# StopAsyncIteration:
# Definition: Signals that an asynchronous iterator is exhausted.
# Example: Requesting another item from a completed asynchronous iterator.


# GeneratorExit:
# Definition: Signals that a generator or coroutine is being closed.
# Example: Closing a generator suspended at a yield expression.


# ============================================================
# 05. IMPORTS AND MODULES
# ============================================================

# ImportError:
# Definition: Occurs when an import operation fails.
# Example: Importing a nonexistent function from the math module.


# ModuleNotFoundError:
# Definition: Occurs when Python cannot locate a requested module.
# Example: Importing a package that is not installed.


# ImportCycleError (Python 3.15+):
# Definition: Occurs when a lazy import encounters a circular dependency.
# Example: A lazy import indirectly depends on its own resolution.


# ============================================================
# 06. FILES, OPERATING SYSTEM AND PROCESSES
# ============================================================

# OSError:
# Definition: Occurs when an operating-system operation fails.
# Example: Writing to a disk with insufficient storage.


# FileNotFoundError:
# Definition: Occurs when a requested filesystem path does not exist.
# Example: Reading a nonexistent text file.


# FileExistsError:
# Definition: Occurs when creating a path that already exists.
# Example: Creating an existing directory without allowing duplicates.


# PermissionError:
# Definition: Occurs when an operation lacks the required permissions.
# Example: Reading a file without read permission.


# IsADirectoryError:
# Definition: Occurs when a file operation receives a directory instead.
# Example: Opening a directory as a regular file on a POSIX system.


# NotADirectoryError:
# Definition: Occurs when an expected directory is not a directory.
# Example: Listing a regular file as a directory.


# BlockingIOError:
# Definition: Occurs when a nonblocking I/O operation cannot proceed immediately.
# Example: Reading from a nonblocking socket without available data.


# InterruptedError:
# Definition: Occurs when a system call is interrupted and not retried.
# Example: A system operation interrupted by a signal.


# ChildProcessError:
# Definition: Occurs when an operation on a child process fails.
# Example: Waiting for a child process when none exists.


# ProcessLookupError:
# Definition: Occurs when a requested process cannot be found.
# Example: Accessing a nonexistent process ID.


# EOFError:
# Definition: Occurs when input ends before a value can be read.
# Example: Calling input() after standard input is exhausted.


# TimeoutError:
# Definition: Occurs when an operation exceeds its permitted time limit.
# Example: A network read exceeds its configured timeout.


# ============================================================
# 07. NETWORK CONNECTIONS
# ============================================================

# ConnectionError:
# Definition: Base class for connection-related exceptions.
# Example: Catching a failed network connection.


# BrokenPipeError:
# Definition: Occurs when writing to a pipe whose receiving end is closed.
# Example: Sending data after the receiving process exits.


# ConnectionAbortedError:
# Definition: Occurs when a connection is aborted.
# Example: An incoming network connection is unexpectedly terminated.


# ConnectionRefusedError:
# Definition: Occurs when a connection attempt is rejected.
# Example: Connecting to a port without a listening server.


# ConnectionResetError:
# Definition: Occurs when a connection is reset by its peer.
# Example: Reading from a socket after the remote side resets it.


# ============================================================
# 08. TEXT ENCODING AND UNICODE
# ============================================================

# UnicodeError:
# Definition: Base class for Unicode-related conversion exceptions.
# Example: Converting text using an incompatible encoding.


# UnicodeEncodeError:
# Definition: Occurs when text cannot be represented in an encoding.
# Example: Encoding an emoji using ASCII.


# UnicodeDecodeError:
# Definition: Occurs when bytes cannot be decoded using an encoding.
# Example: Decoding invalid UTF-8 bytes.


# UnicodeTranslateError:
# Definition: Occurs when a Unicode translation operation fails.
# Example: A translation routine encounters an unsupported character.


# ============================================================
# 09. RUNTIME, MEMORY AND SYSTEM
# ============================================================

# RuntimeError:
# Definition: Indicates an execution failure without a more specific exception.
# Example: Changing a dictionary's size during iteration.


# RecursionError:
# Definition: Occurs when Python's recursion depth limit is exceeded.
# Example: A recursive function without a stopping condition.


# NotImplementedError:
# Definition: Indicates that a required operation is not implemented.
# Example: Calling an unfinished method that raises this exception.


# PythonFinalizationError (Python 3.13+):
# Definition: Occurs when an operation is blocked during interpreter shutdown.
# Example: Starting a thread during a restricted shutdown phase.


# MemoryError:
# Definition: Occurs when Python cannot allocate the required memory.
# Example: A memory allocation request fails.


# BufferError:
# Definition: Occurs when an operation violates memory buffer restrictions.
# Example: Resizing a bytearray with an active memoryview.


# ReferenceError:
# Definition: Occurs when a weak-reference proxy accesses a collected object.
# Example: Accessing an object after its weakly referenced target is removed.


# SystemError:
# Definition: Indicates an internal interpreter or extension inconsistency.
# Example: A native extension returns an invalid result.


# ============================================================
# 10. EXCEPTION FOUNDATIONS AND CONTROL FLOW
# ============================================================

# BaseException:
# Definition: Root class of all Python exceptions.
# Example: KeyboardInterrupt belongs to this exception hierarchy.


# Exception:
# Definition: Base class for most application-level exceptions.
# Example: Catching TypeError or ValueError.


# KeyboardInterrupt:
# Definition: Occurs when the user interrupts program execution.
# Example: Pressing Ctrl+C in the terminal.


# SystemExit:
# Definition: Signals a request to terminate the Python interpreter.
# Example: Calling sys.exit().


# BaseExceptionGroup (Python 3.11+):
# Definition: Groups multiple exceptions derived from BaseException.
# Example: Grouping KeyboardInterrupt and ValueError.


# ExceptionGroup (Python 3.11+):
# Definition: Groups multiple exceptions derived from Exception.
# Example: Reporting TypeError and ValueError together.


# ============================================================
# 11. WARNINGS
# ============================================================

# Warning:
# Definition: Base class for all warning categories.
# Example: Configuring warnings to be treated as exceptions.


# UserWarning:
# Definition: A general warning generated by application code.
# Example: Warning about a missing configuration setting.


# DeprecationWarning:
# Definition: Warns developers about deprecated functionality.
# Example: Using an outdated library method.


# PendingDeprecationWarning:
# Definition: Warns about functionality planned for future deprecation.
# Example: Using a method scheduled for later deprecation.


# FutureWarning:
# Definition: Warns application users about deprecated or changing behavior.
# Example: A library announces a future change to its default settings.


# SyntaxWarning:
# Definition: Warns about questionable or potentially unintended syntax.
# Example: Using an unrecognized string escape sequence.


# RuntimeWarning:
# Definition: Warns about a potentially problematic runtime condition.
# Example: Creating a coroutine without awaiting it.


# ImportWarning:
# Definition: Warns about nonfatal module import issues.
# Example: An import loader uses an outdated interface.


# UnicodeWarning:
# Definition: Warns about potentially problematic Unicode behavior.
# Example: A library detects a questionable Unicode conversion.


# BytesWarning:
# Definition: Warns about potentially unintended bytes and string operations.
# Example: Comparing bytes with a string when bytes warnings are enabled.


# ResourceWarning:
# Definition: Warns about resources that have not been properly released.
# Example: Allowing an unclosed file to be garbage-collected.


# EncodingWarning (Python 3.10+):
# Definition: Warns about relying on an implicit text encoding.
# Example: Opening a text file without an explicit encoding when enabled.


# ============================================================
# 12. LEGACY EXCEPTION ALIASES
# ============================================================

# IOError:
# Definition: Historical alias of OSError.
# Example: Legacy code catches a failed file operation.


# EnvironmentError:
# Definition: Historical alias of OSError.
# Example: Legacy code handles an operating-system failure.


# WindowsError (Windows only):
# Definition: Windows-specific historical alias of OSError.
# Example: Legacy Windows code handles a failed system operation.


# ============================================================
#                         END OF NOTES
# ============================================================