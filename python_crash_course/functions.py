# block of code, use curly braces, indentation with tabs or spaces

# Create a function
def sayHello(name="sam"):
    print(f"Hello {name}");

sayHello()

# Return values
def getSum(num1, num2):
    total = num1+ num2
    return total
num = getSum(3, 4)
print(num)
    


# lamba is anonymous function
# lambda can take any number of arguments, but can only have one expression, Very similar to JS arrow functions

getSum2 = lambda num1, num2 : num1 * num2
print(getSum2(4, 5))

