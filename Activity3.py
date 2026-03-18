#Writing a program using nested while loop. If value is divivded by 2, then it will run an infinte loop for 'bye'

valid=False
while not valid:
    try:
        n=int(input("Enter a number: "))
        while n%2==0:
            print("bye")
        valid=True
    except ValueError as ex:
        print("Exception: ", ex)