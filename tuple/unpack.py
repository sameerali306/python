# we can extract the data from tuple and paack it into anather variable
fruits="orange","banana","charry"
(green,yellow,red)=fruits
print(green)
print(yellow)
print(red)

#we can add the first and second vaue to varaible var1 var2 and the rest of the value to var3
element="sameer ali","faria hussain","charry",True,False,12,20
(var1,var2,*var3)=element
print(var1)
print(var2)
print(var3)

#if we add the asterisk to the middle of any variable the pthon assign the value to it until the varibale left to fit the other value
items="sameer ali","faria hussain","apple",True,False,12,17,"python"
(first,*second ,third)=items
print(first)
print(second)
print(third)