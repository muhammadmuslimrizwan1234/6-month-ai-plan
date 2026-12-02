from numpy import *

# arr1=array([[1,2,3,4,5,6],[7,8,9,10,11,12]])
# print(arr1)
# print(arr1.ndim)
# print(arr1.min())
# print(arr1.max())
# print(arr1.shape)
# print(arr1.size)
# print(arr1.flatten()) # it will print the array in 1D

# arr2=arr1.reshape(3,4) # it will reshape the array to 3 rows and 4 columns
# print(arr2)
# arr3=arr1.reshape(2,3,2) # it will reshape the array to 2 rows, 3 columns and 2 depth
# print(arr3)

#now matrix
arrnew=matrix('1 2 3;3 4 5;5 6 7')
arrnew1=arrnew ** 2
print(arrnew1) # it will print the square of the matrix
print(arrnew)
# print(arrnew.min())
# print(arrnew.max())
# print(diagonal(arrnew)) # it will print the diagonal elements of the matrix

#opearations on matrix
mul=arrnew*arrnew1 # it will multiply the two matrices
print(mul)