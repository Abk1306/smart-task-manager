
try:
    a=int(input("Enter a Number: "))
    res=100/a
    print(res)
except ZeroDivisionError:
    print("Can't divide with Zero")
except ValueError:
    print("Enter a valid Number")
finally:
    print("Program execution finished")