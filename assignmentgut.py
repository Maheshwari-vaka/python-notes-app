##1 A Parking lot records vechicles entering and exiting
'''n = int(input("Enter number of events: "))
count = 0
max_count = 0

for i in range(n):
    event = input().upper()

    if event == "IN":
        count += 1
    elif event == "OUT":
        count -= 1

    if count > max_count:
        max_count = count

print("Maximum vehicles:", max_count)'''

###2
'''floor=int(input())

count = 0

for i in range(1,4):
    n=int(input())
    count+= abs(n-floor)
    floor = count

print(count)'''

###3
'''run=list(map(int,input().split()))
score=sum(run)
boundaries=0
dot_balls=0
for run in run:
    if run==4 or run==6:
        boundaries+=1
    if run == 0:
          dot_balls+=1
print("score:",score)
print("Boundaries:",boundaries)
print("Dot_balls:",dot_balls)'''

###4
'''n=int(input("enter a earnings:"))
a=0
if  n>20:
    b=200
    a=b+(n*50)
else:
    a=n*50
print(a)'''

###5
'''total = 0

while True:
    vehicle = input().lower()

    if vehicle == "stop":
        break
    elif vehicle == "bike":
        total += 20
    elif vehicle == "car":
        total += 50
    elif vehicle == "bus":
        total += 100

print(total)'''

###6
'''units = int(input("Enter units: "))

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = (100 * 2) + ((units - 100) * 3)
else:
    bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)

print("Electricity Bill =", bill)'''

###7
'''count = 0

while True:
    value = int(input())

    if value > 100:
        count += 1
    else:
        count = 0

    if count == 3:
        print("Intruder Detected")
        break'''
###8
'''fuel = 20

while fuel > 0:
    trip = int(input("Fuel consumed: "))

    fuel = fuel - trip

    if fuel <= 0:
        print("Fuel Empty")
        break

    print("Remaining Fuel:", fuel)'''

###9
'''battery=100
session=0

while battery>=10:
    usage=int(input("enter a usage:"))
    battery-=usage
    session+=1
print("critical at session",session)'''

###1
'''rows = 5
for i in range(1,rows+1):
    for j in range(i):
        print("*",end=" ")
    print()'''

##2
'''rows=5
for i in range(rows,0,-1):
    for j in range(i):
        print("*",end="")
    print()'''

###3
'''rows=10
for i in range(1, rows+1):
    for j in range(rows - i):
        print(" ", end="")
    for k in range(i - 1):
        print("*", end=" ")
    print()'''

###4
'''rows=5
for i in range(1, rows+1):
    if i%2 != 0:
        for j in range(i):
            print("1", end="")
    else:
        for j in range(i):
            print("0", end="")
    print()'''

###5
'''rows=4
for i in range(rows):
    for j in range(rows):
        if i == 0 or i == rows-1 or j == 0 or j == rows-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()'''

###6
'''rows=5
for i in range(1, rows+1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
for i in range(rows-1, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()'''

###7
'''rows=5
for i in range(1, rows+1):
    if i%2 ==1:
        for j in range(1, i+1):
            print(j, end="")
    else:
        for i in range(i, 0, -1):
           print(i, end="")
    print()'''

###8
'''rows = 5
total = 0

for i in range(rows):
    temp = int(input("Enter a number: "))
    total += temp

avg = total / rows
print("Average =", avg)'''

###9
'''n = int(input("Enter number of values: "))

status = list(map(int, input("Enter values (0 or 1): ").split()))

count = 0
maximum = 0

for value in status:
    if value == 0:
        count += 1
        maximum = max(maximum, count)
    else:
        count = 0

print("Maximum consecutive zeros:", maximum)'''

###10
'''n = int(input())

numbers = list(map(int, input().split()))

count = 0

for num in numbers:
    if num % 2 == 0:
        count += 1

        if count == 3:
            print("Alert")
            break
    else:
        count = 0
else:
    print("No Alert")'''


###1

