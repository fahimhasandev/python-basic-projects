# modularity - set of function for application. There are core python modules. Modules can install using the pip manager as well as custom modules.

import datetime;
from datetime import date
import time
from time import time


# pip module
# from CamelCase import camelcase
from validator import validate_email

# print(datetime.date.today())
today = datetime.date.today()

today2 = date.today()
print(today2)

timestamp = time()
print(timestamp)

# c = CamelCase()
# print(c.hump('Hello world'))


email = 'test.test.com'
if validate_email(email):
    print('Email is valid')
else:
    print('Email is bad')