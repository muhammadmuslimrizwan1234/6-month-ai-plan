a=~12
print(a)
print(bin(12))
#now 00001100 binary of 12 now compliments 11110011 now how this become -13
# now 00001101 binary of 13 now compliments 11110010 now add +1 so 2's complement which is -13
# 11110011 which equal to above

c=10 & 12
print(c)
# 10 = 1010   12= 1100 now applying and operator  1000 == 8 which the answer

d=5 | 10 # or
print(d)

e=10 ^ 20 #xor only 1 when value diff 0 when same like 01=1 10=1 00=0 11=0
print(e)

# let suppose 10=1010 now 10<<2 means 10 left shift 2 so 101000 means 40 similary right shift of 10 >> 2 is 10 means 2
print(10<<2 , 10>>2)