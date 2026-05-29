# A loop is used to iterating over a sequence (list, tuple, dict, set, string)

people = ['John', 'Paul', 'Henderson', 'Sara', 'Susan']


# for loop
# for person in people:
#     print(f"Current Person: {person}")

# break - to stop the loop
# for person in people:
#     if person == 'Henderson':
#         break
#     print(f"Current Person: {person}")

#Continue
# for person in people:
#     if person == 'Sara':
#         continue # skip Sara
#     print(f"Current Person: {person}")
    
# range
for i in range(len(people)):
    print(people[i])
    
for i in range(0, 11):
    print(f"Number: {i}")
    
# While loop
count = 0
while count <= 10:
    print(f'Count: {count}')
    count +=1