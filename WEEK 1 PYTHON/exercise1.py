#   # # # #
#   # # # #
#   # # # #
#   # # # #
#want to print this

for i in range(4):
    k=1
    for j in range(4):
        print(" # ",end=" ")
    print()

#   # 
#   # # 
#   # # # 
#   # # # #
#want to print this
print("new pattern")
for i in range(4):
    for j in range(i+1):
        print(" # ",end=" ")
    print()

#   # # # #
#   # # # 
#   # # 
#   # 
#want to print this

print("new pattern")
for i in range(4):
    for j in range(4-i):
        print(" # ",end=" ")
    print()