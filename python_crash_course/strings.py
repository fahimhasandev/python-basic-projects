# strings in python single quote or double quote

name = 'fahim'
age = 37

# concatenate
print('hello, my name is ' + name + "and I am " + str(age))

# Argument by position
print('My name is {name} and I am {age}'.format(name=name, age=age))

# f-string
print(f'Hello, my name is {name} and I am {age} years old')

# string methods
s = 'hello world'

# Capitalize string
print(s.capitalize())   # first word capitalize --> Hello world

# Make all Uppercase
print(s.upper())        # HELLO WORLD


# Make all lowercase
print(s.lower())        # hello world


# Swap case
print('swapcase' ,s.swapcase())  # swapcase HELLO WORLD

# get length
print(len(s))  # 11

# Replace
print(s.replace('world', 'everyone')) #hello everyone


# count
sub = 'h'
print(s.count(sub)) # 1


# Startwith
print(s.startswith('hello')) # True or False


# ends with
print(s.endswith('worlds')) # Return True or False


# Split into a list
print(s.split())  #['hello', 'world']
print(s.split())  #['hello', 'world']


# Find position
print(s.find('r'))  # 8


# Is all alphanumeric
print(s.isalpha())      #False


# Is all numbericv
print(s.isnumeric())   # False









