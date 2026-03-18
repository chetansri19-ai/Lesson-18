#Using a code to find how exception or finally works in python

try:
    num1,num2=eval(input("Enter 2 numbers seperated by a comma: "))
    result=num1/num2
    print("The result of this division is ", result)
except ZeroDivisionError as ex:
    print("Exception: ", ex)
except SyntaxError as ex:
    print("Exception: ", ex)
except:
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("This block will execute no matter what!!!")