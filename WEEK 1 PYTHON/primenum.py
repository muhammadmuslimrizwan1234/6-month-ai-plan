a=int(input("enter number you want to found it prime or not"))
for i in range (2,a):
    if(a%i==0):
        break
else:
    print(a, "is a prime number")