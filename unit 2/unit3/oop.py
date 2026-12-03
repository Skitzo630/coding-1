
# oop.py

# 1. Difference between a class constructor and an object
# A constructor is a special function that runs when an object is created.
# An object is something made from a class. The class is like a blueprint,
# and the object is the actual thing made from it.

# 2. Difference between an object property and an object method
# A property stores information about an object, like its name or age.
# A method is a function that belongs to an object and tells it what to do.


# 3. Book Inventory System

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def show_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Pages:", self.pages)

    def update_title(self, new_title):
        self.title = new_title


# Create a book object
book1 = Book("Harry Potter", "J.K. Rowling", 300)
book1.show_info()


# 4. Bank Account System

class BankAccount:
    def __init__(self, owner, balance, account_number):
        self.owner = owner
        self.balance = balance
        self.account_number = account_number

    def deposit(self, amount):
        self.balance += amount
        print("New balance:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("New balance:", self.balance)
        else:
            print("Not enough money in account")


# Create a bank account object
account1 = BankAccount("John", 500, "12345")
account1.deposit(100)
account1.withdraw(50)
