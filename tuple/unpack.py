# unpacking the tuple mean extracting the value from the tuple and assigning it to the variable
mytuple=("apple","banana","cherry")
(a,b,c)=mytuple
print(a) # Output: apple
print(b) # Output: banana
print(c) # Output: cherry
# if the number of the variable are less than the number of the value in the tuple then we can use * to assign the remmaining value to a variable
mytuple1=("apple","banana","cherry","orange","kiwi")
(a,b,*c)=mytuple1 # using * to assign the remaining values to a variable
print(c)
mytuple2=("apple","banana","cherry","orange","kiwi")
(a,*b,c)=mytuple2 # using * to assign the remaining values to a variable
print(a,b,c)