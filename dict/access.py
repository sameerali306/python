car={
    "brand":"Toyota",
    "price":25000
}
print(car["brand"]) #this will thrown an error when the key is not present in the dict
print(car.get("price"))  #this is anather way to acccess the value when the keu is not present in the dict it will return none instead of throwing an error
x=car.keys()
car["color"]="white" # this will add a new key value pair to the dict
car["price"]=30000   # when the value is already present in the dict it will update the value of thaat key
print(x)
print(car.values())
print(car.items()) #it retun the key value in the pair format in the form of tuple

if "brand" in car:
    print("yes, 'brand' is present in the car dictionary")