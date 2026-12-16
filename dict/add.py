car={
    "name":"toyota",
    "price":25000
}
car["color"]="white" # this will add a new key value pair to the dict
print(car)
car.update({"price":30000,"color":"black"}) # we can update multiple key value pairs in the dict using the update method
print(car)