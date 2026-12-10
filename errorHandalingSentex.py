# 1. Basic try / except
# python
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
# 2. Catch the error message with as
# python
try:
    x = 10 / 0
except ZeroDivisionError as e:
    print("Error:", e)
# 3. Multiple except blocks
# python
try:
    num = int(input("Enter number: "))
    print(10 / num)
except ValueError:
    print("Enter a valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
# 4. Catch multiple errors in one except
# python
try:
    num = int("abc")
except (ValueError, TypeError):
    print("Value or type problem")
# 5. Catch any error (general)
# python
try:
    risky_code()
except Exception as e:
    print("Something went wrong:", e)

# Put this last, after specific exceptions.

# 6. else block

# Runs only if no error happened.

# python
try:
    num = int("5")
except ValueError:
    print("Invalid number")
else:
    print("Success:", num)
# 7. finally block

# Runs always, whether there was an error or not. Good for cleanup.

# python
try:
    f = open("file.txt")
except FileNotFoundError:
    print("File not found")
finally:
    print("This always runs")
# 8. Full structure (all together)
# python
try:
    # code that may fail
except SpecificError as e:
    # handle that error
except AnotherError:
    # handle another error
else:
    # runs if no error
finally:
    # always runs
# 9. try / finally only (no except)
# python
try:
    print("Working")
finally:
    print("Cleanup")
# 10. Raise your own exception: raise
# python
age = -5
if age < 0:
    raise ValueError("Age cannot be negative")
# 11. Re-raise the same error
# python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("Logging error...")
    raise
# 12. Chain exceptions: raise ... from
# python
try:
    int("abc")
except ValueError as e:
    raise RuntimeError("Conversion failed") from e
# 13. Custom exception class
# python
class MyError(Exception):
    pass

try:
    raise MyError("Custom problem")
except MyError as e:
    print(e)
# 14. assert
# python
x = 5
assert x > 10, "x must be greater than 10"

Raises AssertionError if the condition is false.

# 15. Exception groups (Python 3.11+)
# python
try:
    raise ExceptionGroup("errors", [ValueError("a"), TypeError("b")])
except* ValueError as e:
    print("Value errors:", e.exceptions)
except* TypeError as e:
    print("Type errors:", e.exceptions)