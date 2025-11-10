import numpy as np
'''
NumPy is used to work with arrays. The array object in NumPy is called ndarray.

We can create a NumPy ndarray object by using the array() function
'''
n_array = np.array([1,2,3,4,5,6])
#prints the num py array
print(n_array)
#prints the type of file that it is
print(type(n_array))

#array dimensions
#0D
print('O Dimension array')
array0= np.array(10)
print(array0)
print(type(array0))

#1D
array1 = np.array([1,2,3,4,5,6])
print('1D array')
print(array1)
print(type(array1))

#2D
array2 = np.array([[1,2,3] , [4,5,6]])
print('2D array')
print(array2)
print(type(array2))

#3D
array3 = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print('3D array')
print(array3)
print(type(array3))

#Check number of dimension
print('Number of Dimensions')
print(array3.ndim)
print(array2.ndim)
print(array1.ndim)
print(array0.ndim)

#create an array that has 5 dimensions
print('Creating a NumPy array with 5 dimensions')
arr = np.array([1,2,3,4], ndmin=5)
print(arr)
print(f'Number of dimensions: {arr.ndim}')
