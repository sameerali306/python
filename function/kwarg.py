# def my_function(*kids):
#   for  x in kids:
#     print("hello,",x)

# my_function("Emil", "Tobias", "Linus","sameer ali","faria hussain")

# def Sum(*number):
#   total=0
#   for x in number:
#     total +=x
#   print(total)
# Sum(2,3,4,5)  
# Sum(5,6,5,10)  
# Sum(5,6,5,10,50) 


def Smallest(*numbers):
    result=[]
    nums=list(numbers)
    while len(nums)>0:
        smallest=nums[0]
        for x in nums:
            if x<smallest:
                smallest=x
        result.append(smallest)
        nums.remove(smallest)
        print(Smallest)
    print(result)
Smallest(45,10,2,3,7,9,1,3)              