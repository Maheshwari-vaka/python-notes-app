###1
'''class movie:
    def get_data():
        self.movie_name = input("movie_name:")
        self.ticket_price = int(input("ticket_price:"))
        self.ticket_booked = int(input("ticket booked:")) 


    def total_amount(self):
        amount = self.ticket_price  * self.ticket_booked
        print("total amount:", amount)


m=movie()
m.get_data()
m.total_amount()'''


###2
'''class mobilephone:
    def get_data(self):
        self.brand = input("brand:")
        self.model = input("model:")
        self.battery = int(input("Battery Percentage: "))


    def battery_status(self):
        if self.battery < 20:
            print("Low Battery")
        else:
            print("Battery Sufficient")
        

m=mobilephone()
m.get_data()
m.battery_status()'''

###3
'''class CricketPlayer:
    def get_data(self):
        self.name = input("Player Name: ")
        self.matches = int(input("Matches: "))
        self.runs = int(input("Runs: "))

    def batting_average(self):
        avg = self.runs / self.matches
        print("Batting Average:", round(avg, 2))

p = CricketPlayer()
p.get_data()
p.batting_average()'''

###4
'''class HotelRoom:
    status = "Available"

    def book_room(self):
        if HotelRoom.status == "Booked":
            print("Room Already Booked")
        else:
            HotelRoom.status = "Booked"
            print("Room Booked Successfully")

    def cancel_booking(self):
        if HotelRoom.status == "Available":
            print("Room Already Available")
        else:
            HotelRoom.status = "Available"
            print("Booking Cancelled")

r = HotelRoom()
r.book_room()
r.book_room()
r.cancel_booking()'''

###5
'''class ElectricityBill:
    def get_data(self):
        self.customer = input("Customer Name: ")
        self.units = int(input("Units Consumed: "))

    def calculate_bill(self):
        if self.units <= 100:
            bill = self.units * 5
        elif self.units <= 300:
            bill = self.units * 7
        else:
            bill = self.units * 10

        print("Total Bill Amount:", bill)

e = ElectricityBill()
e.get_data()
e.calculate_bill()'''

###1
'''class PasswordManager:
    def __init__(self, password):
        self.password = password

    def check_strength(self):
        if len(self.password) >= 8:
            print("Strong Password")
        else:
            print("Weak Password")


pwd = input("Password: ")
obj = PasswordManager(pwd)
obj.check_strength()'''

###2
'''class Battery:
    def __init__(self, percentage):
        self.percentage = percentage

    def battery_status(self):
        if self.percentage > 80:
            print("Full Charge")
        elif self.percentage >= 50:
            print("Medium Charge")
        else:
            print("Low Battery")


percent = int(input("Battery Percentage: "))
b = Battery(percent)
b.battery_status()'''


###3
'''class TrafficSignal:
    def __init__(self, color):
        self.color = color.lower()

    def action(self):
        if self.color == "red":
            print("Stop")
        elif self.color == "yellow":
            print("Ready")
        elif self.color == "green":
            print("Go")
        else:
            print("Invalid Signal")


signal = input("Signal Color: ")
t = TrafficSignal(signal)
t.action()'''

###4
'''class WaterTank:
    def __init__(self, capacity, level):
        self.capacity = capacity
        self.level = level

    def tank_status(self):
        if self.level == self.capacity:
            print("Full")
        elif self.level == 0:
            print("Empty")
        else:
            print("Half Full")


capacity = int(input("Capacity: "))
level = int(input("Current Water Level: "))

tank = WaterTank(capacity, level)
tank.tank_status()'''

###5

'''class Elevator:
    def __init__(self, floor):
        self.floor = floor

    def move_up(self):
        self.floor += 1
        print("Current Floor:", self.floor)

    def move_down(self):
        self.floor -= 1
        print("Current Floor:", self.floor)


floor = int(input("Current Floor: "))

lift = Elevator(floor)

choice = input("Enter Move Up / Move Down: ")

if choice.lower() == "move up":
    lift.move_up()
elif choice.lower() == "move down":
    lift.move_down()
else:
    print("Invalid Choice")'''


###1
'''def reverse_string(text):
    rev = ""
    for ch in text:
        rev = ch + rev
    return rev

print(reverse_string("javascript"))'''


###2. Factorial of a Number
'''def factorial(num):
    result = 1

    while num > 0:
        result *= num
        num -= 1

    return result

print(factorial(5))'''


###3 Remove Duplicates from List
'''def remove_duplicates(lst):
    result = []
    for item in lst:
        if item not in result:
            result.append(item)
    return result

print(remove_duplicates([1, 2, 2, 3, 4, 4]))'''


###4 Check Whether Two Strings are Anagrams

'''def is_anagram(str1, str2):
    return sorted(str1.lower()) == sorted(str2.lower())

print(is_anagram("listen", "silent"))'''


### 5. Merge Lists Without Duplicates

'''def merge_lists(list1, list2):
    merged = list1 + list2
    result = []

    for item in merged:
        if item not in result:
            result.append(item)

    return result

print(merge_lists([1, 2, 3], [2, 3, 4]))'''

###1
'''def char_frequency(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch,0) + 1
    return freq
print(char_frequency("python"))'''

###2
'''class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


class Car(Vehicle):
    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)


c = Car("Hyundai", "Creta")
c.display()'''

###3
'''import random
import string

def generate_password(length):
    chars = string.ascii_letters + string.digits + "@#$%&"
    password = ""

    for i in range(length):
        password += random.choice(chars)

    return password

print("Generated Password:", generate_password(8))'''

###4
'''class NumberCheck:
    def __init__(self, num):
        self.num = num

    def prime(self):
        if self.num < 2:
            return False

        for i in range(2, self.num):
            if self.num % i == 0:
                return False
        return True

    def armstrong(self):
        total = 0
        temp = self.num

        while temp > 0:
            digit = temp % 10
            total += digit ** len(str(self.num))
            temp //= 10

        return total == self.num

    def perfect(self):
        total = 0

        for i in range(1, self.num):
            if self.num % i == 0:
                total += i

        return total == self.num


n = NumberCheck(28)
print("Prime:", n.prime())
print("Armstrong:", n.armstrong())
print("Perfect:", n.perfect())'''

###5
class Student:
    def __init__(self, name):
        self.name = name


class Complaint:
    complaints = {}

    def register(self, cid, text):
        self.complaints[cid] = {
            "Complaint": text,
            "Status": "Pending"
        }

    def view(self):
        for cid, details in self.complaints.items():
            print(cid, details)

    def update(self, cid, status):
        if cid in self.complaints:
            self.complaints[cid]["Status"] = status

    def delete(self, cid):
        if cid in self.complaints:
            del self.complaints[cid]


s = Student("Maheshwari")

c = Complaint()

c.register(101, "Internet Issue")
c.register(102, "Lab System Not Working")

print("Complaints:")
c.view()

c.update(101, "Resolved")

print("\nAfter Update:")
c.view()

c.delete(102)

print("\nAfter Delete:")
c.view()
    

