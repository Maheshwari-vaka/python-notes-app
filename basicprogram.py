###positive|-ve|zero
###if elif else
'''n= int(input("enter the number:"))
if n>0:
    print("positive")
elif n<0:
    print("negative")
else:
    print("zero")'''


###student grade
'''marks=int(input("Enter marks:"))
if marks>=90:
    print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=50:
    print("Grade C")
else:
    print("fail")'''


###largest of two number
'''a=int(input("enter first number:"))
b=int(input("enter second number:"))
if a>b:
    print("A is largest")
elif b>a:
    print("B is largest")
else:
    print("Both are equal")'''


###voting eligibility
'''age=int(input("Enter age:"))
if age>=18:
    print("Eligible a vote")
else:
    print("Not eligible to vote")'''


###battery percentage
'''Battery=int(input("Enter a battery percentage:"))
if Battery>=80:
    print("full charge:")
elif Battery>=50:
    print("medium charge:")
else:
    print("low battery")'''


###1 check if a number is positive
'''M=int(input("enter a number:"))
if M>0:
    print("positive")
elif M<0:
    print("negative")
else:
    print("zero")'''

###even odd
'''n=int(input("enter a number:"))
if n%2==0:
    print("even")
else:
    print("odd")'''
###calculator program
'''a=float(input("enter first number:"))
b=float(input("enter second number:"))


print("Addition=",a+b)
print("Subtraction=",a-b)
print("Multiplication=",a*b)
print("Division=",a/b)'''


###factorial
'''n=int(input("enter a number:"))
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)'''
###2
'''n=int(input("enter a number:"))
fact=2
for i in range(2,n+2):
    fact*=i
print(fact)'''
###Factorial of a Number
'''n=int(input("enter a number:"))
fact=1
for i in range(1,1+n):
    fact*=i
print("factorial=",fact)'''


###Factorial Using while loop
'''n=int(input("enter a number:"))
fact=1
while n>0:
    fact*=n
    n-=1
print(fact)'''

###Factorial Using Function
'''n=int(input("enter N:"))
total=0
for i in range(1,n+1):
    fact=1
for j in range(1,i+1):
    fact*=j
total+=fact
print(total)'''

###Check Whether Number is Factorial of Another Number
'''num=int(input("enter number:"))
fact=1
i=1
while fact<num:
    i+=1
    fact*=i
if fact ==num:
    print("factorial number")
else:
    print("not a factorial number")'''

###Reverse a String
'''s=input("enter a string:")
print(s[::-1])'''


###2
'''s="python"
print(s[::-1])'''
##3
'''n="madam"
print(n[::-1])'''
###Check Palindrome
'''s=input("enter string:")
if s==s[::-1]:
    print("palindrome")
else:
    print("Not palindrome")'''
###
'''text="helloworld"
print(text[0:5])
print(text[0:6])'''
###
'''s1="hello"
s2="python"
s3="welcome"
print(s1)
print(s2)
print(s3)'''
###
'''text="python"
print(text[0:5])
print(text[0:3])
print(text[-1])'''
###
'''text="python programming"
print(len(text))'''
###
'''first="hello"
last="python"
result=first+""+last
print(result)'''
###
'''text="hi"
print(text*3'''
###
'''text="i love you"
print("python in text")
print("java in text")'''

###
'''name="alice"
age=20
print(f"my name is {name} and i am{age} years old,")'''
###
'''text="this is a multi-line string in python"
print(text)'''
###
'''num=[1,2,2,3,4,4,5]
result=list(set(num))
print(result)'''

##
class student:
    def__inti__(self,name):
        self.name=name
s1=student("mahesh")
print(s1.name)
