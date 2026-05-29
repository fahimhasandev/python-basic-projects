# if condition are used to decide to do something being True or False
x = 20
y = 20


# Comparison operators (==, !=, >, <, >=, <=)
# if x > y:
#     print(f"{x} is greater than {y}")
# else:
#     print(f" {x} is not greater than {y}")
    

# elif
if x > y:
    print(f"{x} is greater than {y}")
elif x == y:
    print(f"{x} is equal to {y}")
    
    
    
# nested if
if x > 2:
    if x <= 10:
        print(f"{x} is greater than 2 and less than or equal to 10")


# Logical operator (and , or, not) - used to combine conditiona; statements


# and 
if x > 2 and x <=10:
    print(f"{x} is greater than 2 and less than or equal to 10")
    

# Or
if x> 2 or x <= 10:
    print(f"{x} is greater than 2 or less than or equal to 10")

# not
if not (x == y) :
    print(f"{x} is not equal to {y}")





# Mebership Operators (not, not in ) - Membership operators are used to test if a sequence is presented in an object  or not

numbers = [1, 2, 3, 4, 5]

a = 26
# in
if a in numbers:
    print(x in numbers)
    
    
# Not in
if a not in numbers:
    print(x not in numbers)
    



# Identity operators (is, is not) -compare the objects

# is
if x is y:
    print(f"{x} is {y}")

# is not
if x is not y:
    print(f"{x} is not {y}")