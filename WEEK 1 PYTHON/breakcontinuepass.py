#break
available=3
req=int(input("how many wishes you want"))
i=1
while(i<req):
    if(i>available):
        print("max limit reached")
        break #end the loop
    print("Happy Birthday")
    i+=1
#continue
inp1=int(input("enter number"))
print("number not divisible by three are ")
for ij in range(inp1):
    if(ij%3==0):
        continue # stop the remaining code and back to loop
    else:
        print(ij)
#pass
inp1=int(input("enter number"))
print("even numbers are ")
for ik in range(inp1):
    if(ik%2!=0):
        pass # just code run same
    else:
        print(ik)
