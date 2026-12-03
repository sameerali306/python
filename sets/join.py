set1={"apple","banana","cherry"}
set2=("date","elderberry","fig")
set3=set1.union(set2)#the union() method returns a set that contains all items from both sets, duplicates are excluded aand the order of the elements is not guaranteed. and also join set to other data types like list, tuple, dictionary etc.
# set4=set1|set2 # it do not join set to other data type only join set to set
print(set3)
fruits={"apple","banana","cherry"}
vehicles={"car","bike","bus"}
buildings={"house","school","hospital"}
all=fruits|vehicles|buildings
print(all)

#the intersection() method returns a set that contains the similarity between two or more sets. In other words, it returns a set that contains all items that are present in all sets.
set1={"apple","banana","cherry"}
set2={"banana","kiwi","mango"}
set3=set1.intersection(set2)
set3=set1&set2
print(set3)

#difference() method returns a set that contains the difference between two or more sets. In other words, it returns a set that contains all items that are present in the first set but not in the other sets.
set1={"apple","banana","cherry"}
set2={"banana","kiwi","mango"}
set3=set1.difference(set2)
# set3=set1-set2
print(set3)