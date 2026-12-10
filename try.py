# The try block lets you test a block of code for errors.
try:
    print(x)
# The except block lets you handle the error.
except NameError:
    print("varaiable x is not defined")
except Exception:
    print("somthoing else")

# The else block lets you execute code when there is no error. you  can use the else
else:
    print("nothing wants wrong")
# The finally block lets you execute code, regardless of the result of the try- and except blocks.
finally:
    print("the  try except is finished")


try:
    number = int(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("That is not a number.")
