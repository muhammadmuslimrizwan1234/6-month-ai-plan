dict2={"moin":25,"amin":35,"mubin":45}
print(dict2["moin"]) # value of moin
print(dict2.get("rafay",25)) #set value of rafay to 25
print(dict2.get("amin",45)) # since amin already has value its not change its value

key=["muslim","mubin"]
values=[25,95]
dict1=dict(zip(key,values))
print(dict1)

del dict1["muslim"]
print(dict1)

dict1["mariam"]=256
print(dict1)

#dict can have list dict inside it
data={"amin":[25,45,65,96],"Farooq":{"mobile":"03364662","telephone":"4665952"}}

print(data["amin"][2])
print(data["Farooq"]["mobile"]) # so get value inside of list

