try:
    sef = int(input("Enter a number"))
    result = 10/0
except ZeroDivisionError:
    print("you can,t devide byt zero")
    