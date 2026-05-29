# A list of collection which is ordered an changeable.
# Allows duplicate members


# Create a list
number = []

# Use a constructor
number2 = list((1, 2, 3, 4))
print(number2)


fruits = ['apple', 'banana', 'orange', 'grapes']


# Get a single value
print(fruits[0])

# Get the lenth of 
print(len(fruits))


## Append to list -> append at the end
fruits.append('mangoes')

# Remove fron list
fruits.remove('grapes')

# Insert into position
fruits.insert(3, 'strawberry')

# Change a value
fruits[0] = 'Blueberry'

# Remove with pop
fruits.pop(2)

# Reverse list
fruits.reverse()

# sort list
fruits.sort() # alphabically


# Reverse sort
fruits.sort(reverse=True)




print(fruits)