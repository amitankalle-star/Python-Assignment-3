import sys

# Take input from the user
user_input = input("Enter a value: ")

# Display the details
print("Value entered:", user_input)
print("Data type:", type(user_input))
print("Memory address:", id(user_input))
print("Size in bytes:", sys.getsizeof(user_input))

# Output:-
# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 3>python "Q6-Data Type Memory Address Size in Bytes.py"
# Enter a value: 10
# Value entered: 10
# Data type: <class 'str'>
# Memory address: 1825129004512
# Size in bytes: 43