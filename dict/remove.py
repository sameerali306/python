car={
    "brand":"Toyota",
    "model":"Corolla",
    "price":25000,
    "color":"white"
}
car.pop("model") # this will remove the key value pair from the dict
print(car)
car.popitem() # this will remove the last key value pair from the dict
print(car)
del car["price"] # this will remove the key value pair from the dict
print(car)
car.clear() # this will remove all the key value pairs from the dict
print(car)
del car # this will delete the dict completely
print(car) # this will throw an error because the dict has been deleted