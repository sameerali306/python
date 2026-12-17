car={
    "name":"toyota",
    "model":"camry",
    "year":2020
}
for x in car:
    print(x) #it return the key of the dictioonary

for x in car:
    print(car[x]) #it return the value of the dictionary

for x in car.values():
    print(x) #it return the value of the dictionary    

for x,y in car.items():
    print(x,y) #it return the key and value of the dictionary

for x in car.keys():
    print(x) #it return the key of the dictionary        