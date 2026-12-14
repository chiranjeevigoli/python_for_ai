# Updating a single element

employees = ['Alex', 'Rahul', 'Priya', 'John']
employees[1] = 'Ramesh'
print(employees)

# Modifying multiple elements in the list

numbers = [10, 20, 30, 40, 50]
numbers[1:3] = [60, 70]
print(numbers)

# we can also change the lenght of the list

nums = [10, 20, 30, 40, 50, 60]
nums[1:4] = [999]
print(nums)

# Replacing elements using extended slicing

n = [10, 20, 30, 40, 50, 60]
n[::2] = [1,2,3]
print(n) # if the step is greater than 1 then replacement should have same number of elements else ValueError
