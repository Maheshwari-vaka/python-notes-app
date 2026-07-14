#Class & Object

###Student Management System###

'''class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)

s1 = Student("Maheswari", 101, 95)
s2 = Student("Ravi", 102, 88)
s3 = Student("Priya", 103, 92)

s1.display()
s2.display()
s3.display()'''


###Library Management System###

'''class Book:
    def __init__(self, book_name, author, price):
        self.book_name = book_name
        self.author = author
        self.price = price

    def display(self):
        print("Book Name:", self.book_name)
        print("Author:", self.author)
        print("Price:", self.price)
        print()


b1 = Book("Python Basics", "Guido", 500)
b2 = Book("Java Programming", "James Gosling", 650)
b3 = Book("Data Science", "Andrew Ng", 800)

b1.display()
b2.display()
b3.display()'''


###Bank Account System###


'''class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance


    def display(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)
        print()


c1 = BankAccount("Maheswari", 1001, 50000)
c2 = BankAccount("Ram", 1002, 30000)
c3 = BankAccount("Sita", 1003, 45000)

c1.display()
c2.display()
c3.display()'''


#Encapsulation

###ATM System###


'''class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self,amount):
        self.__balance += amount
        print("Deposited:", amount)


    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")


    def check_balance(self):
        print("Current Balance:", self.__balance)



acc = BankAccount(10000)

acc.deposit(2000)
acc.withdraw(3000)
acc.check_balance()'''


###Employee Salary Management###


'''class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary  #private Variable

    def set_salary(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def display(self):
        print("Employee Name:", self.name)
        print("Salary:", self.__salary)


e1 = Employee("Maheswari",50000)

e1.display()

e1.set_salary(60000)

print("Updated Salary:", e1.get_salary())'''


###Student Marks Portal###

'''class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks    # Private Variable

    def update_marks(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks


s1 = Student("Maheswari", 85)

print("Marks:", s1.get_marks())

s1.update_marks(95)

print("Updated Marks:", s1.get_marks())

# print(s1.__marks)  # Error'''


###Abstraction

#====Vehicle System===

'''from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car starts with key")


class Bike(Vehicle):
    def start(self):
        print("Bike starts with self-start button")


class Bus(Vehicle):
    def start(self):
        print("Bus starts with ignition system")


c = Car()
b = Bike()
bs = Bus()

c.start()
b.start()
bs.start()'''

###Food Delivery Application###


'''from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):
    def pay(self, amount):
        print(f"₹{amount} paid using UPI")


class CreditCard(Payment):
    def pay(self, amount):
        print(f"₹{amount} paid using Credit Card")


class NetBanking(Payment):
    def pay(self, amount):
        print(f"₹{amount} paid using Net Banking")


u = UPI()
c = CreditCard()
n = NetBanking()

u.pay(1000)
c.pay(2000)
n.pay(3000)'''


#Inheritance


#Banking System (Single Inheritance)

''''class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance


class SavingsAccount(Account):
    def calculate_interest(self):
        interest = self.balance * 0.05
        print("Interest:", interest)


s1 = SavingsAccount("Maheswari", 50000)

print("Name:", s1.name)
print("Balance:", s1.balance)

s1.calculate_interest()'''


##Employee Management (Hierarchical Inheritance)


'''class Employee:
    def work(self):
        print("Employee is Working")


class Developer(Employee):
    def work(self):
        print("Developer writes code")


class Manager(Employee):
    def work(self):
        print("Manager manages team")


d = Developer()
m = Manager()

d.work()
m.work()'''


#E-Commerce System (Multiple Inheritance)


'''class Buyer:
    def buy(self):
        print("User is buying a product")


class Seller:
    def sell(self):
        print("User is selling a product")


class User(Buyer, Seller):
    pass


u = User()

u.buy()
u.sell()'''


#School System (super())


'''class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Grade:", self.grade)


s = Student("Maheswari", 22, "A")

s.display()'''


#Animal Sounds (Method Overriding)


'''class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


d = Dog()
c = Cat()

d.sound()
c.sound()'''


#Payment System (Runtime Polymorphism)


'''class Payment:
    def pay(self):
        pass


class CreditCard(Payment):
    def pay(self):
        print("Payment through Credit Card")


class UPI(Payment):
    def pay(self):
        print("Payment through UPI")


class Cash(Payment):
    def pay(self):
        print("Payment through Cash")


payments = [CreditCard(), UPI(), Cash()]

for p in payments:
    p.pay()'''
    

##Ride Booking System (Runtime Polymorphism)
    

'''class Ride:
    def fare(self):
        pass


class BikeRide(Ride):
    def fare(self):
        print("Bike Fare = ₹50")


class CarRide(Ride):
    def fare(self):
        print("Car Fare = ₹200")


rides = [BikeRide(), CarRide()]

for r in rides:
    r.fare()'''
    

#Notification System (Polymorphism)
    

'''class Notification:
    def send(self):
        pass


class Email(Notification):
    def send(self):
        print("Email Sent")


class SMS(Notification):
    def send(self):
        print("SMS Sent")


class WhatsApp(Notification):
    def send(self):
        print("WhatsApp Message Sent")


notifications = [Email(), SMS(), WhatsApp()]

for n in notifications:
    n.send()'''
