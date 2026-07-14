###1
'''try:
    a = int(input("enter a number:"))
    b = int(input("enter a number:"))
    result = a / b
    print(result)
except ZeroDivisionError:
    print("cannot divide by zero")'''


###2
'''try:
    marks = int(input("enter a nummber:"))

    if marks < 0 or marks > 100:
        raise ValueError


    print("Valid marks")
except ValueError:
    print("Invalid marks")'''


###3
'''try:
    balance = int(input("enter a number:"))
    withdraw = int(input("enter a number:"))



    if withdraw > balance:
        raise Exception("Insufficient Balance")


    balance -= withdraw
    print("Remaning Balance:",balance)
except Exception as e:
    print(e)'''

##4
try:
    age = int(input(":enter a number:"))

    if age < 18:
        raise Exception("Not Eligible to Vote")

    print("Eligible to Vote")

except Exception as e:
    print(e)
