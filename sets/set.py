#set is a collection which is unordered, unchangeable*, and unindexed. In Python sets are written with curly brackets.
fruits={"apple",'banana',"cherry"}
print(fruits)
#check the type of fruits
print(type(fruits))
#check the length of fruits
print(len(fruits))
#making the set using the set constructor
thisset=set(("apple","banana","cherry"))
print(thisset)
print(type(thisset))

#sets can contain different data types the True and False are considered as 1 and 0 respectively it means that if we add True and 1 to a set it will only keep one of them because they are considered the same value. The same goes for False and 0.
myset={True,False,1,2,3,0}
print(myset)