'''def login_activity_analyzer(users):
    duplicate = {}
    duplicates = []

    for user in users:
        if user in duplicate:
            duplicate[user] += 1
        else:
            duplicate[user] = 1

    for user in duplicate:
        if duplicate[user] > 1:
            duplicates.append(user)

    print("Duplicate Logins:", duplicates)
    print("Unique Users Count:", len(duplicate))
    print("Users Logged In More Than Once:", duplicates)

users = input("Enter usernames: ").split()
login_activity_analyzer(users)'''

###2
'''def ip_Monitor(ips):
    duplicate = []
    suspicious = []

    for ip in ips:
        if ips.count(ip) > 1 and ip not in duplicate:
            duplicate.append(ip)

        if ips.count(ip) > 3 and ip not in suspicious:
            suspicious.append(ip)

    print("Duplicate IP addresses:", duplicate)
    print("Count unique:", len(set(ips)))
    print("Detect suspicious IPs appearing more than 3 times:", suspicious)

ips = input("Enter IP addresses: ").split()

ip_Monitor(ips)'''
###3
'''def employee_attendance():
    employees = list(map(int, input("Enter Employee IDs: ").split()))

    duplicates = []

    for emp in set(employees):
        if employees.count(emp) > 1:
            duplicates.append(emp)

    print("Total Entries:", len(employees))
    print("Duplicate Employee IDs:", duplicates)
    print("Unique Employees:", list(set(employees)))

employee_attendance()'''
###4

'''def patient_records():
    patients = list(map(int, input("Enter Patient IDs: ").split()))
    search_id = int(input("Search Patient ID: "))

    unique_patients = []

    for patient in patients:
        if patient not in unique_patients:
            unique_patients.append(patient)

    print("Unique Patients:", unique_patients)
    print("Unique Patient Count:", len(unique_patients))

    if search_id in patients:
        print("Patient Exists: True")
    else:
        print("Patient Exists: False")

patient_records()'''

###5
'''def inventory_management():
    inventory ={
        "Laptop":15,
        "Mouse":0,
        "Keyword":10,
        "":5,'''
###1
'''n = int(input("Enter N: "))

count = 0
num = 2

while True:
    prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            prime = False
            break

    if prime:
        count += 1
        if count == n:
            print(num)
            break

    num += 1'''
###1
'''def count_vowels_consonants(s):
    vowels = "aeiouAEIOU"
    v = c = 0

    for ch in s:
        if ch.isalpha():
            if ch in vowels:
                v += 1
            else:
                c += 1

    print("Vowels =", v)
    print("Consonants =", c)

s = input("Enter a string: ")
count_vowels_consonants(s)'''
###2
'''def reverse_string(s):
     print(s[::-1])
s=input("Enter a string:")
reverse_string(s)'''
###3
'''def palindrome(s):
    if s == s[::-1]:
         print("Palindrome")
    else:
         print("Not Palindrome")
s=input("Enter a palindrome:")
palindrome(s)'''

###4
'''def remove_dupllicate(s):
    remove =""
    for m in s:
        if m not in remove:
            remove+= m
    print(remove)
s=input("enter a string:")
 sentence.split()
    print(max(word, key=len))

sentence=input("Enter a word:")
longest_word(sentence)'''
###5
'''def longest_word(sentence):
    word = sentence.split()
    print(max(word, key=len))

sentence=input("Enter a word:")
longest_word(sentence)'''

###6
'''def longest_word(sentence):
    word = sentence.split()
    print(max(word, key=len))
sentence=input("Enter a word:")
longest_word(sentence)'''
###1
'''def fibonacci(n):
    a, b =0,1
    for _ in range(n):
        yield a
        a,b =b, a + b

n = int(input("Enter n: "))
for i in fibonacci(n):
 print(i, end=" ")'''

###2
'''def decorator(function):
    def wrapper():
        print("*" * 10)

        
        function()


        print("*" * 10)
    return wrapper

@decorator
def welcome():
    print("welcome")


welcome()'''

###3
'''def uppercase(function):
    def wapper():
        text = function()
        print(text.upper())

    return wapper

@uppercase
def language():
    return "python"

language()'''
###4
def repeat(function):
    def wapper():
        for i in range(10):
         function()

    return wapper

@repeat
def message():
    print("python")

message()




