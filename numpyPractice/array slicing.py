import numpy as np
'''
Slicing in python means taking elements from one given index to another given index.

We pass slice instead of index like this: [start:end].

We can also define the step, like this: [start:end:step].

If we don't pass start its considered 0

If we don't pass end its considered length of array in that dimension

If we don't pass step its considered 1

'''

arr = np.array([1, 2, 3, 4, 5, 6, 7])
#from beginning to 2 index
print(arr[:2])
#from 2 to end index (does not include the value of index 2)
print(arr[2:])

#reverse the string
print(arr[::-1])
#between 1 and 5 index (does not include index 5 which is value 6)
print(arr[1:5])

#negative slicing
print('Negative slicing ' + '='*20)
#pretty much like the - that we deal in regular array
print(arr[-3:-1])

#using step value to determine the step of the slicing
print("using step values " + '='*50)
arr = np.array([1, 2, 3, 4, 5, 6, 7])
# it basically skips a certain amount and adds it to the list
print(f'Return every other element from index 1 to index 5 and step or skip 2 times: {arr[1:5:2]}')
print(f'Return everything but step 2 (basically skip)-> {arr[::2]}')
