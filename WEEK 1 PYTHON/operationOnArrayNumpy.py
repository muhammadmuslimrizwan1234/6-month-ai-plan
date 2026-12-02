from numpy import *

arr1=array([4, 16, 64])
arr2=array([4, 5, 6])
arr3=arr1+arr2

print(arr3) # it will print [5 7 9] because it will add the elements of arr1 and arr2
print(sin(arr1)) # it will print the sin of the elements of arr1
print(cos(arr1)) # it will print the cos of the elements of arr1
print(log(arr1)) # it will print the log of the elements of arr1
print(sqrt(arr1)) # it will print the sqrt of the elements of arr1
print(sum(arr1)) # it will print the sum of the elements of arr1

#how to copy array

arr4=arr3
print(id(arr3)) # it will print the id of arr3
print(id(arr4)) # it will print the id of arr4 which is same as arr3
# so this is shallow copy because both arr3 and arr4 are pointing to the same memory location
arr4[2]=100 # it will change the value of arr4[3] to 100
print(arr3) 
print(arr4) 

#deep copy means not dependent on each other
arr5=arr3.copy() # it will create a new memory location for arr5
print(id(arr3)) # it will print the id of arr3      
print(id(arr5)) # it will print the id of arr5 which is different from arr3

arr3[2]=200 # it will change the value of arr3[3] to 200
print(arr3) 
print(arr5) # it will print the original value of arr5 because it is not dependent on arr3