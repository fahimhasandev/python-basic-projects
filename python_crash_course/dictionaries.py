# collection which is unordered, changeable and indexed. No duplicate members


# Create a dictionary
person = { 
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30
}
# print(person, type(person))

# Constructor
person2 = dict(first_name="sara", last_name="williams")
print(person2)


# Get value
print(person['first_name'])
print(person.get('last_name'))           

# Add Key/value
person['phone'] = '555-555-5555'
print(person)


#. Get dict keys
print(person.keys())

# Get dict items
print(person.items())


# Copy dict
person3 = person.copy()
person3['city'] = 'Boston'
print(person3)

# Remove an item
del(person['age'])
person.pop('phone')

#Clear
person.clear()
print(person) # empty the dict


# Get length
print(len(person2))


# List of dict
people = [
    

    {
        "name" : "Martha", "age": 30
    },
    {'name': 'keven', "age": 25}
    
]

print(people[1]['name'])