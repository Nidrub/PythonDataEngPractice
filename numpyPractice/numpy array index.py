import numpy as np

arr = np.array(20)
print('0D array access:')
print(arr)
arr = np.array([1,2,3,4,5])
print('='*50)
print('1D array access:')
print(arr[0]) #[element index
#get the third and fourth element
print(arr[3] + arr[4])

#accessing 2D arrays
print('='*50)
print('2D array access:')
arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
print(f'2nd element on 1st row: {arr[0,1]}') #[row, element index]
print(f'5th element 2nd row: {arr[1,4]}')
print(arr)

#accessing 3D arrays
print('='*50)
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print('3D array access:')
"""
arr [0,1,2] prints the value 6
explain:
FIRST DIMENSION
The first number represents the first dimension which contains
[[1, 2, 3], [4, 5, 6]]
and:
[[7, 8, 9], [10, 11, 12]]

since we selected 0 it is
[[1, 2, 3], [4, 5, 6]]

SECOND DIMENSION
The second number represents the second dimension which contains, two arrays:
[1, 2, 3]
and:
[4, 5, 6]

Since we selected 1, we are left with the second array:
[4, 5, 6]

THIRD DIMENSION
The third number represents the third dimension, which contains three values:
4
5
6
Since we selected 2, we end up with the third value:
6
"""
print(f'result to get 6-> {arr[0,1,2]}')
print(f'result to get 11-> {arr[1,1,1]}')
print(arr)

#Acessing the last one like a normal one
arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
print('Last element from 2nd dim: ', arr[1, -1])
