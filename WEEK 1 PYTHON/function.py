def add(a,b):
    return a+b  

print(add(10,20))

def cv(x):
    x=x+2
    return x

a=5
print(cv(a))
print(a) # it still gives 5 because the value of a is not changed in the function cv() it is only changed inside the function cv()

def cv1(x):
    x[0]=x[0]+2
    return x    
a1=[1,2,3,4]
print(cv1(a1))
print(a1) # it gives [3,2,3,4] because the value of a1 is changed in the function cv1() it is changed inside the function cv1()