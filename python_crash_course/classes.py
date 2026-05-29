# class is blueprint for creaitng objects. An object has properties and methods(functions) associate with it. Almost everything in python is an object

# create Class
class User:
    #constructor
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age
    def geeting(self):
        return f'My name is {self.name}'
    
# Extend Class
class Customer(User):
    def __init__(self, name, email, age):
        super().__init__(name, email, age)
        self.balance = 0
        
    def set_balance(self, balance):
        self.balance = balance
    
    def geeting(self):
        return f'My name is {self.name} and my balance is {self.balance}'
        
# Init user object
brad = User('John Abraham', 'brad@gmail.com', 37)
print(brad.email)
print(brad.age)
print(brad.geeting())


janet = Customer('Jonel Johnson', 'janet@yahoo.com', 25)
janet.set_balance(599)
print(janet.geeting())