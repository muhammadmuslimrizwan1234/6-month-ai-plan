a=int(input("enter any number"))

if(a%2==0):
    print("number is even")
elif(a%3==0):
    print("number is divisble by 3")
else:
    print("its odd and not divisible by 3")


print("the odd number before this are")
i=1
while(i<a):
    if(i%2!=0):
        print(i)
    i+=1
print("Number divisible by 3 are")
for j in range(3,a,3):

    print(j)