# the value in the tuple are unchnageable and cannot be chnage once the tuple is created but we can chnage the tuple by converting it into list and then chnage the value and then convert it back to tuple
mytuple=("apple","banana","cherry")
x=list(mytuple) # converting tuple into list
x.append("orange") # adding new value to the list
mytuple=tuple(x) # converting list back to tuple
print(mytuple)  

# adding tuple to tuple
mytuple1=("apple","banana","cherry")
mytuple2=("orange","kiwi","mango")
mytuple1 +=mytuple2 # adding tuple to tuple
print(mytuple1) # Output: ('apple', 'banana', 'cherry',

# we can not remove items from tuple but we can by converting it into list and then removing the item  and convert back to tuple
mytuple=("apple","banana","cherry")
y=list(mytuple)
y.remove("banana")
mytuple=tuple(y)
print(mytuple)
del mytuple;
print(mytuple) # Output: NameError: name 'mytuple' is not defined
