#python List
a=[1,2,3]
b=["mus",9.4,"hyd",10]
c=[a,b]
# list can have int float string or combine also can have multiple lists in it
#LIST IS MUTABLE
a.append(4) # add at last
print(a)
a.insert(3,17) # add at index 3
print(a.pop()) # remove last
print(a.pop(2)) # remove with index
print("before removing ",a)
a.remove(1) #remove the digit 3 from list
print(a)
del a[2:] # delete all list from index 2 onwards
print(a) 

a.extend([23,45,65,45]) # to append a list use extends
print("after extends",a)

print(min(a))
print(max(a))
print(sum(a))
a.sort() #ascending
print(a)
a.sort(reverse=True)  #descending
print(a)