# A tuple is collection which is ordered and unchangeable. Allow duplicate members

# Create tuple
fruits = ('Apples', 'Oranges', 'Grapes')
fruits2 = tuple(("apples", 'oranges', 'grapes'))
print(fruits, fruits2) # <class 'tuple'>


# Single Value need trailing comma
fruits3 = ('Apples',)

# Get value
print(fruits[1])


# Can't change value
# fruits[0] = 'Pears'


# Delete tuple
del fruits2
# print(fruits2) # name 'fruits2' is not defined.
 

# Get Length
print(len(fruits)) # 3
 
 

# A set is collection which is unordered and unindexed. No duplicate members

# Create set
fruits_set = {
    'Apples',
    'Oranges',
    'Grapes'
}

# Check if in set
print('Apples' in fruits_set) # True

# Add to set
fruits_set.add('Mango')


# Remove from set
fruits_set.remove('Grapes') #Grapes removes


# Add duplicate
fruits_set.add('Apples')

# clear set
fruits_set.clear() # empty set()

# Delete
del fruits_set


print(fruits_set)