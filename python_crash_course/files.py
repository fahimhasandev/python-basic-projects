# Python has functions for creating, reading, updating, and deleteing files

# open a file
myFile = open('myfile.txt', 'w')



# Get some info
print('Name: ', myFile.name)
print('Name: ', myFile.closed)
print('Opening Mode: ', myFile.mode)

# Write to file
myFile.write('I love Python')
myFile.write(' and Javascript.')

# Close the file
myFile.close()


# Append to file/add to file
myFile = open('myfile.txt', 'a')
myFile.write(' I also like php.')
myFile.close()


# Read from file
myFile = open('myfile.txt', 'r+')
text = myFile.read()
print(text)