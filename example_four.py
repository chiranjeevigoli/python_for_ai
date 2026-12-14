# Modifying Nested lists

employees = [
    ["Alex", 25000],
    ["Rahul", 30000],
    ["Priya", 35000]
]

employees[1][1] = 40000

print(employees)


# List Methods

# Adding elements to the python list append(), extend(), insert()

# append() method adds exactly one element at the end of the list.

# list_name.append(element)

employees = ['Alex', 'Rocky', 'Azdine']
employees.append('Cj')
print(employees)

employees.append(['mahi','boby']) # append() preserves the list as one element

print(employees) # append() results None because it modifies the original list in place and doesn't return the modified list

# Excerise

orders = [101, 102, 103]
orders.append(104)
orders.append(105)
print(orders)
print(f'Length of the Orders: {len(orders)}')


# extend() method adds each element from an iterable individually

nums = [10, 20, 30]
nums.extend([40, 50, 60])
print(nums)

letters = ['A', 'B']
letters.extend("DATA")
print(letters)

# extend() with a tuple

numbers = [10, 20, 30]
numbers.extend((40, 50))
print(numbers) # extend() works with other iterables too, including sets, dictionaries, generators

numbers.extend({'Key':1, 'Not Key': 2})
print(numbers)

# Excercise

source = [100, 200, 300]
destination = [400, 500]

source.extend(destination)
print(source)
print(source.extend(destination)) # returns None because it modifies the original list and doesn't return the modified list
print(destination)


# insert() allows to add the element at a particular positon in the list

# list_name.insert(index, element)

employees = ["Alex", "Rahul", "Priya", "John"]
employees.insert(1, "David")
print(employees)

# To insert at the end of the list
employees.insert(len(employees), 'Cj')
print(employees)

# index -1 just inserts the elemnt at last but one position

employees.insert(-1, 'Crazy')
print(employees)

employees.insert(-2, 'XXXX')
print(employees)


# Excercise

tasks = ["Design", "Testing", "Deployment"]
tasks.insert(0, "Planning")
tasks.append("Monitoring")
tasks.extend(["Documentation", "Maintenance"])
print(tasks)
print(f'Length of the list tasks: {len(tasks)}')