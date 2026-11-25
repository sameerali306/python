tech_items = ["laptop", "smartphone", "headphones", "keyboard", "mouse", "monitor", "webcam"]
del tech_items[2]
print(tech_items)
tech_items.remove("laptop") #remove a specific item from a list
print(tech_items)
tech_items.pop(2)#when we give the index the specific index item is remove when we left it empty the last item is delete
print(tech_items)
# del tech_items
# tech_items.clear()
# print(tech_items)
if "laptop" in tech_items:
    print("the element is in tech_items")
