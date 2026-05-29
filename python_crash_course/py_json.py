# JSON is commonly used wihtn data APIS. Here how we can parse JSON into a python dictionary

import json

#Sample JSON
userJSON = '{"first_name": "John", "last_anme": "Doe", "age": 30}'


# Parse to dict
user = json.loads(userJSON)
print(user)

print(user['first_name'])


car = {"make": 'Ford', "model": "Mustand", 'year': 1970}
carJSON = json.dumps(car)
print(carJSON)