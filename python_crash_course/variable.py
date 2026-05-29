name = 'fahim'    # str
age = 34          # int
y = 2.5           # float
isMarried = True  # bool

print(name, age, isMarried, y)

# Multiple Assignment
x, y, name, is_cool = (1, 2.5, 'John', True)


# Basic math
a = x + y

print(x, y, name, is_cool, a)

# Check the type of x
print(type(x))          # <class 'int'>


# Type casting
x = str(x)
y = int(y)
z = float(y)


print(type(y), y)  # <class 'int'> 2
print(type(z), z)  # <class 'float'> 2.0
