# A tuple is the  collection which is ordered ,unchangeable and allow duplicate  values.
mytuple=("apple","banana","cherry")
# tuple can also be created using without parentheses
mytuple="apple","banana","cherry"
print(mytuple[0]) # Accessing tuple items using indexing
mytuple=("apple","banana","cherry","apple","cherry")
print(mytuple) # Allowing duplicate values
print(len(mytuple)) # Finding the length of tuple

# create a tuple with one item using a comma
mytuple=("apple",) # tuple with one item
print(type(mytuple)) # Output: <class 'tuple'>

# create a empty tuple
mytuple=() # empty tuple
print(type(mytuple)) # Output: <class 'tuple'>

# a tuple can contain many data types
mytuple=("apple",1,True ,5.5)
print(mytuple) # Output: ('apple', 1, True, 5.5)

mytuple1=tuple(("apple","banana",1,True,5.5)) # using tuple() constructor
print(mytuple1) # Output: ('apple', 'banana', 1, True