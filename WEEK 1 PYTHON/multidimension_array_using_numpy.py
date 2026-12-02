import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]],int) # can give int
arr1=np.array([[10, 11, 12],
                [13, 14, 15],   
                [16, 17, 18]]) # but not neccessary to give int, it will automatically take int

print(arr)

arr2 = np.array([[1, 2, 3.5]])
print(arr2.dtype) # it will automatically take float because of 3.5

arr3=np.linspace(10,100,91) # here 10 start 100 end and 90 is number of elements in between
# if 90 is not given then it will take 50 as default
print(arr3)

arr4=np.arange(10,100,5) # here 10 start 100 end and 5 is step size
print(arr4)

arr5=np.logspace(1,10,10) # here 1 start 100 end and 10 is number of elements in between but not in linear scale but in log scale
print(arr5)

print('%.2f' %arr5[9]) # it will print 10.00 because 10 is the first element of arr5


print(np.zeros(((5,6)))) # it will print 5 rows and 6 columns of zeros