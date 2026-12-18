days=4
match days:
    case 1:
        print("monday....")
    case 2:
        print("Tuesday")    
    case 3:
        print("wensday....")
    case 4:
        print("Thrusday....")    
    case 5:
        print("friday....")
    case 6:
        print("saturday...")    
    case 7:
        print("sunday...")    

days=5
match days:
    case 1|2|3|4|5:
        print("not off...")    
    case 6|7:
        print("off....")        