student={
    "name":"sameer ali",
    "age":21,
} 
student["age"]=22 #this will change the value of the age from 21 to 22
student["hobbies"]=["coding","reading","gaming"] #this will add a new key value pair to the dict
student.update({"name":"faria hussain"}) # we can update multiple key value pairs in the dict using the update method
print(student)
