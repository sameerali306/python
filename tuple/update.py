# x = ("apple", "banana", "cherry")
# y = list(x) 
# y[1] = "kiwi"
# x = tuple(y)

# # print(x)

# tuple=("apple","orange","banana")
# y=("cake",)
# tuple +=y
# print(tuple)

# we can not add or remove item in the tuple but we can change this into list an do the task of add or remove
element=("apple",True,"shakeel aman")
y=list(element)
print(type(y))
y.remove("shakeel aman")
element= tuple(y)
print(element) 