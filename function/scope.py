def fun():
    global x # we make the  x as the global variable to use it outside the function
    x="sameer ali"
    print(x)
fun()  
print(x)  

def adding():
    num1=2
    def inner():
        num2=3
        print(num1+num2)
    inner()
adding()        

def nextLevel():
    x="hello"
    def info():
        nonlocal x
        x="hi"
        print(x)
    info()
    print(x)
nextLevel()     

x="boy"
def outer():
    x="sameer ali"
    def inner():
        nonlocal x
        x="faria hussain"
        def mostInner():
            nonlocal x
            x="girl"
            print(x)
        mostInner()    
    print(f"name is {x}")  
outer()
print(x)      