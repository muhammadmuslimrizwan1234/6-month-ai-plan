from array import *
arr=array('i',[1,2,3,4,5,-6]) #here i means signed integer
#I means that the array will only store integer values unsigned
#f means that the array will only store float values
#d means that the array will only store double values
#b means that the array will only store signed char values
#B means that the array will only store unsigned char values
#u means that the array will only store unicode values
#h means that the array will only store signed short values
#H means that the array will only store unsigned short values
#l means that the array will only store signed long values
#L means that the array will only store unsigned long values
print(arr)
arr.reverse()
print(arr)  
print(arr.buffer_info()) #it will give the address of the array and the length of the array
arr2=array('u',['a','b','c','d','e']) #here u means unicode
print(arr2)

newarray=array(arr.typecode, [a**2 for a in arr])
print(newarray) #it will create a new array with the same typecode and values as arr

for i in range(len(newarray)):
    print(newarray[i]) #it will print the values of the new array

for i in newarray:
    print(i) #it will print the values of the new array

