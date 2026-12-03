fruits={"orange","kiwi","mango"}
fruits.add("grapes")
myfruits={"pineapple","papaya"}
fruits.update(myfruits)
fruits.remove("kiwi")#it give an error when the element is not present in the set
fruits.discard("banana")#it also remove the item from the set but it will not give an error if the item is not present in the set
removed=fruits.pop()#it will remove a random item from the set
print(removed)
if removed=="orange":
    print("orange is removed")
else:
    print("orange is not removed")
fruits.clear()
# del fruits
print(fruits)