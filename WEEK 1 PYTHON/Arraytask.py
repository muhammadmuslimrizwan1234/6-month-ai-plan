from array import *

arr=array('i',[])
 #here i means signed integer

while True:
    n=int(input("Enter the number you want to add to the array (or -1 to stop): "))
    if n==-1:
        break
    arr.append(n)
print("The array is:", arr)

n=int(input("Enter the number you want to search in the array: "))
# for i in range(len(arr)):
#     if arr[i]==n:
#         print("The number is found at index:", i)
#         break
# else:
#     print("The number is not found in the array")

#Second method to search for a number in the array
print("The number is found at index:", arr.index(n)) 